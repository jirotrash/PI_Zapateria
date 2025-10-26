import tkinter as tk
from tkinter import ttk, messagebox
from database import SessionLocal, Ventas  # Ya importado

# Si tienes un modelo para DetalleVenta, importa aquí:
# from database import DetalleVenta

class VentasTab:
    def __del__(self):
        try:
            self.db.close()
        except Exception:
            pass
    def __init__(self, parent):
        self.parent = parent
        self.db = SessionLocal()
        self.crud = ManagerVentas(self.db)

        self.label_id = tk.Label(parent, text="ID Venta:")
        self.entry_id = tk.Entry(parent, state="readonly", width=10)
        self.label_total = tk.Label(parent, text="Total:")
        self.entry_total = tk.Entry(parent, width=15)
        self.label_cantidad = tk.Label(parent, text="Cantidad:")
        self.entry_cantidad = tk.Entry(parent, width=10)
        self.label_fecha = tk.Label(parent, text="Fecha (YYYY-MM-DD):")
        self.entry_fecha = tk.Entry(parent, width=15)
        self.label_hora = tk.Label(parent, text="Hora (HH:MM:SS):")
        self.entry_hora = tk.Entry(parent, width=12)
        self.label_detalle = tk.Label(parent, text="ID Detalle Venta:")
        self.entry_detalle = tk.Entry(parent, width=10)
        # Si tienes una tabla de detalles, puedes usar un Combobox aquí

        self.boton_crear = tk.Button(parent, text="Crear", command=self.crear_venta, width=12)
        self.boton_actualizar = tk.Button(parent, text="Actualizar", command=self.actualizar_venta, width=12)
        self.boton_eliminar = tk.Button(parent, text="Eliminar", command=self.eliminar_venta, width=12)
        self.boton_todos = tk.Button(parent, text="Mostrar Todas", command=self.mostrar_todas, width=12)
        self.boton_limpiar = tk.Button(parent, text="Limpiar", command=self.limpiar, width=12)

        self.lista_ventas = tk.Listbox(parent, width=90, height=12)
        self.lista_ventas.bind('<<ListboxSelect>>', self.seleccionar_venta)

        # Layout
        self.label_id.grid(row=0, column=0, sticky="e", padx=2, pady=2)
        self.entry_id.grid(row=0, column=1, padx=2, pady=2)
        self.label_total.grid(row=1, column=0, sticky="e", padx=2, pady=2)
        self.entry_total.grid(row=1, column=1, padx=2, pady=2)
        self.label_cantidad.grid(row=1, column=2, sticky="e", padx=2, pady=2)
        self.entry_cantidad.grid(row=1, column=3, padx=2, pady=2)
        self.label_fecha.grid(row=2, column=0, sticky="e", padx=2, pady=2)
        self.entry_fecha.grid(row=2, column=1, padx=2, pady=2)
        self.label_hora.grid(row=2, column=2, sticky="e", padx=2, pady=2)
        self.entry_hora.grid(row=2, column=3, padx=2, pady=2)
        self.label_detalle.grid(row=3, column=0, sticky="e", padx=2, pady=2)
        self.entry_detalle.grid(row=3, column=1, padx=2, pady=2)
        self.boton_crear.grid(row=4, column=0, pady=8)
        self.boton_actualizar.grid(row=4, column=1, pady=8)
        self.boton_eliminar.grid(row=4, column=2, pady=8)
        self.boton_todos.grid(row=4, column=3, pady=8)
        self.boton_limpiar.grid(row=4, column=4, pady=8)
        self.lista_ventas.grid(row=5, column=0, columnspan=5, padx=5, pady=10)

        self.mostrar_todas()

    def crear_venta(self):
        total = self.entry_total.get().strip()
        cantidad = self.entry_cantidad.get().strip()
        fecha = self.entry_fecha.get().strip()
        hora = self.entry_hora.get().strip()
        id_detalle = self.entry_detalle.get().strip()
        if not (total and cantidad and fecha and hora and id_detalle):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        try:
            total = float(total)
            cantidad = int(cantidad)
            id_detalle = int(id_detalle)
        except ValueError:
            messagebox.showerror("Error", "Total debe ser número, cantidad e ID detalle deben ser enteros.")
            return
        venta = self.crud.crear_venta(total, cantidad, fecha, hora, id_detalle)
        messagebox.showinfo("Éxito", f"Venta creada: ID {venta.id_venta}")
        self.limpiar()

    def actualizar_venta(self):
        id_venta = self.entry_id.get().strip()
        total = self.entry_total.get().strip()
        cantidad = self.entry_cantidad.get().strip()
        fecha = self.entry_fecha.get().strip()
        hora = self.entry_hora.get().strip()
        id_detalle = self.entry_detalle.get().strip()
        if not (id_venta and total and cantidad and fecha and hora and id_detalle):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        try:
            id_venta = int(id_venta)
            total = float(total)
            cantidad = int(cantidad)
            id_detalle = int(id_detalle)
        except ValueError:
            messagebox.showerror("Error", "ID venta, cantidad e ID detalle deben ser enteros. Total debe ser número.")
            return
        actualizado = self.crud.actualizar_venta(id_venta, total, cantidad, fecha, hora, id_detalle)
        if actualizado:
            messagebox.showinfo("Actualizado", f"Venta actualizada: ID {actualizado.id_venta}")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrada", "Venta no encontrada.")

    def eliminar_venta(self):
        id_venta = self.entry_id.get().strip()
        if not id_venta:
            messagebox.showwarning("Error", "Seleccione una venta de la lista para eliminar.")
            return
        try:
            id_venta = int(id_venta)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser un número entero.")
            return
        eliminado = self.crud.eliminar_venta(id_venta)
        if eliminado:
            messagebox.showinfo("Eliminado", "Venta eliminada correctamente.")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrada", "Venta no encontrada.")

    def mostrar_todas(self):
        self.lista_ventas.delete(0, tk.END)
        ventas = self.crud.obtener_todas_ventas()
        for v in ventas:
            self.lista_ventas.insert(tk.END, f"ID: {v.id_venta} | Total: {v.total} | Cantidad: {v.cantidad} | Fecha: {v.fecha} | Hora: {v.hora} | Detalle: {v.id_detventa}")

    def seleccionar_venta(self, event):
        if not self.lista_ventas.curselection():
            return
        index = self.lista_ventas.curselection()[0]
        ventas = self.crud.obtener_todas_ventas()
        venta = ventas[index]
        self.set_entry(self.entry_id, str(venta.id_venta))
        self.set_entry(self.entry_total, str(venta.total))
        self.set_entry(self.entry_cantidad, str(venta.cantidad))
        self.set_entry(self.entry_fecha, venta.fecha)
        self.set_entry(self.entry_hora, venta.hora)
        self.set_entry(self.entry_detalle, str(venta.id_detventa))

    def set_entry(self, entry, value):
        entry.configure(state="normal")
        entry.delete(0, tk.END)
        entry.insert(0, value)
        if entry == self.entry_id:
            entry.configure(state="readonly")

    def limpiar(self):
        self.set_entry(self.entry_id, "")
        self.set_entry(self.entry_total, "")
        self.set_entry(self.entry_cantidad, "")
        self.set_entry(self.entry_fecha, "")
        self.set_entry(self.entry_hora, "")
        self.set_entry(self.entry_detalle, "")
        self.lista_ventas.selection_clear(0, tk.END)
        self.mostrar_todas()

    def cerrar(self):
        self.db.close()

from database import SessionLocal, Ventas

class ManagerVentas:
    def __init__(self, db):
        self.db = db

    def crear_venta(self, total, cantidad, fecha, hora, id_detventa):
        nueva_venta = Ventas(total=total, cantidad=cantidad, fecha=fecha, hora=hora, id_detventa=id_detventa)
        self.db.add(nueva_venta)
        self.db.commit()
        self.db.refresh(nueva_venta)
        return nueva_venta

    def obtener_venta_id(self, id_venta):
        return self.db.query(Ventas).filter(Ventas.id_venta == id_venta).first()

    def actualizar_venta(self, id_venta, total, cantidad, fecha, hora, id_detventa):
        venta = self.obtener_venta_id(id_venta)
        if venta:
            venta.total = total
            venta.cantidad = cantidad
            venta.fecha = fecha
            venta.hora = hora
            venta.id_detventa = id_detventa
            self.db.commit()
            self.db.refresh(venta)
            return venta
        return None

    def eliminar_venta(self, id_venta):
        venta = self.obtener_venta_id(id_venta)
        if venta:
            self.db.delete(venta)
            self.db.commit()
            return True
        return False

    def obtener_todas_ventas(self):
        return self.db.query(Ventas).all()

