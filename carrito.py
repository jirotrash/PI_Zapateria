import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime
from database import SessionLocal, Producto, Empleado, Cliente, Pedido, DetallePedido

class CarritoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Ventas - Carrito de Compras")
        self.root.geometry("800x500")
        
        self.db = SessionLocal()
        self.carrito = []
        
        # Frame para selección de empleado y cliente
        frame_seleccion = ttk.LabelFrame(root, text="Selección")
        frame_seleccion.pack(fill=tk.X, padx=10, pady=5)
        
        # Empleado
        ttk.Label(frame_seleccion, text="Empleado:").grid(row=0, column=0, padx=5, pady=5)
        self.combo_empleado = ttk.Combobox(frame_seleccion, state="readonly", width=40)
        self.combo_empleado.grid(row=0, column=1, padx=5, pady=5)
        
        # Cliente
        ttk.Label(frame_seleccion, text="Cliente:").grid(row=0, column=2, padx=5, pady=5)
        self.combo_cliente = ttk.Combobox(frame_seleccion, state="readonly", width=40)
        self.combo_cliente.grid(row=0, column=3, padx=5, pady=5)
        
        # Frame para productos
        frame_productos = ttk.LabelFrame(root, text="Productos Disponibles")
        frame_productos.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Treeview para productos
        columns = ("id", "nombre", "descripcion", "precio")
        self.tree_productos = ttk.Treeview(
            frame_productos, 
            columns=columns, 
            show="headings",
            selectmode="browse"
        )
        
        # Configurar columnas
        self.tree_productos.heading("id", text="ID")
        self.tree_productos.heading("nombre", text="Nombre")
        self.tree_productos.heading("descripcion", text="Descripción")
        self.tree_productos.heading("precio", text="Precio")
        
        self.tree_productos.column("id", width=50, anchor=tk.CENTER)
        self.tree_productos.column("nombre", width=100)
        self.tree_productos.column("descripcion", width=250)
        self.tree_productos.column("precio", width=80, anchor=tk.E)
        
        # Scrollbar
        scroll_productos = ttk.Scrollbar(frame_productos, orient=tk.VERTICAL, command=self.tree_productos.yview)
        self.tree_productos.configure(yscroll=scroll_productos.set)
        scroll_productos.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree_productos.pack(fill=tk.BOTH, expand=True)
        
        # Botón para agregar al carrito
        self.btn_agregar = ttk.Button(
            frame_productos, 
            text="Agregar al Carrito", 
            command=self.agregar_al_carrito
        )
        self.btn_agregar.pack(pady=5)
        
        # Frame para carrito
        frame_carrito = ttk.LabelFrame(root, text="Carrito de Compras")
        frame_carrito.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Treeview para carrito
        columns_carrito = ("id", "nombre", "precio", "cantidad", "subtotal")
        self.tree_carrito = ttk.Treeview(
            frame_carrito, 
            columns=columns_carrito, 
            show="headings",
            selectmode="browse"
        )
        
        # Configurar columnas
        self.tree_carrito.heading("id", text="ID")
        self.tree_carrito.heading("nombre", text="Nombre")
        self.tree_carrito.heading("precio", text="Precio Unitario")
        self.tree_carrito.heading("cantidad", text="Cantidad")
        self.tree_carrito.heading("subtotal", text="Subtotal")
        
        self.tree_carrito.column("id", width=50, anchor=tk.CENTER)
        self.tree_carrito.column("nombre", width=200)
        self.tree_carrito.column("precio", width=100, anchor=tk.E)
        self.tree_carrito.column("cantidad", width=80, anchor=tk.CENTER)
        self.tree_carrito.column("subtotal", width=100, anchor=tk.E)
        
        # Scrollbar
        scroll_carrito = ttk.Scrollbar(frame_carrito, orient=tk.VERTICAL, command=self.tree_carrito.yview)
        self.tree_carrito.configure(yscroll=scroll_carrito.set)
        scroll_carrito.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree_carrito.pack(fill=tk.BOTH, expand=True)
        
        # Botones para carrito
        frame_botones_carrito = ttk.Frame(frame_carrito)
        frame_botones_carrito.pack(fill=tk.X, pady=5)
        
        self.btn_modificar = ttk.Button(
            frame_botones_carrito, 
            text="Modificar Cantidad", 
            command=self.modificar_cantidad
        )
        self.btn_modificar.pack(side=tk.LEFT, padx=5)
        
        self.btn_eliminar = ttk.Button(
            frame_botones_carrito, 
            text="Eliminar del Carrito", 
            command=self.eliminar_del_carrito
        )
        self.btn_eliminar.pack(side=tk.LEFT, padx=5)
        
        self.btn_vaciar = ttk.Button(
            frame_botones_carrito, 
            text="Vaciar Carrito", 
            command=self.vaciar_carrito
        )
        self.btn_vaciar.pack(side=tk.LEFT, padx=5)

        
        # Frame para total y botones
        frame_total = ttk.Frame(root)
        frame_total.pack(fill=tk.X, padx=10, pady=5)
        
        # Total
        ttk.Label(frame_total, text="TOTAL:", font=("Arial", 12, "bold")).pack(side=tk.LEFT, padx=5)
        self.lbl_total = ttk.Label(frame_total, text="$0.00", font=("Arial", 12, "bold"))
        self.lbl_total.pack(side=tk.LEFT, padx=5)
        
        # Botón finalizar compra
        self.btn_finalizar = ttk.Button(
            frame_total, 
            text="Finalizar Compra", 
            command=self.finalizar_compra,
            style="Accent.TButton"
        )
        self.btn_finalizar.pack(side=tk.LEFT,padx=5)
        
        # Cargar datos iniciales
        self.cargar_datos()
        
        # Configurar estilo
        self.configurar_estilos()
        
        # Manejar cierre de ventana
        self.root.protocol("WM_DELETE_WINDOW", self.cerrar)

    def configurar_estilos(self):
        style = ttk.Style()
        style.configure("Accent.TButton", font=("Arial", 10, "bold"), foreground="green")
        style.configure("Treeview", rowheight=25)
        style.configure("Treeview.Heading", font=("Arial", 9, "bold"))
        
    def cargar_datos(self):
        # Cargar empleados
        empleados = self.db.query(Empleado).all()
        self.empleados_dict = {f"{e.nombre} {e.apellidoP}": e.id_empleado for e in empleados}
        self.combo_empleado['values'] = list(self.empleados_dict.keys())
        if empleados:
            self.combo_empleado.current(0)
        
        # Cargar clientes
        clientes = self.db.query(Cliente).all()
        self.clientes_dict = {f"{c.nombre} {c.apellidoP}": c.id_cliente for c in clientes}
        self.combo_cliente['values'] = list(self.clientes_dict.keys())
        if clientes:
            self.combo_cliente.current(0)
        
        # Cargar productos
        productos = self.db.query(Producto).all()
        self.tree_productos.delete(*self.tree_productos.get_children())
        for p in productos:
            self.tree_productos.insert("", tk.END, values=(
                p.id_producto, 
                p.nombre, 
                p.descripcion[:50] + "..." if p.descripcion and len(p.descripcion) > 50 else p.descripcion, 
                f"${p.precio:.2f}"
            ))
    
    def agregar_al_carrito(self):
        # Obtener producto seleccionado
        seleccion = self.tree_productos.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione un producto primero")
            return
        
        item = self.tree_productos.item(seleccion[0])
        id_producto = item['values'][0]
        nombre = item['values'][1]
        precio = float(item['values'][3].replace("$", ""))
        
        # Pedir cantidad
        cantidad = simpledialog.askinteger(
            "Cantidad", 
            f"Ingrese cantidad para {nombre}:",
            parent=self.root,
            minvalue=1,
            initialvalue=1
        )
        
        if not cantidad:
            return
        
        # Verificar si ya está en el carrito
        for idx, item_carrito in enumerate(self.carrito):
            if item_carrito['id'] == id_producto:
                self.carrito[idx]['cantidad'] += cantidad
                self.carrito[idx]['subtotal'] = self.carrito[idx]['cantidad'] * precio
                self.actualizar_carrito()
                return
        
        # Agregar nuevo item al carrito
        self.carrito.append({
            'id': id_producto,
            'nombre': nombre,
            'precio': precio,
            'cantidad': cantidad,
            'subtotal': cantidad * precio
        })
        
        self.actualizar_carrito()
    
    def actualizar_carrito(self):
        # Limpiar treeview
        self.tree_carrito.delete(*self.tree_carrito.get_children())
        
        # Agregar items
        total = 0
        for item in self.carrito:
            self.tree_carrito.insert("", tk.END, values=(
                item['id'],
                item['nombre'],
                f"${item['precio']:.2f}",
                item['cantidad'],
                f"${item['subtotal']:.2f}"
            ))
            total += item['subtotal']
        
        # Actualizar total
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
        
        # Pedir nueva cantidad
        nueva_cantidad = simpledialog.askinteger(
            "Modificar Cantidad", 
            f"Nueva cantidad para {nombre}:",
            parent=self.root,
            minvalue=1,
            initialvalue=cantidad_actual
        )
        
        if not nueva_cantidad:
            return
        
        # Actualizar carrito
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
        
        # Eliminar del carrito
        self.carrito = [item for item in self.carrito if item['id'] != id_producto]
        self.actualizar_carrito()
    
    def vaciar_carrito(self):
        if not self.carrito:
            return
            
        if messagebox.askyesno("Vaciar Carrito", "¿Está seguro que desea vaciar el carrito?"):
            self.carrito = []
            self.actualizar_carrito()
    
    def finalizar_compra(self):
        # Validar selección de empleado y cliente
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
        
        # Obtener IDs
        id_empleado = self.empleados_dict.get(empleado_nombre)
        id_cliente = self.clientes_dict.get(cliente_nombre)
        
        # Crear pedido
        nuevo_pedido = Pedido(
            fecha=datetime.now().date(),
            id_cliente=id_cliente,
            id_empleado=id_empleado,
            estado="Completado"
        )
        
        self.db.add(nuevo_pedido)
        self.db.commit()
        self.db.refresh(nuevo_pedido)
        
        # Crear detalles del pedido
        for item in self.carrito:
            detalle = DetallePedido(
                id_pedido=nuevo_pedido.id_pedido,
                id_producto=item['id'],
                cantidad=item['cantidad'],
                precio_unitario=item['precio']
            )
            self.db.add(detalle)
        
        self.db.commit()
        
        # Mostrar resumen
        total = sum(item['subtotal'] for item in self.carrito)
        resumen = f"¡Venta completada con éxito!\n\n"
        resumen += f"Pedido ID: {nuevo_pedido.id_pedido}\n"
        resumen += f"Fecha: {nuevo_pedido.fecha}\n"
        resumen += f"Empleado: {empleado_nombre}\n"
        resumen += f"Cliente: {cliente_nombre}\n"
        resumen += f"Total: ${total:.2f}\n\n"
        resumen += f"Productos vendidos:\n"
        
        for item in self.carrito:
            resumen += f"- {item['nombre']} x {item['cantidad']}: ${item['subtotal']:.2f}\n"
        
        messagebox.showinfo("Venta Completada", resumen)
        
        # Reiniciar carrito
        self.carrito = []
        self.actualizar_carrito()
    
    def cerrar(self):
        self.db.close()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = CarritoApp(root)
    root.mainloop()
