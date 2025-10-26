import tkinter as tk
import ttkbootstrap as ttk
#from tkinter import tk
from ttkbootstrap.constants import *






#importando las clases de los diferentes 
#modulos para que se muestren las tabulaciones 
#en un mismo programa
from gui_estado import EstadoTab
from gui_municipio import MunicipioTab
from gui_rol import RolTab
from gui_clientes import ClientesTab
from gui_usuario import UsuarioTab
from gui_empleados import EmpleadosTab
from gui_provedores import ProvedoresTab
from gui_productos import ProductosTab
from gui_sucursal import SucursalTab
from gui_materiaprima import MateriaPrimaTab
from gui_inventario import InventarioApp
from carrito import CarritoApp
from gui_detalleproducto import DetalleProductoTab
from gui_detalleproductoinventario import DetalleProductoInvTab
from gui_ventas import VentasTab
from gui_detalleventa import DetalleVentaTab
from gui_Graficas import GraficasTab

ventana = ttk.Window(themename="vapor")
#ventana = tk.Tk()
ventana.geometry('1300x800')
ventana.title("Gestión de Base de Datos Zapateria-Online Shoes Store")

control_tabulador = ttk.Notebook(ventana)
control_tabulador.pack(fill="both", expand=True)

# Tabulador de Estados
frame_estado = ttk.Frame(control_tabulador)
control_tabulador.add(frame_estado, text="Estados")
estado_tab = EstadoTab(frame_estado)

# Tabulador de Municipios
frame_municipio = ttk.Frame(control_tabulador)
control_tabulador.add(frame_municipio, text="Municipios")
municipio_tab = MunicipioTab(frame_municipio)

# Refrescar estados al cambiar de pestaña

def on_tab_changed(event):
    selected_tab = event.widget.select()
    tab_text = event.widget.tab(selected_tab, "text")
    if tab_text == "Municipios":
        municipio_tab.cargar_estados()
    elif tab_text == "Clientes":
        clientes_tab.cargar_municipios()
    elif tab_text == "Empleados":
        empleados_tab.cargar_municipios()
    elif tab_text == "Proveedores":
        provedores_tab.cargar_municipios()
    elif tab_text == "Sucursal":
        sucursal_tab.cargar_municipios()
        sucursal_tab.cargar_empleados()
    elif tab_text == "Materia Prima":
        materia_prima_tab.cargar_productos()
    elif tab_text == "Inventario":
        inventario_tab.cargar_productos()
    elif tab_text == "Detalle Producto":
        detalle_producto_tab.cargar_productos()
    elif tab_text == "Detalle Producto Inventario":
        detalle_producto_inventario_tab.cargar_productos()
    elif tab_text == "Carrito de Compras":
        carrito_tab.cargar_datos()

control_tabulador.bind("<<NotebookTabChanged>>", on_tab_changed)

# Tabulador de Roles
frame_rol = ttk.Frame(control_tabulador)
control_tabulador.add(frame_rol, text="Roles")
rol_tab = RolTab(frame_rol)

# Tabulador de Clientes
frame_clientes = ttk.Frame(control_tabulador)
control_tabulador.add(frame_clientes, text="Clientes")
clientes_tab = ClientesTab(frame_clientes)

# Tabulador de Usuarios
frame_usuarios = ttk.Frame(control_tabulador)
control_tabulador.add(frame_usuarios, text="Usuarios")
usuarios_tab = UsuarioTab(frame_usuarios)

# Tabulador de Empleados
frame_empleados = ttk.Frame(control_tabulador)
control_tabulador.add(frame_empleados, text="Empleados")
empleados_tab = EmpleadosTab(frame_empleados)
#tabulador de provedores
frame_proveedores = ttk.Frame(control_tabulador)
control_tabulador.add(frame_proveedores, text="Proveedores")
provedores_tab = ProvedoresTab(frame_proveedores)

#tabulador de productos
frame_productos = ttk.Frame(control_tabulador)
control_tabulador.add(frame_productos, text="Productos")
productos_tab = ProductosTab(frame_productos)

#Tabulador de Sucursal
frame_sucursal = ttk.Frame(control_tabulador)
control_tabulador.add(frame_sucursal, text="Sucursal")
sucursal_tab = SucursalTab(frame_sucursal)

#tabualador de materia prima
frame_materia_prima = ttk.Frame(control_tabulador)
control_tabulador.add(frame_materia_prima, text="Materia Prima")
materia_prima_tab = MateriaPrimaTab(frame_materia_prima)

# Tabulador de Inventario SOLO con el nuevo diseño (Treeview, no Listbox)
frame_inventario = ttk.Frame(control_tabulador)
control_tabulador.add(frame_inventario, text="Inventario")
inventario_tab = InventarioApp(frame_inventario)

#Tabulador de Detalle Ventas (¡PRIMERO!)
frame_detalle_venta = ttk.Frame(control_tabulador)
control_tabulador.add(frame_detalle_venta, text="Detalle Venta")
detalle_venta_tab = DetalleVentaTab(frame_detalle_venta)

# Tabulador de Carrito de Compras (¡DESPUÉS!)
frame_carrito = ttk.Frame(control_tabulador)
control_tabulador.add(frame_carrito, text="Carrito de Compras")
carrito_tab = CarritoApp(frame_carrito, detalle_venta_tab)

#Tabulador detalle producto
frame_detalle_producto = ttk.Frame(control_tabulador)
control_tabulador.add(frame_detalle_producto, text="Detalle Producto")
detalle_producto_tab = DetalleProductoTab(frame_detalle_producto)

#Tabulador de Detalle Producto Inventario
frame_detalle_producto_inventario = ttk.Frame(control_tabulador)
control_tabulador.add(frame_detalle_producto_inventario, text="Detalle Producto Inventario")
detalle_producto_inventario_tab = DetalleProductoInvTab(frame_detalle_producto_inventario)

#Tabulador de Ventas
frame_ventas = ttk.Frame(control_tabulador)
control_tabulador.add(frame_ventas, text="Ventas")
ventas_tab = VentasTab(frame_ventas)

# Conectar el carrito con la pestaña de ventas
carrito_tab.ventas_tab = ventas_tab
print(f"Conexión establecida: {hasattr(carrito_tab, 'ventas_tab')}")  # Para debug

frame_graficas = ttk.Frame(control_tabulador)
control_tabulador.add(frame_graficas, text="Gráficas")
graficas_tab = GraficasTab(frame_graficas)

ventana.mainloop()
