import tkinter as tk
from tkinter import messagebox
from database import SessionLocal
from estado import ManagerEstado

class EstadoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Estados")

        self.db = SessionLocal()
        self.crud = ManagerEstado(self.db)

        # Widgets
        self.label_id = tk.Label(root, text="ID Estado:")
        self.entry_id = tk.Entry(root, state="readonly")

        self.label_nombre = tk.Label(root, text="Nombre del Estado:")
        self.entry_nombre = tk.Entry(root)

        self.boton_crear = tk.Button(root, text="Crear", command=self.crear_estado)
        self.boton_actualizar = tk.Button(root, text="Actualizar", command=self.actualizar_estado)
        self.boton_eliminar = tk.Button(root, text="Eliminar", command=self.eliminar_estado)
        self.boton_todos = tk.Button(root, text="Mostrar Todos", command=self.mostrar_todos)
        self.boton_limpiar = tk.Button(root, text="Limpiar", command=self.limpiar)

        self.lista_estados = tk.Listbox(root, width=50)
        self.lista_estados.bind('<<ListboxSelect>>', self.seleccionar_estado)

        # Layout
        self.label_id.grid(row=0, column=0, sticky="e")
        self.entry_id.grid(row=0, column=1, padx=5, pady=5)

        self.label_nombre.grid(row=1, column=0, sticky="e")
        self.entry_nombre.grid(row=1, column=1, padx=5, pady=5)

        self.boton_crear.grid(row=2, column=0, pady=5)
        self.boton_actualizar.grid(row=2, column=1, pady=5)
        self.boton_eliminar.grid(row=3, column=0, pady=5)
        self.boton_todos.grid(row=3, column=1, pady=5)
        self.boton_limpiar.grid(row=4, column=0, columnspan=2, pady=5)

        self.lista_estados.grid(row=5, column=0, columnspan=2, padx=5, pady=5)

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
        self.estados = self.crud.obtener_todos_los_estados()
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
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = EstadoApp(root)
    root.protocol("WM_DELETE_WINDOW", app.cerrar)
    root.mainloop()
