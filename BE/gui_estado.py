import ttkbootstrap as ttk
from ttkbootstrap.constants import *
import tkinter as tk
from tkinter import messagebox
from database import SessionLocal
from estado import ManagerEstado

class EstadoTab:
    def __del__(self):
        try:
            self.db.close()
        except Exception:
            pass

    def __init__(self, parent):
        self.parent = parent
        self.db = SessionLocal()
        self.crud = ManagerEstado(self.db)

        # Frame principal con padding
        main_frame = ttk.Frame(parent, padding=15)
        main_frame.pack(fill="both", expand=True)

        
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=2)  
        main_frame.columnconfigure(2, weight=1)

        # Título centrado
        ttk.Label(main_frame, text="Gestión de Estados", font=("Segoe UI", 16, "bold"), bootstyle="primary")\
            .grid(row=0, column=0, columnspan=3, pady=(0, 15), sticky="ew")

        # ID Estado centrado (etiqueta y entrada en columna 1)
        ttk.Label(main_frame, text="ID ESTADO", bootstyle="secondary")\
            .grid(row=1, column=1, sticky="s", padx=5, pady=(10, 0))
        self.entry_id = ttk.Entry(main_frame, bootstyle="info", state="readonly", width=25, justify="center")
        self.entry_id.grid(row=2, column=1, padx=5, pady=(0, 15), sticky="n")

        # Nombre Estado centrado (etiqueta y entrada en columna 1)
        ttk.Label(main_frame, text="Nombre del Estado", bootstyle="secondary")\
            .grid(row=3, column=1, sticky="s", padx=5, pady=(10, 0))
        self.entry_nombre = ttk.Entry(main_frame, bootstyle="success", width=25, justify="center")
        self.entry_nombre.grid(row=4, column=1, padx=5, pady=(0, 15), sticky="n")

        # Botones centrados
        btn_frame = ttk.Frame(main_frame)
        btn_frame.grid(row=5, column=0, columnspan=3, pady=10)
        ttk.Button(btn_frame, text="Crear", command=self.crear_estado, bootstyle="success-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Actualizar", command=self.actualizar_estado, bootstyle="warning-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Eliminar", command=self.eliminar_estado, bootstyle="danger-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Mostrar Todos", command=self.mostrar_todos, bootstyle="info-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Limpiar", command=self.limpiar, bootstyle="secondary-outline").pack(side="left", padx=5)

        # Listbox con Scrollbar
        list_frame = ttk.Frame(main_frame)
        list_frame.grid(row=6, column=0, columnspan=3, pady=10, sticky="nsew")
        self.lista_estados = tk.Listbox(list_frame, width=45, font=("Segoe UI", 11))
        self.scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.lista_estados.yview, bootstyle="info-round")
        self.lista_estados.config(yscrollcommand=self.scrollbar.set)
        self.lista_estados.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        self.lista_estados.bind('<<ListboxSelect>>', self.seleccionar_estado)

        # Expande el listbox al crecer la ventana
        main_frame.rowconfigure(6, weight=1)
        main_frame.columnconfigure(1, weight=1)

        self.mostrar_todos()

    def crear_estado(self):
        nombre = self.entry_nombre.get().strip()
        if not nombre:
            messagebox.showwarning("Error", "Ingrese un nombre.")
            return
        if self.get_entry_id():
            respuesta = messagebox.askyesno("Atención", "Está llenado el ID. ¿Deseas crear un nuevo estado igualmente?")
            if not respuesta:
                return
        estado = self.crud.crear_estado(nombre)
        messagebox.showinfo("Éxito", f"Estado creado: {estado.nombre}")
        self.limpiar()

    def actualizar_estado(self):
        id_texto = self.get_entry_id()
        if not id_texto:
            messagebox.showwarning("Error", "Seleccione un estado de la lista para actualizar.")
            return
        nuevo_nombre = self.entry_nombre.get().strip()
        if not nuevo_nombre:
            messagebox.showwarning("Error", "Ingrese un nombre nuevo.")
            return
        try:
            id_estado = int(id_texto)
            actualizado = self.crud.actualizar_estado(id_estado, nuevo_nombre)
            if actualizado:
                messagebox.showinfo("Actualizado", f"Nuevo nombre: {actualizado.nombre}")
                self.limpiar()
            else:
                messagebox.showwarning("No encontrado", "Estado no encontrado.")
        except ValueError:
            messagebox.showerror("Error", "ID inválido.")

    def eliminar_estado(self):
        id_texto = self.get_entry_id()
        if not id_texto:
            messagebox.showwarning("Error", "Seleccione un estado de la lista para eliminar.")
            return
        try:
            id_estado = int(id_texto)
            eliminado = self.crud.eliminar_estado(id_estado)
            if eliminado:
                messagebox.showinfo("Eliminado", f"Estado eliminado: {eliminado.nombre}")
                self.limpiar()
            else:
                messagebox.showwarning("No encontrado", "Estado no encontrado.")
        except ValueError:
            messagebox.showerror("Error", "ID inválido.")

    def mostrar_todos(self):
        self.lista_estados.delete(0, tk.END)
        self.estados = self.crud.obtener_todos_estados()
        for estado in self.estados:
            self.lista_estados.insert(tk.END, f"ID: {estado.id_estado} | {estado.nombre}")

    def seleccionar_estado(self, event):
        if not self.lista_estados.curselection():
            return
        index = self.lista_estados.curselection()[0]
        estado = self.estados[index]
        self.set_entry(self.entry_id, str(estado.id_estado))
        self.set_entry(self.entry_nombre, estado.nombre)

    def set_entry(self, entry, value):
        entry.configure(state="normal")
        entry.delete(0, tk.END)
        entry.insert(0, value)
        if entry == self.entry_id:
            entry.configure(state="readonly")

    def get_entry_id(self):
        return self.entry_id.get().strip()

    def limpiar(self):
        self.set_entry(self.entry_id, "")
        self.entry_nombre.delete(0, tk.END)
        self.lista_estados.selection_clear(0, tk.END)
        self.mostrar_todos()

    def cerrar(self):
        self.db.close()