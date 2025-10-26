import ttkbootstrap as ttk
from datetime import date

ventana = ttk.Window(themename="darkly")
ventana.title("Avanzados")

medidor = ttk.Meter(
    ventana,
    metersize=180,
    padding=10,
    amountused=65,
    metertype="semi",
    subtext="Velocidad",
    interactive=True,
    bootstyle="success"
)
medidor.pack(pady=20)

# DateEntry
etiqueta_fecha = ttk.Label(ventana, text="Selecciona una fecha:")
etiqueta_fecha.pack()
calendario = ttk.DateEntry(ventana, bootstyle="danger", startdate=date(2024, 1, 1))
calendario.pack(pady=10)

ventana.mainloop()
