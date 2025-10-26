import ttkbootstrap as ttk
from ttkbootstrap.constants import *

root = ttk.Window(themename="superhero")
root.title("'Te sere siempre fiel'")

ttk.Button(root, text="Primary", bootstyle=PRIMARY).pack(pady=10)
ttk.Button(root, text="Sucess", bootstyle=SUCCESS).pack(pady=10)
ttk.Button(root, text="Info", bootstyle=INFO).pack(pady=10)
ttk.Button(root, text="Danger", bootstyle=DANGER).pack(pady=10)
ttk.Button(root, text="Warning", bootstyle=WARNING).pack(pady=10)
root.mainloop()


