import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox
from database import SessionLocal, MateriaPrima, Productos
import tkinter as tk

class ManagerMateriaPrima:
    def __init__(self, db):
        self.db = db
    def crear_materia_prima(self, nombre, tipo, cantidad_matprima, id_producto):
        nueva_materia_prima = MateriaPrima(nombre=nombre, tipo=tipo, cantidad_matprima=cantidad_matprima,
                                           id_producto=id_producto)
        self.db.add(nueva_materia_prima)
        self.db.commit()
        self.db.refresh(nueva_materia_prima)
        return nueva_materia_prima
    def obtener_materia_prima_id(self, id_matprima):
        return self.db.query(MateriaPrima).filter(MateriaPrima.id_matprima == id_matprima).first()
    def actualizar_materia_prima(self, id_matprima, nombre, tipo, cantidad_matprima, id_producto):
        materia_prima = self.obtener_materia_prima_id(id_matprima)
        if materia_prima:
            materia_prima.nombre = nombre
            materia_prima.tipo = tipo
            materia_prima.cantidad_matprima = cantidad_matprima
            materia_prima.id_producto = id_producto
            self.db.commit()
            self.db.refresh(materia_prima)
            return materia_prima
        return None
    def eliminar_materia_prima(self, id_matprima):
        materia_prima = self.obtener_materia_prima_id(id_matprima)
        if materia_prima:
            self.db.delete(materia_prima)
            self.db.commit()
            return True
        return False
    def obtener_todas_materias_primas(self):
        return self.db.query(MateriaPrima).all()
    def obtener_productos(self):
        return self.db.query(Productos).all()

class MateriaPrimaTab:
    def __del__(self):
        try:
            self.db.close()
        except Exception:
            pass

    def __init__(self, parent):
        self.parent = parent
        self.db = SessionLocal()
        self.crud = ManagerMateriaPrima(self.db)

        # Frame principal
        main_frame = ttk.Frame(parent, padding=15)
        main_frame.pack(fill="both", expand=True)

        # Configura columnas para formulario y lista
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=2)
        main_frame.rowconfigure(1, weight=1)

        # Título centrado
        ttk.Label(main_frame, text="Gestión de Materia Prima", font=("Segoe UI", 16, "bold"), bootstyle="primary")\
            .grid(row=0, column=0, columnspan=2, pady=(0, 15), sticky="ew")

        # Frame para formulario (izquierda)
        form_frame = ttk.Frame(main_frame)
        form_frame.grid(row=1, column=0, sticky="nw", padx=10, pady=10)

        # Frame para lista (derecha, alineado arriba)
        list_frame = ttk.Frame(main_frame)
        list_frame.grid(row=1, column=1, sticky="nw", padx=10, pady=10)

        # Fila 1
        ttk.Label(form_frame, text="ID Materia Prima:", bootstyle="secondary").grid(row=0, column=0, sticky="e", padx=2, pady=2)
        self.entry_id = ttk.Entry(form_frame, bootstyle="info", state="readonly", width=10, justify="center")
        self.entry_id.grid(row=0, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="Nombre:", bootstyle="secondary").grid(row=0, column=2, sticky="e", padx=2, pady=2)
        self.entry_nombre = ttk.Entry(form_frame, bootstyle="success", width=20)
        self.entry_nombre.grid(row=0, column=3, padx=2, pady=2)

        # Fila 2
        ttk.Label(form_frame, text="Tipo:", bootstyle="secondary").grid(row=1, column=0, sticky="e", padx=2, pady=2)
        self.entry_tipo = ttk.Entry(form_frame, bootstyle="info", width=15)
        self.entry_tipo.grid(row=1, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="Cantidad:", bootstyle="secondary").grid(row=1, column=2, sticky="e", padx=2, pady=2)
        self.entry_cantidad = ttk.Entry(form_frame, bootstyle="warning", width=10)
        self.entry_cantidad.grid(row=1, column=3, padx=2, pady=2)

        # Fila 3
        ttk.Label(form_frame, text="Producto:", bootstyle="secondary").grid(row=2, column=0, sticky="e", padx=2, pady=2)
        self.combo_producto = ttk.Combobox(form_frame, state="readonly", width=18, bootstyle="info")
        self.combo_producto.grid(row=2, column=1, padx=2, pady=2)
        self.cargar_productos()

        # Botones modernos alineados horizontalmente
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=3, column=0, columnspan=4, pady=8)
        ttk.Button(btn_frame, text="Crear", command=self.crear_materia_prima, bootstyle="success-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Actualizar", command=self.actualizar_materia_prima, bootstyle="warning-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Eliminar", command=self.eliminar_materia_prima, bootstyle="danger-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Mostrar Todas", command=self.mostrar_todas, bootstyle="info-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Limpiar", command=self.limpiar, bootstyle="secondary-outline").pack(side="left", padx=5)

        # Listbox con Scrollbar a la derecha, estilo moderno
        self.lista_materias = tk.Listbox(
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
            command=self.lista_materias.yview,
            bootstyle="info-round"
        )
        self.lista_materias.config(yscrollcommand=self.scrollbar.set)
        self.lista_materias.pack(side="left", fill="both", expand=True, padx=(0, 2), pady=2)
        self.scrollbar.pack(side="right", fill="y", pady=2)
        self.lista_materias.bind('<<ListboxSelect>>', self.seleccionar_materia)

        self.mostrar_todas()

    def cargar_productos(self):
        # Cierra la sesión y crea una nueva para forzar productos frescos
        try:
            self.db.close()
        except Exception:
            pass
        self.db = SessionLocal()
        self.crud = ManagerMateriaPrima(self.db)
        productos = self.crud.obtener_productos()
        self.productos_dict = {p.nombre: p.id_producto for p in productos}
        self.combo_producto['values'] = list(self.productos_dict.keys())

    def crear_materia_prima(self):
        nombre = self.entry_nombre.get().strip()
        tipo = self.entry_tipo.get().strip()
        cantidad = self.entry_cantidad.get().strip()
        producto_nombre = self.combo_producto.get()
        if not (nombre and tipo and cantidad and producto_nombre):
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
        materia = self.crud.crear_materia_prima(nombre, tipo, cantidad, id_producto)
        messagebox.showinfo("Éxito", f"Materia prima creada: {materia.nombre}")
        self.limpiar()

    def actualizar_materia_prima(self):
        id_matprima = self.entry_id.get().strip()
        nombre = self.entry_nombre.get().strip()
        tipo = self.entry_tipo.get().strip()
        cantidad = self.entry_cantidad.get().strip()
        producto_nombre = self.combo_producto.get()
        if not (id_matprima and nombre and tipo and cantidad and producto_nombre):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        try:
            id_matprima = int(id_matprima)
            cantidad = float(cantidad)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser entero y cantidad debe ser un número.")
            return
        id_producto = self.productos_dict.get(producto_nombre)
        if not id_producto:
            messagebox.showerror("Error", "Producto inválido.")
            return
        actualizado = self.crud.actualizar_materia_prima(id_matprima, nombre, tipo, cantidad, id_producto)
        if actualizado:
            messagebox.showinfo("Actualizado", f"Materia prima actualizada: {actualizado.nombre}")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrada", "Materia prima no encontrada.")

    def eliminar_materia_prima(self):
        id_matprima = self.entry_id.get().strip()
        if not id_matprima:
            messagebox.showwarning("Error", "Seleccione una materia prima de la lista para eliminar.")
            return
        try:
            id_matprima = int(id_matprima)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser un número entero.")
            return
        eliminado = self.crud.eliminar_materia_prima(id_matprima)
        if eliminado:
            messagebox.showinfo("Eliminado", "Materia prima eliminada correctamente.")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrada", "Materia prima no encontrada.")

    def mostrar_todas(self):
        self.lista_materias.delete(0, tk.END)
        materias = self.crud.obtener_todas_materias_primas()
        for m in materias:
            producto = m.producto.nombre if hasattr(m, 'producto') and m.producto else m.id_producto
            self.lista_materias.insert(tk.END, f"ID: {m.id_matprima} | {m.nombre} | Tipo: {m.tipo} | Cantidad: {m.cantidad_matprima} | Producto: {producto}")

    def seleccionar_materia(self, event):
        if not self.lista_materias.curselection():
            return
        index = self.lista_materias.curselection()[0]
        materias = self.crud.obtener_todas_materias_primas()
        materia = materias[index]
        self.set_entry(self.entry_id, str(materia.id_matprima))
        self.set_entry(self.entry_nombre, materia.nombre)
        self.set_entry(self.entry_tipo, materia.tipo)
        self.set_entry(self.entry_cantidad, str(materia.cantidad_matprima))
        if hasattr(materia, 'producto') and materia.producto:
            self.combo_producto.set(materia.producto.nombre)
        else:
            self.combo_producto.set('')

    def set_entry(self, entry, value):
        entry.configure(state="normal")
        entry.delete(0, tk.END)
        entry.insert(0, value)
        if entry == self.entry_id:
            entry.configure(state="readonly")

    def limpiar(self):
        self.set_entry(self.entry_id, "")
        self.set_entry(self.entry_nombre, "")
        self.set_entry(self.entry_tipo, "")
        self.set_entry(self.entry_cantidad, "")
        self.combo_producto.set('')
        self.lista_materias.selection_clear(0, tk.END)
        self.mostrar_todas()

    def cerrar(self):
        self.db.close()
