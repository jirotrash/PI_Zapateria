import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox
from database import SessionLocal, Clientes, Municipio
import tkinter as tk
import os
class ManagerClientes:
    def __init__(self, db):
        self.db = db
    def crear_cliente(self, nombre, ap, am, telefono, edad, direccion, id_municipio):
        nuevo_cliente = Clientes(nombre=nombre, ap=ap, am=am, telefono=telefono, edad=edad, direccion=direccion, id_municipio=id_municipio)
        self.db.add(nuevo_cliente)
        self.db.commit()
        self.db.refresh(nuevo_cliente)
        return nuevo_cliente
    def obtener_cliente_id(self, id_cliente):
        return self.db.query(Clientes).filter(Clientes.id_cliente == id_cliente).first()
    def actualizar_cliente(self, id_cliente, nombre, ap, am, telefono, edad, direccion, id_municipio):
        cliente = self.obtener_cliente_id(id_cliente)
        if cliente:
            cliente.nombre = nombre
            cliente.ap = ap
            cliente.am = am
            cliente.telefono = telefono
            cliente.edad = edad
            cliente.direccion = direccion
            cliente.id_municipio = id_municipio
            self.db.commit()
            self.db.refresh(cliente)
            return cliente
        return None
    def eliminar_cliente(self, id_cliente):
        cliente = self.obtener_cliente_id(id_cliente)
        if cliente:
            self.db.delete(cliente)
            self.db.commit()
            return True
        return False
    def obtener_todos_clientes(self):
        return self.db.query(Clientes).all()
    def obtener_municipios(self):
        return self.db.query(Municipio).all()

class ClientesTab:
    def __del__(self):
        try:
            self.db.close()
        except Exception:
            pass

    def __init__(self, parent):
        self.parent = parent
        self.db = SessionLocal()
        self.crud = ManagerClientes(self.db)

        # Frame principal
        main_frame = ttk.Frame(parent, padding=15)
        main_frame.pack(fill="both", expand=True)

        # Configura columnas para formulario y lista
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=2)
        main_frame.rowconfigure(1, weight=1)

        # Título centrado con imagen al lado
        style = ttk.Style()
        bg_color = style.lookup("TFrame", "background")

        titulo_frame = ttk.Frame(main_frame)
        titulo_frame.grid(row=0, column=0, columnspan=2, pady=(0, 15), sticky="ew")

        from PIL import Image, ImageTk, ImageOps
        ruta_base = os.path.dirname(os.path.abspath(__file__))
        ruta_img = os.path.join(ruta_base, "Resources", "clientes.png")
        imagen = Image.open(ruta_img).resize((90, 90))
        
        fondo = Image.new("RGBA", imagen.size, bg_color)
        imagen = Image.alpha_composite(fondo, imagen.convert("RGBA"))
        self.img_cliente = ImageTk.PhotoImage(imagen)
        ttk.Label(titulo_frame, image=self.img_cliente, background=bg_color).pack(side="left", padx=(0, 10))
        ttk.Label(titulo_frame, text="Gestión de Clientes", font=("Segoe UI", 16, "bold"), bootstyle="primary").pack(side="left")

        # Frame para formulario (izquierda)
        form_frame = ttk.Frame(main_frame)
        form_frame.grid(row=1, column=0, sticky="nw", padx=10, pady=10)

        # Frame para lista (derecha, alineado arriba)
        list_frame = ttk.Frame(main_frame)
        list_frame.grid(row=1, column=1, sticky="nw", padx=10, pady=10)


        # Fila 1
        ttk.Label(form_frame, text="ID Cliente:", bootstyle="secondary").grid(row=0, column=0, sticky="e", padx=2, pady=2)
        self.entry_id = ttk.Entry(form_frame, bootstyle="info", state="readonly", width=10, justify="center")
        self.entry_id.grid(row=0, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="Nombre:", bootstyle="secondary").grid(row=0, column=2, sticky="e", padx=2, pady=2)
        self.entry_nombre = ttk.Entry(form_frame, bootstyle="success", width=20)
        self.entry_nombre.grid(row=0, column=3, padx=2, pady=2)

        # Fila 2
        ttk.Label(form_frame, text="Apellido Paterno:", bootstyle="secondary").grid(row=1, column=0, sticky="e", padx=2, pady=2)
        self.entry_ap = ttk.Entry(form_frame, bootstyle="success", width=20)
        self.entry_ap.grid(row=1, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="Apellido Materno:", bootstyle="secondary").grid(row=1, column=2, sticky="e", padx=2, pady=2)
        self.entry_am = ttk.Entry(form_frame, bootstyle="success", width=20)
        self.entry_am.grid(row=1, column=3, padx=2, pady=2)

        # Fila 3
        ttk.Label(form_frame, text="Teléfono:", bootstyle="secondary").grid(row=2, column=0, sticky="e", padx=2, pady=2)
        self.entry_telefono = ttk.Entry(form_frame, bootstyle="info", width=15)
        self.entry_telefono.grid(row=2, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="Edad:", bootstyle="secondary").grid(row=2, column=2, sticky="e", padx=2, pady=2)
        self.entry_edad = ttk.Entry(form_frame, bootstyle="info", width=5)
        self.entry_edad.grid(row=2, column=3, padx=2, pady=2)

        # Fila 4
        ttk.Label(form_frame, text="Dirección:", bootstyle="secondary").grid(row=3, column=0, sticky="e", padx=2, pady=2)
        self.entry_direccion = ttk.Entry(form_frame, bootstyle="info", width=30)
        self.entry_direccion.grid(row=3, column=1, padx=2, pady=2, columnspan=3, sticky="ew")

        # Fila 5
        ttk.Label(form_frame, text="Municipio:", bootstyle="secondary").grid(row=4, column=0, sticky="e", padx=2, pady=2)
        self.combo_municipio = ttk.Combobox(form_frame, state="readonly", width=18, bootstyle="info")
        self.combo_municipio.grid(row=4, column=1, padx=2, pady=2)

        # Botones modernos
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=5, column=0, columnspan=4, pady=8)
        ttk.Button(btn_frame, text="Crear", command=self.crear_cliente, bootstyle="success-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Actualizar", command=self.actualizar_cliente, bootstyle="warning-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Eliminar", command=self.eliminar_cliente, bootstyle="danger-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Mostrar Todos", command=self.mostrar_todos, bootstyle="info-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Limpiar", command=self.limpiar, bootstyle="secondary-outline").pack(side="left", padx=5)

        # Listbox con Scrollbar a la derecha, en su propio frame
        self.lista_clientes = tk.Listbox(list_frame, width=90, height=18, font=("Segoe UI", 11))
        self.scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.lista_clientes.yview, bootstyle="info-round")
        self.lista_clientes.config(yscrollcommand=self.scrollbar.set)
        self.lista_clientes.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        self.lista_clientes.bind('<<ListboxSelect>>', self.seleccionar_cliente)

        main_frame.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)

        self.mostrar_todos()

    def cargar_municipios(self):
        # Cierra la sesión y crea una nueva para forzar municipios frescos
        try:
            self.db.close()
        except Exception:
            pass
        self.db = SessionLocal()
        self.crud = ManagerClientes(self.db)
        municipios = self.crud.obtener_municipios()
        self.municipios_dict = {m.nombre: m.id_municipio for m in municipios}
        self.combo_municipio['values'] = list(self.municipios_dict.keys())

    def crear_cliente(self):
        nombre = self.entry_nombre.get().strip()
        ap = self.entry_ap.get().strip()
        am = self.entry_am.get().strip()
        telefono = self.entry_telefono.get().strip()
        edad = self.entry_edad.get().strip()
        direccion = self.entry_direccion.get().strip()
        municipio_nombre = self.combo_municipio.get()
        if not (nombre and ap and am and telefono and edad and direccion and municipio_nombre):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        try:
            edad = int(edad)
        except ValueError:
            messagebox.showerror("Error", "Edad debe ser un número entero.")
            return
        # Refresca municipios antes de crear
        self.cargar_municipios()
        id_municipio = self.municipios_dict.get(municipio_nombre)
        if not id_municipio:
            messagebox.showerror("Error", "Municipio inválido.")
            return
        cliente = self.crud.crear_cliente(nombre, ap, am, telefono, edad, direccion, id_municipio)
        messagebox.showinfo("Éxito", f"Cliente creado: {cliente.nombre} {cliente.ap} {cliente.am}")
        self.limpiar()

    def actualizar_cliente(self):
        id_cliente = self.entry_id.get().strip()
        nombre = self.entry_nombre.get().strip()
        ap = self.entry_ap.get().strip()
        am = self.entry_am.get().strip()
        telefono = self.entry_telefono.get().strip()
        edad = self.entry_edad.get().strip()
        direccion = self.entry_direccion.get().strip()
        municipio_nombre = self.combo_municipio.get()
        if not (id_cliente and nombre and ap and am and telefono and edad and direccion and municipio_nombre):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        try:
            id_cliente = int(id_cliente)
            edad = int(edad)
        except ValueError:
            messagebox.showerror("Error", "ID y Edad deben ser números enteros.")
            return
        id_municipio = self.municipios_dict.get(municipio_nombre)
        if not id_municipio:
            messagebox.showerror("Error", "Municipio inválido.")
            return
        actualizado = self.crud.actualizar_cliente(id_cliente, nombre, ap, am, telefono, edad, direccion, id_municipio)
        if actualizado:
            messagebox.showinfo("Actualizado", f"Cliente actualizado: {actualizado.nombre} {actualizado.ap} {actualizado.am}")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Cliente no encontrado.")

    def eliminar_cliente(self):
        id_cliente = self.entry_id.get().strip()
        if not id_cliente:
            messagebox.showwarning("Error", "Seleccione un cliente de la lista para eliminar.")
            return
        try:
            id_cliente = int(id_cliente)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser un número entero.")
            return
        eliminado = self.crud.eliminar_cliente(id_cliente)
        if eliminado:
            messagebox.showinfo("Eliminado", "Cliente eliminado correctamente.")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Cliente no encontrado.")

    def mostrar_todos(self):
        # Cierra la sesión y crea una nueva para forzar datos frescos
        try:
            self.db.close()
        except Exception:
            pass
        self.db = SessionLocal()
        self.crud = ManagerClientes(self.db)
        self.lista_clientes.delete(0, tk.END)
        clientes = self.crud.obtener_todos_clientes()
        for c in clientes:
            municipio = c.municipio.nombre if hasattr(c, 'municipio') and c.municipio else c.id_municipio
            self.lista_clientes.insert(tk.END, f"ID: {c.id_cliente} | {c.nombre} {c.ap} {c.am} | Tel: {c.telefono} | Edad: {c.edad} | Dir: {c.direccion} | Municipio: {municipio}")

    def seleccionar_cliente(self, event):
        if not self.lista_clientes.curselection():
            return
        index = self.lista_clientes.curselection()[0]
        clientes = self.crud.obtener_todos_clientes()
        cliente = clientes[index]
        self.set_entry(self.entry_id, str(cliente.id_cliente))
        self.set_entry(self.entry_nombre, cliente.nombre)
        self.set_entry(self.entry_ap, cliente.ap)
        self.set_entry(self.entry_am, cliente.am)
        self.set_entry(self.entry_telefono, cliente.telefono)
        self.set_entry(self.entry_edad, str(cliente.edad))
        self.set_entry(self.entry_direccion, cliente.direccion)
        if hasattr(cliente, 'municipio') and cliente.municipio:
            self.combo_municipio.set(cliente.municipio.nombre)
        else:
            self.combo_municipio.set('')

    def set_entry(self, entry, value):
        entry.configure(state="normal")
        entry.delete(0, tk.END)
        entry.insert(0, value)
        if entry == self.entry_id:
            entry.configure(state="readonly")

    def limpiar(self):
        self.set_entry(self.entry_id, "")
        self.set_entry(self.entry_nombre, "")
        self.set_entry(self.entry_ap, "")
        self.set_entry(self.entry_am, "")
        self.set_entry(self.entry_telefono, "")
        self.set_entry(self.entry_edad, "")
        self.set_entry(self.entry_direccion, "")
        self.combo_municipio.set('')
        self.lista_clientes.selection_clear(0, tk.END)
        self.mostrar_todos()

    def cerrar(self):
        self.db.close()
