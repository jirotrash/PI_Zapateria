import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from database import SessionLocal, Producto, Ingrediente, Proveedor, ProductoIngrediente, Municipio

class InventarioApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Gestión de Inventario")
        self.root.geometry("1200x800")
        
        self.db = SessionLocal()
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Crear pestañas
        self.tab_productos = ttk.Frame(self.notebook)
        self.tab_ingredientes = ttk.Frame(self.notebook)
        self.tab_proveedores = ttk.Frame(self.notebook)
        self.tab_relaciones = ttk.Frame(self.notebook)
        
        self.notebook.add(self.tab_productos, text="Productos")
        self.notebook.add(self.tab_ingredientes, text="Ingredientes")
        self.notebook.add(self.tab_proveedores, text="Proveedores")
        self.notebook.add(self.tab_relaciones, text="Relaciones Producto-Ingrediente")
        
        # Configurar cada pestaña
        self.configurar_pestaña_productos()
        self.configurar_pestaña_ingredientes()
        self.configurar_pestaña_proveedores()
        self.configurar_pestaña_relaciones()
        
        # Cargar datos iniciales
        self.cargar_datos()
        
        # Manejar cierre de ventana
        self.root.protocol("WM_DELETE_WINDOW", self.cerrar)

    def configurar_pestaña_productos(self):
        # Frame principal
        frame = ttk.Frame(self.tab_productos)
        frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Frame de formulario
        frame_form = ttk.LabelFrame(frame, text="Detalles del Producto")
        frame_form.pack(fill=tk.X, padx=5, pady=5)
        
        # Campos del formulario
        labels = ["ID:", "Nombre:", "Descripción:", "Precio:"]
        entries = []
        for i, label in enumerate(labels):
            ttk.Label(frame_form, text=label).grid(row=i, column=0, sticky="e", padx=5, pady=5)
            entry = ttk.Entry(frame_form, width=40)
            if label == "ID:":
                entry.config(state="readonly")
            entry.grid(row=i, column=1, padx=5, pady=5)
            entries.append(entry)
        
        self.producto_id, self.producto_nombre, self.producto_desc, self.producto_precio = entries
        
        # Botones
        frame_botones = ttk.Frame(frame_form)
        frame_botones.grid(row=4, column=0, columnspan=2, pady=10)
        
        self.btn_crear_producto = ttk.Button(frame_botones, text="Crear", command=self.crear_producto)
        self.btn_crear_producto.pack(side=tk.LEFT, padx=5)
        
        self.btn_actualizar_producto = ttk.Button(frame_botones, text="Actualizar", command=self.actualizar_producto)
        self.btn_actualizar_producto.pack(side=tk.LEFT, padx=5)
        
        self.btn_eliminar_producto = ttk.Button(frame_botones, text="Eliminar", command=self.eliminar_producto)
        self.btn_eliminar_producto.pack(side=tk.LEFT, padx=5)
        
        self.btn_limpiar_producto = ttk.Button(frame_botones, text="Limpiar", command=self.limpiar_formulario_producto)
        self.btn_limpiar_producto.pack(side=tk.LEFT, padx=5)
        
        # Lista de productos
        frame_lista = ttk.LabelFrame(frame, text="Lista de Productos")
        frame_lista.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        columns = ("id", "nombre", "descripcion", "precio")
        self.tree_productos = ttk.Treeview(
            frame_lista, 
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
        self.tree_productos.column("nombre", width=150)
        self.tree_productos.column("descripcion", width=300)
        self.tree_productos.column("precio", width=80, anchor=tk.E)
        
        # Scrollbar
        scroll = ttk.Scrollbar(frame_lista, orient=tk.VERTICAL, command=self.tree_productos.yview)
        self.tree_productos.configure(yscroll=scroll.set)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree_productos.pack(fill=tk.BOTH, expand=True)
        
        # Evento de selección
        self.tree_productos.bind("<<TreeviewSelect>>", self.seleccionar_producto)

    def configurar_pestaña_ingredientes(self):
        # Frame principal
        frame = ttk.Frame(self.tab_ingredientes)
        frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Frame de formulario
        frame_form = ttk.LabelFrame(frame, text="Detalles del Ingrediente")
        frame_form.pack(fill=tk.X, padx=5, pady=5)
        
        # Campos del formulario
        labels = ["ID:", "Nombre:", "Unidad de Medida:", "Cantidad en Stock:"]
        entries = []
        for i, label in enumerate(labels):
            ttk.Label(frame_form, text=label).grid(row=i, column=0, sticky="e", padx=5, pady=5)
            entry = ttk.Entry(frame_form, width=40)
            if label == "ID:":
                entry.config(state="readonly")
            entry.grid(row=i, column=1, padx=5, pady=5)
            entries.append(entry)
        
        self.ingrediente_id, self.ingrediente_nombre, self.ingrediente_unidad, self.ingrediente_cantidad = entries
        
        # Botones
        frame_botones = ttk.Frame(frame_form)
        frame_botones.grid(row=4, column=0, columnspan=2, pady=10)
        
        self.btn_crear_ingrediente = ttk.Button(frame_botones, text="Crear", command=self.crear_ingrediente)
        self.btn_crear_ingrediente.pack(side=tk.LEFT, padx=5)
        
        self.btn_actualizar_ingrediente = ttk.Button(frame_botones, text="Actualizar", command=self.actualizar_ingrediente)
        self.btn_actualizar_ingrediente.pack(side=tk.LEFT, padx=5)
        
        self.btn_eliminar_ingrediente = ttk.Button(frame_botones, text="Eliminar", command=self.eliminar_ingrediente)
        self.btn_eliminar_ingrediente.pack(side=tk.LEFT, padx=5)
        
        self.btn_limpiar_ingrediente = ttk.Button(frame_botones, text="Limpiar", command=self.limpiar_formulario_ingrediente)
        self.btn_limpiar_ingrediente.pack(side=tk.LEFT, padx=5)
        
        # Lista de ingredientes
        frame_lista = ttk.LabelFrame(frame, text="Lista de Ingredientes")
        frame_lista.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        columns = ("id", "nombre", "unidad", "cantidad")
        self.tree_ingredientes = ttk.Treeview(
            frame_lista, 
            columns=columns, 
            show="headings",
            selectmode="browse"
        )
        
        # Configurar columnas
        self.tree_ingredientes.heading("id", text="ID")
        self.tree_ingredientes.heading("nombre", text="Nombre")
        self.tree_ingredientes.heading("unidad", text="Unidad")
        self.tree_ingredientes.heading("cantidad", text="Cantidad")
        
        self.tree_ingredientes.column("id", width=50, anchor=tk.CENTER)
        self.tree_ingredientes.column("nombre", width=150)
        self.tree_ingredientes.column("unidad", width=100)
        self.tree_ingredientes.column("cantidad", width=100, anchor=tk.E)
        
        # Scrollbar
        scroll = ttk.Scrollbar(frame_lista, orient=tk.VERTICAL, command=self.tree_ingredientes.yview)
        self.tree_ingredientes.configure(yscroll=scroll.set)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree_ingredientes.pack(fill=tk.BOTH, expand=True)
        
        # Evento de selección
        self.tree_ingredientes.bind("<<TreeviewSelect>>", self.seleccionar_ingrediente)

    def configurar_pestaña_proveedores(self):
        # Frame principal
        frame = ttk.Frame(self.tab_proveedores)
        frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Frame de formulario
        frame_form = ttk.LabelFrame(frame, text="Detalles del Proveedor")
        frame_form.pack(fill=tk.X, padx=5, pady=5)
        
        # Campos del formulario
        labels = ["ID:", "Nombre:", "Teléfono:", "Correo:", "Dirección:", "Municipio:"]
        entries = []
        for i, label in enumerate(labels):
            ttk.Label(frame_form, text=label).grid(row=i, column=0, sticky="e", padx=5, pady=5)
            if label == "Municipio:":
                combo = ttk.Combobox(frame_form, width=37)
                combo.grid(row=i, column=1, padx=5, pady=5)
                entries.append(combo)
            else:
                entry = ttk.Entry(frame_form, width=40)
                if label == "ID:":
                    entry.config(state="readonly")
                entry.grid(row=i, column=1, padx=5, pady=5)
                entries.append(entry)
        
        self.proveedor_id, self.proveedor_nombre, self.proveedor_telefono, \
        self.proveedor_correo, self.proveedor_direccion, self.combo_proveedor_municipio = entries
        
        # Botones
        frame_botones = ttk.Frame(frame_form)
        frame_botones.grid(row=6, column=0, columnspan=2, pady=10)
        
        self.btn_crear_proveedor = ttk.Button(frame_botones, text="Crear", command=self.crear_proveedor)
        self.btn_crear_proveedor.pack(side=tk.LEFT, padx=5)
        
        self.btn_actualizar_proveedor = ttk.Button(frame_botones, text="Actualizar", command=self.actualizar_proveedor)
        self.btn_actualizar_proveedor.pack(side=tk.LEFT, padx=5)
        
        self.btn_eliminar_proveedor = ttk.Button(frame_botones, text="Eliminar", command=self.eliminar_proveedor)
        self.btn_eliminar_proveedor.pack(side=tk.LEFT, padx=5)
        
        self.btn_limpiar_proveedor = ttk.Button(frame_botones, text="Limpiar", command=self.limpiar_formulario_proveedor)
        self.btn_limpiar_proveedor.pack(side=tk.LEFT, padx=5)
        
        # Lista de proveedores
        frame_lista = ttk.LabelFrame(frame, text="Lista de Proveedores")
        frame_lista.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        columns = ("id", "nombre", "telefono", "correo", "municipio")
        self.tree_proveedores = ttk.Treeview(
            frame_lista, 
            columns=columns, 
            show="headings",
            selectmode="browse"
        )
        
        # Configurar columnas
        self.tree_proveedores.heading("id", text="ID")
        self.tree_proveedores.heading("nombre", text="Nombre")
        self.tree_proveedores.heading("telefono", text="Teléfono")
        self.tree_proveedores.heading("correo", text="Correo")
        self.tree_proveedores.heading("municipio", text="Municipio")
        
        self.tree_proveedores.column("id", width=50, anchor=tk.CENTER)
        self.tree_proveedores.column("nombre", width=150)
        self.tree_proveedores.column("telefono", width=100)
        self.tree_proveedores.column("correo", width=150)
        self.tree_proveedores.column("municipio", width=150)
        
        # Scrollbar
        scroll = ttk.Scrollbar(frame_lista, orient=tk.VERTICAL, command=self.tree_proveedores.yview)
        self.tree_proveedores.configure(yscroll=scroll.set)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree_proveedores.pack(fill=tk.BOTH, expand=True)
        
        # Evento de selección
        self.tree_proveedores.bind("<<TreeviewSelect>>", self.seleccionar_proveedor)

    def configurar_pestaña_relaciones(self):
        # Frame principal
        frame = ttk.Frame(self.tab_relaciones)
        frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Frame de selección
        frame_seleccion = ttk.Frame(frame)
        frame_seleccion.pack(fill=tk.X, padx=5, pady=5)
        
        # Productos
        ttk.Label(frame_seleccion, text="Producto:").pack(side=tk.LEFT, padx=5)
        self.combo_rel_producto = ttk.Combobox(frame_seleccion, state="readonly", width=40)
        self.combo_rel_producto.pack(side=tk.LEFT, padx=5)
        
        # Ingredientes
        ttk.Label(frame_seleccion, text="Ingrediente:").pack(side=tk.LEFT, padx=5)
        self.combo_rel_ingrediente = ttk.Combobox(frame_seleccion, state="readonly", width=40)
        self.combo_rel_ingrediente.pack(side=tk.LEFT, padx=5)
        
        # Botones de relación
        frame_botones_rel = ttk.Frame(frame_seleccion)
        frame_botones_rel.pack(side=tk.LEFT, padx=10)
        
        self.btn_agregar_rel = ttk.Button(frame_botones_rel, text="Agregar Relación", command=self.agregar_relacion)
        self.btn_agregar_rel.pack(side=tk.LEFT, padx=2)
        
        self.btn_eliminar_rel = ttk.Button(frame_botones_rel, text="Eliminar Relación", command=self.eliminar_relacion)
        self.btn_eliminar_rel.pack(side=tk.LEFT, padx=2)
        
        # Frame para listas
        frame_listas = ttk.Frame(frame)
        frame_listas.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Lista de ingredientes del producto
        frame_ingredientes = ttk.LabelFrame(frame_listas, text="Ingredientes del Producto")
        frame_ingredientes.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        columns = ("id", "nombre", "cantidad", "unidad")
        self.tree_ingredientes_producto = ttk.Treeview(
            frame_ingredientes, 
            columns=columns, 
            show="headings",
            selectmode="browse"
        )
        
        # Configurar columnas
        self.tree_ingredientes_producto.heading("id", text="ID")
        self.tree_ingredientes_producto.heading("nombre", text="Nombre")
        self.tree_ingredientes_producto.heading("cantidad", text="Cantidad")
        self.tree_ingredientes_producto.heading("unidad", text="Unidad")
        
        self.tree_ingredientes_producto.column("id", width=50, anchor=tk.CENTER)
        self.tree_ingredientes_producto.column("nombre", width=150)
        self.tree_ingredientes_producto.column("cantidad", width=80, anchor=tk.E)
        self.tree_ingredientes_producto.column("unidad", width=80)
        
        # Scrollbar
        scroll = ttk.Scrollbar(frame_ingredientes, orient=tk.VERTICAL, command=self.tree_ingredientes_producto.yview)
        self.tree_ingredientes_producto.configure(yscroll=scroll.set)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree_ingredientes_producto.pack(fill=tk.BOTH, expand=True)
        
        # Lista de productos del ingrediente
        frame_productos = ttk.LabelFrame(frame_listas, text="Productos que usan este Ingrediente")
        frame_productos.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        columns = ("id", "nombre", "cantidad")
        self.tree_productos_ingrediente = ttk.Treeview(
            frame_productos, 
            columns=columns, 
            show="headings",
            selectmode="browse"
        )
        
        # Configurar columnas
        self.tree_productos_ingrediente.heading("id", text="ID")
        self.tree_productos_ingrediente.heading("nombre", text="Nombre")
        self.tree_productos_ingrediente.heading("cantidad", text="Cantidad")
        
        self.tree_productos_ingrediente.column("id", width=50, anchor=tk.CENTER)
        self.tree_productos_ingrediente.column("nombre", width=150)
        self.tree_productos_ingrediente.column("cantidad", width=80, anchor=tk.E)
        
        # Scrollbar
        scroll = ttk.Scrollbar(frame_productos, orient=tk.VERTICAL, command=self.tree_productos_ingrediente.yview)
        self.tree_productos_ingrediente.configure(yscroll=scroll.set)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree_productos_ingrediente.pack(fill=tk.BOTH, expand=True)
        
        # Eventos de selección
        self.combo_rel_producto.bind("<<ComboboxSelected>>", self.actualizar_ingredientes_producto)
        self.combo_rel_ingrediente.bind("<<ComboboxSelected>>", self.actualizar_productos_ingrediente)

    def cargar_datos(self):
        # Cargar productos
        productos = self.db.query(Producto).all()
        self.productos_dict = {p.nombre: p.id_producto for p in productos}
        self.tree_productos.delete(*self.tree_productos.get_children())
        for p in productos:
            self.tree_productos.insert("", tk.END, values=(
                p.id_producto, 
                p.nombre, 
                p.descripcion[:50] + "..." if p.descripcion and len(p.descripcion) > 50 else p.descripcion, 
                f"${p.precio:.2f}"
            ))
        
        # Cargar ingredientes
        ingredientes = self.db.query(Ingrediente).all()
        self.ingredientes_dict = {i.nombre: i.id_ingrediente for i in ingredientes}
        self.tree_ingredientes.delete(*self.tree_ingredientes.get_children())
        for i in ingredientes:
            self.tree_ingredientes.insert("", tk.END, values=(
                i.id_ingrediente, 
                i.nombre, 
                i.unidad_medida, 
                i.cantidad
            ))
        
        # Cargar proveedores y municipios
        municipios = self.db.query(Municipio).all()
        self.municipios_dict = {f"{mun.nombre} ({mun.estado.nombre})": mun.id_municipio for mun in municipios}
        self.combo_proveedor_municipio['values'] = list(self.municipios_dict.keys())
        
        proveedores = self.db.query(Proveedor).all()
        self.proveedores_dict = {p.nombre: p.id_proveedor for p in proveedores}
        self.tree_proveedores.delete(*self.tree_proveedores.get_children())
        for p in proveedores:
            municipio = f"{p.municipio.nombre} ({p.municipio.estado.nombre})" if p.municipio else "Sin municipio"
            self.tree_proveedores.insert("", tk.END, values=(
                p.id_proveedor, 
                p.nombre, 
                p.telefono, 
                p.correo,
                municipio
            ))
        
        # Cargar relaciones para la pestaña de relaciones
        self.combo_rel_producto['values'] = list(self.productos_dict.keys())
        self.combo_rel_ingrediente['values'] = list(self.ingredientes_dict.keys())
        if productos:
            self.combo_rel_producto.current(0)
            self.actualizar_ingredientes_producto()
        if ingredientes:
            self.combo_rel_ingrediente.current(0)
            self.actualizar_productos_ingrediente()

    # Métodos para productos
    def seleccionar_producto(self, event):
        seleccion = self.tree_productos.selection()
        if not seleccion:
            return
        
        item = self.tree_productos.item(seleccion[0])
        self.producto_id.config(state="normal")
        self.producto_id.delete(0, tk.END)
        self.producto_id.insert(0, item['values'][0])
        self.producto_id.config(state="readonly")
        
        self.producto_nombre.delete(0, tk.END)
        self.producto_nombre.insert(0, item['values'][1])
        
        self.producto_desc.delete(0, tk.END)
        self.producto_desc.insert(0, item['values'][2])
        
        precio = item['values'][3].replace("$", "")
        self.producto_precio.delete(0, tk.END)
        self.producto_precio.insert(0, precio)

    def crear_producto(self):
        nombre = self.producto_nombre.get().strip()
        desc = self.producto_desc.get().strip()
        precio = self.producto_precio.get().strip()
        
        if not nombre:
            messagebox.showwarning("Error", "Ingrese un nombre para el producto")
            return
            
        try:
            precio_val = float(precio)
        except ValueError:
            messagebox.showwarning("Error", "Precio inválido")
            return
            
        nuevo_producto = Producto(
            nombre=nombre,
            descripcion=desc,
            precio=precio_val
        )
        
        self.db.add(nuevo_producto)
        self.db.commit()
        self.db.refresh(nuevo_producto)
        
        messagebox.showinfo("Éxito", f"Producto creado: {nuevo_producto.nombre}")
        self.limpiar_formulario_producto()
        self.cargar_datos()

    def actualizar_producto(self):
        id_texto = self.producto_id.get().strip()
        if not id_texto:
            messagebox.showwarning("Error", "Seleccione un producto primero")
            return
            
        nombre = self.producto_nombre.get().strip()
        desc = self.producto_desc.get().strip()
        precio = self.producto_precio.get().strip()
        
        if not nombre:
            messagebox.showwarning("Error", "Ingrese un nombre para el producto")
            return
            
        try:
            id_val = int(id_texto)
            precio_val = float(precio)
        except ValueError:
            messagebox.showwarning("Error", "ID o Precio inválido")
            return
            
        producto = self.db.query(Producto).get(id_val)
        if producto:
            producto.nombre = nombre
            producto.descripcion = desc
            producto.precio = precio_val
            self.db.commit()
            self.db.refresh(producto)
            messagebox.showinfo("Éxito", f"Producto actualizado: {producto.nombre}")
            self.cargar_datos()
        else:
            messagebox.showwarning("Error", "Producto no encontrado")

    def eliminar_producto(self):
        id_texto = self.producto_id.get().strip()
        if not id_texto:
            messagebox.showwarning("Error", "Seleccione un producto primero")
            return
            
        try:
            id_val = int(id_texto)
        except ValueError:
            messagebox.showwarning("Error", "ID inválido")
            return
            
        producto = self.db.query(Producto).get(id_val)
        if producto:
            if messagebox.askyesno("Confirmar", f"¿Eliminar producto {producto.nombre}?"):
                self.db.delete(producto)
                self.db.commit()
                messagebox.showinfo("Éxito", "Producto eliminado")
                self.limpiar_formulario_producto()
                self.cargar_datos()
        else:
            messagebox.showwarning("Error", "Producto no encontrado")

    def limpiar_formulario_producto(self):
        self.producto_id.config(state="normal")
        self.producto_id.delete(0, tk.END)
        self.producto_id.config(state="readonly")
        self.producto_nombre.delete(0, tk.END)
        self.producto_desc.delete(0, tk.END)
        self.producto_precio.delete(0, tk.END)
        self.tree_productos.selection_remove(self.tree_productos.selection())

    # Métodos para ingredientes (similares a productos)
    def seleccionar_ingrediente(self, event):
        seleccion = self.tree_ingredientes.selection()
        if not seleccion:
            return
        
        item = self.tree_ingredientes.item(seleccion[0])
        self.ingrediente_id.config(state="normal")
        self.ingrediente_id.delete(0, tk.END)
        self.ingrediente_id.insert(0, item['values'][0])
        self.ingrediente_id.config(state="readonly")
        
        self.ingrediente_nombre.delete(0, tk.END)
        self.ingrediente_nombre.insert(0, item['values'][1])
        
        self.ingrediente_unidad.delete(0, tk.END)
        self.ingrediente_unidad.insert(0, item['values'][2])
        
        self.ingrediente_cantidad.delete(0, tk.END)
        self.ingrediente_cantidad.insert(0, item['values'][3])

    def crear_ingrediente(self):
        nombre = self.ingrediente_nombre.get().strip()
        unidad = self.ingrediente_unidad.get().strip()
        cantidad = self.ingrediente_cantidad.get().strip()
        
        if not nombre or not unidad:
            messagebox.showwarning("Error", "Ingrese nombre y unidad de medida")
            return
            
        try:
            cantidad_val = float(cantidad)
        except ValueError:
            messagebox.showwarning("Error", "Cantidad inválida")
            return
            
        nuevo_ingrediente = Ingrediente(
            nombre=nombre,
            unidad_medida=unidad,
            cantidad=cantidad_val
        )
        
        self.db.add(nuevo_ingrediente)
        self.db.commit()
        self.db.refresh(nuevo_ingrediente)
        
        messagebox.showinfo("Éxito", f"Ingrediente creado: {nuevo_ingrediente.nombre}")
        self.limpiar_formulario_ingrediente()
        self.cargar_datos()

    def actualizar_ingrediente(self):
        # Implementación similar a actualizar_producto
        pass

    def eliminar_ingrediente(self):
        # Implementación similar a eliminar_producto
        pass

    def limpiar_formulario_ingrediente(self):
        # Implementación similar a limpiar_formulario_producto
        pass

    # Métodos para proveedores
    def seleccionar_proveedor(self, event):
        seleccion = self.tree_proveedores.selection()
        if not seleccion:
            return
        
        item = self.tree_proveedores.item(seleccion[0])
        self.proveedor_id.config(state="normal")
        self.proveedor_id.delete(0, tk.END)
        self.proveedor_id.insert(0, item['values'][0])
        self.proveedor_id.config(state="readonly")
        
        self.proveedor_nombre.delete(0, tk.END)
        self.proveedor_nombre.insert(0, item['values'][1])
        
        self.proveedor_telefono.delete(0, tk.END)
        self.proveedor_telefono.insert(0, item['values'][2])
        
        self.proveedor_correo.delete(0, tk.END)
        self.proveedor_correo.insert(0, item['values'][3])
        
        self.combo_proveedor_municipio.set(item['values'][4])

    def crear_proveedor(self):
        nombre = self.proveedor_nombre.get().strip()
        telefono = self.proveedor_telefono.get().strip()
        correo = self.proveedor_correo.get().strip()
        direccion = self.proveedor_direccion.get().strip()
        municipio_nombre = self.combo_proveedor_municipio.get()
        
        if not nombre:
            messagebox.showwarning("Error", "Ingrese un nombre para el proveedor")
            return
            
        id_municipio = self.municipios_dict.get(municipio_nombre)
        if not id_municipio:
            messagebox.showwarning("Error", "Seleccione un municipio válido")
            return
            
        nuevo_proveedor = Proveedor(
            nombre=nombre,
            telefono=telefono,
            correo=correo,
            direccion=direccion,
            id_municipio=id_municipio
        )
        
        self.db.add(nuevo_proveedor)
        self.db.commit()
        self.db.refresh(nuevo_proveedor)
        
        messagebox.showinfo("Éxito", f"Proveedor creado: {nuevo_proveedor.nombre}")
        self.limpiar_formulario_proveedor()
        self.cargar_datos()

    def actualizar_proveedor(self):
        # Implementación similar a actualizar_producto
        pass

    def eliminar_proveedor(self):
        # Implementación similar a eliminar_producto
        pass

    def limpiar_formulario_proveedor(self):
        # Implementación similar a limpiar_formulario_producto
        pass

    # Métodos para relaciones producto-ingrediente
    def actualizar_ingredientes_producto(self, event=None):
        producto_nombre = self.combo_rel_producto.get()
        if not producto_nombre:
            return
            
        id_producto = self.productos_dict.get(producto_nombre)
        if not id_producto:
            return
            
        producto = self.db.query(Producto).get(id_producto)
        if not producto:
            return
            
        self.tree_ingredientes_producto.delete(*self.tree_ingredientes_producto.get_children())
        
        for ingrediente in producto.ingredientes:
            ing = ingrediente.ingrediente
            self.tree_ingredientes_producto.insert("", tk.END, values=(
                ing.id_ingrediente,
                ing.nombre,
                ingrediente.cantidad,
                ing.unidad_medida
            ))

    def actualizar_productos_ingrediente(self, event=None):
        ingrediente_nombre = self.combo_rel_ingrediente.get()
        if not ingrediente_nombre:
            return
            
        id_ingrediente = self.ingredientes_dict.get(ingrediente_nombre)
        if not id_ingrediente:
            return
            
        ingrediente = self.db.query(Ingrediente).get(id_ingrediente)
        if not ingrediente:
            return
            
        self.tree_productos_ingrediente.delete(*self.tree_productos_ingrediente.get_children())
        
        for producto in ingrediente.productos:
            prod = producto.producto
            self.tree_productos_ingrediente.insert("", tk.END, values=(
                prod.id_producto,
                prod.nombre,
                producto.cantidad
            ))

    def agregar_relacion(self):
        producto_nombre = self.combo_rel_producto.get()
        ingrediente_nombre = self.combo_rel_ingrediente.get()
        
        if not producto_nombre or not ingrediente_nombre:
            messagebox.showwarning("Error", "Seleccione un producto y un ingrediente")
            return
            
        id_producto = self.productos_dict.get(producto_nombre)
        id_ingrediente = self.ingredientes_dict.get(ingrediente_nombre)
        
        # Verificar si ya existe la relación
        existe = self.db.query(ProductoIngrediente).filter_by(
            id_producto=id_producto,
            id_ingrediente=id_ingrediente
        ).first()
        
        if existe:
            messagebox.showwarning("Error", "Esta relación ya existe")
            return
            
        # Pedir cantidad
        cantidad = simpledialog.askfloat(
            "Cantidad", 
            "Ingrese la cantidad necesaria:",
            parent=self.root,
            minvalue=0.1
        )
        
        if not cantidad:
            return
            
        nueva_relacion = ProductoIngrediente(
            id_producto=id_producto,
            id_ingrediente=id_ingrediente,
            cantidad=cantidad
        )
        
        self.db.add(nueva_relacion)
        self.db.commit()
        
        messagebox.showinfo("Éxito", "Relación agregada")
        self.actualizar_ingredientes_producto()
        self.actualizar_productos_ingrediente()

    def eliminar_relacion(self):
        # Se puede implementar seleccionando de cualquiera de las dos listas
        pass

    def cerrar(self):
        self.db.close()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = InventarioApp(root)
    root.mainloop()
