import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure


window = tk.Tk()
window.title("Grafico con matplotl")
window.geometry("600x400")

#Grafico
fig = Figure(figsize=(5,3),dpi=100)
ax = fig.add_subplot(111)
"""
    consulta con pymysql
"""
ax.plot([0,1,2,3],[10,20,30,40])
ax.set_title("Grafico de ventas")
ax.set_xlabel("Nombres de los empleados")
ax.set_ylabel("Ventas")

canvas = FigureCanvasTkAgg(fig,master=window)
canvas.draw()
canvas.get_tk_widget().pack(fill=tk.BOTH,expand=True)

window.mainloop()









