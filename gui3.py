import ttkbootstrap as ttk
from ttkbootstrap.constants import *

ventana = ttk.Window(themename="darkly")
ventana.title("Widgets Básicos")

# Entry y Button
entry = ttk.Entry(ventana, bootstyle=PRIMARY)
entry.pack(padx=20, pady=10, fill=X)
ttk.Button(ventana, text="Enviar", bootstyle=INFO).pack()

# Checkbutton
check = ttk.Checkbutton(ventana, text="Marcar esta opción", bootstyle=SUCCESS)
check.pack(pady=10)

# Combobox
opciones = ["Opción 1", "Opción 2", "Opción 3"]
combo = ttk.Combobox(ventana, values=opciones, bootstyle=PRIMARY)
combo.pack(pady=10)
combo.current(0)

progreso = ttk.Progressbar(ventana, bootstyle="striped,success", value=75)
progreso.pack(pady=20, fill=X, padx=20)

ventana.mainloop()

