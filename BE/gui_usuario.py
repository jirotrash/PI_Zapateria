import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox
from database import SessionLocal, Usuario
import tkinter as tk

class ManagerUsuario:
    def __init__(self):

        pass
        
    def crear_usuario(self, nombre, contraseña, correo, id_empleado, id_cliente, id_rol):
        db = SessionLocal()
        try:
            nuevo_usuario = Usuario(
                nombre=nombre, 
                contraseña=contraseña, 
                correo=correo,
                id_empleado=id_empleado, 
                id_cliente=id_cliente, 
                id_rol=id_rol
            )
            db.add(nuevo_usuario)
            db.commit()
            db.refresh(nuevo_usuario)
            return nuevo_usuario
        except Exception as e:
            db.rollback()
            raise e
        finally:
            db.close()
            
    def obtener_usuario_id(self, id_usuario):
        db = SessionLocal()
        try:
            return db.query(Usuario).filter(Usuario.id_usuario == id_usuario).first()
        except Exception as e:
            raise e
        finally:
            db.close()
            
    def actualizar_usuario(self, id_usuario, nombre, contraseña, correo, id_empleado, id_cliente, id_rol):
        db = SessionLocal()
        try:
            usuario = db.query(Usuario).filter(Usuario.id_usuario == id_usuario).first()
            if usuario:
                usuario.nombre = nombre
                usuario.contraseña = contraseña
                usuario.correo = correo
                usuario.id_empleado = id_empleado
                usuario.id_cliente = id_cliente
                usuario.id_rol = id_rol
                db.commit()
                return usuario
            return None
        except Exception as e:
            db.rollback()
            raise e
        finally:
            db.close()
            
    def eliminar_usuario(self, id_usuario):
        db = SessionLocal()
        try:
            usuario = db.query(Usuario).filter(Usuario.id_usuario == id_usuario).first()
            if usuario:
                db.delete(usuario)
                db.commit()
                return True
            return False
        except Exception as e:
            db.rollback()
            raise e
        finally:
            db.close()
            
    def obtener_todos_usuarios(self):
        db = SessionLocal()
        try:
            return db.query(Usuario).all()
        except Exception as e:
            raise e
        finally:
            db.close()

class UsuarioTab:
    def __init__(self, parent):
        self.parent = parent
        self.crud = ManagerUsuario()

        # Frame principal
        main_frame = ttk.Frame(parent, padding=15)
        main_frame.pack(fill="both", expand=True)

        # Configura columnas para formulario y lista
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=2)
        main_frame.rowconfigure(1, weight=1)

        # Título centrado
        ttk.Label(main_frame, text="Gestión de Usuarios", font=("Segoe UI", 16, "bold"), bootstyle="primary")\
            .grid(row=0, column=0, columnspan=2, pady=(0, 15), sticky="ew")

        # Frame para formulario (izquierda)
        form_frame = ttk.Frame(main_frame)
        form_frame.grid(row=1, column=0, sticky="nw", padx=10, pady=10)

        # Frame para lista (derecha, alineado arriba)
        list_frame = ttk.Frame(main_frame)
        list_frame.grid(row=1, column=1, sticky="nw", padx=10, pady=10)

        # Campos del formulario
        ttk.Label(form_frame, text="ID Usuario:", bootstyle="secondary").grid(row=0, column=0, sticky="e", padx=2, pady=2)
        self.entry_id = ttk.Entry(form_frame, bootstyle="info", state="readonly", width=10, justify="center")
        self.entry_id.grid(row=0, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="Nombre:", bootstyle="secondary").grid(row=0, column=2, sticky="e", padx=2, pady=2)
        self.entry_nombre = ttk.Entry(form_frame, bootstyle="success", width=20)
        self.entry_nombre.grid(row=0, column=3, padx=2, pady=2)

        ttk.Label(form_frame, text="Contraseña:", bootstyle="secondary").grid(row=1, column=0, sticky="e", padx=2, pady=2)
        self.entry_contra = ttk.Entry(form_frame, bootstyle="info", width=20, show="*")
        self.entry_contra.grid(row=1, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="Correo:", bootstyle="secondary").grid(row=1, column=2, sticky="e", padx=2, pady=2)
        self.entry_correo = ttk.Entry(form_frame, bootstyle="info", width=25)
        self.entry_correo.grid(row=1, column=3, padx=2, pady=2)

        ttk.Label(form_frame, text="ID Empleado:", bootstyle="secondary").grid(row=2, column=0, sticky="e", padx=2, pady=2)
        self.entry_id_empleado = ttk.Entry(form_frame, bootstyle="info", width=10)
        self.entry_id_empleado.grid(row=2, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="ID Cliente:", bootstyle="secondary").grid(row=2, column=2, sticky="e", padx=2, pady=2)
        self.entry_id_cliente = ttk.Entry(form_frame, bootstyle="info", width=10)
        self.entry_id_cliente.grid(row=2, column=3, padx=2, pady=2)

        ttk.Label(form_frame, text="ID Rol:", bootstyle="secondary").grid(row=3, column=0, sticky="e", padx=2, pady=2)
        self.entry_id_rol = ttk.Entry(form_frame, bootstyle="info", width=10)
        self.entry_id_rol.grid(row=3, column=1, padx=2, pady=2)

        # Radio buttons para tipo de usuario
        self.tipo_usuario = tk.StringVar(value="ninguno")
        ttk.Radiobutton(form_frame, text="Cliente", variable=self.tipo_usuario, value="cliente", bootstyle="info-round-toggle", command=self.toggle_tipo_usuario).grid(row=4, column=0, padx=2, pady=2, sticky="w")
        ttk.Radiobutton(form_frame, text="Empleado", variable=self.tipo_usuario, value="empleado", bootstyle="info-round-toggle", command=self.toggle_tipo_usuario).grid(row=4, column=1, padx=2, pady=2, sticky="w")

        self.entry_id_cliente.configure(state="disabled")
        self.entry_id_empleado.configure(state="disabled")

        # Botones
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=5, column=0, columnspan=4, pady=8)
        ttk.Button(btn_frame, text="Crear", command=self.crear_usuario, bootstyle="success-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Actualizar", command=self.actualizar_usuario, bootstyle="warning-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Eliminar", command=self.eliminar_usuario, bootstyle="danger-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Mostrar Todos", command=self.mostrar_todos, bootstyle="info-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Limpiar", command=self.limpiar, bootstyle="secondary-outline").pack(side="left", padx=5)

        # Listbox con Scrollbar
        self.lista_usuarios = tk.Listbox(list_frame, width=80, height=18, font=("Segoe UI", 11))
        self.scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.lista_usuarios.yview, bootstyle="info-round")
        self.lista_usuarios.config(yscrollcommand=self.scrollbar.set)
        self.lista_usuarios.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        self.lista_usuarios.bind('<<ListboxSelect>>', self.seleccionar_usuario)

        self.mostrar_todos()

    def crear_usuario(self):
        # Validar campos obligatorios
        nombre = self.entry_nombre.get().strip()
        contra = self.entry_contra.get().strip()
        correo = self.entry_correo.get().strip()
        id_rol = self.entry_id_rol.get().strip()
        
        if not all([nombre, contra, correo, id_rol]):
            messagebox.showwarning("Error", "Nombre, contraseña, correo e ID Rol son obligatorios.")
            return
        
        # Obtener valores de campos opcionales
        id_empleado_str = self.entry_id_empleado.get().strip()
        id_cliente_str = self.entry_id_cliente.get().strip()
        
        # Convertir valores a None si están vacíos
        id_empleado = int(id_empleado_str) if id_empleado_str else None
        id_cliente = int(id_cliente_str) if id_cliente_str else None
        
        try:
            id_rol = int(id_rol)
        except ValueError:
            messagebox.showerror("Error", "ID Rol debe ser un número entero.")
            return
        
        # Validar que no se llenen ambos campos
        if id_empleado and id_cliente:
            messagebox.showerror("Error", "No puede ser empleado y cliente al mismo tiempo.")
            return
            
        try:
            usuario = self.crud.crear_usuario(nombre, contra, correo, id_empleado, id_cliente, id_rol)
            messagebox.showinfo("Éxito", f"Usuario creado: {usuario.nombre}")
            self.limpiar()
            self.mostrar_todos()
        except Exception as e:
            messagebox.showerror("Error", f"Error al crear usuario: {str(e)}")

    def actualizar_usuario(self):
        id_usuario_str = self.entry_id.get().strip()
        nombre = self.entry_nombre.get().strip()
        contra = self.entry_contra.get().strip()
        correo = self.entry_correo.get().strip()
        id_rol_str = self.entry_id_rol.get().strip()
        
        if not all([id_usuario_str, nombre, contra, correo, id_rol_str]):
            messagebox.showwarning("Error", "ID Usuario, nombre, contraseña, correo e ID Rol son obligatorios.")
            return
        
        try:
            id_usuario = int(id_usuario_str)
            id_rol = int(id_rol_str)
        except ValueError:
            messagebox.showerror("Error", "IDs deben ser números enteros.")
            return
        
        # Campos opcionales
        id_empleado_str = self.entry_id_empleado.get().strip()
        id_cliente_str = self.entry_id_cliente.get().strip()
        
        id_empleado = int(id_empleado_str) if id_empleado_str else None
        id_cliente = int(id_cliente_str) if id_cliente_str else None
        
        # Validar que no se llenen ambos campos
        if id_empleado and id_cliente:
            messagebox.showerror("Error", "No puede ser empleado y cliente al mismo tiempo.")
            return
            
        try:
            actualizado = self.crud.actualizar_usuario(id_usuario, nombre, contra, correo, id_empleado, id_cliente, id_rol)
            if actualizado:
                messagebox.showinfo("Actualizado", f"Usuario actualizado: {actualizado.nombre}")
                self.limpiar()
                self.mostrar_todos()
            else:
                messagebox.showwarning("No encontrado", "Usuario no encontrado.")
        except Exception as e:
            messagebox.showerror("Error", f"Error al actualizar usuario: {str(e)}")

    def eliminar_usuario(self):
        id_usuario_str = self.entry_id.get().strip()
        if not id_usuario_str:
            messagebox.showwarning("Error", "Seleccione un usuario de la lista para eliminar.")
            return
            
        try:
            id_usuario = int(id_usuario_str)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser un número entero.")
            return
            
        try:
            eliminado = self.crud.eliminar_usuario(id_usuario)
            if eliminado:
                messagebox.showinfo("Eliminado", "Usuario eliminado correctamente.")
                self.limpiar()
                self.mostrar_todos()
            else:
                messagebox.showwarning("No encontrado", "Usuario no encontrado.")
        except Exception as e:
            messagebox.showerror("Error", f"Error al eliminar usuario: {str(e)}")

    def mostrar_todos(self):
        try:
            self.lista_usuarios.delete(0, tk.END)
            usuarios = self.crud.obtener_todos_usuarios()
            for u in usuarios:
                emp_info = f"Emp: {u.id_empleado}" if u.id_empleado else "Emp: -"
                cli_info = f"Cli: {u.id_cliente}" if u.id_cliente else "Cli: -"
                rol_info = f"Rol: {u.id_rol}" if u.id_rol else "Rol: -"
                self.lista_usuarios.insert(tk.END, 
                    f"ID: {u.id_usuario} | {u.nombre} | {u.correo} | {emp_info} | {cli_info} | {rol_info}")
        except Exception as e:
            messagebox.showerror("Error", f"Error al mostrar usuarios: {str(e)}")

    def seleccionar_usuario(self, event):
        if not self.lista_usuarios.curselection():
            return
        try:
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
            
            # Actualizar radio buttons según el tipo de usuario
            if usuario.id_cliente:
                self.tipo_usuario.set("cliente")
                self.entry_id_cliente.configure(state="normal")
                self.entry_id_empleado.configure(state="disabled")
            elif usuario.id_empleado:
                self.tipo_usuario.set("empleado")
                self.entry_id_empleado.configure(state="normal")
                self.entry_id_cliente.configure(state="disabled")
            else:
                self.tipo_usuario.set("ninguno")
                self.entry_id_cliente.configure(state="disabled")
                self.entry_id_empleado.configure(state="disabled")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al seleccionar usuario: {str(e)}")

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
        
        self.tipo_usuario.set("ninguno")
        self.entry_id_cliente.configure(state="disabled")
        self.entry_id_empleado.configure(state="disabled")

    def toggle_tipo_usuario(self):
        tipo = self.tipo_usuario.get()
        if tipo == "cliente":
            self.entry_id_cliente.configure(state="normal")
            self.entry_id_empleado.delete(0, tk.END)
            self.entry_id_empleado.configure(state="disabled")
        elif tipo == "empleado":
            self.entry_id_empleado.configure(state="normal")
            self.entry_id_cliente.delete(0, tk.END)
            self.entry_id_cliente.configure(state="disabled")
        else:
            self.entry_id_cliente.delete(0, tk.END)
            self.entry_id_empleado.delete(0, tk.END)
            self.entry_id_cliente.configure(state="disabled")
            self.entry_id_empleado.configure(state="disabled")
