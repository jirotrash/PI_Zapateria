import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox
from database import SessionLocal, Sucursal, Empleados, Municipio
import tkinter as tk

class ManagerSucursal:
    def __init__(self, db):
        self.db = db
    def crear_sucursal(self, nombre, num_sucursal, direccion, telefono, id_empleado, id_municipio):
        nueva_sucursal = Sucursal(nombre=nombre, num_sucursal=num_sucursal, direccion=direccion,
                                  telefono=telefono, id_empleado=id_empleado, id_municipio=id_municipio)
        self.db.add(nueva_sucursal)
        self.db.commit()
        self.db.refresh(nueva_sucursal)
        return nueva_sucursal
    def obtener_sucursal_id(self, id_sucursal):
        return self.db.query(Sucursal).filter(Sucursal.id_sucursal == id_sucursal).first()
    def actualizar_sucursal(self, id_sucursal, nombre, num_sucursal, direccion, telefono, id_empleado, id_municipio):
        sucursal = self.obtener_sucursal_id(id_sucursal)
        if sucursal:
            sucursal.nombre = nombre
            sucursal.num_sucursal = num_sucursal
            sucursal.direccion = direccion
            sucursal.telefono = telefono
            sucursal.id_empleado = id_empleado
            sucursal.id_municipio = id_municipio
            self.db.commit()
            self.db.refresh(sucursal)
            return sucursal
        return None
    def eliminar_sucursal(self, id_sucursal):
        sucursal = self.obtener_sucursal_id(id_sucursal)
        if sucursal:
            self.db.delete(sucursal)
            self.db.commit()
            return True
        return False
    def obtener_todas_sucursales(self):
        return self.db.query(Sucursal).all()
    def obtener_empleados(self):
        return self.db.query(Empleados).all()
    def obtener_municipios(self):
        return self.db.query(Municipio).all()

class SucursalTab:
    def __del__(self):
        try:
            self.db.close()
        except Exception:
            pass

    def __init__(self, parent):
        self.parent = parent
        self.db = SessionLocal()
        self.crud = ManagerSucursal(self.db)

        # Frame principal
        main_frame = ttk.Frame(parent, padding=15)
        main_frame.pack(fill="both", expand=True)

        # Configura columnas para formulario y lista
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=2)
        main_frame.rowconfigure(1, weight=1)

        # Título centrado
        ttk.Label(main_frame, text="Gestión de Sucursales", font=("Segoe UI", 16, "bold"), bootstyle="primary")\
            .grid(row=0, column=0, columnspan=2, pady=(0, 15), sticky="ew")

        # Frame para formulario (izquierda)
        form_frame = ttk.Frame(main_frame)
        form_frame.grid(row=1, column=0, sticky="nw", padx=10, pady=10)

        # Frame para lista (derecha, alineado arriba)
        list_frame = ttk.Frame(main_frame)
        list_frame.grid(row=1, column=1, sticky="nw", padx=10, pady=10)

        # Fila 1
        ttk.Label(form_frame, text="ID Sucursal:", bootstyle="secondary").grid(row=0, column=0, sticky="e", padx=2, pady=2)
        self.entry_id = ttk.Entry(form_frame, bootstyle="info", state="readonly", width=10, justify="center")
        self.entry_id.grid(row=0, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="Nombre:", bootstyle="secondary").grid(row=0, column=2, sticky="e", padx=2, pady=2)
        self.entry_nombre = ttk.Entry(form_frame, bootstyle="success", width=20)
        self.entry_nombre.grid(row=0, column=3, padx=2, pady=2)

        # Fila 2
        ttk.Label(form_frame, text="Num. Sucursal:", bootstyle="secondary").grid(row=1, column=0, sticky="e", padx=2, pady=2)
        self.entry_num = ttk.Entry(form_frame, bootstyle="info", width=10)
        self.entry_num.grid(row=1, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="Dirección:", bootstyle="secondary").grid(row=1, column=2, sticky="e", padx=2, pady=2)
        self.entry_direccion = ttk.Entry(form_frame, bootstyle="info", width=30)
        self.entry_direccion.grid(row=1, column=3, padx=2, pady=2)

        # Fila 3
        ttk.Label(form_frame, text="Teléfono:", bootstyle="secondary").grid(row=2, column=0, sticky="e", padx=2, pady=2)
        self.entry_telefono = ttk.Entry(form_frame, bootstyle="info", width=15)
        self.entry_telefono.grid(row=2, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="Empleado Encargado:", bootstyle="secondary").grid(row=2, column=2, sticky="e", padx=2, pady=2)
        self.combo_empleado = ttk.Combobox(form_frame, state="readonly", width=18, bootstyle="info")
        self.combo_empleado.grid(row=2, column=3, padx=2, pady=2)

        # Fila 4
        ttk.Label(form_frame, text="Municipio:", bootstyle="secondary").grid(row=3, column=0, sticky="e", padx=2, pady=2)
        self.combo_municipio = ttk.Combobox(form_frame, state="readonly", width=18, bootstyle="info")
        self.combo_municipio.grid(row=3, column=1, padx=2, pady=2)

        self.cargar_empleados()
        self.cargar_municipios()

        # Botones modernos alineados horizontalmente
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=4, column=0, columnspan=4, pady=8)
        ttk.Button(btn_frame, text="Crear", command=self.crear_sucursal, bootstyle="success-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Actualizar", command=self.actualizar_sucursal, bootstyle="warning-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Eliminar", command=self.eliminar_sucursal, bootstyle="danger-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Mostrar Todas", command=self.mostrar_todas, bootstyle="info-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Limpiar", command=self.limpiar, bootstyle="secondary-outline").pack(side="left", padx=5)

        # Listbox con Scrollbar a la derecha, estilo moderno
        self.lista_sucursales = tk.Listbox(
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
            command=self.lista_sucursales.yview,
            bootstyle="info-round"
        )
        self.lista_sucursales.config(yscrollcommand=self.scrollbar.set)
        self.lista_sucursales.pack(side="left", fill="both", expand=True, padx=(0, 2), pady=2)
        self.scrollbar.pack(side="right", fill="y", pady=2)
        self.lista_sucursales.bind('<<ListboxSelect>>', self.seleccionar_sucursal)

        self.mostrar_todas()

    def cargar_empleados(self):
        empleados = self.crud.obtener_empleados()
        self.empleados_dict = {f"{e.nombre} {e.ap} {e.am}": e.id_empleado for e in empleados}
        self.combo_empleado['values'] = list(self.empleados_dict.keys())

    def cargar_municipios(self):
        # Cierra la sesión y crea una nueva para forzar municipios frescos
        try:
            self.db.close()
        except Exception:
            pass
        self.db = SessionLocal()
        self.crud = ManagerSucursal(self.db)
        municipios = self.crud.obtener_municipios()
        self.municipios_dict = {m.nombre: m.id_municipio for m in municipios}
        self.combo_municipio['values'] = list(self.municipios_dict.keys())

    def crear_sucursal(self):
        nombre = self.entry_nombre.get().strip()
        num_sucursal = self.entry_num.get().strip()
        direccion = self.entry_direccion.get().strip()
        telefono = self.entry_telefono.get().strip()
        empleado_nombre = self.combo_empleado.get()
        municipio_nombre = self.combo_municipio.get()
        if not (nombre and num_sucursal and direccion and telefono and empleado_nombre and municipio_nombre):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        try:
            num_sucursal = int(num_sucursal)
        except ValueError:
            messagebox.showerror("Error", "El número de sucursal debe ser un número entero.")
            return
        # Refresca municipios antes de crear
        self.cargar_municipios()
        id_empleado = self.empleados_dict.get(empleado_nombre)
        id_municipio = self.municipios_dict.get(municipio_nombre)
        if not id_empleado or not id_municipio:
            messagebox.showerror("Error", "Empleado o Municipio inválido.")
            return
        sucursal = self.crud.crear_sucursal(nombre, num_sucursal, direccion, telefono, id_empleado, id_municipio)
        messagebox.showinfo("Éxito", f"Sucursal creada: {sucursal.nombre}")
        self.limpiar()

    def actualizar_sucursal(self):
        id_sucursal = self.entry_id.get().strip()
        nombre = self.entry_nombre.get().strip()
        num_sucursal = self.entry_num.get().strip()
        direccion = self.entry_direccion.get().strip()
        telefono = self.entry_telefono.get().strip()
        empleado_nombre = self.combo_empleado.get()
        municipio_nombre = self.combo_municipio.get()
        if not (id_sucursal and nombre and num_sucursal and direccion and telefono and empleado_nombre and municipio_nombre):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        try:
            id_sucursal = int(id_sucursal)
            num_sucursal = int(num_sucursal)
        except ValueError:
            messagebox.showerror("Error", "ID y número de sucursal deben ser números enteros.")
            return
        id_empleado = self.empleados_dict.get(empleado_nombre)
        id_municipio = self.municipios_dict.get(municipio_nombre)
        if not id_empleado or not id_municipio:
            messagebox.showerror("Error", "Empleado o Municipio inválido.")
            return
        actualizado = self.crud.actualizar_sucursal(id_sucursal, nombre, num_sucursal, direccion, telefono, id_empleado, id_municipio)
        if actualizado:
            messagebox.showinfo("Actualizado", f"Sucursal actualizada: {actualizado.nombre}")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Sucursal no encontrada.")

    def eliminar_sucursal(self):
        id_sucursal = self.entry_id.get().strip()
        if not id_sucursal:
            messagebox.showwarning("Error", "Seleccione una sucursal de la lista para eliminar.")
            return
        try:
            id_sucursal = int(id_sucursal)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser un número entero.")
            return
        eliminado = self.crud.eliminar_sucursal(id_sucursal)
        if eliminado:
            messagebox.showinfo("Eliminado", "Sucursal eliminada correctamente.")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Sucursal no encontrada.")

    def mostrar_todas(self):
        # Cierra la sesión y crea una nueva para forzar datos frescos
        try:
            self.db.close()
        except Exception:
            pass
        self.db = SessionLocal()
        self.crud = ManagerSucursal(self.db)
        self.lista_sucursales.delete(0, tk.END)
        sucursales = self.crud.obtener_todas_sucursales()
        for s in sucursales:
            empleado = s.empleado.nombre if hasattr(s, 'empleado') and s.empleado else s.id_empleado
            municipio = s.municipio.nombre if hasattr(s, 'municipio') and s.municipio else s.id_municipio
            self.lista_sucursales.insert(tk.END, f"ID: {s.id_sucursal} | {s.nombre} | Num: {s.num_sucursal} | Dir: {s.direccion} | Tel: {s.telefono} | Empleado: {empleado} | Municipio: {municipio}")

    def seleccionar_sucursal(self, event):
        if not self.lista_sucursales.curselection():
            return
        index = self.lista_sucursales.curselection()[0]
        sucursales = self.crud.obtener_todas_sucursales()
        sucursal = sucursales[index]
        self.set_entry(self.entry_id, str(sucursal.id_sucursal))
        self.set_entry(self.entry_nombre, sucursal.nombre)
        self.set_entry(self.entry_num, str(sucursal.num_sucursal))
        self.set_entry(self.entry_direccion, sucursal.direccion)
        self.set_entry(self.entry_telefono, sucursal.telefono)
        if hasattr(sucursal, 'empleado') and sucursal.empleado:
            nombre_empleado = f"{sucursal.empleado.nombre} {sucursal.empleado.ap} {sucursal.empleado.am}"
            self.combo_empleado.set(nombre_empleado)
        else:
            self.combo_empleado.set('')
        if hasattr(sucursal, 'municipio') and sucursal.municipio:
            self.combo_municipio.set(sucursal.municipio.nombre)
        else:
            self.combo_municipio.set('')

    def set_entry(self, entry, value):
        entry.configure(state="normal")
        entry.delete(0, tk.END)
        entry.insert(0, value)
        if entry == self.entry_id:
            entry.configure(state="readonly")

    def limpiar(self):
        self.set_entry(self.entry_id, "")
        self.set_entry(self.entry_nombre, "")
        self.set_entry(self.entry_num, "")
        self.set_entry(self.entry_direccion, "")
        self.set_entry(self.entry_telefono, "")
        self.combo_empleado.set('')
        self.combo_municipio.set('')
        self.lista_sucursales.selection_clear(0, tk.END)
        self.mostrar_todas()

    def cerrar(self):
        self.db.close()
