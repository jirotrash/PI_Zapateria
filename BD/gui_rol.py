import tkinter as tk
from tkinter import messagebox
from database import SessionLocal, Rol

class ManagerRol:
    def __init__(self, db):
        self.db = db
    def crear_rol(self, id_rol, tipo_rol):
        nuevo_rol = Rol(id_rol=id_rol, tipo_rol=tipo_rol)
        self.db.add(nuevo_rol)
        self.db.commit()
        self.db.refresh(nuevo_rol)
        return nuevo_rol
    def obtener_rol_id(self, id_rol):
        return self.db.query(Rol).filter(Rol.id_rol == id_rol).first()
    def actualizar_rol(self, id_rol, tipo_rol):
        rol = self.obtener_rol_id(id_rol)
        if rol:
            rol.tipo_rol = tipo_rol
            self.db.commit()
            self.db.refresh(rol)
            return rol
        return None
    def eliminar_rol(self, id_rol):
        rol = self.obtener_rol_id(id_rol)
        if rol:
            self.db.delete(rol)
            self.db.commit()
            return rol
        return None
    def obtener_todos_roles(self):
        return self.db.query(Rol).all()

class RolTab:
    def __del__(self):
        try:
            self.db.close()
        except Exception:
            pass
    def __init__(self, parent):
        self.parent = parent
        self.db = SessionLocal()
        self.crud = ManagerRol(self.db)

        self.label_id = tk.Label(parent, text="ID Rol:")
        self.entry_id = tk.Entry(parent, width=40, state="readonly")

        self.label_tipo = tk.Label(parent, text="Tipo de Rol:")
        self.entry_tipo = tk.Entry(parent, width=40)

        self.boton_crear = tk.Button(parent, text="Crear", command=self.crear_rol, width=15)
        self.boton_actualizar = tk.Button(parent, text="Actualizar", command=self.actualizar_rol, width=15)
        self.boton_eliminar = tk.Button(parent, text="Eliminar", command=self.eliminar_rol, width=15)
        self.boton_todos = tk.Button(parent, text="Mostrar Todos", command=self.mostrar_todos, width=15)
        self.boton_limpiar = tk.Button(parent, text="Limpiar", command=self.limpiar, width=15)

        self.lista_roles = tk.Listbox(parent, width=60, height=15)
        self.lista_roles.bind('<<ListboxSelect>>', self.seleccionar_rol)

        self.label_id.grid(row=0, column=0, sticky="e", padx=5, pady=5)
        self.entry_id.grid(row=0, column=1, padx=5, pady=5)
        self.label_tipo.grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.entry_tipo.grid(row=1, column=1, padx=5, pady=5)
        self.boton_crear.grid(row=2, column=0, pady=10)
        self.boton_actualizar.grid(row=2, column=1, pady=10)
        self.boton_eliminar.grid(row=3, column=0, pady=10)
        self.boton_todos.grid(row=3, column=1, pady=10)
        self.boton_limpiar.grid(row=4, column=0, columnspan=2, pady=10)
        self.lista_roles.grid(row=5, column=0, columnspan=2, padx=10, pady=10)

        self.mostrar_todos()

    def crear_rol(self):
        tipo_rol = self.entry_tipo.get().strip()
        if not tipo_rol:
            messagebox.showwarning("Error", "Ingrese el tipo de rol.")
            return
        rol = self.crud.crear_rol(None, tipo_rol)
        messagebox.showinfo("Éxito", f"Rol creado: {rol.tipo_rol}")
        self.limpiar()

    def actualizar_rol(self):
        id_rol = self.entry_id.get().strip()
        tipo_rol = self.entry_tipo.get().strip()
        if not id_rol or not tipo_rol:
            messagebox.showwarning("Error", "Seleccione un rol y escriba el nuevo tipo.")
            return
        try:
            id_rol = int(id_rol)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser un número entero.")
            return
        actualizado = self.crud.actualizar_rol(id_rol, tipo_rol)
        if actualizado:
            messagebox.showinfo("Actualizado", f"Rol actualizado: {actualizado.tipo_rol}")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Rol no encontrado.")

    def eliminar_rol(self):
        id_rol = self.entry_id.get().strip()
        if not id_rol:
            messagebox.showwarning("Error", "Seleccione un rol de la lista para eliminar.")
            return
        try:
            id_rol = int(id_rol)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser un número entero.")
            return
        eliminado = self.crud.eliminar_rol(id_rol)
        if eliminado:
            messagebox.showinfo("Eliminado", f"Rol eliminado: {eliminado.tipo_rol}")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Rol no encontrado.")

    def mostrar_todos(self):
        self.lista_roles.delete(0, tk.END)
        roles = self.crud.obtener_todos_roles()
        for r in roles:
            self.lista_roles.insert(tk.END, f"ID: {r.id_rol} | Tipo: {r.tipo_rol}")

    def seleccionar_rol(self, event):
        if not self.lista_roles.curselection():
            return
        index = self.lista_roles.curselection()[0]
        roles = self.crud.obtener_todos_roles()
        rol = roles[index]
        self.set_entry(self.entry_id, str(rol.id_rol))
        self.set_entry(self.entry_tipo, rol.tipo_rol)

    def set_entry(self, entry, value):
        entry.configure(state="normal")
        entry.delete(0, tk.END)
        entry.insert(0, value)
        if entry == self.entry_id:
            entry.configure(state="readonly")

    def limpiar(self):
        self.set_entry(self.entry_id, "")
        self.set_entry(self.entry_tipo, "")
        self.lista_roles.selection_clear(0, tk.END)
        self.mostrar_todos()

    def cerrar(self):
        self.db.close()
