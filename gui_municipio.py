import tkinter as tk
from tkinter import ttk, messagebox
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

class MunicipioApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Municipios")
        self.root.geometry("500x500")

        self.db = SessionLocal()
        self.crud = ManagerMunicipio(self.db)

        # Widgets
        self.label_id = tk.Label(root, text="ID Municipio:")
        self.entry_id = tk.Entry(root, state="readonly", width=40)

        self.label_nombre = tk.Label(root, text="Nombre:")
        self.entry_nombre = tk.Entry(root, width=40)

        self.label_estado = tk.Label(root, text="Estado:")
        self.combo_estado = ttk.Combobox(root, state="readonly", width=37)
        self.cargar_estados()

        self.boton_crear = tk.Button(root, text="Crear", command=self.crear_municipio, width=15)
        self.boton_actualizar = tk.Button(root, text="Actualizar", command=self.actualizar_municipio, width=15)
        self.boton_eliminar = tk.Button(root, text="Eliminar", command=self.eliminar_municipio, width=15)
        self.boton_todos = tk.Button(root, text="Mostrar Todos", command=self.mostrar_todos, width=15)
        self.boton_limpiar = tk.Button(root, text="Limpiar", command=self.limpiar, width=15)

        self.lista_municipios = tk.Listbox(root, width=60, height=15)
        self.lista_municipios.bind('<<ListboxSelect>>', self.seleccionar_municipio)

        # Layout
        self.label_id.grid(row=0, column=0, sticky="e", padx=5, pady=5)
        self.entry_id.grid(row=0, column=1, padx=5, pady=5)
        
        self.label_nombre.grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.entry_nombre.grid(row=1, column=1, padx=5, pady=5)
        
        self.label_estado.grid(row=2, column=0, sticky="e", padx=5, pady=5)
        self.combo_estado.grid(row=2, column=1, padx=5, pady=5)
        
        self.boton_crear.grid(row=3, column=0, pady=10)
        self.boton_actualizar.grid(row=3, column=1, pady=10)
        self.boton_eliminar.grid(row=4, column=0, pady=10)
        self.boton_todos.grid(row=4, column=1, pady=10)
        self.boton_limpiar.grid(row=5, column=0, columnspan=2, pady=10)

        self.lista_municipios.grid(row=6, column=0, columnspan=2, padx=10, pady=10)

        self.mostrar_todos()

    def cargar_estados(self):
        estados = self.crud.obtener_estados()
        self.estados_dict = {estado.nombre: estado.id_estado for estado in estados}
        self.combo_estado['values'] = list(self.estados_dict.keys())

    def crear_municipio(self):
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

        municipio = self.crud.crear_municipio(nombre, id_estado)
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
        self.set_entry(self.entry_id, "")
        self.entry_nombre.delete(0, tk.END)
        self.combo_estado.set('')
        self.lista_municipios.selection_clear(0, tk.END)
        self.mostrar_todos()

    def cerrar(self):
        self.db.close()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = MunicipioApp(root)
    root.protocol("WM_DELETE_WINDOW", app.cerrar)
    root.mainloop()
