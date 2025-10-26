
import tkinter as tk
from tkinter import ttk, messagebox
from database import SessionLocal, Usuario

class ManagerUsuario:
    def __init__(self, db):
        self.db = db
    def crear_usuario(self, nombre, contraseña, correo, id_empleado, id_cliente, id_rol):
        nuevo_usuario = Usuario(nombre=nombre, contraseña=contraseña, correo=correo,
                                id_empleado=id_empleado, id_cliente=id_cliente, id_rol=id_rol)
        self.db.add(nuevo_usuario)
        self.db.commit()
        self.db.refresh(nuevo_usuario)
        return nuevo_usuario
    def obtener_usuario_id(self, id_usuario):
        return self.db.query(Usuario).filter(Usuario.id_usuario == id_usuario).first()
    def actualizar_usuario(self, id_usuario, nombre, contraseña, correo, id_empleado, id_cliente, id_rol):
        usuario = self.obtener_usuario_id(id_usuario)
        if usuario:
            usuario.nombre = nombre
            usuario.contraseña = contraseña
            usuario.correo = correo
            usuario.id_empleado = id_empleado
            usuario.id_cliente = id_cliente
            usuario.id_rol = id_rol
            self.db.commit()
            self.db.refresh(usuario)
            return usuario
        return None
    def eliminar_usuario(self, id_usuario):
        usuario = self.obtener_usuario_id(id_usuario)
        if usuario:
            self.db.delete(usuario)
            self.db.commit()
            return True
        return False
    def obtener_todos_usuarios(self):
        return self.db.query(Usuario).all()

class UsuarioTab:
    def __del__(self):
        try:
            self.db.close()
        except Exception:
            pass
    def __init__(self, parent):
        self.parent = parent
        self.db = SessionLocal()
        self.crud = ManagerUsuario(self.db)

        self.label_id = tk.Label(parent, text="ID Usuario:")
        self.entry_id = tk.Entry(parent, state="readonly", width=10)
        self.label_nombre = tk.Label(parent, text="Nombre:")
        self.entry_nombre = tk.Entry(parent, width=20)
        self.label_contra = tk.Label(parent, text="Contraseña:")
        self.entry_contra = tk.Entry(parent, width=20, show="*")
        self.label_correo = tk.Label(parent, text="Correo:")
        self.entry_correo = tk.Entry(parent, width=25)
        self.label_id_empleado = tk.Label(parent, text="ID Empleado:")
        self.entry_id_empleado = tk.Entry(parent, width=10)
        self.label_id_cliente = tk.Label(parent, text="ID Cliente:")
        self.entry_id_cliente = tk.Entry(parent, width=10)
        self.label_id_rol = tk.Label(parent, text="ID Rol:")
        self.entry_id_rol = tk.Entry(parent, width=10)

        self.boton_crear = tk.Button(parent, text="Crear", command=self.crear_usuario, width=12)
        self.boton_actualizar = tk.Button(parent, text="Actualizar", command=self.actualizar_usuario, width=12)
        self.boton_eliminar = tk.Button(parent, text="Eliminar", command=self.eliminar_usuario, width=12)
        self.boton_todos = tk.Button(parent, text="Mostrar Todos", command=self.mostrar_todos, width=12)
        self.boton_limpiar = tk.Button(parent, text="Limpiar", command=self.limpiar, width=12)

        self.lista_usuarios = tk.Listbox(parent, width=90, height=12)
        self.lista_usuarios.bind('<<ListboxSelect>>', self.seleccionar_usuario)

        # Layout
        self.label_id.grid(row=0, column=0, sticky="e", padx=2, pady=2)
        self.entry_id.grid(row=0, column=1, padx=2, pady=2)
        self.label_nombre.grid(row=1, column=0, sticky="e", padx=2, pady=2)
        self.entry_nombre.grid(row=1, column=1, padx=2, pady=2)
        self.label_contra.grid(row=1, column=2, sticky="e", padx=2, pady=2)
        self.entry_contra.grid(row=1, column=3, padx=2, pady=2)
        self.label_correo.grid(row=2, column=0, sticky="e", padx=2, pady=2)
        self.entry_correo.grid(row=2, column=1, padx=2, pady=2)
        self.label_id_empleado.grid(row=2, column=2, sticky="e", padx=2, pady=2)
        self.entry_id_empleado.grid(row=2, column=3, padx=2, pady=2)
        self.label_id_cliente.grid(row=3, column=0, sticky="e", padx=2, pady=2)
        self.entry_id_cliente.grid(row=3, column=1, padx=2, pady=2)
        self.label_id_rol.grid(row=3, column=2, sticky="e", padx=2, pady=2)
        self.entry_id_rol.grid(row=3, column=3, padx=2, pady=2)
        self.boton_crear.grid(row=4, column=0, pady=8)
        self.boton_actualizar.grid(row=4, column=1, pady=8)
        self.boton_eliminar.grid(row=4, column=2, pady=8)
        self.boton_todos.grid(row=4, column=3, pady=8)
        self.boton_limpiar.grid(row=4, column=4, pady=8)
        self.lista_usuarios.grid(row=5, column=0, columnspan=5, padx=5, pady=10)

        self.mostrar_todos()

    def crear_usuario(self):
        nombre = self.entry_nombre.get().strip()
        contra = self.entry_contra.get().strip()
        correo = self.entry_correo.get().strip()
        id_empleado = self.entry_id_empleado.get().strip()
        id_cliente = self.entry_id_cliente.get().strip()
        id_rol = self.entry_id_rol.get().strip()
        if not (nombre and contra and correo and id_rol):
            messagebox.showwarning("Error", "Nombre, contraseña, correo e ID Rol son obligatorios.")
            return
        # Si el campo es vacío, None, o 0, se guarda como None (NULL en SQL)
        def parse_fk(val):
            if val is None or val == '' or val.lower() == 'none' or val == '0':
                return None
            try:
                return int(val)
            except ValueError:
                raise ValueError
        try:
            id_empleado_fk = parse_fk(id_empleado)
            id_cliente_fk = parse_fk(id_cliente)
            id_rol_fk = parse_fk(id_rol)
        except ValueError:
            messagebox.showerror("Error", "IDs deben ser números enteros, vacíos o 'None'.")
            return
        usuario = self.crud.crear_usuario(nombre, contra, correo, id_empleado_fk, id_cliente_fk, id_rol_fk)
        messagebox.showinfo("Éxito", f"Usuario creado: {usuario.nombre}")
        self.limpiar()

    def actualizar_usuario(self):
        id_usuario = self.entry_id.get().strip()
        nombre = self.entry_nombre.get().strip()
        contra = self.entry_contra.get().strip()
        correo = self.entry_correo.get().strip()
        id_empleado = self.entry_id_empleado.get().strip() or None
        id_cliente = self.entry_id_cliente.get().strip() or None
        id_rol = self.entry_id_rol.get().strip() or None
        if not (id_usuario and nombre and contra and correo and id_rol):
            messagebox.showwarning("Error", "Todos los campos son obligatorios menos ID Empleado y ID Cliente.")
            return
        try:
            id_usuario = int(id_usuario)
            id_empleado = int(id_empleado) if id_empleado else None
            id_cliente = int(id_cliente) if id_cliente else None
            id_rol = int(id_rol)
        except ValueError:
            messagebox.showerror("Error", "IDs deben ser números enteros o vacíos.")
            return
        actualizado = self.crud.actualizar_usuario(id_usuario, nombre, contra, correo, id_empleado, id_cliente, id_rol)
        if actualizado:
            messagebox.showinfo("Actualizado", f"Usuario actualizado: {actualizado.nombre}")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Usuario no encontrado.")

    def eliminar_usuario(self):
        id_usuario = self.entry_id.get().strip()
        if not id_usuario:
            messagebox.showwarning("Error", "Seleccione un usuario de la lista para eliminar.")
            return
        try:
            id_usuario = int(id_usuario)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser un número entero.")
            return
        eliminado = self.crud.eliminar_usuario(id_usuario)
        if eliminado:
            messagebox.showinfo("Eliminado", "Usuario eliminado correctamente.")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Usuario no encontrado.")

    def mostrar_todos(self):
        self.lista_usuarios.delete(0, tk.END)
        usuarios = self.crud.obtener_todos_usuarios()
        for u in usuarios:
            self.lista_usuarios.insert(tk.END, f"ID: {u.id_usuario} | {u.nombre} | Correo: {u.correo} | Empleado: {u.id_empleado} | Cliente: {u.id_cliente} | Rol: {u.id_rol}")

    def seleccionar_usuario(self, event):
        if not self.lista_usuarios.curselection():
            return
        index = self.lista_usuarios.curselection()[0]
        usuarios = self.crud.obtener_todos_usuarios()
        usuario = usuarios[index]
        self.set_entry(self.entry_id, str(usuario.id_usuario))
        self.set_entry(self.entry_nombre, usuario.nombre)
        self.set_entry(self.entry_contra, usuario.contraseña)
        self.set_entry(self.entry_correo, usuario.correo)
        self.set_entry(self.entry_id_empleado, str(usuario.id_empleado) if usuario.id_empleado else "")
        self.set_entry(self.entry_id_cliente, str(usuario.id_cliente) if usuario.id_cliente else "")
        self.set_entry(self.entry_id_rol, str(usuario.id_rol) if usuario.id_rol else "")

    def set_entry(self, entry, value):
        entry.configure(state="normal")
        entry.delete(0, tk.END)
        entry.insert(0, value)
        if entry == self.entry_id:
            entry.configure(state="readonly")

    def limpiar(self):
        self.set_entry(self.entry_id, "")
        self.set_entry(self.entry_nombre, "")
        self.set_entry(self.entry_contra, "")
        self.set_entry(self.entry_correo, "")
        self.set_entry(self.entry_id_empleado, "")
        self.set_entry(self.entry_id_cliente, "")
        self.set_entry(self.entry_id_rol, "")
        self.lista_usuarios.selection_clear(0, tk.END)
        self.mostrar_todos()

    def cerrar(self):
        self.db.close()
