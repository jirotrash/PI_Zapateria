import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import ttk as classic_ttk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def crear_canvas(frame, fig):
    canvas = FigureCanvasTkAgg(fig, master=frame)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=BOTH, expand=YES)

# Crear ventana principal
app = ttk.Window(themename="superhero")  # Puedes probar "darkly", "flatly", etc.
app.title("5 Gráficas con Matplotlib + ttkbootstrap")
app.geometry("1200x800")

# Crear marco principal con grilla
container = classic_ttk.Frame(app)
container.pack(fill=BOTH, expand=YES)
container.columnconfigure((0, 1), weight=1)
container.rowconfigure((0, 1, 2), weight=1)

### 1. Gráfico de líneas
fig1 = Figure(figsize=(5, 3), dpi=100)
ax1 = fig1.add_subplot(111)
ax1.plot([0, 1, 2, 3], [10, 20, 10, 25], marker='o')
ax1.set_title("Gráfico de líneas")
frame1 = classic_ttk.Frame(container)
frame1.grid(row=0, column=0, padx=5, pady=5, sticky="nsew")
crear_canvas(frame1, fig1)

### 2. Gráfico de barras
fig2 = Figure(figsize=(5, 3), dpi=100)
ax2 = fig2.add_subplot(111)
frutas = ["Manzana", "Banana", "Fresa", "Uva"]
valores = [10, 14, 8, 12]
ax2.bar(frutas, valores, color='skyblue')
ax2.set_title("Gráfico de barras")
frame2 = classic_ttk.Frame(container)
frame2.grid(row=0, column=1, padx=5, pady=5, sticky="nsew")
crear_canvas(frame2, fig2)

### 3. Gráfico de pastel
fig3 = Figure(figsize=(5, 3), dpi=100)
ax3 = fig3.add_subplot(111)
valores_pie = [30, 20, 25, 25]
labels = ['Python', 'Java', 'C++', 'Otros']
ax3.pie(valores_pie, labels=labels, autopct='%1.1f%%')
ax3.set_title("Gráfico de pastel")
frame3 = classic_ttk.Frame(container)
frame3.grid(row=1, column=0, padx=5, pady=5, sticky="nsew")
crear_canvas(frame3, fig3)

### 4. Histograma
fig4 = Figure(figsize=(5, 3), dpi=100)
ax4 = fig4.add_subplot(111)
import numpy as np
datos = np.random.normal(0, 1, 1000)
ax4.hist(datos, bins=20, color='orange', edgecolor='black')
ax4.set_title("Histograma")
frame4 = classic_ttk.Frame(container)
frame4.grid(row=1, column=1, padx=5, pady=5, sticky="nsew")
crear_canvas(frame4, fig4)

### 5. Dispersión
fig5 = Figure(figsize=(10, 3), dpi=100)
ax5 = fig5.add_subplot(111)
x = np.random.rand(50)
y = np.random.rand(50)
ax5.scatter(x, y, color='green')
ax5.set_title("Gráfico de dispersión")
frame5 = classic_ttk.Frame(container)
frame5.grid(row=2, column=0, columnspan=2, padx=5, pady=5, sticky="nsew")
crear_canvas(frame5, fig5)

app.mainloop()
