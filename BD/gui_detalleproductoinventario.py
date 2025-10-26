import tkinter as tk
from tkinter import ttk, messagebox
from database import SessionLocal, Detalle_productoInv, Productos

class ManagerDetalleProdInv:
    def __init__(self, db):
        self.db = db
    def crear_detalle_prod_inv(self, id_producto, cantidad_actual):
        nuevo_detalle = Detalle_productoInv(id_producto=id_producto, cantidad_actual=cantidad_actual)
        self.db.add(nuevo_detalle)
        self.db.commit()
        self.db.refresh(nuevo_detalle)
        return nuevo_detalle
    def obtener_detalle_prod_inv_id(self, id_detalle):
        return self.db.query(Detalle_productoInv).filter(Detalle_productoInv.id_detalle == id_detalle).first()
    def actualizar_detalle_prod_inv(self, id_detalle, id_producto, cantidad_actual):
        detalle = self.obtener_detalle_prod_inv_id(id_detalle)
        if detalle:
            detalle.id_producto = id_producto
            detalle.cantidad_actual = cantidad_actual
            self.db.commit()
            self.db.refresh(detalle)
            return detalle
        return None
    def eliminar_detalle_prod_inv(self, id_detalle):
        detalle = self.obtener_detalle_prod_inv_id(id_detalle)
        if detalle:
            self.db.delete(detalle)
            self.db.commit()
            return True
        return False
    def obtener_todos_detalle_prod_inv(self):
        return self.db.query(Detalle_productoInv).all()
    def obtener_productos(self):
        return self.db.query(Productos).all()

class DetalleProductoInvTab:
    def __del__(self):
        try:
            self.db.close()
        except Exception:
            pass
    def __init__(self, parent):
        self.parent = parent
        self.db = SessionLocal()
        self.crud = ManagerDetalleProdInv(self.db)

        self.label_id = tk.Label(parent, text="ID Detalle:")
        self.entry_id = tk.Entry(parent, state="readonly", width=10)
        self.label_producto = tk.Label(parent, text="Producto:")
        self.combo_producto = ttk.Combobox(parent, state="readonly", width=18)
        self.label_cantidad = tk.Label(parent, text="Cantidad Actual:")
        self.entry_cantidad = tk.Entry(parent, width=10)
        self.cargar_productos()

        self.boton_crear = tk.Button(parent, text="Crear", command=self.crear_detalle, width=12)
        self.boton_actualizar = tk.Button(parent, text="Actualizar", command=self.actualizar_detalle, width=12)
        self.boton_eliminar = tk.Button(parent, text="Eliminar", command=self.eliminar_detalle, width=12)
        self.boton_todos = tk.Button(parent, text="Mostrar Todos", command=self.mostrar_todos, width=12)
        self.boton_limpiar = tk.Button(parent, text="Limpiar", command=self.limpiar, width=12)

        self.lista_detalles = tk.Listbox(parent, width=90, height=12)
        self.lista_detalles.bind('<<ListboxSelect>>', self.seleccionar_detalle)

        # Layout
        self.label_id.grid(row=0, column=0, sticky="e", padx=2, pady=2)
        self.entry_id.grid(row=0, column=1, padx=2, pady=2)
        self.label_producto.grid(row=1, column=0, sticky="e", padx=2, pady=2)
        self.combo_producto.grid(row=1, column=1, padx=2, pady=2)
        self.label_cantidad.grid(row=1, column=2, sticky="e", padx=2, pady=2)
        self.entry_cantidad.grid(row=1, column=3, padx=2, pady=2)
        self.boton_crear.grid(row=2, column=0, pady=8)
        self.boton_actualizar.grid(row=2, column=1, pady=8)
        self.boton_eliminar.grid(row=2, column=2, pady=8)
        self.boton_todos.grid(row=2, column=3, pady=8)
        self.boton_limpiar.grid(row=2, column=4, pady=8)
        self.lista_detalles.grid(row=3, column=0, columnspan=5, padx=5, pady=10)

        self.mostrar_todos()

    def cargar_productos(self):
        productos = self.crud.obtener_productos()
        self.productos_dict = {p.nombre: p.id_producto for p in productos}
        self.combo_producto['values'] = list(self.productos_dict.keys())

    def crear_detalle(self):
        producto_nombre = self.combo_producto.get()
        cantidad = self.entry_cantidad.get().strip()
        if not (producto_nombre and cantidad):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        try:
            cantidad = float(cantidad)
        except ValueError:
            messagebox.showerror("Error", "La cantidad debe ser un número.")
            return
        id_producto = self.productos_dict.get(producto_nombre)
        if not id_producto:
            messagebox.showerror("Error", "Producto inválido.")
            return
        detalle = self.crud.crear_detalle_prod_inv(id_producto, cantidad)
        messagebox.showinfo("Éxito", f"Detalle creado para producto: {producto_nombre}")
        self.limpiar()

    def actualizar_detalle(self):
        id_detalle = self.entry_id.get().strip()
        producto_nombre = self.combo_producto.get()
        cantidad = self.entry_cantidad.get().strip()
        if not (id_detalle and producto_nombre and cantidad):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        try:
            id_detalle = int(id_detalle)
            cantidad = float(cantidad)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser entero y cantidad debe ser un número.")
            return
        id_producto = self.productos_dict.get(producto_nombre)
        if not id_producto:
            messagebox.showerror("Error", "Producto inválido.")
            return
        actualizado = self.crud.actualizar_detalle_prod_inv(id_detalle, id_producto, cantidad)
        if actualizado:
            messagebox.showinfo("Actualizado", f"Detalle actualizado para producto: {producto_nombre}")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Detalle no encontrado.")

    def eliminar_detalle(self):
        id_detalle = self.entry_id.get().strip()
        if not id_detalle:
            messagebox.showwarning("Error", "Seleccione un detalle de la lista para eliminar.")
            return
        try:
            id_detalle = int(id_detalle)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser un número entero.")
            return
        eliminado = self.crud.eliminar_detalle_prod_inv(id_detalle)
        if eliminado:
            messagebox.showinfo("Eliminado", "Detalle eliminado correctamente.")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Detalle no encontrado.")

    def mostrar_todos(self):
        self.lista_detalles.delete(0, tk.END)
        detalles = self.crud.obtener_todos_detalle_prod_inv()
        for d in detalles:
            producto = d.producto.nombre if hasattr(d, 'producto') and d.producto else d.id_producto
            self.lista_detalles.insert(tk.END, f"ID: {d.id_detalle} | Producto: {producto} | Cantidad Actual: {d.cantidad_actual}")

    def seleccionar_detalle(self, event):
        if not self.lista_detalles.curselection():
            return
        index = self.lista_detalles.curselection()[0]
        detalles = self.crud.obtener_todos_detalle_prod_inv()
        detalle = detalles[index]
        self.set_entry(self.entry_id, str(detalle.id_detalle))
        if hasattr(detalle, 'producto') and detalle.producto:
            self.combo_producto.set(detalle.producto.nombre)
        else:
            self.combo_producto.set('')
        self.set_entry(self.entry_cantidad, str(detalle.cantidad_actual))

    def set_entry(self, entry, value):
        entry.configure(state="normal")
        entry.delete(0, tk.END)
        entry.insert(0, value)
        if entry == self.entry_id:
            entry.configure(state="readonly")

    def limpiar(self):
        self.set_entry(self.entry_id, "")
        self.combo_producto.set('')
        self.set_entry(self.entry_cantidad, "")
        self.lista_detalles.selection_clear(0, tk.END)
        self.mostrar_todos()

    def cerrar(self):
        self.db.close()
