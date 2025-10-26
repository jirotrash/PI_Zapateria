import tkinter as tk
from tkinter import ttk, messagebox
from database import SessionLocal, DetalleVent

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
            pass  # Puede que ya esté cerrada o no inicializada
    def __init__(self, parent):
        self.parent = parent
        self.db = SessionLocal()
        self.crud = ManagerDetalleVent(self.db)

        self.label_id = tk.Label(parent, text="ID Detalle Venta:")
        self.entry_id = tk.Entry(parent, state="readonly", width=10)
        self.label_subtotal = tk.Label(parent, text="Subtotal:")
        self.entry_subtotal = tk.Entry(parent, width=15)
        self.label_iva = tk.Label(parent, text="IVA:")
        self.entry_iva = tk.Entry(parent, width=10)

        self.boton_crear = tk.Button(parent, text="Crear", command=self.crear_detalle, width=12)
        self.boton_actualizar = tk.Button(parent, text="Actualizar", command=self.actualizar_detalle, width=12)
        self.boton_eliminar = tk.Button(parent, text="Eliminar", command=self.eliminar_detalle, width=12)
        self.boton_todos = tk.Button(parent, text="Mostrar Todos", command=self.mostrar_todos, width=12)
        self.boton_limpiar = tk.Button(parent, text="Limpiar", command=self.limpiar, width=12)

        self.lista_detalles = tk.Listbox(parent, width=70, height=12)
        self.lista_detalles.bind('<<ListboxSelect>>', self.seleccionar_detalle)

        # Layout
        self.label_id.grid(row=0, column=0, sticky="e", padx=2, pady=2)
        self.entry_id.grid(row=0, column=1, padx=2, pady=2)
        self.label_subtotal.grid(row=1, column=0, sticky="e", padx=2, pady=2)
        self.entry_subtotal.grid(row=1, column=1, padx=2, pady=2)
        self.label_iva.grid(row=1, column=2, sticky="e", padx=2, pady=2)
        self.entry_iva.grid(row=1, column=3, padx=2, pady=2)
        self.boton_crear.grid(row=2, column=0, pady=8)
        self.boton_actualizar.grid(row=2, column=1, pady=8)
        self.boton_eliminar.grid(row=2, column=2, pady=8)
        self.boton_todos.grid(row=2, column=3, pady=8)
        self.boton_limpiar.grid(row=2, column=4, pady=8)
        self.lista_detalles.grid(row=3, column=0, columnspan=5, padx=5, pady=10)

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
        # El id_detventa se autogenera o se debe ingresar manualmente?
        # Aquí se asume que se autogenera, si no, agrega un campo para capturarlo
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
        self.lista_detalles.delete(0, tk.END)
        detalles = self.crud.obtener_todos_detallevent()
        for d in detalles:
            self.lista_detalles.insert(tk.END, f"ID: {d.id_detventa} | Subtotal: {d.subtotal} | IVA: {d.iva}")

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

