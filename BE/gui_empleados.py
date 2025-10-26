import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox
from database import SessionLocal, Empleados, Municipio
import tkinter as tk

class ManagerEmpleados:
    def __init__(self, db):
        self.db = db
    def crear_empleado(self, nombre, ap, am, puesto, direccion, id_municipio):
        nuevo_empleado = Empleados(nombre=nombre, ap=ap, am=am, puesto=puesto, direccion=direccion, id_municipio=id_municipio)
        self.db.add(nuevo_empleado)
        self.db.commit()
        self.db.refresh(nuevo_empleado)
        return nuevo_empleado
    def obtener_empleado_id(self, id_empleado):
        return self.db.query(Empleados).filter(Empleados.id_empleado == id_empleado).first()
    def actualizar_empleado(self, id_empleado, nombre, ap, am, puesto, direccion, id_municipio):
        empleado = self.obtener_empleado_id(id_empleado)
        if empleado:
            empleado.nombre = nombre
            empleado.ap = ap
            empleado.am = am
            empleado.puesto = puesto
            empleado.direccion = direccion
            empleado.id_municipio = id_municipio
            self.db.commit()
            self.db.refresh(empleado)
            return empleado
        return None
    def eliminar_empleado(self, id_empleado):
        empleado = self.obtener_empleado_id(id_empleado)
        if empleado:
            self.db.delete(empleado)
            self.db.commit()
            return True
        return False
    def obtener_todos_empleados(self):
        return self.db.query(Empleados).all()
    def obtener_municipios(self):
        return self.db.query(Municipio).all()

class EmpleadosTab:
    def __del__(self):
        try:
            self.db.close()
        except Exception:
            pass

    def __init__(self, parent):
        self.parent = parent
        self.db = SessionLocal()
        self.crud = ManagerEmpleados(self.db)

        # Frame principal
        main_frame = ttk.Frame(parent, padding=15)
        main_frame.pack(fill="both", expand=True)

        # Configura columnas para formulario y lista
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=2)
        main_frame.rowconfigure(1, weight=1)

        # Título centrado
        ttk.Label(main_frame, text="Gestión de Empleados", font=("Segoe UI", 16, "bold"), bootstyle="primary")\
            .grid(row=0, column=0, columnspan=2, pady=(0, 15), sticky="ew")

        # Frame para formulario (izquierda)
        form_frame = ttk.Frame(main_frame)
        form_frame.grid(row=1, column=0, sticky="nw", padx=10, pady=10)

        # Frame para lista (derecha, alineado arriba)
        list_frame = ttk.Frame(main_frame)
        list_frame.grid(row=1, column=1, sticky="nw", padx=10, pady=10)

        # Fila 1
        ttk.Label(form_frame, text="ID Empleado:", bootstyle="secondary").grid(row=0, column=0, sticky="e", padx=2, pady=2)
        self.entry_id = ttk.Entry(form_frame, bootstyle="info", state="readonly", width=10, justify="center")
        self.entry_id.grid(row=0, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="Nombre:", bootstyle="secondary").grid(row=0, column=2, sticky="e", padx=2, pady=2)
        self.entry_nombre = ttk.Entry(form_frame, bootstyle="success", width=20)
        self.entry_nombre.grid(row=0, column=3, padx=2, pady=2)

        # Fila 2
        ttk.Label(form_frame, text="Apellido Paterno:", bootstyle="secondary").grid(row=1, column=0, sticky="e", padx=2, pady=2)
        self.entry_ap = ttk.Entry(form_frame, bootstyle="success", width=20)
        self.entry_ap.grid(row=1, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="Apellido Materno:", bootstyle="secondary").grid(row=1, column=2, sticky="e", padx=2, pady=2)
        self.entry_am = ttk.Entry(form_frame, bootstyle="success", width=20)
        self.entry_am.grid(row=1, column=3, padx=2, pady=2)

        # Fila 3
        ttk.Label(form_frame, text="Puesto:", bootstyle="secondary").grid(row=2, column=0, sticky="e", padx=2, pady=2)
        self.entry_puesto = ttk.Entry(form_frame, bootstyle="info", width=20)
        self.entry_puesto.grid(row=2, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="Municipio:", bootstyle="secondary").grid(row=2, column=2, sticky="e", padx=2, pady=2)
        self.combo_municipio = ttk.Combobox(form_frame, state="readonly", width=18, bootstyle="info")
        self.combo_municipio.grid(row=2, column=3, padx=2, pady=2)
        self.cargar_municipios()

        # Fila 4 (Dirección ocupa toda la fila)
        ttk.Label(form_frame, text="Dirección:", bootstyle="secondary").grid(row=3, column=0, sticky="e", padx=2, pady=2)
        self.entry_direccion = ttk.Entry(form_frame, bootstyle="info", width=50)
        self.entry_direccion.grid(row=3, column=1, columnspan=3, padx=2, pady=2, sticky="ew")

        # Botones modernos alineados horizontalmente (como en los otros GUI)
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=5, column=0, columnspan=4, pady=8)
        ttk.Button(btn_frame, text="Crear", command=self.crear_empleado, bootstyle="success-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Actualizar", command=self.actualizar_empleado, bootstyle="warning-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Eliminar", command=self.eliminar_empleado, bootstyle="danger-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Mostrar Todos", command=self.mostrar_todos, bootstyle="info-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Limpiar", command=self.limpiar, bootstyle="secondary-outline").pack(side="left", padx=5)

        # Listbox con Scrollbar a la derecha
        self.lista_empleados = tk.Listbox(list_frame, width=90, height=18, font=("Segoe UI", 11))
        self.scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.lista_empleados.yview, bootstyle="info-round")
        self.lista_empleados.config(yscrollcommand=self.scrollbar.set)
        self.lista_empleados.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        self.lista_empleados.bind('<<ListboxSelect>>', self.seleccionar_empleado)

        self.mostrar_todos()

    def cargar_municipios(self):
        # Cierra la sesión y crea una nueva para forzar municipios frescos
        try:
            self.db.close()
        except Exception:
            pass
        self.db = SessionLocal()
        self.crud = ManagerEmpleados(self.db)
        municipios = self.crud.obtener_municipios()
        self.municipios_dict = {m.nombre: m.id_municipio for m in municipios}
        self.combo_municipio['values'] = list(self.municipios_dict.keys())

    def crear_empleado(self):
        nombre = self.entry_nombre.get().strip()
        ap = self.entry_ap.get().strip()
        am = self.entry_am.get().strip()
        puesto = self.entry_puesto.get().strip()
        direccion = self.entry_direccion.get().strip()
        municipio_nombre = self.combo_municipio.get()
        if not (nombre and ap and am and puesto and direccion and municipio_nombre):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        # Refresca municipios antes de crear
        self.cargar_municipios()
        id_municipio = self.municipios_dict.get(municipio_nombre)
        if not id_municipio:
            messagebox.showerror("Error", "Municipio inválido.")
            return
        empleado = self.crud.crear_empleado(nombre, ap, am, puesto, direccion, id_municipio)
        messagebox.showinfo("Éxito", f"Empleado creado: {empleado.nombre} {empleado.ap} {empleado.am}")
        self.limpiar()

    def actualizar_empleado(self):
        id_empleado = self.entry_id.get().strip()
        nombre = self.entry_nombre.get().strip()
        ap = self.entry_ap.get().strip()
        am = self.entry_am.get().strip()
        puesto = self.entry_puesto.get().strip()
        direccion = self.entry_direccion.get().strip()
        municipio_nombre = self.combo_municipio.get()
        if not (id_empleado and nombre and ap and am and puesto and direccion and municipio_nombre):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        try:
            id_empleado = int(id_empleado)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser un número entero.")
            return
        id_municipio = self.municipios_dict.get(municipio_nombre)
        if not id_municipio:
            messagebox.showerror("Error", "Municipio inválido.")
            return
        actualizado = self.crud.actualizar_empleado(id_empleado, nombre, ap, am, puesto, direccion, id_municipio)
        if actualizado:
            messagebox.showinfo("Actualizado", f"Empleado actualizado: {actualizado.nombre} {actualizado.ap} {actualizado.am}")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Empleado no encontrado.")

    def eliminar_empleado(self):
        id_empleado = self.entry_id.get().strip()
        if not id_empleado:
            messagebox.showwarning("Error", "Seleccione un empleado de la lista para eliminar.")
            return
        try:
            id_empleado = int(id_empleado)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser un número entero.")
            return
        eliminado = self.crud.eliminar_empleado(id_empleado)
        if eliminado:
            messagebox.showinfo("Eliminado", "Empleado eliminado correctamente.")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Empleado no encontrado.")

    def mostrar_todos(self):
        # Cierra la sesión y crea una nueva para forzar datos frescos
        try:
            self.db.close()
        except Exception:
            pass
        self.db = SessionLocal()
        self.crud = ManagerEmpleados(self.db)
        self.lista_empleados.delete(0, tk.END)
        empleados = self.crud.obtener_todos_empleados()
        for e in empleados:
            municipio = e.municipio.nombre if hasattr(e, 'municipio') and e.municipio else e.id_municipio
            self.lista_empleados.insert(tk.END, f"ID: {e.id_empleado} | {e.nombre} {e.ap} {e.am} | Puesto: {e.puesto} | Dir: {e.direccion} | Municipio: {municipio}")

    def seleccionar_empleado(self, event):
        if not self.lista_empleados.curselection():
            return
        index = self.lista_empleados.curselection()[0]
        empleados = self.crud.obtener_todos_empleados()
        empleado = empleados[index]
        self.set_entry(self.entry_id, str(empleado.id_empleado))
        self.set_entry(self.entry_nombre, empleado.nombre)
        self.set_entry(self.entry_ap, empleado.ap)
        self.set_entry(self.entry_am, empleado.am)
        self.set_entry(self.entry_puesto, empleado.puesto)
        self.set_entry(self.entry_direccion, empleado.direccion)
        if hasattr(empleado, 'municipio') and empleado.municipio:
            self.combo_municipio.set(empleado.municipio.nombre)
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
        self.set_entry(self.entry_ap, "")
        self.set_entry(self.entry_am, "")
        self.set_entry(self.entry_puesto, "")
        self.set_entry(self.entry_direccion, "")
        self.combo_municipio.set('')
        self.lista_empleados.selection_clear(0, tk.END)
        self.mostrar_todos()

    def cerrar(self):
        self.db.close()
