import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox
from database import SessionLocal, Detalle_Producto, Productos
import tkinter as tk

class ManagerDetalleProducto:
    def __init__(self, db):
        self.db = db
    def crear_detalle_producto(self, id_producto, cantidadproducto):
        nuevo_detalle = Detalle_Producto(id_producto=id_producto, cantidadproducto=cantidadproducto)
        self.db.add(nuevo_detalle)
        self.db.commit()
        self.db.refresh(nuevo_detalle)
        return nuevo_detalle
    def obtener_detalle_producto_id(self, id_detalle):
        return self.db.query(Detalle_Producto).filter(Detalle_Producto.id_detalle == id_detalle).first()
    def actualizar_detalle_producto(self, id_detalle, id_producto, cantidadproducto):
        detalle = self.obtener_detalle_producto_id(id_detalle)
        if detalle:
            detalle.id_producto = id_producto
            detalle.cantidadproducto = cantidadproducto
            self.db.commit()
            self.db.refresh(detalle)
            return detalle
        return None
    def eliminar_detalle_producto(self, id_detalle):
        detalle = self.obtener_detalle_producto_id(id_detalle)
        if detalle:
            self.db.delete(detalle)
            self.db.commit()
            return True
        return False
    def obtener_todos_detalle_productos(self):
        return self.db.query(Detalle_Producto).all()
    def obtener_productos(self):
        return self.db.query(Productos).all()

class DetalleProductoTab:
    def __del__(self):
        try:
            self.db.close()
        except Exception:
            pass

    def __init__(self, parent):
        self.parent = parent
        self.db = SessionLocal()
        self.crud = ManagerDetalleProducto(self.db)

        # Frame principal
        main_frame = ttk.Frame(parent, padding=15)
        main_frame.pack(fill="both", expand=True)

        # Título destacado
        ttk.Label(main_frame, text="Gestión de Detalle de Producto", font=("Segoe UI", 16, "bold"), bootstyle="primary")\
            .grid(row=0, column=0, columnspan=2, pady=(0, 15), sticky="ew")

        # Frame para formulario (izquierda)
        form_frame = ttk.Frame(main_frame)
        form_frame.grid(row=1, column=0, sticky="nw", padx=10, pady=10)

        # Frame para lista (derecha)
        list_frame = ttk.Frame(main_frame)
        list_frame.grid(row=1, column=1, sticky="nw", padx=10, pady=10)

        # Fila 1
        ttk.Label(form_frame, text="ID Detalle:", bootstyle="secondary").grid(row=0, column=0, sticky="e", padx=2, pady=2)
        self.entry_id = ttk.Entry(form_frame, bootstyle="info", state="readonly", width=10, justify="center")
        self.entry_id.grid(row=0, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="Producto:", bootstyle="secondary").grid(row=1, column=0, sticky="e", padx=2, pady=2)
        self.combo_producto = ttk.Combobox(form_frame, state="readonly", width=18, bootstyle="success")
        self.combo_producto.grid(row=1, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="Cantidad:", bootstyle="secondary").grid(row=1, column=2, sticky="e", padx=2, pady=2)
        self.entry_cantidad = ttk.Entry(form_frame, bootstyle="warning", width=10)
        self.entry_cantidad.grid(row=1, column=3, padx=2, pady=2)
        self.cargar_productos()

        # Botones alineados horizontalmente
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=2, column=0, columnspan=4, pady=8)
        ttk.Button(btn_frame, text="Crear", command=self.crear_detalle, bootstyle="success-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Actualizar", command=self.actualizar_detalle, bootstyle="warning-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Eliminar", command=self.eliminar_detalle, bootstyle="danger-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Mostrar Todos", command=self.mostrar_todos, bootstyle="info-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Limpiar", command=self.limpiar, bootstyle="secondary-outline").pack(side="left", padx=5)

        # Listbox con Scrollbar a la derecha, estilo moderno
        self.lista_detalles = tk.Listbox(
            list_frame,
            width=60,
            height=16,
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
            command=self.lista_detalles.yview,
            bootstyle="info-round"
        )
        self.lista_detalles.config(yscrollcommand=self.scrollbar.set)
        self.lista_detalles.pack(side="left", fill="both", expand=True, padx=(0, 2), pady=2)
        self.scrollbar.pack(side="right", fill="y", pady=2)
        self.lista_detalles.bind('<<ListboxSelect>>', self.seleccionar_detalle)

        self.mostrar_todos()

    def cargar_productos(self):
        # Cierra la sesión y crea una nueva para forzar productos frescos
        try:
            self.db.close()
        except Exception:
            pass
        self.db = SessionLocal()
        self.crud = ManagerDetalleProducto(self.db)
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
        detalle = self.crud.crear_detalle_producto(id_producto, cantidad)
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
        actualizado = self.crud.actualizar_detalle_producto(id_detalle, id_producto, cantidad)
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
        eliminado = self.crud.eliminar_detalle_producto(id_detalle)
        if eliminado:
            messagebox.showinfo("Eliminado", "Detalle eliminado correctamente.")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Detalle no encontrado.")

    def mostrar_todos(self):
        self.lista_detalles.delete(0, tk.END)
        detalles = self.crud.obtener_todos_detalle_productos()
        for d in detalles:
            producto = d.producto.nombre if hasattr(d, 'producto') and d.producto else d.id_producto
            self.lista_detalles.insert(tk.END, f"ID: {d.id_detalle} | Producto: {producto} | Cantidad: {d.cantidadproducto}")

    def seleccionar_detalle(self, event):
        if not self.lista_detalles.curselection():
            return
        index = self.lista_detalles.curselection()[0]
        detalles = self.crud.obtener_todos_detalle_productos()
        detalle = detalles[index]
        self.set_entry(self.entry_id, str(detalle.id_detalle))
        if hasattr(detalle, 'producto') and detalle.producto:
            self.combo_producto.set(detalle.producto.nombre)
        else:
            self.combo_producto.set('')
        self.set_entry(self.entry_cantidad, str(detalle.cantidadproducto))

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
