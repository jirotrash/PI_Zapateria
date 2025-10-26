import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox
from database import SessionLocal, DetalleVent
import tkinter as tk

class ManagerDetalleVent:
    def __init__ (self, db):
        self.db = db
    def crear_detallevent(self, id_detventa, subtotal, iva):
        nuevo_detallevent = DetalleVent(id_detventa=id_detventa, subtotal=subtotal, iva=iva)
        self.db.add(nuevo_detallevent)
        self.db.commit()
        self.db.refresh(nuevo_detallevent)
        return nuevo_detallevent
    def obtener_detallevent_id(self, id_detventa):
        return self.db.query(DetalleVent).filter(DetalleVent.id_detventa == id_detventa).first()
    def actualizar_detallevent(self, id_detventa, subtotal, iva):
        detallevent = self.obtener_detallevent_id(id_detventa)
        if detallevent:
            detallevent.subtotal = subtotal
            detallevent.iva = iva
            self.db.commit()
            self.db.refresh(detallevent)
            return detallevent
        return None
    def eliminar_detallevent(self, id_detventa):
        detallevent = self.obtener_detallevent_id(id_detventa)
        if detallevent:
            self.db.delete(detallevent)
            self.db.commit()
            return detallevent
        return None
    def obtener_todos_detallevent(self):
        return self.db.query(DetalleVent).all()

class DetalleVentaTab:
    def __del__(self):
        try:
            self.db.close()
        except Exception:
            pass

    def __init__(self, parent):
        self.parent = parent
        self.db = SessionLocal()
        self.crud = ManagerDetalleVent(self.db)

        # Frame principal
        main_frame = ttk.Frame(parent, padding=15)
        main_frame.pack(fill="both", expand=True)

        # Título destacado
        ttk.Label(main_frame, text="Gestión de Detalle de Venta", font=("Segoe UI", 16, "bold"), bootstyle="primary")\
            .pack(pady=(0, 15))

        # Frame para formulario (arriba)
        form_frame = ttk.Frame(main_frame)
        form_frame.pack(fill="x", pady=(0, 15))

        # Fila 1
        ttk.Label(form_frame, text="ID Detalle Venta:", bootstyle="secondary").grid(row=0, column=0, sticky="e", padx=2, pady=2)
        self.entry_id = ttk.Entry(form_frame, bootstyle="info", state="readonly", width=10, justify="center")
        self.entry_id.grid(row=0, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="Subtotal:", bootstyle="secondary").grid(row=1, column=0, sticky="e", padx=2, pady=2)
        self.entry_subtotal = ttk.Entry(form_frame, bootstyle="success", width=15)
        self.entry_subtotal.grid(row=1, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="IVA:", bootstyle="secondary").grid(row=1, column=2, sticky="e", padx=2, pady=2)
        self.entry_iva = ttk.Entry(form_frame, bootstyle="warning", width=10)
        self.entry_iva.grid(row=1, column=3, padx=2, pady=2)

        # Botones alineados horizontalmente
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=2, column=0, columnspan=4, pady=8)
        ttk.Button(btn_frame, text="Crear", command=self.crear_detalle, bootstyle="success-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Actualizar", command=self.actualizar_detalle, bootstyle="warning-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Eliminar", command=self.eliminar_detalle, bootstyle="danger-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Mostrar Todos", command=self.mostrar_todos, bootstyle="info-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Limpiar", command=self.limpiar, bootstyle="secondary-outline").pack(side="left", padx=5)

        # Frame para lista (abajo) - SE ESTIRA
        list_frame = ttk.Frame(main_frame)
        list_frame.pack(fill="both", expand=True)

        # Listbox con Scrollbar - SE ESTIRA HORIZONTALMENTE Y VERTICALMENTE
        self.lista_detalles = tk.Listbox(
            list_frame,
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
        
        # PACK MODIFICADO: La listbox se estira en ambas direcciones
        self.lista_detalles.pack(side="left", fill="both", expand=True, padx=(0, 2), pady=2)
        self.scrollbar.pack(side="right", fill="y", pady=2)
        self.lista_detalles.bind('<<ListboxSelect>>', self.seleccionar_detalle)

        self.mostrar_todos()

    def crear_detalle(self):
        subtotal = self.entry_subtotal.get().strip()
        iva = self.entry_iva.get().strip()
        if not (subtotal and iva):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        try:
            subtotal = float(subtotal)
            iva = float(iva)
        except ValueError:
            messagebox.showerror("Error", "Subtotal e IVA deben ser números.")
            return
        
        detalle = self.crud.crear_detallevent(None, subtotal, iva)
        messagebox.showinfo("Éxito", f"Detalle de venta creado: ID {detalle.id_detventa}")
        self.limpiar()

    def actualizar_detalle(self):
        id_detventa = self.entry_id.get().strip()
        subtotal = self.entry_subtotal.get().strip()
        iva = self.entry_iva.get().strip()
        if not (id_detventa and subtotal and iva):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        try:
            id_detventa = int(id_detventa)
            subtotal = float(subtotal)
            iva = float(iva)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser entero, subtotal e IVA deben ser números.")
            return
        actualizado = self.crud.actualizar_detallevent(id_detventa, subtotal, iva)
        if actualizado:
            messagebox.showinfo("Actualizado", f"Detalle actualizado: ID {actualizado.id_detventa}")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Detalle de venta no encontrado.")

    def eliminar_detalle(self):
        id_detventa = self.entry_id.get().strip()
        if not id_detventa:
            messagebox.showwarning("Error", "Seleccione un detalle de la lista para eliminar.")
            return
        try:
            id_detventa = int(id_detventa)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser un número entero.")
            return
        eliminado = self.crud.eliminar_detallevent(id_detventa)
        if eliminado:
            messagebox.showinfo("Eliminado", "Detalle de venta eliminado correctamente.")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Detalle de venta no encontrado.")

    def mostrar_todos(self):
        try:
            self.db.close()
        except Exception:
            pass
        self.db = SessionLocal()
        self.db.expire_all()  # Fuerza refresco de datos en la sesión
        self.crud = ManagerDetalleVent(self.db)
        self.lista_detalles.delete(0, tk.END)
        detalles = self.crud.obtener_todos_detallevent()
        for d in detalles:
            total = d.subtotal + d.iva
            productos_vendidos = ", ".join(
                [f"{dp.producto.nombre} (x{dp.cantidadproducto})" for dp in d.detalle_productos]
            ) if d.detalle_productos else "No disponible"
            self.lista_detalles.insert(
                tk.END,
                f"ID: {d.id_detventa} | Subtotal: {d.subtotal} | IVA: {d.iva} | Total: {total} | Productos: {productos_vendidos}"
            )

    def seleccionar_detalle(self, event):
        if not self.lista_detalles.curselection():
            return
        index = self.lista_detalles.curselection()[0]
        detalles = self.crud.obtener_todos_detallevent()
        detalle = detalles[index]
        self.set_entry(self.entry_id, str(detalle.id_detventa))
        self.set_entry(self.entry_subtotal, str(detalle.subtotal))
        self.set_entry(self.entry_iva, str(detalle.iva))

    def set_entry(self, entry, value):
        entry.configure(state="normal")
        entry.delete(0, tk.END)
        entry.insert(0, value)
        if entry == self.entry_id:
            entry.configure(state="readonly")

    def limpiar(self):
        self.set_entry(self.entry_id, "")
        self.set_entry(self.entry_subtotal, "")
        self.set_entry(self.entry_iva, "")
        self.lista_detalles.selection_clear(0, tk.END)
        self.mostrar_todos()

    def cerrar(self):
        self.db.close()

