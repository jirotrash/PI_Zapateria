import tkinter as tk
from tkinter import ttk, messagebox
from database import SessionLocal, Clientes, Municipio

class ManagerClientes:
    def __init__(self, db):
        self.db = db
    def crear_cliente(self, nombre, ap, am, telefono, edad, direccion, id_municipio):
        nuevo_cliente = Clientes(nombre=nombre, ap=ap, am=am, telefono=telefono, edad=edad, direccion=direccion, id_municipio=id_municipio)
        self.db.add(nuevo_cliente)
        self.db.commit()
        self.db.refresh(nuevo_cliente)
        return nuevo_cliente
    def obtener_cliente_id(self, id_cliente):
        return self.db.query(Clientes).filter(Clientes.id_cliente == id_cliente).first()
    def actualizar_cliente(self, id_cliente, nombre, ap, am, telefono, edad, direccion, id_municipio):
        cliente = self.obtener_cliente_id(id_cliente)
        if cliente:
            cliente.nombre = nombre
            cliente.ap = ap
            cliente.am = am
            cliente.telefono = telefono
            cliente.edad = edad
            cliente.direccion = direccion
            cliente.id_municipio = id_municipio
            self.db.commit()
            self.db.refresh(cliente)
            return cliente
        return None
    def eliminar_cliente(self, id_cliente):
        cliente = self.obtener_cliente_id(id_cliente)
        if cliente:
            self.db.delete(cliente)
            self.db.commit()
            return True
        return False
    def obtener_todos_clientes(self):
        return self.db.query(Clientes).all()
    def obtener_municipios(self):
        return self.db.query(Municipio).all()

class ClientesTab:
    def __del__(self):
        try:
            self.db.close()
        except Exception:
            pass
    def __init__(self, parent):
        self.parent = parent
        self.db = SessionLocal()
        self.crud = ManagerClientes(self.db)

        self.label_id = tk.Label(parent, text="ID Cliente:")
        self.entry_id = tk.Entry(parent, state="readonly", width=10)
        self.label_nombre = tk.Label(parent, text="Nombre:")
        self.entry_nombre = tk.Entry(parent, width=20)
        self.label_ap = tk.Label(parent, text="Apellido Paterno:")
        self.entry_ap = tk.Entry(parent, width=20)
        self.label_am = tk.Label(parent, text="Apellido Materno:")
        self.entry_am = tk.Entry(parent, width=20)
        self.label_telefono = tk.Label(parent, text="Teléfono:")
        self.entry_telefono = tk.Entry(parent, width=15)
        self.label_edad = tk.Label(parent, text="Edad:")
        self.entry_edad = tk.Entry(parent, width=5)
        self.label_direccion = tk.Label(parent, text="Dirección:")
        self.entry_direccion = tk.Entry(parent, width=30)
        self.label_municipio = tk.Label(parent, text="Municipio:")
        self.combo_municipio = ttk.Combobox(parent, state="readonly", width=18)
        self.cargar_municipios()

        self.boton_crear = tk.Button(parent, text="Crear", command=self.crear_cliente, width=12)
        self.boton_actualizar = tk.Button(parent, text="Actualizar", command=self.actualizar_cliente, width=12)
        self.boton_eliminar = tk.Button(parent, text="Eliminar", command=self.eliminar_cliente, width=12)
        self.boton_todos = tk.Button(parent, text="Mostrar Todos", command=self.mostrar_todos, width=12)
        self.boton_limpiar = tk.Button(parent, text="Limpiar", command=self.limpiar, width=12)

        self.lista_clientes = tk.Listbox(parent, width=90, height=12)
        self.lista_clientes.bind('<<ListboxSelect>>', self.seleccionar_cliente)

        # Layout
        self.label_id.grid(row=0, column=0, sticky="e", padx=2, pady=2)
        self.entry_id.grid(row=0, column=1, padx=2, pady=2)
        self.label_nombre.grid(row=1, column=0, sticky="e", padx=2, pady=2)
        self.entry_nombre.grid(row=1, column=1, padx=2, pady=2)
        self.label_ap.grid(row=1, column=2, sticky="e", padx=2, pady=2)
        self.entry_ap.grid(row=1, column=3, padx=2, pady=2)
        self.label_am.grid(row=1, column=4, sticky="e", padx=2, pady=2)
        self.entry_am.grid(row=1, column=5, padx=2, pady=2)
        self.label_telefono.grid(row=2, column=0, sticky="e", padx=2, pady=2)
        self.entry_telefono.grid(row=2, column=1, padx=2, pady=2)
        self.label_edad.grid(row=2, column=2, sticky="e", padx=2, pady=2)
        self.entry_edad.grid(row=2, column=3, padx=2, pady=2)
        self.label_direccion.grid(row=2, column=4, sticky="e", padx=2, pady=2)
        self.entry_direccion.grid(row=2, column=5, padx=2, pady=2)
        self.label_municipio.grid(row=3, column=0, sticky="e", padx=2, pady=2)
        self.combo_municipio.grid(row=3, column=1, padx=2, pady=2)
        self.boton_crear.grid(row=4, column=0, pady=8)
        self.boton_actualizar.grid(row=4, column=1, pady=8)
        self.boton_eliminar.grid(row=4, column=2, pady=8)
        self.boton_todos.grid(row=4, column=3, pady=8)
        self.boton_limpiar.grid(row=4, column=4, pady=8)
        self.lista_clientes.grid(row=5, column=0, columnspan=6, padx=5, pady=10)

        self.mostrar_todos()

    def cargar_municipios(self):
        municipios = self.crud.obtener_municipios()
        self.municipios_dict = {m.nombre: m.id_municipio for m in municipios}
        self.combo_municipio['values'] = list(self.municipios_dict.keys())

    def crear_cliente(self):
        nombre = self.entry_nombre.get().strip()
        ap = self.entry_ap.get().strip()
        am = self.entry_am.get().strip()
        telefono = self.entry_telefono.get().strip()
        edad = self.entry_edad.get().strip()
        direccion = self.entry_direccion.get().strip()
        municipio_nombre = self.combo_municipio.get()
        if not (nombre and ap and am and telefono and edad and direccion and municipio_nombre):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        try:
            edad = int(edad)
        except ValueError:
            messagebox.showerror("Error", "Edad debe ser un número entero.")
            return
        id_municipio = self.municipios_dict.get(municipio_nombre)
        if not id_municipio:
            messagebox.showerror("Error", "Municipio inválido.")
            return
        cliente = self.crud.crear_cliente(nombre, ap, am, telefono, edad, direccion, id_municipio)
        messagebox.showinfo("Éxito", f"Cliente creado: {cliente.nombre} {cliente.ap} {cliente.am}")
        self.limpiar()

    def actualizar_cliente(self):
        id_cliente = self.entry_id.get().strip()
        nombre = self.entry_nombre.get().strip()
        ap = self.entry_ap.get().strip()
        am = self.entry_am.get().strip()
        telefono = self.entry_telefono.get().strip()
        edad = self.entry_edad.get().strip()
        direccion = self.entry_direccion.get().strip()
        municipio_nombre = self.combo_municipio.get()
        if not (id_cliente and nombre and ap and am and telefono and edad and direccion and municipio_nombre):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        try:
            id_cliente = int(id_cliente)
            edad = int(edad)
        except ValueError:
            messagebox.showerror("Error", "ID y Edad deben ser números enteros.")
            return
        id_municipio = self.municipios_dict.get(municipio_nombre)
        if not id_municipio:
            messagebox.showerror("Error", "Municipio inválido.")
            return
        actualizado = self.crud.actualizar_cliente(id_cliente, nombre, ap, am, telefono, edad, direccion, id_municipio)
        if actualizado:
            messagebox.showinfo("Actualizado", f"Cliente actualizado: {actualizado.nombre} {actualizado.ap} {actualizado.am}")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Cliente no encontrado.")

    def eliminar_cliente(self):
        id_cliente = self.entry_id.get().strip()
        if not id_cliente:
            messagebox.showwarning("Error", "Seleccione un cliente de la lista para eliminar.")
            return
        try:
            id_cliente = int(id_cliente)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser un número entero.")
            return
        eliminado = self.crud.eliminar_cliente(id_cliente)
        if eliminado:
            messagebox.showinfo("Eliminado", "Cliente eliminado correctamente.")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Cliente no encontrado.")

    def mostrar_todos(self):
        self.lista_clientes.delete(0, tk.END)
        clientes = self.crud.obtener_todos_clientes()
        for c in clientes:
            municipio = c.municipio.nombre if hasattr(c, 'municipio') and c.municipio else c.id_municipio
            self.lista_clientes.insert(tk.END, f"ID: {c.id_cliente} | {c.nombre} {c.ap} {c.am} | Tel: {c.telefono} | Edad: {c.edad} | Dir: {c.direccion} | Municipio: {municipio}")

    def seleccionar_cliente(self, event):
        if not self.lista_clientes.curselection():
            return
        index = self.lista_clientes.curselection()[0]
        clientes = self.crud.obtener_todos_clientes()
        cliente = clientes[index]
        self.set_entry(self.entry_id, str(cliente.id_cliente))
        self.set_entry(self.entry_nombre, cliente.nombre)
        self.set_entry(self.entry_ap, cliente.ap)
        self.set_entry(self.entry_am, cliente.am)
        self.set_entry(self.entry_telefono, cliente.telefono)
        self.set_entry(self.entry_edad, str(cliente.edad))
        self.set_entry(self.entry_direccion, cliente.direccion)
        if hasattr(cliente, 'municipio') and cliente.municipio:
            self.combo_municipio.set(cliente.municipio.nombre)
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
        self.set_entry(self.entry_telefono, "")
        self.set_entry(self.entry_edad, "")
        self.set_entry(self.entry_direccion, "")
        self.combo_municipio.set('')
        self.lista_clientes.selection_clear(0, tk.END)
        self.mostrar_todos()

    def cerrar(self):
        self.db.close()
