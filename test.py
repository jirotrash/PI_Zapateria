import tkinter as tk
from tkinter import messagebox
import ttkbootstrap as ttk 
from ttkbootstrap.constants import *
from hola import SessionLocal, Donacion, Donatario, Voluntario

class ManagerDonacion:
    def __init__(self, db):  # ← CORREGIDO: __init__ en lugar de _init_
        self.db = db

    def crear_donacion(self, fecha, id_donador, id_donatario, observaciones):
        nueva_donacion = Donacion(fecha=fecha, id_donador=id_donador, id_donatario=id_donatario, observaciones=observaciones)
        self.db.add(nueva_donacion)
        self.db.commit()
        self.db.refresh(nueva_donacion)
        return nueva_donacion

    def obtener_donacion_id(self, id_donacion):
        return self.db.query(Donacion).filter(Donacion.id_donacion == id_donacion).first()

    def actualizar_donacion(self, id_donacion, fecha, id_donador, id_donatario, observaciones):
        donacion = self.obtener_donacion_id(id_donacion)
        if donacion:
            donacion.fecha = fecha
            donacion.id_donador = id_donador
            donacion.id_donatario = id_donatario
            donacion.observaciones = observaciones
            self.db.commit()
            self.db.refresh(donacion)
            return donacion
        return None

    def eliminar_donacion(self, id_donacion):
        donacion = self.obtener_donacion_id(id_donacion)
        if donacion:
            self.db.delete(donacion)
            self.db.commit()
            return True
        return False

    def obtener_todas_donaciones(self):
        return self.db.query(Donacion).all()
    
    def obtener_donatarios(self):  # ← CORREGIDO: método para obtener donatarios
        return self.db.query(Donatario).all()
    
    def obtener_voluntarios(self):  # ← CORREGIDO: método para obtener voluntarios
        return self.db.query(Voluntario).all()

class DonacionApp:
    def __init__(self, root):  # ← CORREGIDO: __init__ en lugar de _init_
        self.root = root
        self.root.title("Gestión de Donaciones")
        self.root.geometry("700x600")

        self.db = SessionLocal()
        self.manager = ManagerDonacion(self.db)

        # Labels y entradas
        tk.Label(root, text="ID Donación:").grid(row=0, column=0, sticky="e", padx=5, pady=5)
        self.entry_id = tk.Entry(root, width=40)
        self.entry_id.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(root, text="Fecha (YYYY-MM-DD):").grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.entry_fecha = tk.Entry(root, width=40)
        self.entry_fecha.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(root, text="ID Donador:").grid(row=2, column=0, sticky="e", padx=5, pady=5)
        self.entry_id_donador = tk.Entry(root, width=40)
        self.entry_id_donador.grid(row=2, column=1, padx=5, pady=5)

        tk.Label(root, text="ID Donatario:").grid(row=3, column=0, sticky="e", padx=5, pady=5)
        self.combo_id_donatario = ttk.Combobox(root, width=37, state="readonly")
        self.combo_id_donatario.grid(row=3, column=1, padx=5, pady=5)

        tk.Label(root, text="Observaciones:").grid(row=4, column=0, sticky="e", padx=5, pady=5)
        self.entry_observaciones = tk.Entry(root, width=40)
        self.entry_observaciones.grid(row=4, column=1, padx=5, pady=5)

        # ← CORREGIDO: Cargar donatarios en la combobox
        self.cargar_donatarios()

        # Botones
        tk.Button(root, text="Crear", command=self.crear_donacion, width=15).grid(row=5, column=0, pady=10)
        tk.Button(root, text="Actualizar", command=self.actualizar_donacion, width=15).grid(row=5, column=1, pady=10)
        tk.Button(root, text="Eliminar", command=self.eliminar_donacion, width=15).grid(row=6, column=0, pady=10)
        tk.Button(root, text="Mostrar Todos", command=self.mostrar_todos, width=15).grid(row=6, column=1, pady=10)
        tk.Button(root, text="Limpiar", command=self.limpiar, width=32).grid(row=7, column=0, columnspan=2, pady=10)

        # Listbox para mostrar donaciones
        self.lista_donaciones = tk.Listbox(root, width=90, height=20)
        self.lista_donaciones.grid(row=8, column=0, columnspan=2, padx=10, pady=10)
        self.lista_donaciones.bind('<<ListboxSelect>>', self.seleccionar_donacion)

        self.mostrar_todos()

    def cargar_donatarios(self):
        """Cargar todos los donatarios en la combobox"""
        try:
            donatarios = self.manager.obtener_donatarios()
            
            # Crear lista de valores para la combobox
            valores_combo = []
            self.donatarios_dict = {}  # Diccionario para mapear ID -> objeto
            
            for donatario in donatarios:
                # Formato: "ID: 1 - Nombre del donatario"
                if hasattr(donatario, 'nombre'):
                    texto = f"ID: {donatario.id_donatario} - {donatario.nombre}"
                else:
                    texto = f"ID: {donatario.id_donatario}"
                
                valores_combo.append(texto)
                self.donatarios_dict[donatario.id_donatario] = donatario
            
            # Configurar la combobox
            self.combo_id_donatario['values'] = valores_combo
            
            if valores_combo:
                self.combo_id_donatario.set(valores_combo[0])  # Seleccionar el primero por defecto
                

        except Exception as e:
            print(f"❌ Error cargando donatarios: {e}")
            messagebox.showerror("Error", f"Error al cargar donatarios: {e}")

    def obtener_id_donatario_seleccionado(self):
        """Obtener el ID del donatario seleccionado en la combobox"""
        seleccion = self.combo_id_donatario.get()
        if seleccion:
            try:
                # Extraer el ID del texto "ID: 1 - Nombre"
                id_donatario = int(seleccion.split(" - ")[0].replace("ID: ", ""))
                return id_donatario
            except (ValueError, IndexError):
                return None
        return None

    def crear_donacion(self):
        fecha = self.entry_fecha.get().strip()
        id_donador = self.entry_id_donador.get().strip()
        id_donatario = self.obtener_id_donatario_seleccionado()  # ← CORREGIDO: usar método
        observaciones = self.entry_observaciones.get().strip()

        if not fecha or not id_donador.isdigit() or not id_donatario:
            messagebox.showwarning("Error", "Fecha, ID Donador y ID Donatario son obligatorios y deben ser válidos.")
            return

        try:
            nueva = self.manager.crear_donacion(fecha, int(id_donador), id_donatario, observaciones)
            messagebox.showinfo("Éxito", f"Donación creada con ID: {nueva.id_donacion}")
            self.limpiar()
            self.mostrar_todos()
        except Exception as e:
            messagebox.showerror("Error", f"Error al crear donación: {e}")

    def actualizar_donacion(self):
        id_donacion = self.entry_id.get().strip()
        if not id_donacion.isdigit():
            messagebox.showwarning("Error", "ID Donación debe ser un número entero para actualizar.")
            return

        fecha = self.entry_fecha.get().strip()
        id_donador = self.entry_id_donador.get().strip()
        id_donatario = self.obtener_id_donatario_seleccionado()  # ← CORREGIDO: usar método
        observaciones = self.entry_observaciones.get().strip()

        try:
            actualizado = self.manager.actualizar_donacion(int(id_donacion), fecha, int(id_donador), id_donatario, observaciones)
            if actualizado:
                messagebox.showinfo("Éxito", "Donación actualizada correctamente.")
                self.limpiar()
                self.mostrar_todos()
            else:
                messagebox.showwarning("No encontrado", "Donación no encontrada para actualizar.")
        except Exception as e:
            messagebox.showerror("Error", f"Error al actualizar donación: {e}")

    def eliminar_donacion(self):
        id_donacion = self.entry_id.get().strip()
        if not id_donacion.isdigit():
            messagebox.showwarning("Error", "ID Donación debe ser un número entero para eliminar.")
            return

        try:
            eliminado = self.manager.eliminar_donacion(int(id_donacion))
            if eliminado:
                messagebox.showinfo("Éxito", "Donación eliminada correctamente.")
                self.limpiar()
                self.mostrar_todos()
            else:
                messagebox.showwarning("No encontrado", "Donación no encontrada para eliminar.")
        except Exception as e:
            messagebox.showerror("Error", f"Error al eliminar donación: {e}")

    def mostrar_todos(self):
        self.lista_donaciones.delete(0, tk.END)
        donaciones = self.manager.obtener_todas_donaciones()
        for d in donaciones:
            self.lista_donaciones.insert(tk.END, f"ID: {d.id_donacion} | Fecha: {d.fecha} | Donador ID: {d.id_donador} | Donatario ID: {d.id_donatario} | Obs: {d.observaciones}")

    def seleccionar_donacion(self, event):
        if not self.lista_donaciones.curselection():
            return
        index = self.lista_donaciones.curselection()[0]
        donaciones = self.manager.obtener_todas_donaciones()
        if index >= len(donaciones):
            return
        donacion = donaciones[index]

        self.entry_id.delete(0, tk.END)
        self.entry_id.insert(0, str(donacion.id_donacion))

        self.entry_fecha.delete(0, tk.END)
        self.entry_fecha.insert(0, donacion.fecha)

        self.entry_id_donador.delete(0, tk.END)
        self.entry_id_donador.insert(0, str(donacion.id_donador))

        # ← CORREGIDO: Seleccionar el donatario en la combobox
        self.seleccionar_donatario_en_combo(donacion.id_donatario)

        self.entry_observaciones.delete(0, tk.END)
        self.entry_observaciones.insert(0, donacion.observaciones)

    def seleccionar_donatario_en_combo(self, id_donatario):
        """Seleccionar un donatario específico en la combobox"""
        valores = self.combo_id_donatario['values']
        for valor in valores:
            if valor.startswith(f"ID: {id_donatario}"):
                self.combo_id_donatario.set(valor)
                break

    def limpiar(self):
        self.entry_id.delete(0, tk.END)
        self.entry_fecha.delete(0, tk.END)
        self.entry_id_donador.delete(0, tk.END)
        self.combo_id_donatario.set("")  # ← CORREGIDO: limpiar combobox
        self.entry_observaciones.delete(0, tk.END)
        self.lista_donaciones.selection_clear(0, tk.END)

    def cerrar(self):
        self.db.close()
        self.root.destroy()

if __name__ == "__main__":  # ← CORREGIDO: __name__ y __main__
    root = tk.Tk()
    app = DonacionApp(root)
    root.protocol("WM_DELETE_WINDOW", app.cerrar)
    root.mainloop()