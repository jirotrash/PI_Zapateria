import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox
from database import SessionLocal, Inventario, Productos
import tkinter as tk

class ManagerInventario:
    def __init__(self, db):
        self.db = db
    def crear_inventario(self, id_producto, cantminima, cantmaxima):
        nuevo_inventario = Inventario(id_producto=id_producto, cantminima=cantminima, cantmaxima=cantmaxima)
        self.db.add(nuevo_inventario)
        self.db.commit()
        self.db.refresh(nuevo_inventario)
        return nuevo_inventario
    def obtener_inventario_id(self, id_inventario):
        return self.db.query(Inventario).filter(Inventario.id_inventario == id_inventario).first()
    def actualizar_inventario(self, id_inventario, id_producto, cantminima, cantmaxima):
        inventario = self.obtener_inventario_id(id_inventario)
        if inventario:
            inventario.id_producto = id_producto
            inventario.cantminima = cantminima
            inventario.cantmaxima = cantmaxima
            self.db.commit()
            self.db.refresh(inventario)
            return inventario
        return None
    def eliminar_inventario(self, id_inventario):
        inventario = self.obtener_inventario_id(id_inventario)
        if inventario:
            self.db.delete(inventario)
            self.db.commit()
            return True
        return False
    def obtener_todos_inventarios(self):
        return self.db.query(Inventario).all()
    def obtener_productos(self):
        return self.db.query(Productos).all()

class InventarioTab:
    def __del__(self):
        try:
            self.db.close()
        except Exception:
            pass

    def __init__(self, parent):
        self.parent = parent
        self.db = SessionLocal()
        self.crud = ManagerInventario(self.db)

        # Frame principal
        main_frame = ttk.Frame(parent, padding=15)
        main_frame.pack(fill="both", expand=True)

        # Título con icono de inventario
        titulo_frame = ttk.Frame(main_frame)
        titulo_frame.grid(row=0, column=0, columnspan=2, pady=(0, 15), sticky="ew")
        try:
            from PIL import Image, ImageTk
            imagen = Image.open("Resources/inventario.png").resize((60, 60))
            self.img_inv = ImageTk.PhotoImage(imagen)
            ttk.Label(titulo_frame, image=self.img_inv).pack(side="left", padx=(0, 10))
        except Exception:
            pass
        ttk.Label(titulo_frame, text="Gestión de Inventario", font=("Segoe UI", 16, "bold"), bootstyle="primary").pack(side="left")

        # Frame para formulario (izquierda)
        form_frame = ttk.LabelFrame(main_frame, text="Detalle de Inventario", bootstyle="info")
        form_frame.grid(row=1, column=0, sticky="nw", padx=10, pady=10)

        # Frame para lista (derecha)
        list_frame = ttk.LabelFrame(main_frame, text="Lista de Inventario", bootstyle="secondary")
        list_frame.grid(row=1, column=1, sticky="nsew", padx=10, pady=10)
        main_frame.columnconfigure(1, weight=2)
        main_frame.rowconfigure(1, weight=1)

        # Fila 1
        ttk.Label(form_frame, text="ID:", bootstyle="secondary").grid(row=0, column=0, sticky="e", padx=2, pady=2)
        self.entry_id = ttk.Entry(form_frame, bootstyle="info", state="readonly", width=10, justify="center")
        self.entry_id.grid(row=0, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="Producto:", bootstyle="secondary").grid(row=0, column=2, sticky="e", padx=2, pady=2)
        self.combo_producto = ttk.Combobox(form_frame, state="readonly", width=20, bootstyle="success")
        self.combo_producto.grid(row=0, column=3, padx=2, pady=2)
        self.cargar_productos()

        # Fila 2
        ttk.Label(form_frame, text="Cantidad Mínima:", bootstyle="secondary").grid(row=1, column=0, sticky="e", padx=2, pady=2)
        self.entry_cantmin = ttk.Entry(form_frame, bootstyle="warning", width=12)
        self.entry_cantmin.grid(row=1, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="Cantidad Máxima:", bootstyle="secondary").grid(row=1, column=2, sticky="e", padx=2, pady=2)
        self.entry_cantmax = ttk.Entry(form_frame, bootstyle="warning", width=12)
        self.entry_cantmax.grid(row=1, column=3, padx=2, pady=2)

        # Botones alineados horizontalmente
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=2, column=0, columnspan=4, pady=8)
        ttk.Button(btn_frame, text="Crear", command=self.crear_inventario, bootstyle="success-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Actualizar", command=self.actualizar_inventario, bootstyle="warning-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Eliminar", command=self.eliminar_inventario, bootstyle="danger-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Mostrar Todos", command=self.mostrar_todos, bootstyle="info-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Limpiar", command=self.limpiar, bootstyle="secondary-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Refrescar Productos", command=self.cargar_productos, bootstyle="primary-outline").pack(side="left", padx=5)

        # Treeview moderno para lista de inventario
        columns = ("id", "producto", "minima", "maxima")
        self.tree_inventario = ttk.Treeview(
            list_frame,
            columns=columns,
            show="headings",
            selectmode="browse",
            bootstyle="info"
        )
        self.tree_inventario.heading("id", text="ID")
        self.tree_inventario.heading("producto", text="Producto")
        self.tree_inventario.heading("minima", text="Cantidad Mínima")
        self.tree_inventario.heading("maxima", text="Cantidad Máxima")
        self.tree_inventario.column("id", width=50, anchor="center")
        self.tree_inventario.column("producto", width=180)
        self.tree_inventario.column("minima", width=110, anchor="e")
        self.tree_inventario.column("maxima", width=110, anchor="e")

        scroll = ttk.Scrollbar(list_frame, orient="vertical", command=self.tree_inventario.yview, bootstyle="info-round")
        self.tree_inventario.configure(yscroll=scroll.set)
        self.tree_inventario.pack(side="left", fill="both", expand=True, padx=(0, 2), pady=2)
        scroll.pack(side="right", fill="y", pady=2)
        self.tree_inventario.bind("<<TreeviewSelect>>", self.seleccionar_inventario)

        self.mostrar_todos()

    def cargar_productos(self):
        db = SessionLocal()  # NUEVA sesión temporal
        productos = db.query(Productos).all()
        db.close()
        self.productos_dict = {p.nombre: p.id_producto for p in productos}
        self.combo_producto['values'] = list(self.productos_dict.keys())

    def crear_inventario(self):
        producto_nombre = self.combo_producto.get()
        cantmin = self.entry_cantmin.get().strip()
        cantmax = self.entry_cantmax.get().strip()
        if not (producto_nombre and cantmin and cantmax):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        try:
            cantmin = float(cantmin)
            cantmax = float(cantmax)
        except ValueError:
            messagebox.showerror("Error", "Las cantidades deben ser números.")
            return
        id_producto = self.productos_dict.get(producto_nombre)
        if not id_producto:
            messagebox.showerror("Error", "Producto inválido.")
            return
        inventario = self.crud.crear_inventario(id_producto, cantmin, cantmax)
        messagebox.showinfo("Éxito", f"Inventario creado para producto: {producto_nombre}")
        self.limpiar()

    def actualizar_inventario(self):
        id_inventario = self.entry_id.get().strip()
        producto_nombre = self.combo_producto.get()
        cantmin = self.entry_cantmin.get().strip()
        cantmax = self.entry_cantmax.get().strip()
        if not (id_inventario and producto_nombre and cantmin and cantmax):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        try:
            id_inventario = int(id_inventario)
            cantmin = float(cantmin)
            cantmax = float(cantmax)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser entero y cantidades deben ser números.")
            return
        id_producto = self.productos_dict.get(producto_nombre)
        if not id_producto:
            messagebox.showerror("Error", "Producto inválido.")
            return
        actualizado = self.crud.actualizar_inventario(id_inventario, id_producto, cantmin, cantmax)
        if actualizado:
            messagebox.showinfo("Actualizado", f"Inventario actualizado para producto: {producto_nombre}")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Inventario no encontrado.")

    def eliminar_inventario(self):
        id_inventario = self.entry_id.get().strip()
        if not id_inventario:
            messagebox.showwarning("Error", "Seleccione un inventario de la lista para eliminar.")
            return
        try:
            id_inventario = int(id_inventario)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser un número entero.")
            return
        eliminado = self.crud.eliminar_inventario(id_inventario)
        if eliminado:
            messagebox.showinfo("Eliminado", "Inventario eliminado correctamente.")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Inventario no encontrado.")

    def mostrar_todos(self):
        self.cargar_productos()
        self.tree_inventario.delete(*self.tree_inventario.get_children())
        inventarios = self.crud.obtener_todos_inventarios()
        for inv in inventarios:
            producto = inv.producto.nombre if hasattr(inv, 'producto') and inv.producto else inv.id_producto
            self.tree_inventario.insert(
                "", tk.END,
                values=(inv.id_inventario, producto, inv.cantminima, inv.cantmaxima)
            )

    def seleccionar_inventario(self, event):
        seleccion = self.tree_inventario.selection()
        if not seleccion:
            return
        item = self.tree_inventario.item(seleccion[0])
        self.entry_id.config(state="normal")
        self.entry_id.delete(0, tk.END)
        self.entry_id.insert(0, item['values'][0])
        self.entry_id.config(state="readonly")
        self.combo_producto.set(item['values'][1])
        self.entry_cantmin.delete(0, tk.END)
        self.entry_cantmin.insert(0, item['values'][2])
        self.entry_cantmax.delete(0, tk.END)
        self.entry_cantmax.insert(0, item['values'][3])

    def limpiar(self):
        self.entry_id.config(state="normal")
        self.entry_id.delete(0, tk.END)
        self.entry_id.config(state="readonly")
        self.combo_producto.set('')
        self.entry_cantmin.delete(0, tk.END)
        self.entry_cantmax.delete(0, tk.END)
        self.tree_inventario.selection_remove(self.tree_inventario.selection())
        self.cargar_productos()

    def cerrar(self):
        self.db.close()

class InventarioApp:
    def __init__(self, parent):
        self.tab = InventarioTab(parent)
    
    def cargar_productos(self):
        """Método wrapper para acceder a cargar_productos de InventarioTab"""
        return self.tab.cargar_productos()
    
    def mostrar_todos(self):
        """Método wrapper para acceder a mostrar_todos de InventarioTab"""
        return self.tab.mostrar_todos()
