import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox
from database import SessionLocal, Rol
import tkinter as tk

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

        # Frame principal con padding
        main_frame = ttk.Frame(parent, padding=15)
        main_frame.pack(fill="both", expand=True)

        # Configura dos columnas para formulario y lista
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=2)
        main_frame.rowconfigure(0, weight=1)

        # Frame para formulario (izquierda)
        form_frame = ttk.Frame(main_frame)
        form_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        # Frame para lista (derecha)
        list_frame = ttk.Frame(main_frame)
        list_frame.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        # Título
        ttk.Label(form_frame, text="Gestión de Roles", font=("Segoe UI", 16, "bold"), bootstyle="primary")\
            .grid(row=0, column=0, columnspan=2, pady=(0, 15), sticky="ew")

        # ID Rol centrado
        ttk.Label(form_frame, text="ID Rol", bootstyle="secondary")\
            .grid(row=1, column=0, sticky="e", padx=5, pady=(10, 0))
        self.entry_id = ttk.Entry(form_frame, bootstyle="info", state="readonly", width=25, justify="center")
        self.entry_id.grid(row=1, column=1, padx=5, pady=(10, 0), sticky="w")

        # Tipo de Rol centrado
        ttk.Label(form_frame, text="Tipo de Rol", bootstyle="secondary")\
            .grid(row=2, column=0, sticky="e", padx=5, pady=(10, 0))
        self.entry_tipo = ttk.Entry(form_frame, bootstyle="success", width=25, justify="center")
        self.entry_tipo.grid(row=2, column=1, padx=5, pady=(10, 0), sticky="w")

        # Botones centrados
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=3, column=0, columnspan=2, pady=10)
        ttk.Button(btn_frame, text="Crear", command=self.crear_rol, bootstyle="success-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Actualizar", command=self.actualizar_rol, bootstyle="warning-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Eliminar", command=self.eliminar_rol, bootstyle="danger-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Mostrar Todos", command=self.mostrar_todos, bootstyle="info-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Limpiar", command=self.limpiar, bootstyle="secondary-outline").pack(side="left", padx=5)

        # Listbox moderno con Scrollbar (a la derecha)
        self.lista_roles = tk.Listbox(list_frame, width=45, font=("Segoe UI", 11))
        self.scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.lista_roles.yview, bootstyle="info-round")
        self.lista_roles.config(yscrollcommand=self.scrollbar.set)
        self.lista_roles.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        self.lista_roles.bind('<<ListboxSelect>>', self.seleccionar_rol)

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
        self.lista_roles.delete(0, ttk.END)
        roles = self.crud.obtener_todos_roles()
        for r in roles:
            self.lista_roles.insert(ttk.END, f"ID: {r.id_rol} | Tipo: {r.tipo_rol}")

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
        entry.delete(0, ttk.END)
        entry.insert(0, value)
        if entry == self.entry_id:
            entry.configure(state="readonly")

    def limpiar(self):
        self.set_entry(self.entry_id, "")
        self.set_entry(self.entry_tipo, "")
        self.lista_roles.selection_clear(0, ttk.END)
        self.mostrar_todos()

    def cerrar(self):
        self.db.close()
