import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'BE')))

import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox
from database import SessionLocal, Usuario, Clientes, Municipio  # Agregar Municipio
import subprocess
from PIL import Image, ImageTk

class LoginApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Online Shoes Store")
        self.root.geometry("350x540")  # Aumenta el alto para la imagen
        self.root.resizable(False, False)

        frame = ttk.Frame(root, padding=20)
        frame.pack(fill="both", expand=True)

        # Mensaje de bienvenida
        ttk.Label(
            frame,
            text="Bienvenido a Online Shoes Store",
            font=("Segoe UI", 14, "bold"),
            bootstyle="primary"
        ).grid(row=0, column=0, columnspan=2, pady=(0, 10))

        # Cargar y mostrar la imagen logo.png
        ruta_logo = os.path.join(os.path.dirname(__file__), "..","BE","Resources", "logo.png")
        imagen_logo = Image.open(ruta_logo).resize((120, 120))
        self.logo_img = ImageTk.PhotoImage(imagen_logo)
        ttk.Label(frame, image=self.logo_img).grid(row=1, column=0, columnspan=2, pady=(0, 10))

        ttk.Label(frame, text="Usuario:", bootstyle="secondary").grid(row=2, column=0, pady=10, sticky="e")
        self.entry_user = ttk.Entry(frame, width=20, bootstyle="info")
        self.entry_user.grid(row=2, column=1, pady=10)

        ttk.Label(frame, text="Contraseña:", bootstyle="secondary").grid(row=3, column=0, pady=10, sticky="e")
        self.entry_pass = ttk.Entry(frame, width=20, show="*", bootstyle="info")
        self.entry_pass.grid(row=3, column=1, pady=10)

        ttk.Button(frame, text="Iniciar Sesión", command=self.login, bootstyle="success-outline").grid(row=4, column=0, columnspan=2, pady=10)
        ttk.Button(frame, text="Registrarse", command=self.abrir_registro, bootstyle="info-outline").grid(row=5, column=0, columnspan=2, pady=5)

    def login(self):
        usuario = self.entry_user.get().strip()
        contrasena = self.entry_pass.get().strip()
        if not usuario or not contrasena:
            messagebox.showwarning("Campos vacíos", "Por favor ingresa usuario y contraseña.")
            return

        db = SessionLocal()
        user = db.query(Usuario).filter_by(nombre=usuario, contraseña=contrasena).first()
        db.close()

        if user:
            if getattr(user, "id_rol", None) == 4:
                messagebox.showinfo("Bienvenido", "Acceso concedido como administrador.")
                self.root.destroy()
                subprocess.Popen([sys.executable, "c:\\Users\\jivao\\OneDrive\\Desktop\\prueba1\\BE\\gui_all_in.py"])
            elif getattr(user, "id_rol", None) == 3:
                messagebox.showinfo("Bienvenido", "Acceso concedido como cliente.")
                self.root.destroy()
                subprocess.Popen([sys.executable, "c:\\Users\\jivao\\OneDrive\\Desktop\\prueba1\\FE\\gui_tienda.py"])
            else:
                messagebox.showerror("Acceso denegado", "No tienes permisos para acceder a esta aplicación.")
        else:
            messagebox.showerror("Acceso denegado", "Usuario o contraseña incorrectos.")

    def abrir_registro(self):
        RegistroWindow(self.root)

class RegistroWindow:
    def __init__(self, parent):
        self.top = ttk.Toplevel(parent)
        self.top.title("Registro de usuario")
        self.top.geometry("500x650")  # Aumentar altura para nuevos campos
        self.top.resizable(False, False)

        frame = ttk.Frame(self.top, padding=20)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="Nombre:", bootstyle="secondary").grid(row=0, column=0, pady=5, sticky="e")
        self.entry_nombre = ttk.Entry(frame, width=25, bootstyle="info")
        self.entry_nombre.grid(row=0, column=1, pady=5)

        ttk.Label(frame, text="Apellido paterno:", bootstyle="secondary").grid(row=1, column=0, pady=5, sticky="e")
        self.entry_ap_paterno = ttk.Entry(frame, width=25, bootstyle="info")
        self.entry_ap_paterno.grid(row=1, column=1, pady=5)

        ttk.Label(frame, text="Apellido materno:", bootstyle="secondary").grid(row=2, column=0, pady=5, sticky="e")
        self.entry_ap_materno = ttk.Entry(frame, width=25, bootstyle="info")
        self.entry_ap_materno.grid(row=2, column=1, pady=5)

        ttk.Label(frame, text="Teléfono:", bootstyle="secondary").grid(row=3, column=0, pady=5, sticky="e")
        self.entry_telefono = ttk.Entry(frame, width=25, bootstyle="info")
        self.entry_telefono.grid(row=3, column=1, pady=5)

        ttk.Label(frame, text="Edad:", bootstyle="secondary").grid(row=4, column=0, pady=5, sticky="e")
        self.entry_edad = ttk.Entry(frame, width=25, bootstyle="info")
        self.entry_edad.grid(row=4, column=1, pady=5)

        ttk.Label(frame, text="Dirección:", bootstyle="secondary").grid(row=5, column=0, pady=5, sticky="e")
        self.entry_direccion = ttk.Entry(frame, width=25, bootstyle="info")
        self.entry_direccion.grid(row=5, column=1, pady=5)

        ttk.Label(frame, text="Municipio:", bootstyle="secondary").grid(row=6, column=0, pady=5, sticky="e")
        self.combo_municipio = ttk.Combobox(frame, width=23, bootstyle="info", state="readonly")
        self.combo_municipio.grid(row=6, column=1, pady=5)
        self.cargar_municipios()

        ttk.Label(frame, text="Usuario:", bootstyle="secondary").grid(row=7, column=0, pady=5, sticky="e")
        self.entry_usuario = ttk.Entry(frame, width=25, bootstyle="info")
        self.entry_usuario.grid(row=7, column=1, pady=5)

        ttk.Label(frame, text="Correo:", bootstyle="secondary").grid(row=8, column=0, pady=5, sticky="e")
        self.entry_correo = ttk.Entry(frame, width=25, bootstyle="info")
        self.entry_correo.grid(row=8, column=1, pady=5)

        ttk.Label(frame, text="Contraseña:", bootstyle="secondary").grid(row=9, column=0, pady=5, sticky="e")
        self.entry_contrasena = ttk.Entry(frame, width=25, show="*", bootstyle="info")
        self.entry_contrasena.grid(row=9, column=1, pady=5)

        ttk.Label(frame, text="Confirmar contraseña:", bootstyle="secondary").grid(row=10, column=0, pady=5, sticky="e")
        self.entry_confirmar = ttk.Entry(frame, width=25, show="*", bootstyle="info")
        self.entry_confirmar.grid(row=10, column=1, pady=5)

        ttk.Button(frame, text="Registrar", command=self.registrar, bootstyle="success-outline").grid(row=11, column=0, columnspan=2, pady=15)

    def cargar_municipios(self):
        db = SessionLocal()
        try:
            municipios = db.query(Municipio).all()
            valores = [f"{m.id_municipio} - {m.nombre}" for m in municipios]
            self.combo_municipio['values'] = valores
            if valores:
                self.combo_municipio.set(valores[0])  # Seleccionar el primero por defecto
        except Exception as e:
            print(f"Error al cargar municipios: {e}")
        finally:
            db.close()

    def registrar(self):
        nombre = self.entry_nombre.get().strip()
        ap_paterno = self.entry_ap_paterno.get().strip()
        ap_materno = self.entry_ap_materno.get().strip()
        telefono = self.entry_telefono.get().strip()
        edad = self.entry_edad.get().strip()
        direccion = self.entry_direccion.get().strip()
        usuario = self.entry_usuario.get().strip()
        correo = self.entry_correo.get().strip()
        contrasena = self.entry_contrasena.get().strip()
        confirmar = self.entry_confirmar.get().strip()

        if not all([nombre, ap_paterno, ap_materno, telefono, edad, direccion, usuario, correo, contrasena, confirmar]):
            messagebox.showwarning("Campos vacíos", "Todos los campos son obligatorios.", parent=self.top)
            return

        if contrasena != confirmar:
            messagebox.showerror("Error", "Las contraseñas no coinciden.", parent=self.top)
            return

        # Validar edad
        try:
            edad_int = int(edad)
            if edad_int < 1 or edad_int > 120:
                messagebox.showerror("Error", "La edad debe estar entre 1 y 120 años.", parent=self.top)
                return
        except ValueError:
            messagebox.showerror("Error", "La edad debe ser un número.", parent=self.top)
            return

        # Obtener ID del municipio seleccionado
        municipio_seleccionado = self.combo_municipio.get()
        if not municipio_seleccionado:
            messagebox.showerror("Error", "Debe seleccionar un municipio.", parent=self.top)
            return
        
        id_municipio = int(municipio_seleccionado.split(" - ")[0])

        db = SessionLocal()
        try:
            # Verifica que el usuario o correo no existan ya
            existe = db.query(Usuario).filter((Usuario.nombre == usuario) | (Usuario.correo == correo)).first()
            if existe:
                messagebox.showerror("Error", "El usuario o correo ya existen.", parent=self.top)
                return

            nuevo_cliente = Clientes(
                nombre=nombre,
                ap=ap_paterno,
                am=ap_materno,
                direccion=direccion,
                telefono=telefono,
                edad=edad_int,
                id_municipio=id_municipio
            )
            db.add(nuevo_cliente)
            db.flush()
            
            nuevo_usuario = Usuario(
                nombre=usuario,
                contraseña=contrasena,
                correo=correo,
                id_cliente=nuevo_cliente.id_cliente,
                id_rol=3  # Cliente por defecto
            )
            db.add(nuevo_usuario)
            db.commit()
            
            messagebox.showinfo("Éxito", "Usuario registrado correctamente.", parent=self.top)
            self.top.destroy()
            
        except Exception as e:
            db.rollback()
            messagebox.showerror("Error", f"Error al registrar usuario: {str(e)}", parent=self.top)
        finally:
            db.close()

if __name__ == "__main__":
    root = ttk.Window(themename="superhero")
    app = LoginApp(root)
    root.mainloop()