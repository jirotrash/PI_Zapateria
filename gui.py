import ttkbootstrap as ttk

ventana = ttk.Window(themename="flatly")
# darkly, superhero, cosmo
ventana.title("Mi primer amor")
ventana.geometry("600x400")

etiqueta = ttk.Label(ventana, text="Hola ttkbootstrap!",font=("Helvetica",20))
etiqueta.pack(pady=20)

ventana.mainloop()
