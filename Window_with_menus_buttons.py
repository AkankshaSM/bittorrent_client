import tkinter
from tkinter import ttk
def get_torrent_file():
    #open browser and select file
    pass

def remove_torrent_file():
    #select torrent and ckick remove
    pass

window = tkinter.Tk()
window.title("Bittorrent Client")
window_size =[500, 550]
window.geometry(str(window_size[0]) + 'x' + str(window_size[1]))
window.minsize(width = window_size[0], height = window_size[1])
window.maxsize(width = window_size[0], height = window_size[1])
window.configure(background = "white")

#create frame
frame = tkinter.Frame(window)
frame.pack()
add_button = tkinter.Button(frame, text = "Add Torrent File", command = get_torrent_file)
add_button.pack(side = tkinter.LEFT)
#upload_button.place(x = window_size[0] / 2.5, y = window_size[1] / 2.5)

rem_button = tkinter.Button(frame, text = "Remove Torrent File", command = remove_torrent_file)
rem_button.pack(side = tkinter.LEFT)
#rem_button.place(x = window_size[0] / 2.5, y = window_size[1] / 2.5)

pause_button = tkinter.Button(frame, text = "Pause", command = remove_torrent_file)
pause_button.pack(side = tkinter.LEFT)

resume_button = tkinter.Button(frame, text = "Resume", command = remove_torrent_file)
resume_button.pack(side = tkinter.LEFT)
window.grid_columnconfigure(1, weight = 1)

'''
#creating combo box for sorting
labelTop = tkinter.Label(window,
                    text = "Choose your favourite month")
labelTop.grid(column = 0, row = 0)

comboExample = ttk.Combobox(window,
                            values=[
                                    "January",
                                    "February",
                                    "March",
                                    "April"])
print(dict(comboExample))
comboExample.grid(column=0, row=1)
comboExample.current(1)

print(comboExample.current(), comboExample.get())
'''
#menu
from tkinter import Toplevel, Button, Tk, Menu

menus = Menu(window)

#File Menu
file = Menu(menus, tearoff=0)
file.add_command(label = "New")
file.add_command(label = "Open")
file.add_command(label = "Open URL..")
file.add_command(label = "Start All")
file.add_command(label = "Pause All")
file.add_command(label = "Exit", command = window.quit)
menus.add_cascade(label = "File", menu=file)

#Edit Menu
#add command parameter to associate a menu option with a python function
edit = Menu(menus, tearoff = 0)
edit.add_command(label = "Select All")
edit.add_command(label = "Deselect All")
edit.add_command(label = "Preferences")

menus.add_cascade(label="Edit", menu=edit)
help = Menu(menus, tearoff=0)
help.add_command(label="About")
menus.add_cascade(label="Help", menu=help)

window.config(menu=menus)
window.mainloop()
