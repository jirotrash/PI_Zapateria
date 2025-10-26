import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox
from database import SessionLocal, Provedores, Municipio, MateriaPrima
import tkinter as tk

class ManagerProvedores:
    def __init__(self, db):
        self.db = db
    def crear_provedores(self, nombre, telefono, direccion, id_municipio, id_matprima):
        nuevo_provedores = Provedores(nombre=nombre, telefono=telefono, direccion=direccion,
                                    id_municipio=id_municipio, id_matprima=id_matprima)
        self.db.add(nuevo_provedores)
        self.db.commit()
        self.db.refresh(nuevo_provedores)
        return nuevo_provedores
    def obtener_provedores_id(self, id_provedor):
        return self.db.query(Provedores).filter(Provedores.id_provedor == id_provedor).first()
    def actualizar_provedores(self, id_provedor, nombre, telefono, direccion, id_municipio, id_matprima):
        provedores = self.db.query(Provedores).filter(Provedores.id_provedor == id_provedor).first()
        if provedores:
            provedores.nombre = nombre
            provedores.telefono = telefono
            provedores.direccion = direccion
            provedores.id_municipio = id_municipio
            provedores.id_matprima = id_matprima
            self.db.commit()
            self.db.refresh(provedores)
            return provedores
        return None
    def eliminar_provedores(self, id_provedor):
        provedores = self.db.query(Provedores).filter(Provedores.id_provedor == id_provedor).first()
        if provedores:
            self.db.delete(provedores)
            self.db.commit()
            return True
        return False
    def obtener_todos_provedores(self):
        return self.db.query(Provedores).all()
    def obtener_municipios(self):
        return self.db.query(Municipio).all()
    def obtener_materias_primas(self):
        return self.db.query(MateriaPrima).all()

class ProvedoresTab:
    def __del__(self):
        try:
            self.db.close()
        except Exception:
            pass

    def __init__(self, parent):
        self.parent = parent
        self.db = SessionLocal()
        self.crud = ManagerProvedores(self.db)

        # Frame principal
        main_frame = ttk.Frame(parent, padding=15)
        main_frame.pack(fill="both", expand=True)

        # Configura columnas para formulario y lista
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=2)
        main_frame.rowconfigure(1, weight=1)

        # Título centrado
        ttk.Label(main_frame, text="Gestión de Proveedores", font=("Segoe UI", 16, "bold"), bootstyle="primary")\
            .grid(row=0, column=0, columnspan=2, pady=(0, 15), sticky="ew")

        # Frame para formulario (izquierda)
        form_frame = ttk.Frame(main_frame)
        form_frame.grid(row=1, column=0, sticky="nw", padx=10, pady=10)

        # Frame para lista (derecha, alineado arriba)
        list_frame = ttk.Frame(main_frame)
        list_frame.grid(row=1, column=1, sticky="nw", padx=10, pady=10)

        # Fila 1
        ttk.Label(form_frame, text="ID Proveedor:", bootstyle="secondary").grid(row=0, column=0, sticky="e", padx=2, pady=2)
        self.entry_id = ttk.Entry(form_frame, bootstyle="info", state="readonly", width=10, justify="center")
        self.entry_id.grid(row=0, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="Nombre:", bootstyle="secondary").grid(row=0, column=2, sticky="e", padx=2, pady=2)
        self.entry_nombre = ttk.Entry(form_frame, bootstyle="success", width=20)
        self.entry_nombre.grid(row=0, column=3, padx=2, pady=2)

        # Fila 2
        ttk.Label(form_frame, text="Teléfono:", bootstyle="secondary").grid(row=1, column=0, sticky="e", padx=2, pady=2)
        self.entry_telefono = ttk.Entry(form_frame, bootstyle="info", width=15)
        self.entry_telefono.grid(row=1, column=1, padx=2, pady=2)

        # Fila 3
        ttk.Label(form_frame, text="Municipio:", bootstyle="secondary").grid(row=2, column=0, sticky="e", padx=2, pady=2)
        self.combo_municipio = ttk.Combobox(form_frame, state="readonly", width=18, bootstyle="info")
        self.combo_municipio.grid(row=2, column=1, padx=2, pady=2)
        ttk.Label(form_frame, text="Materia Prima:", bootstyle="secondary").grid(row=2, column=2, sticky="e", padx=2, pady=2)
        self.combo_matprima = ttk.Combobox(form_frame, state="readonly", width=18, bootstyle="info")
        self.combo_matprima.grid(row=2, column=3, padx=2, pady=2)
        ttk.Button(form_frame, text="🔄️", width=2, command=self.cargar_materias_primas, bootstyle="info-outline").grid(row=2, column=4, padx=2, pady=2)

        # Fila 4 (Dirección ocupa toda la fila, debajo de municipio y materia prima)
        ttk.Label(form_frame, text="Dirección:", bootstyle="secondary").grid(row=3, column=0, sticky="e", padx=2, pady=2)
        self.entry_direccion = ttk.Entry(form_frame, bootstyle="info", width=30)
        self.entry_direccion.grid(row=3, column=1, columnspan=3, padx=2, pady=2, sticky="ew")

        self.cargar_municipios()
        self.cargar_materias_primas()

        # Botones modernos alineados horizontalmente
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=4, column=0, columnspan=4, pady=8)
        ttk.Button(btn_frame, text="Crear", command=self.crear_provedor, bootstyle="success-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Actualizar", command=self.actualizar_provedor, bootstyle="warning-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Eliminar", command=self.eliminar_provedor, bootstyle="danger-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Mostrar Todos", command=self.mostrar_todos, bootstyle="info-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Limpiar", command=self.limpiar, bootstyle="secondary-outline").pack(side="left", padx=5)

        # Listbox con Scrollbar justo debajo del formulario y botones (pegada, no tan abajo)
        listbox_frame = ttk.Frame(main_frame)
        listbox_frame.grid(row=2, column=0, columnspan=2, sticky="ew", padx=10, pady=(0, 5))
        self.lista_provedores = tk.Listbox(
            listbox_frame,
            width=110,
            height=10,
            font=("Segoe UI", 11),
            borderwidth=0,
            highlightthickness=1,
            relief="flat",
            selectbackground="#0d6efd",
            selectforeground="#ffffff"
        )
        self.scrollbar = ttk.Scrollbar(
            listbox_frame,
            orient="vertical",
            command=self.lista_provedores.yview,
            bootstyle="info-round"
        )
        self.lista_provedores.config(yscrollcommand=self.scrollbar.set)
        self.lista_provedores.pack(side="left", fill="both", expand=True, padx=(0, 2), pady=2)
        self.scrollbar.pack(side="right", fill="y", pady=2)
        self.lista_provedores.bind('<<ListboxSelect>>', self.seleccionar_provedor)

        self.mostrar_todos()

    def cargar_municipios(self):
        # Cierra la sesión y crea una nueva para forzar municipios frescos
        try:
            self.db.close()
        except Exception:
            pass
        self.db = SessionLocal()
        self.crud = ManagerProvedores(self.db)
        municipios = self.crud.obtener_municipios()
        self.municipios_dict = {m.nombre: m.id_municipio for m in municipios}
        self.combo_municipio['values'] = list(self.municipios_dict.keys())

    def cargar_materias_primas(self):
        materias = self.crud.obtener_materias_primas()
        self.matprima_dict = {m.nombre: m.id_matprima for m in materias}
        self.combo_matprima['values'] = list(self.matprima_dict.keys())

    def crear_provedor(self):
        nombre = self.entry_nombre.get().strip()
        telefono = self.entry_telefono.get().strip()
        direccion = self.entry_direccion.get().strip()
        municipio_nombre = self.combo_municipio.get()
        matprima_nombre = self.combo_matprima.get()
        if not (nombre and telefono and direccion and municipio_nombre and matprima_nombre):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        # Refresca municipios antes de crear
        self.cargar_municipios()
        id_municipio = self.municipios_dict.get(municipio_nombre)
        id_matprima = self.matprima_dict.get(matprima_nombre)
        if not id_municipio or not id_matprima:
            messagebox.showerror("Error", "Municipio o Materia Prima inválidos.")
            return
        provedor = self.crud.crear_provedores(nombre, telefono, direccion, id_municipio, id_matprima)
        messagebox.showinfo("Éxito", f"Proveedor creado: {provedor.nombre}")
        self.limpiar()

    def actualizar_provedor(self):
        id_provedor = self.entry_id.get().strip()
        nombre = self.entry_nombre.get().strip()
        telefono = self.entry_telefono.get().strip()
        direccion = self.entry_direccion.get().strip()
        municipio_nombre = self.combo_municipio.get()
        matprima_nombre = self.combo_matprima.get()
        if not (id_provedor and nombre and telefono and direccion and municipio_nombre and matprima_nombre):
            messagebox.showwarning("Error", "Todos los campos son obligatorios.")
            return
        try:
            id_provedor = int(id_provedor)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser un número entero.")
            return
        id_municipio = self.municipios_dict.get(municipio_nombre)
        id_matprima = self.matprima_dict.get(matprima_nombre)
        if not id_municipio or not id_matprima:
            messagebox.showerror("Error", "Municipio o Materia Prima inválidos.")
            return
        actualizado = self.crud.actualizar_provedores(id_provedor, nombre, telefono, direccion, id_municipio, id_matprima)
        if actualizado:
            messagebox.showinfo("Actualizado", f"Proveedor actualizado: {actualizado.nombre}")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Proveedor no encontrado.")

    def eliminar_provedor(self):
        id_provedor = self.entry_id.get().strip()
        if not id_provedor:
            messagebox.showwarning("Error", "Seleccione un proveedor de la lista para eliminar.")
            return
        try:
            id_provedor = int(id_provedor)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser un número entero.")
            return
        eliminado = self.crud.eliminar_provedores(id_provedor)
        if eliminado:
            messagebox.showinfo("Eliminado", "Proveedor eliminado correctamente.")
            self.limpiar()
        else:
            messagebox.showwarning("No encontrado", "Proveedor no encontrado.")

    def mostrar_todos(self):
        # Cierra la sesión y crea una nueva para forzar datos frescos
        try:
            self.db.close()
        except Exception:
            pass
        self.db = SessionLocal()
        self.crud = ManagerProvedores(self.db)
        self.lista_provedores.delete(0, tk.END)
        provedores = self.crud.obtener_todos_provedores()
        for p in provedores:
            municipio = p.municipio.nombre if hasattr(p, 'municipio') and p.municipio else p.id_municipio
            matprima = p.materiaprima.nombre if hasattr(p, 'materiaprima') and p.materiaprima else p.id_matprima
            self.lista_provedores.insert(tk.END, f"ID: {p.id_provedor} | {p.nombre} | Tel: {p.telefono} | Dir: {p.direccion} | Municipio: {municipio} | Materia Prima: {matprima}")

    def seleccionar_provedor(self, event):
        if not self.lista_provedores.curselection():
            return
        index = self.lista_provedores.curselection()[0]
        provedores = self.crud.obtener_todos_provedores()
        provedor = provedores[index]
        self.set_entry(self.entry_id, str(provedor.id_provedor))
        self.set_entry(self.entry_nombre, provedor.nombre)
        self.set_entry(self.entry_telefono, provedor.telefono)
        self.set_entry(self.entry_direccion, provedor.direccion)
        if hasattr(provedor, 'municipio') and provedor.municipio:
            self.combo_municipio.set(provedor.municipio.nombre)
        else:
            self.combo_municipio.set('')
        if hasattr(provedor, 'materiaprima') and provedor.materiaprima:
            self.combo_matprima.set(provedor.materiaprima.nombre)
        else:
            self.combo_matprima.set('')

    def set_entry(self, entry, value):
        entry.configure(state="normal")
        entry.delete(0, tk.END)
        entry.insert(0, value)
        if entry == self.entry_id:
            entry.configure(state="readonly")

    def limpiar(self):
        self.set_entry(self.entry_id, "")
        self.set_entry(self.entry_nombre, "")
        self.set_entry(self.entry_telefono, "")
        self.set_entry(self.entry_direccion, "")
        self.combo_municipio.set('')
        self.combo_matprima.set('')
        self.lista_provedores.selection_clear(0, tk.END)
        self.mostrar_todos()

    def cerrar(self):
        self.db.close()
