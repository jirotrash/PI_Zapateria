import tkinter as tk
import ttkbootstrap as ttk
from tkinter import messagebox
from ttkbootstrap.constants import *
import time
from PIL import Image, ImageTk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from sqlalchemy import func

# Asumiendo que 'hola.py' contiene tus modelos de SQLAlchemy
from hola import (
    SessionLocal, Producto, MateriaPrima, Merma, Almacen, Voluntario,
    Donatario, Donador, Donacion, Entrega, DetalleProductoMateriaPrima,
    DetalleDonacionProducto, DetalleAlmacenProducto
)

# --- Configuración de Usuarios y Colores ---
usuarios_validos = {
    "yavet@gmail.com": "1234",
    "egresado@yolxi.com": "donar",
    "nuevo@yolxi.com": "ingresar"
}

# Colores base para la interfaz (armonizados con el tema "superhero")
COLOR_FONDO = "#0d1b2a"
COLOR_TEXTO = "#e0e6f0"
COLOR_SECUNDARIO = "#415a77"
COLOR_DESTAQUE = "#6b9ac4"
COLOR_ERROR = "#dc3545"
COLOR_EXITO = "#28a745"

# --- Configuración de Matplotlib ---
COLOR_FONDO_PESTANA = "#0d1b2a"
COLOR_FONDO_GRAFICA = "#2b3e50"
COLOR_EJE_TEXTO = "#e0e6f0"
COLOR_CUADRICULA = "#415a77"
COLOR_TITULO = "#6b9ac4"
COLOR_ETIQUETAS = "#a0a9b8"
COLOR_BARRAS = "#6b9ac4"
COLOR_LINEAS = "#00bcd4"

# Ajuste drástico del tamaño de fuente para hacer las gráficas lo más pequeñas posible
TAMAÑO_FUENTE = 3

def configurar_estilo_matplotlib():
    plt.style.use('dark_background')
    plt.rcParams.update({
        "axes.facecolor": COLOR_FONDO_GRAFICA,
        "figure.facecolor": COLOR_FONDO_GRAFICA,
        "axes.edgecolor": COLOR_EJE_TEXTO,
        "axes.labelcolor": COLOR_ETIQUETAS,
        "xtick.color": COLOR_EJE_TEXTO,
        "ytick.color": COLOR_EJE_TEXTO,
        "text.color": COLOR_EJE_TEXTO,
        "axes.titlecolor": COLOR_TITULO,
        "grid.color": COLOR_CUADRICULA,
        "grid.linestyle": '--',
        "grid.linewidth": 0.2,
        "font.size": TAMAÑO_FUENTE,
        "figure.constrained_layout.use": True
    })

# --- Clase para la Ventana de Gráficas ---
class GraficasApp(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("YOLXI - Gráficas y Estadísticas")
        self.state('zoomed')
        self.configure(bg=COLOR_FONDO)
        self.parent = parent
        self.transient(parent)
        self.grab_set()
        
        configurar_estilo_matplotlib()
        self.db = SessionLocal()

        titulo = ttk.Label(
            self,
            text="📈 Gráficas y Reportes Estadísticos 📊",
            font=("Segoe UI", 36, "bold"),
            foreground=COLOR_DESTAQUE,
            anchor="center"
        )
        titulo.pack(pady=(40, 20), fill='x')

        self.notebook = ttk.Notebook(self, bootstyle="primary")
        self.notebook.pack(fill="both", expand=True, padx=40, pady=20)
        
        self.canvas = {}
        self.frames = {}
        self.graficas_info = [
            ("Productos", self.mostrar_grafica_producto, COLOR_BARRAS),
            ("Materia Prima", self.mostrar_grafica_materia_prima, '#2ecc71'),
            ("Merma", self.mostrar_grafica_merma, '#e74c3c'),
            ("Almacén", self.mostrar_grafica_almacen, '#f39c12'),
            ("Voluntarios", self.mostrar_grafica_voluntarios, '#9b59b6'),
            ("Donatarios", self.mostrar_grafica_donatarios, '#e91e63'),
            ("Donadores", self.mostrar_grafica_donadores, '#795548'),
            ("Donaciones", self.mostrar_grafica_donaciones, COLOR_LINEAS),
            ("Entregas", self.mostrar_grafica_entregas, '#8bc34a'),
            ("Detalle P-MP", self.mostrar_grafica_detalle_pm, '#95a5a6'),
            ("Detalle D-P", self.mostrar_grafica_detalle_dp, '#3498db'),
            ("Detalle A-P", self.mostrar_grafica_detalle_ap, '#9b59b6'),
        ]

        for nombre, funcion, _ in self.graficas_info:
            frame = ttk.Frame(self.notebook, bootstyle="dark")
            self.notebook.add(frame, text=nombre)
            self.frames[nombre] = frame
            self.canvas[nombre] = None
            funcion(frame, nombre)
        
        self.protocol("WM_DELETE_WINDOW", self.on_close)

    def on_close(self):
        self.db.close()
        self.grab_release()
        self.destroy()

    def _crear_grafico(self, frame, nombre, fig):
        if self.canvas.get(nombre):
            self.canvas[nombre].get_tk_widget().destroy()
        
        self.canvas[nombre] = FigureCanvasTkAgg(fig, master=frame)
        self.canvas[nombre].draw()
        # Eliminar el padding para hacer la gráfica lo más pequeña posible
        self.canvas[nombre].get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=0, pady=0)

    def _crear_grafico_general(self, frame, nombre, titulo, y_label, data_x, data_y, tipo_grafico='bar', color=COLOR_BARRAS):
        fig = Figure(dpi=100)
        ax = fig.add_subplot(111)

        if not data_x or not data_y:
            ax.text(0.5, 0.5, f"No hay datos de {titulo.lower()}", ha='center', va='center', fontsize=TAMAÑO_FUENTE + 2, color=COLOR_EJE_TEXTO)
            ax.set_xticks([])
            ax.set_yticks([])
        else:
            if tipo_grafico == 'bar':
                ax.bar(data_x, data_y, color=color)
                for i, v in enumerate(data_y):
                    ax.text(i, v + (max(data_y) * 0.02), str(v), ha='center', color=COLOR_EJE_TEXTO, fontsize=TAMAÑO_FUENTE)
            elif tipo_grafico == 'line':
                ax.plot(data_x, data_y, marker='o', linestyle='-', color=color)
                for i, v in enumerate(data_y):
                    ax.text(i, v + (max(data_y) * 0.02), str(v), ha='center', color=COLOR_EJE_TEXTO, fontsize=TAMAÑO_FUENTE)
            
            ax.set_title(titulo, fontsize=TAMAÑO_FUENTE + 2, fontweight='bold', color=COLOR_TITULO)
            ax.set_ylabel(y_label, fontsize=TAMAÑO_FUENTE, color=COLOR_ETIQUETAS)
            ax.set_xlabel("", fontsize=TAMAÑO_FUENTE, color=COLOR_ETIQUETAS)
            
            if len(data_x) > 5:
                ax.tick_params(axis='x', rotation=45, labelsize=TAMAÑO_FUENTE - 2)
            else:
                ax.tick_params(axis='x', rotation=0, labelsize=TAMAÑO_FUENTE)
        
        self._crear_grafico(frame, nombre, fig)

    def mostrar_grafica_producto(self, frame, nombre):
        total = self.db.query(Producto).count()
        self._crear_grafico_general(frame, nombre, "Productos registrados", "Cantidad", ["Productos"], [total], color=self.graficas_info[0][2])

    def mostrar_grafica_materia_prima(self, frame, nombre):
        total = self.db.query(MateriaPrima).count()
        self._crear_grafico_general(frame, nombre, "Materia Prima registrada", "Cantidad", ["Materia Prima"], [total], color=self.graficas_info[1][2])

    def mostrar_grafica_merma(self, frame, nombre):
        resultados = (
            self.db.query(MateriaPrima.nombre, func.sum(Merma.cantidad).label("cantidad_merma"))
            .join(Merma, Merma.id_materia_prima == MateriaPrima.id_materia_prima)
            .group_by(MateriaPrima.nombre)
            .all()
        )
        nombres = [fila[0] for fila in resultados]
        cantidades = [float(fila[1]) for fila in resultados]
        self._crear_grafico_general(frame, nombre, "Merma por materia prima", "Cantidad de merma", nombres, cantidades, color=self.graficas_info[2][2])

    def mostrar_grafica_almacen(self, frame, nombre):
        resultados = (
            self.db.query(Almacen.nombre, func.sum(DetalleAlmacenProducto.cantidad).label("cantidad_almacen"))
            .join(DetalleAlmacenProducto, DetalleAlmacenProducto.id_almacen == Almacen.id_almacen)
            .group_by(Almacen.nombre)
            .all()
        )
        nombres = [fila[0] for fila in resultados]
        cantidades = [float(fila[1]) for fila in resultados]
        self._crear_grafico_general(frame, nombre, "Productos en Almacén", "Cantidad de productos", nombres, cantidades, color=self.graficas_info[3][2])

    def mostrar_grafica_voluntarios(self, frame, nombre):
        total = self.db.query(Voluntario).count()
        self._crear_grafico_general(frame, nombre, "Voluntarios registrados", "Cantidad", ["Voluntarios"], [total], color=self.graficas_info[4][2])

    def mostrar_grafica_donatarios(self, frame, nombre):
        total = self.db.query(Donatario).count()
        self._crear_grafico_general(frame, nombre, "Donatarios registrados", "Cantidad", ["Donatarios"], [total], color=self.graficas_info[5][2])

    def mostrar_grafica_donadores(self, frame, nombre):
        total = self.db.query(Donador).count()
        self._crear_grafico_general(frame, nombre, "Donadores registrados", "Cantidad", ["Donadores"], [total], color=self.graficas_info[6][2])

    def mostrar_grafica_donaciones(self, frame, nombre):
        resultados = (
            self.db.query(Donacion.fecha, func.count(Donacion.id_donacion).label("total_donaciones"))
            .group_by(Donacion.fecha)
            .order_by(Donacion.fecha)
            .all()
        )
        fechas = [str(fila[0]) for fila in resultados]
        donaciones = [int(fila[1]) for fila in resultados]
        self._crear_grafico_general(frame, nombre, "Donaciones por fecha", "Número de donaciones", fechas, donaciones, tipo_grafico='line', color=self.graficas_info[7][2])

    def mostrar_grafica_entregas(self, frame, nombre):
        resultados = (
            self.db.query(Entrega.fecha, func.count(Entrega.id_entrega).label("total_entregas"))
            .group_by(Entrega.fecha)
            .order_by(Entrega.fecha)
            .all()
        )
        fechas = [str(fila[0]) for fila in resultados]
        entregas = [int(fila[1]) for fila in resultados]
        self._crear_grafico_general(frame, nombre, "Entregas por fecha", "Número de entregas", fechas, entregas, tipo_grafico='line', color=self.graficas_info[8][2])

    def mostrar_grafica_detalle_pm(self, frame, nombre):
        resultados = (
            self.db.query(Producto.nombre, func.count(DetalleProductoMateriaPrima.id_materia_prima).label("total_materias_primas"))
            .join(DetalleProductoMateriaPrima, DetalleProductoMateriaPrima.id_producto == Producto.id_producto)
            .group_by(Producto.nombre)
            .all()
        )
        nombres = [fila[0] for fila in resultados]
        cantidades = [int(fila[1]) for fila in resultados]
        self._crear_grafico_general(frame, nombre, "Cantidad de Materia Prima por Producto", "Cantidad de Materia Prima", nombres, cantidades, color=self.graficas_info[9][2])

    def mostrar_grafica_detalle_dp(self, frame, nombre):
        resultados = (
            self.db.query(Donacion.id_donacion, func.count(DetalleDonacionProducto.id_producto).label("total_productos"))
            .join(DetalleDonacionProducto, DetalleDonacionProducto.id_donacion == Donacion.id_donacion)
            .group_by(Donacion.id_donacion)
            .all()
        )
        nombres = [f"Donación {fila[0]}" for fila in resultados]
        cantidades = [int(fila[1]) for fila in resultados]
        self._crear_grafico_general(frame, nombre, "Cantidad de Productos por Donación", "Cantidad de Productos", nombres, cantidades, color=self.graficas_info[10][2])

    def mostrar_grafica_detalle_ap(self, frame, nombre):
        resultados = (
            self.db.query(Almacen.nombre, func.count(DetalleAlmacenProducto.id_producto).label("total_productos"))
            .join(DetalleAlmacenProducto, DetalleAlmacenProducto.id_almacen == Almacen.id_almacen)
            .group_by(Almacen.nombre)
            .all()
        )
        nombres = [fila[0] for fila in resultados]
        cantidades = [int(fila[1]) for fila in resultados]
        self._crear_grafico_general(frame, nombre, "Cantidad de Productos por Almacén", "Cantidad de Productos", nombres, cantidades, color=self.graficas_info[11][2])

# --- Clase Principal de la Aplicación YOLXI ---
class YOLXIApp(ttk.Window):
    def __init__(self):
        super().__init__(themename="superhero")
        self.title("YOLXI - Inicio de Sesión")
        self.geometry("750x600")
        self.resizable(False, False)
        self.configure(bg=COLOR_FONDO)

        self.update_idletasks()
        x = self.winfo_screenwidth() // 2 - self.winfo_width() // 2
        y = self.winfo_screenheight() // 2 - self.winfo_height() // 2
        self.geometry(f"+{x}+{y}")

        self._crear_login()

    def _crear_login(self):
        self.login_frame = ttk.Frame(self, padding=60, bootstyle="dark")
        self.login_frame.place(relx=0.5, rely=0.5, anchor="center")

        self.titulo_login = ttk.Label(
            self.login_frame,
            text="",
            font=("Segoe UI", 38, "bold"),
            foreground=COLOR_DESTAQUE,
            anchor="center"
        )
        self.titulo_login.pack(pady=(0, 65), fill='x')
        self._animar_titulo("🔐 ¡Bienvenido a YOLXI! 🚀")

        correo_frame = ttk.Frame(self.login_frame)
        correo_frame.pack(fill='x', pady=25)

        correo_icon = ttk.Label(correo_frame, text="📧", font=("Segoe UI Emoji", 24), foreground=COLOR_TEXTO)
        correo_icon.pack(side="left", padx=(0, 25))

        self.correo_entry = ttk.Entry(
            correo_frame,
            font=("Segoe UI", 20),
            bootstyle="info",
            foreground="gray70"
        )
        self.correo_entry.pack(side="left", fill='x', expand=True, ipady=10)
        self.correo_entry.insert(0, "Correo electrónico")
        self.correo_entry.bind("<FocusIn>", lambda e: self._on_entry_click(e, self.correo_entry, "Correo electrónico"))
        self.correo_entry.bind("<FocusOut>", lambda e: self._on_focusout(e, self.correo_entry, "Correo electrónico"))

        contraseña_frame = ttk.Frame(self.login_frame)
        contraseña_frame.pack(fill='x', pady=25)

        contraseña_icon = ttk.Label(contraseña_frame, text="🔒", font=("Segoe UI Emoji", 24), foreground=COLOR_TEXTO)
        contraseña_icon.pack(side="left", padx=(0, 25))

        self.contraseña_entry = ttk.Entry(
            contraseña_frame,
            font=("Segoe UI", 20),
            bootstyle="info",
            show="",
            foreground="gray70"
        )
        self.contraseña_entry.pack(side="left", fill='x', expand=True, ipady=10)
        self.contraseña_entry.insert(0, "Contraseña")
        self.contraseña_entry.bind("<FocusIn>", lambda e: self._on_entry_click(e, self.contraseña_entry, "Contraseña"))
        self.contraseña_entry.bind("<FocusOut>", lambda e: self._on_focusout(e, self.contraseña_entry, "Contraseña"))

        self.boton_login = ttk.Button(
            self.login_frame,
            text="Acceder al Sistema",
            bootstyle="success-outline",
            width=35,
            command=self.validar_login,
            cursor="hand2",
            padding=20
        )
        self.boton_login.pack(pady=65)
        self.boton_login.bind("<Enter>", lambda e: e.widget.config(bootstyle="success"))
        self.boton_login.bind("<Leave>", lambda e: e.widget.config(bootstyle="success-outline"))
        self.boton_login.bind("<ButtonPress-1>", self._on_button_press)
        self.boton_login.bind("<ButtonRelease-1>", self._on_button_release)

    def _animar_titulo(self, texto):
        self.titulo_login.config(text="")
        for i in range(len(texto) + 1):
            self.titulo_login.config(text=texto[:i])
            self.update_idletasks()
            time.sleep(0.03)

    def _on_entry_click(self, event, entry, placeholder):
        if entry.get() == placeholder:
            entry.delete(0, "end")
            entry.configure(foreground=COLOR_TEXTO)
            if entry == self.contraseña_entry:
                entry.configure(show="*")

    def _on_focusout(self, event, entry, placeholder):
        if entry.get() == "":
            entry.insert(0, placeholder)
            entry.configure(foreground="gray70")
            if entry == self.contraseña_entry:
                entry.configure(show="")

    def _on_button_press(self, event):
        current_padding = event.widget.cget('padding')
        try:
            if isinstance(current_padding, (int, float)):
                event.widget.config(padding=int(current_padding) - 2)
            elif isinstance(current_padding, str):
                parts = [int(p) for p in current_padding.split()]
                if len(parts) == 1:
                    event.widget.config(padding=parts[0] - 2)
                elif len(parts) == 2:
                    event.widget.config(padding=(parts[0] - 2, parts[1] - 2))
                elif len(parts) == 4:
                    event.widget.config(padding=(parts[0] - 2, parts[1] - 2, parts[2] - 2, parts[3] - 2))
            elif isinstance(current_padding, tuple):
                event.widget.config(padding=(int(current_padding[0]) - 2, int(current_padding[1]) - 2))
        except Exception:
            pass

    def _on_button_release(self, event):
        current_padding = event.widget.cget('padding')
        try:
            if isinstance(current_padding, (int, float)):
                event.widget.config(padding=int(current_padding) + 2)
            elif isinstance(current_padding, str):
                parts = [int(p) for p in current_padding.split()]
                if len(parts) == 1:
                    event.widget.config(padding=parts[0] + 2)
                elif len(parts) == 2:
                    event.widget.config(padding=(parts[0] + 2, parts[1] + 2))
                elif len(parts) == 4:
                    event.widget.config(padding=(parts[0] + 2, parts[1] + 2, parts[2] + 2, parts[3] + 2))
            elif isinstance(current_padding, tuple):
                event.widget.config(padding=(int(current_padding[0]) + 2, int(current_padding[1]) + 2))
        except Exception:
            pass

    def validar_login(self):
        correo = self.correo_entry.get()
        contraseña = self.contraseña_entry.get()

        if correo == "Correo electrónico" or contraseña == "Contraseña":
            messagebox.showwarning("Campos Requeridos", "Por favor, ingresa tu correo y contraseña para continuar.", parent=self)
            return

        if correo in usuarios_validos and usuarios_validos[correo] == contraseña:
            messagebox.showinfo("Login Exitoso", f"¡Bienvenido, {correo.split('@')[0].capitalize()}!", parent=self)
            self._abrir_menu_principal()
        else:
            messagebox.showerror("Error de Credenciales", "El correo o la contraseña son incorrectos. Inténtalo de nuevo.", parent=self)

    def _abrir_ventana_graficas(self):
        try:
            GraficasApp(self)
        except Exception as e:
            messagebox.showerror("Error al Cargar Gráficas", f"Ocurrió un error al cargar las gráficas: {e}", parent=self)
            import traceback
            traceback.print_exc()

    def _abrir_menu_principal(self):
        self.login_frame.destroy()
        self.state('zoomed')
        self.title("YOLXI - Sistema de Gestión de Inventarios y Donaciones")
        self.configure(bg=COLOR_FONDO)

        titulo = ttk.Label(
            self,
            text="✨ Sistema de Gestión YOLXI ✨",
            font=("Segoe UI", 42, "bold"),
            foreground=COLOR_DESTAQUE,
            anchor="center"
        )
        titulo.pack(pady=(45, 35), fill='x')

        self.notebook = ttk.Notebook(self, bootstyle="dark")
        self.notebook.pack(fill='both', expand=True, padx=45, pady=35)

        graficas_frame = ttk.Frame(self.notebook, padding=50, bootstyle="dark")
        self.notebook.add(graficas_frame, text="📊 Gráficas")

        bienvenida_graficas = ttk.Label(
            graficas_frame,
            text="Visualización de Gráficas",
            font=('Segoe UI', 32, 'bold'),
            foreground=COLOR_DESTAQUE,
        )
        bienvenida_graficas.pack(pady=(35, 45))

        boton_graficas = ttk.Button(
            graficas_frame,
            text="Ver Gráficas Detalladas",
            command=self._abrir_ventana_graficas,
            bootstyle="info-outline",
            width=45,
            padding=18,
            cursor="hand2"
        )
        boton_graficas.pack(pady=30)
        boton_graficas.bind("<Enter>", lambda e: e.widget.config(bootstyle="info"))
        boton_graficas.bind("<Leave>", lambda e: e.widget.config(bootstyle="info-outline"))

        decor = ttk.Separator(graficas_frame, orient="horizontal", bootstyle="info")
        decor.pack(fill="x", pady=35)

        descripcion_graficas = ttk.Label(
            graficas_frame,
            text="Aquí puedes ver gráficos estadísticos de donaciones, inventario y merma. Se abrirá en una ventana separada.",
            font=('Segoe UI', 16),
            foreground=COLOR_TEXTO,
            wraplength=900,
            justify="center"
        )
        descripcion_graficas.pack(pady=20)

        pestañas = [
            ("📦 Producto", "guiproducto", "ProductoApp"),
            ("🌽 Materia Prima", "guimateria_p", "MateriaPrimaApp"),
            ("🗑 Merma", "guimerma", "MermaApp"),
            ("🏬 Almacén", "guialmacen", "AlmacenApp"),
            ("🙋 Voluntario", "guivoluntario", "VoluntarioApp"),
            ("🎁 Donatario", "guidonatario", "DonatarioApp"),
            ("🤝 Donador", "guidonador", "DonadorApp"),
            ("💝 Donación", "guidonacion", "DonacionApp"),
            ("🚚 Entrega", "guientrega", "EntregaApp"),
            ("🔍 Detalle P-MP", "guiDetallesPM", "DetalleMateriaPrimaApp"),
            ("🔎 Detalle D-P", "guiDetalleDonacionProducto", "DetalleDonacionProductoApp"),
            ("📋 Detalle A-P", "guidetalleAP", "DetalleAlmacenProductoApp")
        ]

        for nombre_tab, modulo, clase in pestañas:
            frame = ttk.Frame(self.notebook, padding=50, bootstyle="dark")
            self.notebook.add(frame, text=nombre_tab)

            bienvenida = ttk.Label(
                frame,
                text=f"Administración de {nombre_tab.split(' ')[-1]}",
                font=('Segoe UI', 32, 'bold'),
                foreground=COLOR_DESTAQUE,
            )
            bienvenida.pack(pady=(35, 45))

            boton_abrir = ttk.Button(
                frame,
                text=f"Abrir Módulo de {nombre_tab.split(' ')[-1]}",
                command=lambda m=modulo, c=clase: self._abrir_ventana_externa(m, c),
                bootstyle="info-outline",
                width=45,
                padding=18,
                cursor="hand2"
            )
            boton_abrir.pack(pady=30)
            boton_abrir.bind("<Enter>", lambda e: e.widget.config(bootstyle="info"))
            boton_abrir.bind("<Leave>", lambda e: e.widget.config(bootstyle="info-outline"))
            boton_abrir.bind("<ButtonPress-1>", self._on_button_press)
            boton_abrir.bind("<ButtonRelease-1>", self._on_button_release)

            decor = ttk.Separator(frame, orient="horizontal", bootstyle="info")
            decor.pack(fill="x", pady=35)

            descripcion = ttk.Label(
                frame,
                text=f"Este módulo te permite gestionar de forma integral todos los datos relacionados con {nombre_tab.split(' ')[-1].lower()}.\nAquí podrás crear, editar, eliminar y visualizar la información relevante.",
                font=('Segoe UI', 16),
                foreground=COLOR_TEXTO,
                wraplength=900,
                justify="center"
            )
            descripcion.pack(pady=20)

    def _abrir_ventana_externa(self, modulo, clase):
        try:
            mod = __import__(modulo, fromlist=[clase])
            clase_app = getattr(mod, clase)

            ventana_modulo = tk.Toplevel(self)
            ventana_modulo.title(f"YOLXI - Gestión de {clase.replace('App', '')}")
            ventana_modulo.state('zoomed')
            ventana_modulo.configure(bg=COLOR_SECUNDARIO)
            ventana_modulo.transient(self)
            ventana_modulo.grab_set()

            clase_app(ventana_modulo)

            ventana_modulo.protocol("WM_DELETE_WINDOW", lambda: self._cerrar_ventana_modulo(ventana_modulo))

        except ImportError:
            messagebox.showerror("Módulo no Encontrado", f"No se pudo cargar el módulo '{modulo}'.", parent=self)
        except AttributeError:
            messagebox.showerror("Clase no Encontrada", f"La clase '{clase}' no se encontró en el módulo '{modulo}'.", parent=self)
        except Exception as e:
            messagebox.showerror("Error al Abrir Ventana", f"Ocurrió un error inesperado: {e}", parent=self)
            import traceback
            traceback.print_exc()

    def _cerrar_ventana_modulo(self, ventana_modulo):
        ventana_modulo.grab_release()
        ventana_modulo.destroy()

if __name__ == "__main__":
    app = YOLXIApp()
    app.mainloop()