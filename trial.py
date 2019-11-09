
from time import sleep


from tkinter import Tk, HORIZONTAL, IntVar
from tkinter.ttk import Progressbar
root = Tk()
window_size =[500, 550]
root.minsize(width = window_size[0], height = window_size[1])
root.maxsize(width = window_size[0], height = window_size[1])
num = IntVar()
p = Progressbar(root, orient = HORIZONTAL, length = 500, variable = num, mode = "determinate")
p.pack()
p["maximum"] = 100
for i in range(100):
    p["value"] = i
    sleep(0.01)
root.mainloop()
