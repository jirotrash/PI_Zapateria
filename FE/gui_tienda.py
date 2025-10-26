import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'BE')))

import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox
from database import SessionLocal, Productos
import tkinter as tk
from PIL import Image, ImageTk

class TiendaOnline:
    def __init__(self, root):
        self.root = root
        self.root.title("Tienda - Online Shoes Store")
        self.root.geometry("1400x800")
        self.root.resizable(True, True)
        
        # Configurar ícono de la ventana
        try:
            icon_path = os.path.join(os.path.dirname(__file__), "..", "BE", "Resources", "icon.ico")
            if os.path.exists(icon_path):
                self.root.iconbitmap(icon_path)
            else:
                # Alternativa: usar imagen PNG como ícono
                icon_png_path = os.path.join(os.path.dirname(__file__), "..", "BE", "Resources", "logo.png")
                if os.path.exists(icon_png_path):
                    icon_img = Image.open(icon_png_path)
                    icon_img = icon_img.resize((32, 32), Image.Resampling.LANCZOS)
                    icon_photo = ImageTk.PhotoImage(icon_img)
                    self.root.iconphoto(False, icon_photo)
        except Exception as e:
            print(f"No se pudo cargar el ícono: {e}")
        
        self.carrito = []
        self.categoria_actual = "Dama"
        
        self.setup_ui()
        self.cargar_productos()
        
    def setup_ui(self):
        # Frame principal con estilo superhero
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill="both", expand=True, padx=15, pady=15)
        
        # Header con título principal
        header_frame = ttk.Frame(main_frame, padding=20)
        header_frame.pack(fill="x", pady=(0, 20))
        
        # Frame para logo y título
        title_container = ttk.Frame(header_frame)
        title_container.pack(side="left")
        
        # Logo del zapato
        try:
            # Cargar la imagen del zapato
            logo_path = os.path.join(os.path.dirname(__file__), "..","BE","Resources", "logo.png")  # Guarda la imagen como logo.png
            if os.path.exists(logo_path):
                logo_img = Image.open(logo_path)
                logo_img = logo_img.resize((80, 80), Image.Resampling.LANCZOS)  # ← CAMBIO: de (50, 50) a (80, 80)
                logo_photo = ImageTk.PhotoImage(logo_img)
                logo_label = ttk.Label(title_container, image=logo_photo)
                logo_label.image = logo_photo  # Mantener referencia
                logo_label.pack(side="left", padx=(0, 20))  # ← CAMBIO: padding aumentado de 15 a 20
            else:
                # Si no existe la imagen, usar emoji más grande
                ttk.Label(title_container, text="👟", font=("Segoe UI", 40),  # ← CAMBIO: de 30 a 40
                         bootstyle="primary").pack(side="left", padx=(0, 20))
        except Exception:
            # Fallback con emoji más grande
            ttk.Label(title_container, text="👟", font=("Segoe UI", 40),  # ← CAMBIO: de 30 a 40
                     bootstyle="primary").pack(side="left", padx=(0, 20))
        
        # Contenedor de títulos
        text_container = ttk.Frame(title_container)
        text_container.pack(side="left")
        
        # Título principal estilo superhero
        ttk.Label(text_container, text="ONLINE SHOES STORE", 
                 font=("Segoe UI", 24, "bold"), bootstyle="light").pack(anchor="w")
        
        ttk.Label(text_container, text="Premium Collection", 
                 font=("Segoe UI", 12), bootstyle="secondary").pack(anchor="w")
        
        # Navbar estilo superhero (similar a la imagen)
        navbar_frame = ttk.Frame(main_frame, padding=15)
        navbar_frame.pack(fill="x", pady=(0, 20))
        
        # Navegación tipo pills
        nav_pills = ttk.Frame(navbar_frame)
        nav_pills.pack(side="left", fill="x", expand=True)
        
        # Pill activo - Categorías (estilo primary)
        self.categoria_var = tk.StringVar(value="Dama")
        self.combo_categoria = ttk.Combobox(
            nav_pills, 
            textvariable=self.categoria_var,
            values=["Dama", "Niña"],
            state="readonly",
            width=15,
            font=("Segoe UI", 11),
            bootstyle="primary"  # Azul vibrante del tema superhero
        )
        self.combo_categoria.pack(side="left", padx=(0, 10))
        self.combo_categoria.bind("<<ComboboxSelected>>", self.cambiar_categoria)
        
        # Pill carrito (estilo success)
        self.btn_carrito = ttk.Button(
            nav_pills,
            text="🛒 Carrito (0)",
            command=self.mostrar_carrito,
            bootstyle="success-outline",  # Verde del tema superhero
            width=18
        )
        self.btn_carrito.pack(side="left", padx=8)
        
        # Pill salir (estilo warning)
        ttk.Button(
            nav_pills,
            text="🚪 Salir",
            command=self.salir,
            bootstyle="warning-outline",  # Amarillo del tema superhero
            width=12
        ).pack(side="right", padx=8)
        
        # Frame para productos con scroll
        self.productos_frame = ttk.Frame(main_frame)
        self.productos_frame.pack(fill="both", expand=True)
        
        # Scrollable frame para productos
        self.canvas = tk.Canvas(self.productos_frame, highlightthickness=0)
        self.scrollbar = ttk.Scrollbar(self.productos_frame, orient="vertical", command=self.canvas.yview, bootstyle="info")
        self.scrollable_frame = ttk.Frame(self.canvas)
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        
        # Bind mousewheel to canvas
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
        
    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")  # ← CORREGIDO: "what" → "units"
        
    def cambiar_categoria(self, event=None):
        self.categoria_actual = self.categoria_var.get()
        self.cargar_productos()
        
    def cargar_productos(self):
        # Limpiar frame de productos
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
            
        db = SessionLocal()
        try:
            # Obtener TODOS los productos
            productos = db.query(Productos).all()
            
            if not productos:
                # Alert de no productos (estilo superhero)
                no_products_frame = ttk.Frame(self.scrollable_frame, padding=50)
                no_products_frame.pack(fill="x")
                
                ttk.Label(no_products_frame, text="⚠️ No hay productos disponibles", 
                         font=("Segoe UI", 18, "bold"), bootstyle="warning").pack(pady=20)
                
                ttk.Button(no_products_frame, text="🔄 Actualizar", 
                          command=self.cargar_productos, bootstyle="primary").pack()
                return
                
            # Título con estilo superhero
            title_frame = ttk.Frame(self.scrollable_frame, padding=20)
            title_frame.pack(fill="x")
            
            ttk.Label(title_frame, text=f" Colección {self.categoria_actual}", 
                     font=("Segoe UI", 20, "bold"), bootstyle="primary").pack(side="left")
            
            ttk.Label(title_frame, text=f"({len(productos)} productos)", 
                     font=("Segoe UI", 12), bootstyle="secondary").pack(side="left", padx=(10, 0))
            
            # Crear grid de productos
            productos_por_fila = 3  # Menos productos por fila para mejor visualización
            for i, producto in enumerate(productos):
                if i % productos_por_fila == 0:
                    fila_frame = ttk.Frame(self.scrollable_frame)
                    fila_frame.pack(fill="x", pady=10, padx=20)
                    
                self.crear_tarjeta_producto(fila_frame, producto)
                
        except Exception as e:
            # Error alert estilo superhero
            error_frame = ttk.Frame(self.scrollable_frame, padding=30)
            error_frame.pack(fill="x")
            
            ttk.Label(error_frame, text="❌ Error al cargar productos", 
                     font=("Segoe UI", 16, "bold"), bootstyle="danger").pack(pady=10)
            
            ttk.Label(error_frame, text=str(e), 
                     font=("Segoe UI", 10), bootstyle="secondary").pack(pady=5)
            
            ttk.Button(error_frame, text="🔄 Reintentar", 
                      command=self.cargar_productos, bootstyle="primary").pack(pady=10)
        finally:
            db.close()
            
    def crear_tarjeta_producto(self, parent, producto):
        # Card con estilo superhero
        card_frame = ttk.Frame(parent, padding=15, relief="solid", borderwidth=2)
        card_frame.pack(side="left", padx=15, pady=10, fill="both", expand=True)
        
        # Imagen del producto
        img_frame = ttk.Frame(card_frame, width=180, height=180)
        img_frame.pack(pady=10)
        img_frame.pack_propagate(False)
        
        # Placeholder con estilo superhero
        try:
            img_path = os.path.join(os.path.dirname(__file__), "..", "BE", "Resources", "shoe_placeholder.png")
            if os.path.exists(img_path):
                img = Image.open(img_path)
                img = img.resize((160, 160), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(img)
                img_label = ttk.Label(img_frame, image=photo)
                img_label.image = photo
                img_label.pack()
            else:
                ttk.Label(img_frame, text="👠", font=("Segoe UI", 60), bootstyle="primary").pack(expand=True)
        except Exception:
            ttk.Label(img_frame, text="👠", font=("Segoe UI", 60), bootstyle="primary").pack(expand=True)
        
        # Información del producto con estilo superhero
        ttk.Label(card_frame, text=producto.nombre, font=("Segoe UI", 14, "bold"), 
                 bootstyle="light").pack(pady=5)
        
        # Precio con badge estilo superhero
        price_frame = ttk.Frame(card_frame)
        price_frame.pack(pady=5)
        
        ttk.Label(price_frame, text=f"${producto.precio:.2f}", 
                 font=("Segoe UI", 16, "bold"), bootstyle="success",
                 padding=5, relief="solid", borderwidth=1).pack()
        
        # Descripción
        if hasattr(producto, 'descripcion') and producto.descripcion:
            desc_text = producto.descripcion[:40] + "..." if len(producto.descripcion) > 40 else producto.descripcion
            ttk.Label(card_frame, text=desc_text, font=("Segoe UI", 9), 
                     bootstyle="secondary", wraplength=160).pack(pady=5)
        
        # Stock badge
        if hasattr(producto, 'stock'):
            stock_color = "success" if producto.stock > 5 else "warning" if producto.stock > 0 else "danger"
            ttk.Label(card_frame, text=f"Stock: {producto.stock}", 
                     font=("Segoe UI", 9), bootstyle=stock_color,
                     padding=3, relief="solid", borderwidth=1).pack(pady=5)
            
            # Botón agregar estilo superhero
            if producto.stock > 0:
                ttk.Button(card_frame, text=" Agregar al Carrito", 
                          command=lambda p=producto: self.agregar_al_carrito(p),
                          bootstyle="primary", width=20).pack(pady=10)
            else:
                ttk.Button(card_frame, text="❌ Sin Stock", 
                          bootstyle="danger", width=20, state="disabled").pack(pady=10)
        else:
            ttk.Button(card_frame, text=" Agregar al Carrito", 
                      command=lambda p=producto: self.agregar_al_carrito(p),
                      bootstyle="primary", width=20).pack(pady=10)
            
    def agregar_al_carrito(self, producto):
        # Verificar si el producto ya está en el carrito
        for item in self.carrito:
            if item['producto'].id_producto == producto.id_producto:
                if hasattr(producto, 'stock') and producto.stock:
                    if item['cantidad'] < producto.stock:
                        item['cantidad'] += 1
                        break
                    else:
                        messagebox.showwarning("Stock Agotado", 
                                             f"No hay más stock disponible para {producto.nombre}",
                                             icon="warning")
                        return
                else:
                    item['cantidad'] += 1
                    break
        else:
            self.carrito.append({
                'producto': producto,
                'cantidad': 1
            })
            
        # Actualizar contador del carrito
        total_items = sum(item['cantidad'] for item in self.carrito)
        self.btn_carrito.config(text=f" Carrito ({total_items})")
        
        # Toast notification estilo superhero
        messagebox.showinfo("Producto Agregado", 
                           f"✅ {producto.nombre} agregado al carrito",
                           icon="info")
        
    def mostrar_carrito(self):
        if not self.carrito:
            messagebox.showinfo("Carrito Vacío", " Tu carrito está vacío\nAgrega algunos productos para continuar")
            return
            
        # Ventana del carrito estilo superhero
        carrito_window = ttk.Toplevel(self.root)
        carrito_window.title(" Carrito de Compras")
        carrito_window.geometry("700x600")
        carrito_window.resizable(False, False)
        
        # Frame principal
        main_frame = ttk.Frame(carrito_window, padding=25)
        main_frame.pack(fill="both", expand=True)
        
        # Título con estilo superhero
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill="x", pady=(0, 25))
        
        ttk.Label(header_frame, text="🛒 Tu Carrito de Compras", 
                 font=("Segoe UI", 18, "bold"), bootstyle="primary").pack(side="left")
        
        items_count = sum(item['cantidad'] for item in self.carrito)
        ttk.Label(header_frame, text=f"({items_count} items)", 
                 font=("Segoe UI", 12), bootstyle="secondary").pack(side="left", padx=(10, 0))
        
        # Lista de productos con estilo superhero
        list_frame = ttk.Frame(main_frame)
        list_frame.pack(fill="both", expand=True, pady=(0, 25))
        
        # Headers estilo superhero
        headers_frame = ttk.Frame(list_frame, padding=10)
        headers_frame.pack(fill="x", pady=(0, 15))
        
        ttk.Label(headers_frame, text="Producto", font=("Segoe UI", 12, "bold"), bootstyle="light").pack(side="left")
        ttk.Label(headers_frame, text="Cantidad", font=("Segoe UI", 12, "bold"), bootstyle="light").pack(side="right", padx=(0, 80))
        ttk.Label(headers_frame, text="Precio", font=("Segoe UI", 12, "bold"), bootstyle="light").pack(side="right", padx=(0, 80))
        ttk.Label(headers_frame, text="Subtotal", font=("Segoe UI", 12, "bold"), bootstyle="light").pack(side="right")
        
        # Separador
        ttk.Separator(list_frame, orient="horizontal").pack(fill="x", pady=5)
        
        # Lista de productos
        total = 0
        for item in self.carrito:
            item_frame = ttk.Frame(list_frame, padding=8)
            item_frame.pack(fill="x", pady=3)
            
            producto = item['producto']
            cantidad = item['cantidad']
            subtotal = producto.precio * cantidad
            total += subtotal
            
            ttk.Label(item_frame, text=producto.nombre, font=("Segoe UI", 11), bootstyle="light").pack(side="left")
            ttk.Label(item_frame, text=str(cantidad), font=("Segoe UI", 11), bootstyle="info").pack(side="right", padx=(0, 100))
            ttk.Label(item_frame, text=f"${producto.precio:.2f}", font=("Segoe UI", 11), bootstyle="warning").pack(side="right", padx=(0, 80))
            ttk.Label(item_frame, text=f"${subtotal:.2f}", font=("Segoe UI", 11, "bold"), bootstyle="success").pack(side="right")
            
            # Botón eliminar estilo superhero
            ttk.Button(item_frame, text="🗑️", 
                      command=lambda p=producto: self.eliminar_del_carrito(p, carrito_window),
                      bootstyle="danger-outline", width=4).pack(side="right", padx=(15, 0))
        
        # Total con estilo superhero
        ttk.Separator(main_frame, orient="horizontal").pack(fill="x", pady=15)
        
        total_frame = ttk.Frame(main_frame, padding=15)
        total_frame.pack(fill="x")
        
        ttk.Label(total_frame, text=f"💰 Total: ${total:.2f}", 
                 font=("Segoe UI", 18, "bold"), bootstyle="success").pack(side="right")
        
        # Botones estilo superhero
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(fill="x", pady=20)
        
        ttk.Button(btn_frame, text="💳 Proceder al Pago", 
                  command=self.proceder_pago, bootstyle="primary", width=20).pack(side="left", padx=8)
        ttk.Button(btn_frame, text="🗑️ Vaciar Carrito", 
                  command=lambda: self.vaciar_carrito(carrito_window), 
                  bootstyle="warning", width=18).pack(side="left", padx=8)
        ttk.Button(btn_frame, text="🔙 Continuar Comprando", 
                  command=carrito_window.destroy, bootstyle="info", width=20).pack(side="right", padx=8)
        
    def eliminar_del_carrito(self, producto, carrito_window):
        self.carrito = [item for item in self.carrito if item['producto'].id_producto != producto.id_producto]
        
        # Actualizar contador
        total_items = sum(item['cantidad'] for item in self.carrito)
        self.btn_carrito.config(text=f" Carrito ({total_items})")
        
        carrito_window.destroy()
        if self.carrito:
            self.mostrar_carrito()
        
    def vaciar_carrito(self, carrito_window):
        if messagebox.askyesno("Confirmar Acción", " ¿Estás seguro de que quieres vaciar el carrito?\nEsta acción no se puede deshacer."):
            self.carrito = []
            self.btn_carrito.config(text=" Carrito (0)")
            carrito_window.destroy()
            
    def proceder_pago(self):
        if not self.carrito:
            messagebox.showwarning("Carrito Vacío", " Tu carrito está vacío")
            return
            
        total = sum(item['producto'].precio * item['cantidad'] for item in self.carrito)
        
        # Diálogo de pago estilo superhero
        resultado = messagebox.askyesno("Proceder al Pago", 
                                       f" Resumen de tu compra:\n\n"
                                       f"Total a pagar: ${total:.2f}\n"
                                       f"Productos: {sum(item['cantidad'] for item in self.carrito)}\n\n"
                                       f"¿Deseas continuar con el pago?")
        if resultado:
            messagebox.showinfo("Pago Exitoso", 
                               " ¡Pago procesado exitosamente!\n\n"
                               " Gracias por tu compra\n"
                               " Recibirás un email con los detalles del pedido")
            self.carrito = []
            self.btn_carrito.config(text="🛒 Carrito (0)")
            
    def salir(self):
        if messagebox.askyesno("Salir de la Aplicación", " ¿Estás seguro de que quieres salir?\nTu carrito se perderá."):
            self.root.quit()
            self.root.destroy()

def main():
    root = ttk.Window(themename="superhero")  # ← Tema superhero aplicado
    app = TiendaOnline(root)
    root.mainloop()

if __name__ == "__main__":
    main()