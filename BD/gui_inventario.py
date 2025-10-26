class InventarioApp:
    def __del__(self):
        try:
            self.db.close()
        except Exception:
            pass  # Puede que ya esté cerrada o no inicializada
    def __init__(self, root):
        self.root = root
        # Eliminar las siguientes líneas para compatibilidad con tabs:
        # self.root.title("Gestión de Inventario")
        # self.root.geometry("800x500")
        self.db = SessionLocal()

        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.tab_inventario = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_inventario, text="Inventario")

        self.configurar_pestaña_inventario()
        self.cargar_datos_inventario()

        # Solo registrar protocolo si es ventana principal
        if hasattr(self.root, 'protocol'):
            self.root.protocol("WM_DELETE_WINDOW", self.cerrar)

    def configurar_pestaña_inventario(self):
        frame = ttk.Frame(self.tab_inventario)
        frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        frame_form = ttk.LabelFrame(frame, text="Detalles de Inventario")
        frame_form.pack(fill=tk.X, padx=5, pady=5)

        ttk.Label(frame_form, text="ID:").grid(row=0, column=0, sticky="e", padx=5, pady=5)
        self.inv_id = ttk.Entry(frame_form, width=10, state="readonly")
        self.inv_id.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(frame_form, text="Producto:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.combo_producto = ttk.Combobox(frame_form, state="readonly", width=30)
        self.combo_producto.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(frame_form, text="Cantidad Mínima:").grid(row=2, column=0, sticky="e", padx=5, pady=5)
        self.inv_cantmin = ttk.Entry(frame_form, width=15)
        self.inv_cantmin.grid(row=2, column=1, padx=5, pady=5)

        ttk.Label(frame_form, text="Cantidad Máxima:").grid(row=3, column=0, sticky="e", padx=5, pady=5)
        self.inv_cantmax = ttk.Entry(frame_form, width=15)
        self.inv_cantmax.grid(row=3, column=1, padx=5, pady=5)

        frame_botones = ttk.Frame(frame_form)
        frame_botones.grid(row=4, column=0, columnspan=2, pady=10)

        self.btn_crear = ttk.Button(frame_botones, text="Crear", command=self.crear_inventario)
        self.btn_crear.pack(side=tk.LEFT, padx=5)
        self.btn_actualizar = ttk.Button(frame_botones, text="Actualizar", command=self.actualizar_inventario)
        self.btn_actualizar.pack(side=tk.LEFT, padx=5)
        self.btn_eliminar = ttk.Button(frame_botones, text="Eliminar", command=self.eliminar_inventario)
        self.btn_eliminar.pack(side=tk.LEFT, padx=5)
        self.btn_limpiar = ttk.Button(frame_botones, text="Limpiar", command=self.limpiar_formulario)
        self.btn_limpiar.pack(side=tk.LEFT, padx=5)

        frame_lista = ttk.LabelFrame(frame, text="Lista de Inventario")
        frame_lista.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        columns = ("id", "producto", "minima", "maxima")
        self.tree_inventario = ttk.Treeview(
            frame_lista,
            columns=columns,
            show="headings",
            selectmode="browse"
        )
        self.tree_inventario.heading("id", text="ID")
        self.tree_inventario.heading("producto", text="Producto")
        self.tree_inventario.heading("minima", text="Cantidad Mínima")
        self.tree_inventario.heading("maxima", text="Cantidad Máxima")
        self.tree_inventario.column("id", width=50, anchor=tk.CENTER)
        self.tree_inventario.column("producto", width=200)
        self.tree_inventario.column("minima", width=100, anchor=tk.E)
        self.tree_inventario.column("maxima", width=100, anchor=tk.E)

        scroll = ttk.Scrollbar(frame_lista, orient=tk.VERTICAL, command=self.tree_inventario.yview)
        self.tree_inventario.configure(yscroll=scroll.set)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree_inventario.pack(fill=tk.BOTH, expand=True)

        self.tree_inventario.bind("<<TreeviewSelect>>", self.seleccionar_inventario)

    def cargar_datos_inventario(self):
        productos = self.db.query(Productos).all()
        self.productos_dict = {p.nombre: p.id_producto for p in productos}
        self.combo_producto['values'] = list(self.productos_dict.keys())

        self.tree_inventario.delete(*self.tree_inventario.get_children())
        inventarios = self.db.query(Inventario).all()
        for inv in inventarios:
            producto = inv.producto.nombre if hasattr(inv, 'producto') and inv.producto else inv.id_producto
            self.tree_inventario.insert("", tk.END, values=(
                inv.id_inventario,
                producto,
                inv.cantminima,
                inv.cantmaxima
            ))

    def seleccionar_inventario(self, event):
        seleccion = self.tree_inventario.selection()
        if not seleccion:
            return
        item = self.tree_inventario.item(seleccion[0])
        self.inv_id.config(state="normal")
        self.inv_id.delete(0, tk.END)
        self.inv_id.insert(0, item['values'][0])
        self.inv_id.config(state="readonly")
        self.combo_producto.set(item['values'][1])
        self.inv_cantmin.delete(0, tk.END)
        self.inv_cantmin.insert(0, item['values'][2])
        self.inv_cantmax.delete(0, tk.END)
        self.inv_cantmax.insert(0, item['values'][3])

    def crear_inventario(self):
        producto_nombre = self.combo_producto.get()
        cantmin = self.inv_cantmin.get().strip()
        cantmax = self.inv_cantmax.get().strip()
        if not (producto_nombre and cantmin and cantmax):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        try:
            cantmin = float(cantmin)
            cantmax = float(cantmax)
        except ValueError:
            messagebox.showerror("Error", "Las cantidades deben ser números.")
            return
        id_producto = self.productos_dict.get(producto_nombre)
        if not id_producto:
            messagebox.showerror("Error", "Producto inválido.")
            return
        nuevo = Inventario(id_producto=id_producto, cantminima=cantmin, cantmaxima=cantmax)
        self.db.add(nuevo)
        self.db.commit()
        self.db.refresh(nuevo)
        messagebox.showinfo("Éxito", f"Inventario creado para producto: {producto_nombre}")
        self.limpiar_formulario()
        self.cargar_datos_inventario()

    def actualizar_inventario(self):
        id_inventario = self.inv_id.get().strip()
        producto_nombre = self.combo_producto.get()
        cantmin = self.inv_cantmin.get().strip()
        cantmax = self.inv_cantmax.get().strip()
        if not (id_inventario and producto_nombre and cantmin and cantmax):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        try:
            id_inventario = int(id_inventario)
            cantmin = float(cantmin)
            cantmax = float(cantmax)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser entero y cantidades deben ser números.")
            return
        id_producto = self.productos_dict.get(producto_nombre)
        if not id_producto:
            messagebox.showerror("Error", "Producto inválido.")
            return
        inv = self.db.query(Inventario).get(id_inventario)
        if inv:
            inv.id_producto = id_producto
            inv.cantminima = cantmin
            inv.cantmaxima = cantmax
            self.db.commit()
            self.db.refresh(inv)
            messagebox.showinfo("Actualizado", f"Inventario actualizado para producto: {producto_nombre}")
            self.limpiar_formulario()
            self.cargar_datos_inventario()
        else:
            messagebox.showwarning("No encontrado", "Inventario no encontrado.")

    def eliminar_inventario(self):
        id_inventario = self.inv_id.get().strip()
        if not id_inventario:
            messagebox.showwarning("Error", "Seleccione un inventario primero.")
            return
        try:
            id_inventario = int(id_inventario)
        except ValueError:
            messagebox.showerror("Error", "ID inválido.")
            return
        inv = self.db.query(Inventario).get(id_inventario)
        if inv:
            if messagebox.askyesno("Confirmar", f"¿Eliminar inventario de producto {inv.id_producto}?"):
                self.db.delete(inv)
                self.db.commit()
                messagebox.showinfo("Éxito", "Inventario eliminado")
                self.limpiar_formulario()
                self.cargar_datos_inventario()
        else:
            messagebox.showwarning("No encontrado", "Inventario no encontrado.")

    def limpiar_formulario(self):
        self.inv_id.config(state="normal")
        self.inv_id.delete(0, tk.END)
        self.inv_id.config(state="readonly")
        self.combo_producto.set('')
        self.inv_cantmin.delete(0, tk.END)
        self.inv_cantmax.delete(0, tk.END)
        self.tree_inventario.selection_remove(self.tree_inventario.selection())

    def cerrar(self):
        self.db.close()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = InventarioApp(root)
    root.mainloop()

import tkinter as tk
from tkinter import ttk, messagebox
from database import SessionLocal, Inventario, Productos

class ManagerInventario:
    def __init__(self, db):
        self.db = db
    def crear_inventario(self, id_producto, cantminima, cantmaxima):
        nuevo_inventario = Inventario(id_producto=id_producto, cantminima=cantminima, cantmaxima=cantmaxima)
        self.db.add(nuevo_inventario)
        self.db.commit()
        self.db.refresh(nuevo_inventario)
        return nuevo_inventario
    def obtener_inventario_id(self, id_inventario):
        return self.db.query(Inventario).filter(Inventario.id_inventario == id_inventario).first()
    def actualizar_inventario(self, id_inventario, id_producto, cantminima, cantmaxima):
        inventario = self.obtener_inventario_id(id_inventario)
        if inventario:
            inventario.id_producto = id_producto
            inventario.cantminima = cantminima
            inventario.cantmaxima = cantmaxima
            self.db.commit()
            self.db.refresh(inventario)
            return inventario
        return None
    def eliminar_inventario(self, id_inventario):
        inventario = self.obtener_inventario_id(id_inventario)
        if inventario:
            self.db.delete(inventario)
            self.db.commit()
            return True
        return False
    def obtener_todos_inventarios(self):
        return self.db.query(Inventario).all()
    def obtener_productos(self):
        return self.db.query(Productos).all()

class InventarioTab:
    def __del__(self):
        try:
            self.db.close()
        except Exception:
            pass
    def __init__(self, parent):
        self.parent = parent
        self.db = SessionLocal()
        self.crud = ManagerInventario(self.db)

        self.label_id = tk.Label(parent, text="ID Inventario:")
        self.entry_id = tk.Entry(parent, state="readonly", width=10)
        self.label_producto = tk.Label(parent, text="Producto:")
        self.combo_producto = ttk.Combobox(parent, state="readonly", width=18)
        self.label_cantmin = tk.Label(parent, text="Cantidad Mínima:")
        self.entry_cantmin = tk.Entry(parent, width=10)
        self.label_cantmax = tk.Label(parent, text="Cantidad Máxima:")
        self.entry_cantmax = tk.Entry(parent, width=10)
        self.cargar_productos()

        self.boton_crear = tk.Button(parent, text="Crear", command=self.crear_inventario, width=12)
        self.boton_actualizar = tk.Button(parent, text="Actualizar", command=self.actualizar_inventario, width=12)
        self.boton_eliminar = tk.Button(parent, text="Eliminar", command=self.eliminar_inventario, width=12)
        self.boton_todos = tk.Button(parent, text="Mostrar Todos", command=self.mostrar_todos, width=12)
        self.boton_limpiar = tk.Button(parent, text="Limpiar", command=self.limpiar, width=12)

        self.lista_inventario = tk.Listbox(parent, width=90, height=12)
        self.lista_inventario.bind('<<ListboxSelect>>', self.seleccionar_inventario)

        # Layout
        self.label_id.grid(row=0, column=0, sticky="e", padx=2, pady=2)
        self.entry_id.grid(row=0, column=1, padx=2, pady=2)
        self.label_producto.grid(row=1, column=0, sticky="e", padx=2, pady=2)
        self.combo_producto.grid(row=1, column=1, padx=2, pady=2)
        self.label_cantmin.grid(row=2, column=0, sticky="e", padx=2, pady=2)
        self.entry_cantmin.grid(row=2, column=1, padx=2, pady=2)
        self.label_cantmax.grid(row=2, column=2, sticky="e", padx=2, pady=2)
        self.entry_cantmax.grid(row=2, column=3, padx=2, pady=2)
        self.boton_crear.grid(row=3, column=0, pady=8)
        self.boton_actualizar.grid(row=3, column=1, pady=8)
        self.boton_eliminar.grid(row=3, column=2, pady=8)
        self.boton_todos.grid(row=3, column=3, pady=8)
        self.boton_limpiar.grid(row=3, column=4, pady=8)
        self.lista_inventario.grid(row=4, column=0, columnspan=5, padx=5, pady=10)

        self.mostrar_todos()

    def cargar_productos(self):
        productos = self.crud.obtener_productos()
        self.productos_dict = {p.nombre: p.id_producto for p in productos}
        self.combo_producto['values'] = list(self.productos_dict.keys())

    def crear_inventario(self):
        producto_nombre = self.combo_producto.get()
        cantmin = self.entry_cantmin.get().strip()
        cantmax = self.entry_cantmax.get().strip()
        if not (producto_nombre and cantmin and cantmax):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        try:
            cantmin = float(cantmin)
            cantmax = float(cantmax)
        except ValueError:
            messagebox.showerror("Error", "Las cantidades deben ser números.")
            return
        id_producto = self.productos_dict.get(producto_nombre)
        if not id_producto:
            messagebox.showerror("Error", "Producto inválido.")
            return
        inventario = self.crud.crear_inventario(id_producto, cantmin, cantmax)
        messagebox.showinfo("Éxito", f"Inventario creado para producto: {producto_nombre}")
        self.limpiar()

    def actualizar_inventario(self):
        id_inventario = self.entry_id.get().strip()
        producto_nombre = self.combo_producto.get()
        cantmin = self.entry_cantmin.get().strip()
        cantmax = self.entry_cantmax.get().strip()
        if not (id_inventario and producto_nombre and cantmin and cantmax):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        try:
            id_inventario = int(id_inventario)
            cantmin = float(cantmin)
            cantmax = float(cantmax)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser entero y cantidades deben ser números.")
            return
        id_producto = self.productos_dict.get(producto_nombre)
        if not id_producto:
            messagebox.showerror("Error", "Producto inválido.")
            return
        actualizado = self.crud.actualizar_inventario(id_inventario, id_producto, cantmin, cantmax)
        if actualizado:
            messagebox.showinfo("Actualizado", f"Inventario actualizado para producto: {producto_nombre}")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Inventario no encontrado.")

    def eliminar_inventario(self):
        id_inventario = self.entry_id.get().strip()
        if not id_inventario:
            messagebox.showwarning("Error", "Seleccione un inventario de la lista para eliminar.")
            return
        try:
            id_inventario = int(id_inventario)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser un número entero.")
            return
        eliminado = self.crud.eliminar_inventario(id_inventario)
        if eliminado:
            messagebox.showinfo("Eliminado", "Inventario eliminado correctamente.")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Inventario no encontrado.")

    def mostrar_todos(self):
        self.lista_inventario.delete(0, tk.END)
        inventarios = self.crud.obtener_todos_inventarios()
        for inv in inventarios:
            producto = inv.producto.nombre if hasattr(inv, 'producto') and inv.producto else inv.id_producto
            self.lista_inventario.insert(tk.END, f"ID: {inv.id_inventario} | Producto: {producto} | Min: {inv.cantminima} | Max: {inv.cantmaxima}")

    def seleccionar_inventario(self, event):
        if not self.lista_inventario.curselection():
            return
        index = self.lista_inventario.curselection()[0]
        inventarios = self.crud.obtener_todos_inventarios()
        inv = inventarios[index]
        self.set_entry(self.entry_id, str(inv.id_inventario))
        if hasattr(inv, 'producto') and inv.producto:
            self.combo_producto.set(inv.producto.nombre)
        else:
            self.combo_producto.set('')
        self.set_entry(self.entry_cantmin, str(inv.cantminima))
        self.set_entry(self.entry_cantmax, str(inv.cantmaxima))

    def set_entry(self, entry, value):
        entry.configure(state="normal")
        entry.delete(0, tk.END)
        entry.insert(0, value)
        if entry == self.entry_id:
            entry.configure(state="readonly")

    def limpiar(self):
        self.set_entry(self.entry_id, "")
        self.combo_producto.set('')
        self.set_entry(self.entry_cantmin, "")
        self.set_entry(self.entry_cantmax, "")
        self.lista_inventario.selection_clear(0, tk.END)
        self.mostrar_todos()

    def cerrar(self):
        self.db.close()
