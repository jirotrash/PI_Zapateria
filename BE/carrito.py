import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime
from clientes import ManagerClientes
from empleados import ManagerEmpleados
from productos import ManagerProductos
from ventas import ManagerVentas
from detallevent import ManagerDetalleVent
from database import SessionLocal

class CarritoApp:
    def __init__(self, root, detalle_venta_tab=None):
        self.root = root
        self.detalle_venta_tab = detalle_venta_tab
        if isinstance(self.root, tk.Tk):
            self.root.title("Carrito de Compras - Ventas")
            self.root.geometry("900x600")
        self.db = SessionLocal()
        self.carrito = []

        # CRUDs
        self.crud_clientes = ManagerClientes(self.db)
        self.crud_empleados = ManagerEmpleados(self.db)
        self.crud_productos = ManagerProductos(self.db)
        self.crud_ventas = ManagerVentas(self.db)
        self.crud_detalle = ManagerDetalleVent(self.db)

        # Frame selección
        frame_sel = ttk.LabelFrame(root, text="Selección")
        frame_sel.pack(fill=tk.X, padx=10, pady=5)
        ttk.Label(frame_sel, text="Empleado:").grid(row=0, column=0, padx=5, pady=5)
        self.combo_empleado = ttk.Combobox(frame_sel, state="readonly", width=30)
        self.combo_empleado.grid(row=0, column=1, padx=5, pady=5)
        ttk.Label(frame_sel, text="Cliente:").grid(row=0, column=2, padx=5, pady=5)
        self.combo_cliente = ttk.Combobox(frame_sel, state="readonly", width=30)
        self.combo_cliente.grid(row=0, column=3, padx=5, pady=5)

        # Frame productos
        frame_prod = ttk.LabelFrame(root, text="Productos Disponibles")
        frame_prod.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        columns = ("id", "nombre", "descripcion", "precio")
        self.tree_productos = ttk.Treeview(frame_prod, columns=columns, show="headings", selectmode="browse")
        for col, txt, w in zip(columns, ["ID", "Nombre", "Descripción", "Precio"], [50, 120, 250, 80]):
            self.tree_productos.heading(col, text=txt)
            self.tree_productos.column(col, width=w)
        scroll_prod = ttk.Scrollbar(frame_prod, orient=tk.VERTICAL, command=self.tree_productos.yview)
        self.tree_productos.configure(yscroll=scroll_prod.set)
        scroll_prod.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree_productos.pack(fill=tk.BOTH, expand=True)
        self.btn_agregar = ttk.Button(frame_prod, text="Agregar al Carrito", command=self.agregar_al_carrito)
        self.btn_agregar.pack(pady=5)

        # Frame carrito
        frame_carrito = ttk.LabelFrame(root, text="Carrito de Compras")
        frame_carrito.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        columns_carrito = ("id", "nombre", "precio", "cantidad", "subtotal")
        self.tree_carrito = ttk.Treeview(frame_carrito, columns=columns_carrito, show="headings", selectmode="browse")
        for col, txt, w in zip(columns_carrito, ["ID", "Nombre", "Precio", "Cantidad", "Subtotal"], [50, 150, 80, 80, 100]):
            self.tree_carrito.heading(col, text=txt)
            self.tree_carrito.column(col, width=w)
        scroll_carrito = ttk.Scrollbar(frame_carrito, orient=tk.VERTICAL, command=self.tree_carrito.yview)
        self.tree_carrito.configure(yscroll=scroll_carrito.set)
        scroll_carrito.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree_carrito.pack(fill=tk.BOTH, expand=True)

        frame_botones = ttk.Frame(frame_carrito)
        frame_botones.pack(fill=tk.X, pady=5)
        self.btn_modificar = ttk.Button(frame_botones, text="Modificar Cantidad", command=self.modificar_cantidad)
        self.btn_modificar.pack(side=tk.LEFT, padx=5)
        self.btn_eliminar = ttk.Button(frame_botones, text="Eliminar del Carrito", command=self.eliminar_del_carrito)
        self.btn_eliminar.pack(side=tk.LEFT, padx=5)
        self.btn_vaciar = ttk.Button(frame_botones, text="Vaciar Carrito", command=self.vaciar_carrito)
        self.btn_vaciar.pack(side=tk.LEFT, padx=5)

        # Frame total
        frame_total = ttk.Frame(root)
        frame_total.pack(fill=tk.X, padx=10, pady=5)
        ttk.Label(frame_total, text="TOTAL:", font=("Arial", 12, "bold")).pack(side=tk.LEFT, padx=5)
        self.lbl_total = ttk.Label(frame_total, text="$0.00", font=("Arial", 12, "bold"))
        self.lbl_total.pack(side=tk.LEFT, padx=5)
        self.btn_finalizar = ttk.Button(frame_total, text="Finalizar Venta", command=self.finalizar_venta)
        self.btn_finalizar.pack(side=tk.LEFT, padx=5)

        self.cargar_datos()

        # Solo configurar protocolo de cierre si root es una ventana principal
        if isinstance(self.root, tk.Tk):
            self.root.protocol("WM_DELETE_WINDOW", self.cerrar)

    def cargar_datos(self):
        # Cierra la sesión y crea una nueva para forzar datos frescos
        try:
            self.db.close()
        except Exception:
            pass
        self.db = SessionLocal()
        self.crud_clientes = ManagerClientes(self.db)
        self.crud_empleados = ManagerEmpleados(self.db)
        self.crud_productos = ManagerProductos(self.db)
        self.crud_ventas = ManagerVentas(self.db)
        self.crud_detalle = ManagerDetalleVent(self.db)
        # Empleados
        empleados = self.crud_empleados.obtener_todos_empleados()
        self.empleados_dict = {f"{e.nombre} {e.ap}": e.id_empleado for e in empleados}
        self.combo_empleado['values'] = list(self.empleados_dict.keys())
        if empleados:
            self.combo_empleado.current(0)
        # Clientes
        clientes = self.crud_clientes.obtener_todos_clientes()
        self.clientes_dict = {f"{c.nombre} {c.ap}": c.id_cliente for c in clientes}
        self.combo_cliente['values'] = list(self.clientes_dict.keys())
        if clientes:
            self.combo_cliente.current(0)
        # Productos
        productos = self.crud_productos.obtener_todos_productos()
        self.tree_productos.delete(*self.tree_productos.get_children())
        for p in productos:
            self.tree_productos.insert("", tk.END, values=(p.id_producto, p.nombre, p.descripcion, p.precio))

    def agregar_al_carrito(self):
        seleccion = self.tree_productos.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione un producto primero")
            return
        item = self.tree_productos.item(seleccion[0])
        id_producto = item['values'][0]
        nombre = item['values'][1]
        precio = float(item['values'][3])
        cantidad = simpledialog.askinteger("Cantidad", f"Ingrese cantidad para {nombre}:", parent=self.root, minvalue=1, initialvalue=1)
        if not cantidad:
            return
        for idx, item_carrito in enumerate(self.carrito):
            if item_carrito['id'] == id_producto:
                self.carrito[idx]['cantidad'] += cantidad
                self.carrito[idx]['subtotal'] = self.carrito[idx]['cantidad'] * precio
                self.actualizar_carrito()
                return
        self.carrito.append({'id': id_producto, 'nombre': nombre, 'precio': precio, 'cantidad': cantidad, 'subtotal': cantidad * precio})
        self.actualizar_carrito()

    def actualizar_carrito(self):
        self.tree_carrito.delete(*self.tree_carrito.get_children())
        total = 0
        for item in self.carrito:
            self.tree_carrito.insert("", tk.END, values=(item['id'], item['nombre'], f"${item['precio']:.2f}", item['cantidad'], f"${item['subtotal']:.2f}"))
            total += item['subtotal']
        self.lbl_total.config(text=f"${total:.2f}")

    def modificar_cantidad(self):
        seleccion = self.tree_carrito.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione un producto del carrito")
            return
        item = self.tree_carrito.item(seleccion[0])
        id_producto = item['values'][0]
        nombre = item['values'][1]
        precio = float(item['values'][2].replace("$", ""))
        cantidad_actual = item['values'][3]
        nueva_cantidad = simpledialog.askinteger("Modificar Cantidad", f"Nueva cantidad para {nombre}:", parent=self.root, minvalue=1, initialvalue=cantidad_actual)
        if not nueva_cantidad:
            return
        for idx, item_carrito in enumerate(self.carrito):
            if item_carrito['id'] == id_producto:
                self.carrito[idx]['cantidad'] = nueva_cantidad
                self.carrito[idx]['subtotal'] = nueva_cantidad * precio
                break
        self.actualizar_carrito()

    def eliminar_del_carrito(self):
        seleccion = self.tree_carrito.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione un producto del carrito")
            return
        item = self.tree_carrito.item(seleccion[0])
        id_producto = item['values'][0]
        self.carrito = [item for item in self.carrito if item['id'] != id_producto]
        self.actualizar_carrito()

    def vaciar_carrito(self):
        if not self.carrito:
            return
        if messagebox.askyesno("Vaciar Carrito", "¿Está seguro que desea vaciar el carrito?"):
            self.carrito = []
            self.actualizar_carrito()

    def finalizar_venta(self):
        empleado_nombre = self.combo_empleado.get()
        cliente_nombre = self.combo_cliente.get()
        if not empleado_nombre:
            messagebox.showerror("Error", "Seleccione un empleado")
            return
        if not cliente_nombre:
            messagebox.showerror("Error", "Seleccione un cliente")
            return
        if not self.carrito:
            messagebox.showerror("Error", "El carrito está vacío")
            return
        id_empleado = self.empleados_dict.get(empleado_nombre)
        id_cliente = self.clientes_dict.get(cliente_nombre)
        # Crear detalle de venta (subtotal y iva)
        subtotal = sum(item['subtotal'] for item in self.carrito)
        iva = subtotal * 0.16
        detalle = self.crud_detalle.crear_detallevent(None, subtotal, iva)
        
        from detalleprod import ManagerDetalleProducto
        crud_detalle_producto = ManagerDetalleProducto(self.db)
        
        for item in self.carrito:
            crud_detalle_producto.crear_detalle_producto(
                id_producto=item['id'],
                id_detventa=detalle.id_detventa,
                cantidadproducto=item['cantidad']
            )
    
        # Crear venta
        fecha = datetime.now().date().isoformat()
        hora = datetime.now().time().strftime("%H:%M:%S")
        total = subtotal + iva
        cantidad = sum(item['cantidad'] for item in self.carrito)
        venta = self.crud_ventas.crear_venta(total, cantidad, fecha, hora, detalle.id_detventa)
        self.db.commit()
        
        # Mostrar resumen
        resumen = f"¡Venta completada!\n\nVenta ID: {venta.id_venta}\nFecha: {fecha}\nHora: {hora}\nEmpleado: {empleado_nombre}\nCliente: {cliente_nombre}\nTotal: ${total:.2f}\n\nProductos vendidos:\n"
        for item in self.carrito:
            resumen += f"- {item['nombre']} x {item['cantidad']}: ${item['subtotal']:.2f}\n"
        messagebox.showinfo("Venta Completada", resumen)
        
        # Limpiar carrito
        self.carrito = []
        self.actualizar_carrito()
        
        
        if self.detalle_venta_tab:
            self.detalle_venta_tab.mostrar_todos()
        
        # ACTUALIZAR PESTAÑA DE VENTAS
        if hasattr(self, 'ventas_tab') and self.ventas_tab:
            self.ventas_tab.mostrar_todas()
            print("Actualizando ventas_tab...")
        else:
            print("No se encontró ventas_tab")

    def cerrar(self):
        self.db.close()
        # Solo destruir si root es una ventana principal
        if isinstance(self.root, tk.Tk):
            self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = CarritoApp(root)
    root.mainloop()
