import ttkbootstrap as ttk
from ttkbootstrap.constants import *
import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from database import SessionLocal, Ventas, Detalle_Producto, Productos, Clientes, Empleados
from sqlalchemy import func

class GraficasTab:
    def __del__(self):
        try:
            self.db.close()
        except Exception:
            pass

    def __init__(self, parent):
        self.parent = parent
        self.db = SessionLocal()
        self.frame = ttk.Frame(parent, padding=15)
        self.frame.pack(fill="both", expand=True)

        # Crear el notebook (tabs internas)
        self.notebook = ttk.Notebook(self.frame, bootstyle="primary")
        self.notebook.pack(fill="both", expand=True)

        # Diccionario para los canvas de cada gráfica
        self.canvas = {}

        # Crear una pestaña para cada gráfica
        self.frames = {}

        # Lista de gráficas: (nombre, función)
        graficas = [
            ("Ventas por fecha", self.mostrar_grafica_ventas_fecha),
            ("Productos más vendidos", self.mostrar_grafica_productos),
            ("Productos no vendidos", self.mostrar_grafica_productos_no_vendidos),
            ("Ventas por hora", self.mostrar_grafica_ventas_hora),
            ("Ventas acumuladas", self.mostrar_grafica_ventas_acumuladas),
            ("Clientes registrados", self.mostrar_grafica_clientes),
            ("Empleados registrados", self.mostrar_grafica_empleados),
        ]

        for nombre, funcion in graficas:
            frame = ttk.Frame(self.notebook)
            self.notebook.add(frame, text=nombre)
            self.frames[nombre] = frame
            self.canvas[nombre] = None
            funcion(frame, nombre)  # Dibuja la gráfica al iniciar

        # Actualiza todas las gráficas cada 50 segundos
        self.actualizar_todas_graficas()

    def actualizar_todas_graficas(self):
        self.mostrar_grafica_ventas_fecha(self.frames["Ventas por fecha"], "Ventas por fecha")
        self.mostrar_grafica_productos(self.frames["Productos más vendidos"], "Productos más vendidos")
        self.mostrar_grafica_productos_no_vendidos(self.frames["Productos no vendidos"], "Productos no vendidos")
        self.mostrar_grafica_ventas_hora(self.frames["Ventas por hora"], "Ventas por hora")
        self.mostrar_grafica_ventas_acumuladas(self.frames["Ventas acumuladas"], "Ventas acumuladas")
        self.mostrar_grafica_clientes(self.frames["Clientes registrados"], "Clientes registrados")
        self.mostrar_grafica_empleados(self.frames["Empleados registrados"], "Empleados registrados")
        self.frame.after(50000, self.actualizar_todas_graficas)

    def mostrar_grafica_ventas_fecha(self, frame, nombre):
        self.db.close()
        self.db = SessionLocal()
        resultados = (
            self.db.query(Ventas.fecha, func.sum(Ventas.total).label("total_ventas"))
            .group_by(Ventas.fecha)
            .all()
        )
        nombres = [str(fila[0]) for fila in resultados]
        ventas = [float(fila[1]) for fila in resultados]

        fig = Figure(figsize=(6,4), dpi=100)
        ax = fig.add_subplot(111)
        ax.plot(nombres, ventas, marker='o', linestyle='-', color='tab:blue')
        ax.set_title("Ventas por fecha")
        ax.set_xlabel("Fecha")
        ax.set_ylabel("Total de ventas")

        if self.canvas[nombre]:
            self.canvas[nombre].get_tk_widget().destroy()
        self.canvas[nombre] = FigureCanvasTkAgg(fig, master=frame)
        self.canvas[nombre].get_tk_widget().pack(fill=tk.BOTH, expand=True)
        self.canvas[nombre].draw()
        self.frames[nombre].update_idletasks()

    def mostrar_grafica_productos(self, frame, nombre):
        self.db.close()
        self.db = SessionLocal()
        resultados = (
            self.db.query(Productos.nombre, func.sum(Ventas.cantidad).label("cantidad_vendida"))
            .join(Detalle_Producto, Detalle_Producto.id_producto == Productos.id_producto)
            .join(Ventas, Ventas.id_detventa == Detalle_Producto.id_detalle)
            .group_by(Productos.nombre)
            .order_by(func.sum(Ventas.cantidad).desc())
            .all()
        )
        nombres = [fila[0] for fila in resultados]
        cantidades = [int(fila[1]) for fila in resultados]

        fig = Figure(figsize=(6,4), dpi=100)
        ax = fig.add_subplot(111)
        ax.plot(nombres, cantidades, marker='o', linestyle='-', color='tab:green')
        ax.set_title("Productos más vendidos")
        ax.set_xlabel("Producto")
        ax.set_ylabel("Cantidad vendida")

        if self.canvas[nombre]:
            self.canvas[nombre].get_tk_widget().destroy()
        self.canvas[nombre] = FigureCanvasTkAgg(fig, master=frame)
        self.canvas[nombre].get_tk_widget().pack(fill=tk.BOTH, expand=True)
        self.canvas[nombre].draw()
        self.frames[nombre].update_idletasks()

    def mostrar_grafica_productos_no_vendidos(self, frame, nombre):
        self.db.close()
        self.db = SessionLocal()
        subquery = self.db.query(Detalle_Producto.id_producto).join(Ventas, Ventas.id_detventa == Detalle_Producto.id_detalle)
        resultados = (
            self.db.query(Productos.nombre)
            .filter(~Productos.id_producto.in_(subquery))
            .all()
        )
        nombres = [fila[0] for fila in resultados]
        cantidades = [0 for _ in nombres]

        fig = Figure(figsize=(6,4), dpi=100)
        ax = fig.add_subplot(111)
        ax.plot(nombres, cantidades, marker='o', linestyle='-', color='tab:red')
        ax.set_title("Productos no vendidos")
        ax.set_xlabel("Producto")
        ax.set_ylabel("Cantidad vendida")

        if self.canvas[nombre]:
            self.canvas[nombre].get_tk_widget().destroy()
        self.canvas[nombre] = FigureCanvasTkAgg(fig, master=frame)
        self.canvas[nombre].get_tk_widget().pack(fill=tk.BOTH, expand=True)
        self.canvas[nombre].draw()
        self.frames[nombre].update_idletasks()

    def mostrar_grafica_ventas_hora(self, frame, nombre):
        self.db.close()
        self.db = SessionLocal()
        resultados = (
            self.db.query(Ventas.hora, func.sum(Ventas.total).label("total_ventas"))
            .group_by(Ventas.hora)
            .all()
        )
        horas = [str(fila[0]) for fila in resultados]
        ventas = [float(fila[1]) for fila in resultados]

        fig = Figure(figsize=(6,4), dpi=100)
        ax = fig.add_subplot(111)
        ax.plot(horas, ventas, marker='o', linestyle='-', color='tab:orange')
        ax.set_title("Ventas por hora")
        ax.set_xlabel("Hora")
        ax.set_ylabel("Total de ventas")

        if self.canvas[nombre]:
            self.canvas[nombre].get_tk_widget().destroy()
        self.canvas[nombre] = FigureCanvasTkAgg(fig, master=frame)
        self.canvas[nombre].get_tk_widget().pack(fill=tk.BOTH, expand=True)
        self.canvas[nombre].draw()
        self.frames[nombre].update_idletasks()

    def mostrar_grafica_ventas_acumuladas(self, frame, nombre):
        self.db.close()
        self.db = SessionLocal()
        resultados = (
            self.db.query(Ventas.fecha, func.sum(Ventas.total).label("total_ventas"))
            .group_by(Ventas.fecha)
            .order_by(Ventas.fecha)
            .all()
        )
        fechas = [str(fila[0]) for fila in resultados]
        ventas_diarias = [float(fila[1]) for fila in resultados]
        ventas_acumuladas = []
        acumulado = 0
        for venta in ventas_diarias:
            acumulado += venta
            ventas_acumuladas.append(acumulado)

        fig = Figure(figsize=(6,4), dpi=100)
        ax = fig.add_subplot(111)
        ax.plot(fechas, ventas_acumuladas, marker='o', linestyle='-', color='tab:purple')
        ax.set_title("Ventas acumuladas")
        ax.set_xlabel("Fecha")
        ax.set_ylabel("Total acumulado")

        if self.canvas[nombre]:
            self.canvas[nombre].get_tk_widget().destroy()
        self.canvas[nombre] = FigureCanvasTkAgg(fig, master=frame)
        self.canvas[nombre].get_tk_widget().pack(fill=tk.BOTH, expand=True)
        self.canvas[nombre].draw()
        self.frames[nombre].update_idletasks()

    def mostrar_grafica_clientes(self, frame, nombre):
        self.db.close()
        self.db = SessionLocal()
        # Obtener todas las edades de los clientes
        edades = [c[0] for c in self.db.query(Clientes.edad).filter(Clientes.edad != None).all()]
        if edades:
            from collections import Counter
            conteo = Counter(edades)
            edades_ordenadas = sorted(conteo.keys())
            cantidades = [conteo[edad] for edad in edades_ordenadas]
            fig = Figure(figsize=(6,4), dpi=100)
            ax = fig.add_subplot(111)
            # Invertimos los ejes: cantidad en X, edad en Y
            ax.plot(cantidades, edades_ordenadas, marker='o', linestyle='-', color='tab:cyan')
            ax.set_title("Cantidad de clientes por edad")
            ax.set_xlabel("Cantidad de clientes")
            ax.set_ylabel("Edad")
        else:
            fig = Figure(figsize=(6,4), dpi=100)
            ax = fig.add_subplot(111)
            ax.text(0.5, 0.5, "No hay datos de edad", ha='center', va='center', fontsize=14)
            ax.set_xticks([])
            ax.set_yticks([])
        if self.canvas[nombre]:
            self.canvas[nombre].get_tk_widget().destroy()
        self.canvas[nombre] = FigureCanvasTkAgg(fig, master=frame)
        self.canvas[nombre].get_tk_widget().pack(fill=tk.BOTH, expand=True)
        self.canvas[nombre].draw()
        self.frames[nombre].update_idletasks()

    def mostrar_grafica_empleados(self, frame, nombre):
        self.db.close()
        self.db = SessionLocal()
        total = self.db.query(Empleados).count()
        fig = Figure(figsize=(4,4), dpi=100)
        ax = fig.add_subplot(111)
        ax.bar(["Empleados"], [total], color='tab:olive')
        ax.set_title("Empleados registrados")
        ax.set_ylabel("Cantidad")
        for i, v in enumerate([total]):
            ax.text(i, v + 0.1, str(v), ha='center')
        if self.canvas[nombre]:
            self.canvas[nombre].get_tk_widget().destroy()
        self.canvas[nombre] = FigureCanvasTkAgg(fig, master=frame)
        self.canvas[nombre].get_tk_widget().pack(fill=tk.BOTH, expand=True)
        self.canvas[nombre].draw()
        self.frames[nombre].update_idletasks()