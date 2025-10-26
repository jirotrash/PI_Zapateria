import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from ttkbootstrap.widgets import DateEntry
from tkinter import messagebox
from database import SessionLocal, Ventas
import tkinter as tk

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

        # Frame principal
        main_frame = ttk.Frame(parent, padding=15)
        main_frame.pack(fill="both", expand=True)

        # Título destacado
        ttk.Label(main_frame, text="Gestión de Ventas", font=("Segoe UI", 16, "bold"), bootstyle="primary")\
            .grid(row=0, column=0, columnspan=2, pady=(0, 15), sticky="ew")

        # Frame para formulario (izquierda)
        form_frame = ttk.Frame(main_frame)
        form_frame.grid(row=1, column=0, sticky="nw", padx=10, pady=10)

        # Frame para lista (derecha)
        list_frame = ttk.Frame(main_frame)
        list_frame.grid(row=1, column=1, sticky="nw", padx=10, pady=10)

        # Fila 1
        ttk.Label(form_frame, text="ID Venta:", bootstyle="secondary").grid(row=0, column=0, sticky="e", padx=2, pady=2)
        self.entry_id = ttk.Entry(form_frame, bootstyle="info", state="readonly", width=10, justify="center")
        self.entry_id.grid(row=0, column=1, padx=2, pady=2)

        ttk.Label(form_frame, text="Total:", bootstyle="secondary").grid(row=1, column=0, sticky="e", padx=2, pady=2)
        self.entry_total = ttk.Entry(form_frame, bootstyle="success", width=15)
        self.entry_total.grid(row=1, column=1, padx=2, pady=2)

        ttk.Label(form_frame, text="Cantidad:", bootstyle="secondary").grid(row=1, column=2, sticky="e", padx=2, pady=2)
        self.entry_cantidad = ttk.Entry(form_frame, bootstyle="warning", width=10)
        self.entry_cantidad.grid(row=1, column=3, padx=2, pady=2)

        ttk.Label(form_frame, text="Fecha:", bootstyle="secondary").grid(row=2, column=0, sticky="e", padx=2, pady=2)
        self.entry_fecha = DateEntry(form_frame, bootstyle="info", width=14)
        self.entry_fecha.grid(row=2, column=1, padx=2, pady=2)

        ttk.Label(form_frame, text="Hora:", bootstyle="secondary").grid(row=2, column=2, sticky="e", padx=2, pady=2)
        self.combo_hora = ttk.Combobox(form_frame, width=4, bootstyle="info", values=[f"{h:02d}" for h in range(0, 24)])
        self.combo_hora.grid(row=2, column=3, padx=(2,0), pady=2, sticky="w")
        self.combo_minuto = ttk.Combobox(form_frame, width=4, bootstyle="info", values=[f"{m:02d}" for m in range(0, 60)])
        self.combo_minuto.grid(row=2, column=3, padx=(45,0), pady=2, sticky="w")
        self.combo_segundo = ttk.Combobox(form_frame, width=4, bootstyle="info", values=[f"{s:02d}" for s in range(0, 60)])
        self.combo_segundo.grid(row=2, column=3, padx=(90,2), pady=2, sticky="w")

        ttk.Label(form_frame, text="ID Detalle Venta:", bootstyle="secondary").grid(row=3, column=0, sticky="e", padx=2, pady=2)
        self.entry_detalle = ttk.Entry(form_frame, bootstyle="info", width=10)
        self.entry_detalle.grid(row=3, column=1, padx=2, pady=2)

        # Botones alineados horizontalmente
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=4, column=0, columnspan=4, pady=8)
        ttk.Button(btn_frame, text="Crear", command=self.crear_venta, bootstyle="success-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Actualizar", command=self.actualizar_venta, bootstyle="warning-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Eliminar", command=self.eliminar_venta, bootstyle="danger-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Mostrar Todas", command=self.mostrar_todas, bootstyle="info-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Limpiar", command=self.limpiar, bootstyle="secondary-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Refrescar", command=self.refrescar_ventas, bootstyle="primary-outline").pack(side="left", padx=5)

        # Listbox con Scrollbar a la derecha, estilo moderno
        self.lista_ventas = tk.Listbox(
            list_frame,
            width=70,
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
            command=self.lista_ventas.yview,
            bootstyle="info-round"
        )
        self.lista_ventas.config(yscrollcommand=self.scrollbar.set)
        self.lista_ventas.pack(side="left", fill="both", expand=True, padx=(0, 2), pady=2)
        self.scrollbar.pack(side="right", fill="y", pady=2)
        self.lista_ventas.bind('<<ListboxSelect>>', self.seleccionar_venta)

        self.mostrar_todas()

    def crear_venta(self):
        total = self.entry_total.get().strip()
        cantidad = self.entry_cantidad.get().strip()
        fecha = self.entry_fecha.entry.get().strip()  # DateEntry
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
        self.mostrar_todas()  # <-- AGREGAR ESTA LÍNEA

    def actualizar_venta(self):
        id_venta = self.entry_id.get().strip()
        total = self.entry_total.get().strip()
        cantidad = self.entry_cantidad.get().strip()
        fecha = self.entry_fecha.entry.get().strip()  # DateEntry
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
            self.mostrar_todas()  # <-- AGREGAR ESTA LÍNEA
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
            self.mostrar_todas()  # <-- AGREGAR ESTA LÍNEA
        else:
            messagebox.showwarning("No encontrada", "Venta no encontrada.")

    def refrescar_ventas(self):
        """Método para refrescar la lista de ventas manualmente"""
        try:
            self.db.close()
        except Exception:
            pass
        self.db = SessionLocal()
        self.db.expire_all()  # Fuerza refresco de datos
        self.mostrar_todas()
        messagebox.showinfo("Actualizado", "Lista de ventas actualizada correctamente")

    def mostrar_todas(self):
        self.crud = ManagerVentas(self.db)
        self.lista_ventas.delete(0, tk.END)
        ventas = self.crud.obtener_todas_ventas()
        for v in ventas:
            self.lista_ventas.insert(tk.END, f"ID: {v.id_venta} | Total: {v.total} | Cantidad: {v.cantidad} | Fecha: {v.fecha} | Hora: {v.hora} | Detalle: {v.id_detventa}")
        print(f"Ventas mostradas: {len(ventas)}")  # Para debug

    def seleccionar_venta(self, event):
        if not self.lista_ventas.curselection():
            return
        index = self.lista_ventas.curselection()[0]
        ventas = self.crud.obtener_todas_ventas()
        venta = ventas[index]
        self.set_entry(self.entry_id, str(venta.id_venta))
        self.set_entry(self.entry_total, str(venta.total))
        self.set_entry(self.entry_cantidad, str(venta.cantidad))
        self.entry_fecha.set_date(venta.fecha)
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
        self.entry_fecha.set_date("")
        self.set_entry(self.entry_hora, "")
        self.set_entry(self.entry_detalle, "")
        self.lista_ventas.selection_clear(0, tk.END)
        self.mostrar_todas()

    def cerrar(self):
        self.db.close()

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