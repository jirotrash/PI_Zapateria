
import tkinter as tk
from tkinter import ttk, messagebox
from database import SessionLocal, Productos

class ManagerProductos:
    def __init__(self, db):
        self.db = db
    def crear_productos(self, nombre, descripcion, precio, talla, modelo):
        nuevo_producto = Productos(nombre=nombre, descripcion=descripcion, precio=precio, talla=talla, modelo=modelo)
        self.db.add(nuevo_producto)
        self.db.commit()
        self.db.refresh(nuevo_producto)
        return nuevo_producto
    def obtener_producto_id(self, id_producto):
        return self.db.query(Productos).filter(Productos.id_producto == id_producto).first()
    def actualizar_productos(self, id_producto, nombre, descripcion, precio, talla, modelo):
        producto = self.obtener_producto_id(id_producto)
        if producto:
            producto.nombre = nombre
            producto.descripcion = descripcion
            producto.precio = precio
            producto.talla = talla
            producto.modelo = modelo
            self.db.commit()
            self.db.refresh(producto)
            return producto
        return None
    def eliminar_productos(self, id_producto):
        producto = self.obtener_producto_id(id_producto)
        if producto:
            self.db.delete(producto)
            self.db.commit()
            return True
        return False
    def obtener_todos_productos(self):
        return self.db.query(Productos).all()

class ProductosTab:
    def __del__(self):
        try:
            self.db.close()
        except Exception:
            pass
    def __init__(self, parent):
        self.parent = parent
        self.db = SessionLocal()
        self.crud = ManagerProductos(self.db)

        self.label_id = tk.Label(parent, text="ID Producto:")
        self.entry_id = tk.Entry(parent, state="readonly", width=10)
        self.label_nombre = tk.Label(parent, text="Nombre:")
        self.entry_nombre = tk.Entry(parent, width=20)
        self.label_descripcion = tk.Label(parent, text="Descripción:")
        self.entry_descripcion = tk.Entry(parent, width=30)
        self.label_precio = tk.Label(parent, text="Precio:")
        self.entry_precio = tk.Entry(parent, width=10)
        self.label_talla = tk.Label(parent, text="Talla:")
        self.entry_talla = tk.Entry(parent, width=10)
        self.label_modelo = tk.Label(parent, text="Modelo:")
        self.entry_modelo = tk.Entry(parent, width=15)

        self.boton_crear = tk.Button(parent, text="Crear", command=self.crear_producto, width=12)
        self.boton_actualizar = tk.Button(parent, text="Actualizar", command=self.actualizar_producto, width=12)
        self.boton_eliminar = tk.Button(parent, text="Eliminar", command=self.eliminar_producto, width=12)
        self.boton_todos = tk.Button(parent, text="Mostrar Todos", command=self.mostrar_todos, width=12)
        self.boton_limpiar = tk.Button(parent, text="Limpiar", command=self.limpiar, width=12)

        self.lista_productos = tk.Listbox(parent, width=90, height=12)
        self.lista_productos.bind('<<ListboxSelect>>', self.seleccionar_producto)

        # Layout
        self.label_id.grid(row=0, column=0, sticky="e", padx=2, pady=2)
        self.entry_id.grid(row=0, column=1, padx=2, pady=2)
        self.label_nombre.grid(row=1, column=0, sticky="e", padx=2, pady=2)
        self.entry_nombre.grid(row=1, column=1, padx=2, pady=2)
        self.label_descripcion.grid(row=1, column=2, sticky="e", padx=2, pady=2)
        self.entry_descripcion.grid(row=1, column=3, padx=2, pady=2)
        self.label_precio.grid(row=2, column=0, sticky="e", padx=2, pady=2)
        self.entry_precio.grid(row=2, column=1, padx=2, pady=2)
        self.label_talla.grid(row=2, column=2, sticky="e", padx=2, pady=2)
        self.entry_talla.grid(row=2, column=3, padx=2, pady=2)
        self.label_modelo.grid(row=2, column=4, sticky="e", padx=2, pady=2)
        self.entry_modelo.grid(row=2, column=5, padx=2, pady=2)
        self.boton_crear.grid(row=3, column=0, pady=8)
        self.boton_actualizar.grid(row=3, column=1, pady=8)
        self.boton_eliminar.grid(row=3, column=2, pady=8)
        self.boton_todos.grid(row=3, column=3, pady=8)
        self.boton_limpiar.grid(row=3, column=4, pady=8)
        self.lista_productos.grid(row=4, column=0, columnspan=6, padx=5, pady=10)

        self.mostrar_todos()

    def crear_producto(self):
        nombre = self.entry_nombre.get().strip()
        descripcion = self.entry_descripcion.get().strip()
        precio = self.entry_precio.get().strip()
        talla = self.entry_talla.get().strip()
        modelo = self.entry_modelo.get().strip()
        if not (nombre and descripcion and precio and talla and modelo):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        try:
            precio = float(precio)
        except ValueError:
            messagebox.showerror("Error", "El precio debe ser un número.")
            return
        producto = self.crud.crear_productos(nombre, descripcion, precio, talla, modelo)
        messagebox.showinfo("Éxito", f"Producto creado: {producto.nombre}")
        self.limpiar()

    def actualizar_producto(self):
        id_producto = self.entry_id.get().strip()
        nombre = self.entry_nombre.get().strip()
        descripcion = self.entry_descripcion.get().strip()
        precio = self.entry_precio.get().strip()
        talla = self.entry_talla.get().strip()
        modelo = self.entry_modelo.get().strip()
        if not (id_producto and nombre and descripcion and precio and talla and modelo):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        try:
            id_producto = int(id_producto)
            precio = float(precio)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser entero y precio debe ser un número.")
            return
        actualizado = self.crud.actualizar_productos(id_producto, nombre, descripcion, precio, talla, modelo)
        if actualizado:
            messagebox.showinfo("Actualizado", f"Producto actualizado: {actualizado.nombre}")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Producto no encontrado.")

    def eliminar_producto(self):
        id_producto = self.entry_id.get().strip()
        if not id_producto:
            messagebox.showwarning("Error", "Seleccione un producto de la lista para eliminar.")
            return
        try:
            id_producto = int(id_producto)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser un número entero.")
            return
        eliminado = self.crud.eliminar_productos(id_producto)
        if eliminado:
            messagebox.showinfo("Eliminado", "Producto eliminado correctamente.")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Producto no encontrado.")

    def mostrar_todos(self):
        self.lista_productos.delete(0, tk.END)
        productos = self.crud.obtener_todos_productos()
        for p in productos:
            self.lista_productos.insert(tk.END, f"ID: {p.id_producto} | {p.nombre} | Desc: {p.descripcion} | Precio: {p.precio} | Talla: {p.talla} | Modelo: {p.modelo}")

    def seleccionar_producto(self, event):
        if not self.lista_productos.curselection():
            return
        index = self.lista_productos.curselection()[0]
        productos = self.crud.obtener_todos_productos()
        producto = productos[index]
        self.set_entry(self.entry_id, str(producto.id_producto))
        self.set_entry(self.entry_nombre, producto.nombre)
        self.set_entry(self.entry_descripcion, producto.descripcion)
        self.set_entry(self.entry_precio, str(producto.precio))
        self.set_entry(self.entry_talla, producto.talla)
        self.set_entry(self.entry_modelo, producto.modelo)

    def set_entry(self, entry, value):
        entry.configure(state="normal")
        entry.delete(0, tk.END)
        entry.insert(0, value)
        if entry == self.entry_id:
            entry.configure(state="readonly")

    def limpiar(self):
        self.set_entry(self.entry_id, "")
        self.set_entry(self.entry_nombre, "")
        self.set_entry(self.entry_descripcion, "")
        self.set_entry(self.entry_precio, "")
        self.set_entry(self.entry_talla, "")
        self.set_entry(self.entry_modelo, "")
        self.lista_productos.selection_clear(0, tk.END)
        self.mostrar_todos()

    def cerrar(self):
        self.db.close()
