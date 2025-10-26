
import tkinter as tk
from tkinter import ttk, messagebox
from database import SessionLocal, Empleados, Municipio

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

        self.label_id = tk.Label(parent, text="ID Empleado:")
        self.entry_id = tk.Entry(parent, state="readonly", width=10)
        self.label_nombre = tk.Label(parent, text="Nombre:")
        self.entry_nombre = tk.Entry(parent, width=20)
        self.label_ap = tk.Label(parent, text="Apellido Paterno:")
        self.entry_ap = tk.Entry(parent, width=20)
        self.label_am = tk.Label(parent, text="Apellido Materno:")
        self.entry_am = tk.Entry(parent, width=20)
        self.label_puesto = tk.Label(parent, text="Puesto:")
        self.entry_puesto = tk.Entry(parent, width=20)
        self.label_direccion = tk.Label(parent, text="Dirección:")
        self.entry_direccion = tk.Entry(parent, width=30)
        self.label_municipio = tk.Label(parent, text="Municipio:")
        self.combo_municipio = ttk.Combobox(parent, state="readonly", width=18)
        self.cargar_municipios()

        self.boton_crear = tk.Button(parent, text="Crear", command=self.crear_empleado, width=12)
        self.boton_actualizar = tk.Button(parent, text="Actualizar", command=self.actualizar_empleado, width=12)
        self.boton_eliminar = tk.Button(parent, text="Eliminar", command=self.eliminar_empleado, width=12)
        self.boton_todos = tk.Button(parent, text="Mostrar Todos", command=self.mostrar_todos, width=12)
        self.boton_limpiar = tk.Button(parent, text="Limpiar", command=self.limpiar, width=12)

        self.lista_empleados = tk.Listbox(parent, width=90, height=12)
        self.lista_empleados.bind('<<ListboxSelect>>', self.seleccionar_empleado)

        # Layout
        self.label_id.grid(row=0, column=0, sticky="e", padx=2, pady=2)
        self.entry_id.grid(row=0, column=1, padx=2, pady=2)
        self.label_nombre.grid(row=1, column=0, sticky="e", padx=2, pady=2)
        self.entry_nombre.grid(row=1, column=1, padx=2, pady=2)
        self.label_ap.grid(row=1, column=2, sticky="e", padx=2, pady=2)
        self.entry_ap.grid(row=1, column=3, padx=2, pady=2)
        self.label_am.grid(row=1, column=4, sticky="e", padx=2, pady=2)
        self.entry_am.grid(row=1, column=5, padx=2, pady=2)
        self.label_puesto.grid(row=2, column=0, sticky="e", padx=2, pady=2)
        self.entry_puesto.grid(row=2, column=1, padx=2, pady=2)
        self.label_direccion.grid(row=2, column=2, sticky="e", padx=2, pady=2)
        self.entry_direccion.grid(row=2, column=3, padx=2, pady=2)
        self.label_municipio.grid(row=2, column=4, sticky="e", padx=2, pady=2)
        self.combo_municipio.grid(row=2, column=5, padx=2, pady=2)
        self.boton_crear.grid(row=3, column=0, pady=8)
        self.boton_actualizar.grid(row=3, column=1, pady=8)
        self.boton_eliminar.grid(row=3, column=2, pady=8)
        self.boton_todos.grid(row=3, column=3, pady=8)
        self.boton_limpiar.grid(row=3, column=4, pady=8)
        self.lista_empleados.grid(row=4, column=0, columnspan=6, padx=5, pady=10)

        self.mostrar_todos()

    def cargar_municipios(self):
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
