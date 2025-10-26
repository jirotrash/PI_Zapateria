import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox, Listbox, END
from database import SessionLocal
from estado import ManagerEstado

class EstadoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Estados")
        self.root.geometry("500x500")
        self.root.resizable(False, False)

        self.db = SessionLocal()
        self.crud = ManagerEstado(self.db)

        # Frame contenedor
        self.frame = ttk.Frame(self.root, padding=20)
        self.frame.pack(fill=BOTH, expand=True)

        # Widgets
        self.label_id = ttk.Label(self.frame, text="ID Estado:")
        self.entry_id = ttk.Entry(self.frame, state="readonly", width=30)

        self.label_nombre = ttk.Label(self.frame, text="Nombre del Estado:")
        self.entry_nombre = ttk.Entry(self.frame, width=30)

        # Crear botones sin comandos inicialmente
        self.boton_crear = ttk.Button(self.frame, text="Crear", bootstyle="success")
        self.boton_actualizar = ttk.Button(self.frame, text="Actualizar", bootstyle="info")
        self.boton_eliminar = ttk.Button(self.frame, text="Eliminar", bootstyle="danger")
        self.boton_todos = ttk.Button(self.frame, text="Mostrar Todos", bootstyle="secondary")
        self.boton_limpiar = ttk.Button(self.frame, text="Limpiar", bootstyle="light")

        self.lista_estados = Listbox(self.frame, width=45, height=10)

        # Layout grid
        self.label_id.grid(row=0, column=0, sticky="e", pady=5)
        self.entry_id.grid(row=0, column=1, pady=5)

        self.label_nombre.grid(row=1, column=0, sticky="e", pady=5)
        self.entry_nombre.grid(row=1, column=1, pady=5)

        self.boton_crear.grid(row=2, column=0, pady=10)
        self.boton_actualizar.grid(row=2, column=1, pady=10)

        self.boton_eliminar.grid(row=3, column=0, pady=5)
        self.boton_todos.grid(row=3, column=1, pady=5)

        self.boton_limpiar.grid(row=4, column=0, columnspan=2, pady=10)

        self.lista_estados.grid(row=5, column=0, columnspan=2, pady=10)

        # Asignar comandos después de definir los métodos
        self.boton_crear.config(command=self.crear_estado)
        self.boton_actualizar.config(command=self.actualizar_estado)
        self.boton_eliminar.config(command=self.eliminar_estado)
        self.boton_todos.config(command=self.mostrar_todos)
        self.boton_limpiar.config(command=self.limpiar)
        self.lista_estados.bind('<<ListboxSelect>>', self.seleccionar_estado)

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
        self.lista_estados.delete(0, END)
        self.estados = self.crud.obtener_todos_los_estados()
        for estado in self.estados:
            self.lista_estados.insert(END, f"ID: {estado.id_estado} | {estado.nombre}")

    def seleccionar_estado(self, event):
        if not self.lista_estados.curselection():
            return
        index = self.lista_estados.curselection()[0]
        estado = self.estados[index]
        self.set_entry(self.entry_id, str(estado.id_estado))
        self.set_entry(self.entry_nombre, estado.nombre)

    def set_entry(self, entry, value):
        entry.config(state="normal")
        entry.delete(0, END)
        entry.insert(0, value)
        if entry == self.entry_id:
            entry.config(state="readonly")

    def get_entry_id(self):
        return self.entry_id.get().strip()

    def limpiar(self):
        self.set_entry(self.entry_id, "")
        self.entry_nombre.delete(0, END)
        self.lista_estados.selection_clear(0, END)
        self.mostrar_todos()

    def cerrar(self):
        self.db.close()
        self.root.destroy()

if __name__ == "__main__":
    app = ttk.Window(themename="superhero")
    estado_app = EstadoApp(app)
    app.protocol("WM_DELETE_WINDOW", estado_app.cerrar)
    app.mainloop()
