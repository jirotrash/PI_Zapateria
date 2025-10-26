import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox
from database import SessionLocal, Productos
import tkinter as tk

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

        # Frame principal
        main_frame = ttk.Frame(parent, padding=15)
        main_frame.pack(fill="both", expand=True)

        # Configura columnas para formulario y lista
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=2)
        main_frame.rowconfigure(1, weight=1)

        # Título centrado
        ttk.Label(main_frame, text="Gestión de Productos", font=("Segoe UI", 16, "bold"), bootstyle="primary")\
            .grid(row=0, column=0, columnspan=2, pady=(0, 15), sticky="ew")

        # Frame para formulario (izquierda)
        form_frame = ttk.Frame(main_frame)
        form_frame.grid(row=1, column=0, sticky="nw", padx=10, pady=10)

        # Frame para lista (derecha, alineado arriba)
        list_frame = ttk.Frame(main_frame)
        list_frame.grid(row=1, column=1, sticky="nw", padx=10, pady=10)

        # Fila 1
        ttk.Label(form_frame, text="ID Producto:", bootstyle="secondary").grid(row=0, column=0, sticky="e", padx=2, pady=2)
        self.entry_id = ttk.Entry(form_frame, bootstyle="info", state="readonly", width=10, justify="center")
        self.entry_id.grid(row=0, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="Nombre:", bootstyle="secondary").grid(row=0, column=2, sticky="e", padx=2, pady=2)
        self.entry_nombre = ttk.Entry(form_frame, bootstyle="success", width=20)
        self.entry_nombre.grid(row=0, column=3, padx=2, pady=2)

        # Fila 2
        ttk.Label(form_frame, text="Descripción:", bootstyle="secondary").grid(row=1, column=0, sticky="e", padx=2, pady=2)
        self.entry_descripcion = ttk.Entry(form_frame, bootstyle="info", width=30)
        self.entry_descripcion.grid(row=1, column=1, columnspan=3, padx=2, pady=2, sticky="ew")

        # Fila 3
        ttk.Label(form_frame, text="Precio:", bootstyle="secondary").grid(row=2, column=0, sticky="e", padx=2, pady=2)
        self.entry_precio = ttk.Entry(form_frame, bootstyle="warning", width=10)
        self.entry_precio.grid(row=2, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="Talla:", bootstyle="secondary").grid(row=2, column=2, sticky="e", padx=2, pady=2)
        self.combo_talla = ttk.Combobox(form_frame, state="readonly", width=10, bootstyle="info")
        self.combo_talla['values'] = [str(i) for i in range(14, 27)]
        self.combo_talla.grid(row=2, column=3, padx=2, pady=2)

        # Fila 4
        ttk.Label(form_frame, text="Modelo:", bootstyle="secondary").grid(row=3, column=0, sticky="e", padx=2, pady=2)
        self.entry_modelo = ttk.Entry(form_frame, bootstyle="info", width=15)
        self.entry_modelo.grid(row=3, column=1, padx=2, pady=2)

        # Botones modernos alineados horizontalmente
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=4, column=0, columnspan=4, pady=8)
        ttk.Button(btn_frame, text="Crear", command=self.crear_producto, bootstyle="success-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Actualizar", command=self.actualizar_producto, bootstyle="warning-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Eliminar", command=self.eliminar_producto, bootstyle="danger-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Mostrar Todos", command=self.mostrar_todos, bootstyle="info-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Limpiar", command=self.limpiar, bootstyle="secondary-outline").pack(side="left", padx=5)

        # Listbox con Scrollbar a la derecha, estilo moderno
        self.lista_productos = tk.Listbox(
            list_frame,
            width=70,
            height=18,
            font=("Segoe UI", 11),
            borderwidth=0,
            highlightthickness=1,
            relief="flat",
            selectbackground="#0d6efd",
            selectforeground="#ffffff"
        )
        self.scrollbar = ttk.Scrollbar(
            list_frame,
            orient="vertical",
            command=self.lista_productos.yview,
            bootstyle="info-round"
        )
        self.lista_productos.config(yscrollcommand=self.scrollbar.set)
        self.lista_productos.pack(side="left", fill="both", expand=True, padx=(0, 2), pady=2)
        self.scrollbar.pack(side="right", fill="y", pady=2)
        self.lista_productos.bind('<<ListboxSelect>>', self.seleccionar_producto)

        self.mostrar_todos()

    def crear_producto(self):
        nombre = self.entry_nombre.get().strip()
        descripcion = self.entry_descripcion.get().strip()
        precio = self.entry_precio.get().strip()
        talla = self.combo_talla.get().strip()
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
        talla = self.combo_talla.get().strip()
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
            self.lista_productos.insert(
                tk.END,
                f"ID: {p.id_producto} | {p.nombre} | Desc: {p.descripcion} | Precio: {p.precio} | Talla: {p.talla} | Modelo: {p.modelo}"
            )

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
        self.combo_talla.set(producto.talla)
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
        self.combo_talla.set("")
        self.set_entry(self.entry_modelo, "")
        self.lista_productos.selection_clear(0, tk.END)
        self.mostrar_todos()

    def cerrar(self):
        self.db.close()
