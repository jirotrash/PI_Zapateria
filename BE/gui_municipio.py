import ttkbootstrap as ttk
from ttkbootstrap.constants import *
import tkinter as tk
from tkinter import messagebox
from database import SessionLocal, Municipio, Estado

class ManagerMunicipio:
    def __init__(self, db) -> None:
        self.db = db
    def crear_municipio(self, nombre: str, id_estado: int):
        nuevo_municipio = Municipio(nombre=nombre, id_estado=id_estado)
        self.db.add(nuevo_municipio)
        self.db.commit()
        self.db.refresh(nuevo_municipio)
        return nuevo_municipio
    def obtener_municipio_por_id(self, municipio_id: int):
        return self.db.query(Municipio).filter(Municipio.id_municipio == municipio_id).first()
    def actualizar_municipio(self, municipio_id: int, nuevo_nombre: str, nuevo_estado: int):
        municipio = self.obtener_municipio_por_id(municipio_id)
        if municipio:
            municipio.nombre = nuevo_nombre
            municipio.id_estado = nuevo_estado
            self.db.commit()
            self.db.refresh(municipio)
            return municipio
    def eliminar_municipio(self, municipio_id: int):
        municipio = self.obtener_municipio_por_id(municipio_id)
        if municipio:
            self.db.delete(municipio)
            self.db.commit()
            return municipio
    def obtener_todos_los_municipios(self):
        return self.db.query(Municipio).all()
    def obtener_estados(self):
        return self.db.query(Estado).all()

class MunicipioTab:
    def __del__(self):
        try:
            self.db.close()
        except Exception:
            pass

    def __init__(self, parent):
        self.parent = parent
        self.db = SessionLocal()
        self.crud = ManagerMunicipio(self.db)

        # Frame principal con padding
        main_frame = ttk.Frame(parent, padding=15)
        main_frame.pack(fill="both", expand=True)

        # Título
        ttk.Label(main_frame, text="Gestión de Municipios", font=("Segoe UI", 16, "bold"), bootstyle="primary").grid(row=0, column=0, columnspan=4, pady=(0, 15))

        # ID Municipio
        ttk.Label(main_frame, text="ID Municipio:", bootstyle="secondary").grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.entry_id = ttk.Entry(main_frame, bootstyle="info", state="readonly", width=12)
        self.entry_id.grid(row=1, column=1, padx=5, pady=5, sticky="w")

        # Nombre Municipio
        ttk.Label(main_frame, text="Nombre:", bootstyle="secondary").grid(row=2, column=0, sticky="e", padx=5, pady=5)
        self.entry_nombre = ttk.Entry(main_frame, bootstyle="success", width=25)
        self.entry_nombre.grid(row=2, column=1, padx=5, pady=5, sticky="w")

        # Estado (Combobox)
        ttk.Label(main_frame, text="Estado:", bootstyle="secondary").grid(row=3, column=0, sticky="e", padx=5, pady=5)
        self.combo_estado = ttk.Combobox(main_frame, bootstyle="info", state="readonly", width=22)
        self.combo_estado.grid(row=3, column=1, padx=5, pady=5, sticky="w")
        self.cargar_estados()

        # Botón Refrescar
        ttk.Button(main_frame, text="Refrescar Estados", command=self.cargar_estados, bootstyle="info-outline").grid(row=3, column=2, padx=5, pady=5)

        # Botones de acción
        btn_frame = ttk.Frame(main_frame)
        btn_frame.grid(row=4, column=0, columnspan=4, pady=10, sticky="ew")
        ttk.Button(btn_frame, text="Crear", command=self.crear_municipio, bootstyle="success-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Actualizar", command=self.actualizar_municipio, bootstyle="warning-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Eliminar", command=self.eliminar_municipio, bootstyle="danger-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Mostrar Todos", command=self.mostrar_todos, bootstyle="info-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Limpiar", command=self.limpiar, bootstyle="secondary-outline").pack(side="left", padx=5)

        # Listbox con Scrollbar
        list_frame = ttk.Frame(main_frame)
        list_frame.grid(row=5, column=0, columnspan=4, pady=10, sticky="nsew")
        self.lista_municipios = tk.Listbox(list_frame, width=55, font=("Segoe UI", 11))
        self.scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.lista_municipios.yview, bootstyle="info-round")
        self.lista_municipios.config(yscrollcommand=self.scrollbar.set)
        self.lista_municipios.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        self.lista_municipios.bind('<<ListboxSelect>>', self.seleccionar_municipio)

        # Barra de progreso (oculta por defecto)
        self.progress = ttk.Progressbar(main_frame, mode="determinate", length=200, maximum=100, bootstyle="info-striped")
        self.progress.grid(row=6, column=0, columnspan=4, pady=5)
        self.progress.grid_remove()

        # Expande el listbox al crecer la ventana
        main_frame.rowconfigure(5, weight=1)
        main_frame.columnconfigure(1, weight=1)

        self.mostrar_todos()

    def cargar_estados(self):
        # Cierra la sesión y crea una nueva para forzar datos frescos
        try:
            self.db.close()
        except Exception:
            pass
        self.db = SessionLocal()
        self.crud = ManagerMunicipio(self.db)
        estados = self.crud.obtener_estados()
        self.estados_dict = {estado.nombre: estado.id_estado for estado in estados}
        current = self.combo_estado.get()
        self.combo_estado.set('')
        self.combo_estado['values'] = list(self.estados_dict.keys())
        if current in self.estados_dict:
            self.combo_estado.set(current)
        else:
            self.combo_estado.set('')

    def crear_municipio(self):
        self.cargar_estados()  # refresca los estados antes de crear
        nombre = self.entry_nombre.get().strip()
        estado_nombre = self.combo_estado.get()
        if not nombre:
            messagebox.showwarning("Error", "Ingrese un nombre para el municipio.")
            return
        if not estado_nombre:
            messagebox.showwarning("Error", "Seleccione un estado.")
            return
        id_estado = self.estados_dict.get(estado_nombre)
        if not id_estado:
            messagebox.showerror("Error", "Estado inválido")
            return
        # Mostrar barra de progreso y llenarla
        self.progress.grid()
        self.progress['value'] = 0
        self.parent.update_idletasks()
        for i in range(1, 101, 10):
            self.progress['value'] = i
            self.parent.update_idletasks()
            self.parent.after(30)  # Simula carga
        municipio = self.crud.crear_municipio(nombre, id_estado)
        self.progress['value'] = 100
        self.parent.update_idletasks()
        self.parent.after(200)
        self.progress.grid_remove()
        messagebox.showinfo("Éxito", f"Municipio creado: {municipio.nombre}")
        self.limpiar()

    def actualizar_municipio(self):
        id_texto = self.get_entry_id()
        if not id_texto:
            messagebox.showwarning("Error", "Seleccione un municipio de la lista para actualizar.")
            return
        nuevo_nombre = self.entry_nombre.get().strip()
        nuevo_estado_nombre = self.combo_estado.get()
        if not nuevo_nombre:
            messagebox.showwarning("Error", "Ingrese un nombre nuevo.")
            return
        if not nuevo_estado_nombre:
            messagebox.showwarning("Error", "Seleccione un estado.")
            return
        try:
            id_municipio = int(id_texto)
            id_estado = self.estados_dict.get(nuevo_estado_nombre)
            if not id_estado:
                messagebox.showerror("Error", "Estado inválido")
                return
            actualizado = self.crud.actualizar_municipio(id_municipio, nuevo_nombre, id_estado)
            if actualizado:
                messagebox.showinfo("Actualizado", f"Municipio actualizado: {actualizado.nombre}")
                self.limpiar()
            else:
                messagebox.showwarning("No encontrado", "Municipio no encontrado.")
        except ValueError:
            messagebox.showerror("Error", "ID inválido.")

    def eliminar_municipio(self):
        id_texto = self.get_entry_id()
        if not id_texto:
            messagebox.showwarning("Error", "Seleccione un municipio de la lista para eliminar.")
            return
        try:
            id_municipio = int(id_texto)
            eliminado = self.crud.eliminar_municipio(id_municipio)
            if eliminado:
                messagebox.showinfo("Eliminado", f"Municipio eliminado: {eliminado.nombre}")
                self.limpiar()
            else:
                messagebox.showwarning("No encontrado", "Municipio no encontrado.")
        except ValueError:
            messagebox.showerror("Error", "ID inválido.")

    def mostrar_todos(self):
        # Cierra la sesión y crea una nueva para forzar datos frescos
        try:
            self.db.close()
        except Exception:
            pass
        self.db = SessionLocal()
        self.crud = ManagerMunicipio(self.db)
        self.lista_municipios.delete(0, tk.END)
        municipios = self.crud.obtener_todos_los_municipios()
        for m in municipios:
            self.lista_municipios.insert(tk.END, f"ID: {m.id_municipio} | {m.nombre} | Estado: {m.estado.nombre}")

    def seleccionar_municipio(self, event):
        if not self.lista_municipios.curselection():
            return
        index = self.lista_municipios.curselection()[0]
        municipios = self.crud.obtener_todos_los_municipios()
        municipio = municipios[index]
        self.set_entry(self.entry_id, str(municipio.id_municipio))
        self.set_entry(self.entry_nombre, municipio.nombre)
        self.combo_estado.set(municipio.estado.nombre)

    def set_entry(self, entry, value):
        entry.configure(state="normal")
        entry.delete(0, tk.END)
        entry.insert(0, value)
        if entry == self.entry_id:
            entry.configure(state="readonly")

    def get_entry_id(self):
        return self.entry_id.get().strip()

    def limpiar(self):
        self.cargar_estados()
        self.set_entry(self.entry_id, "")
        self.entry_nombre.delete(0, tk.END)
        self.combo_estado.set('')
        self.lista_municipios.selection_clear(0, tk.END)
        self.mostrar_todos()

    def cerrar(self):
        self.db.close()
