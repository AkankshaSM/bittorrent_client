from tkinter import Toplevel, Tk, Frame, Menu, Button, LEFT
from tkinter import *
import Tkinter, Tkconstants, tkFileDialog

def get_torrent_file():
    #open browser and select file
    window.filename = tkFileDialog.askopenfilename(initialdir="/", title="Select file", filetypes=(("jpeg files", "*.jpg"), ("all files", "*.*")))
    print (window.filename)
    pass

def get_torrentURL_file():
    # open textbox like thing and allow user to paste(or paste automatically form clipboard
    pass

def remove_torrent_file():
    #remove selectd torrent file
    pass

def create_torrent_file():
    #create a .torrent file
    pass

def select_all_torrent():
    #select all not selected torrent
    pass

def deselect_all_torrent():
    #deselect all selected torrent
    pass

def pause_all_download():
    #call pause download for all the existing torrent files existing in the window
    pass

def pause_download():
    #pause selected torrent downloading file
    pass

def resume_all_download():
    #call resume download for all the existing torrent files existing in the window
    pass

def resume_download():
    #resume selected torrent downloading file
    pass

def customize_window():
    #Dialogbox for default save to option, changing window color
    pass

def about():
    #Dialog showing text and ok button
    pass

window = Tk()
window.title("Bittorrent Client")
window_size =[500, 550]
window.geometry(str(window_size[0]) + 'x' + str(window_size[1]))
window.minsize(width = window_size[0], height = window_size[1])
window.maxsize(width = window_size[0], height = window_size[1])
window.configure(background = "white")

#create frame
frame = Frame(window)
frame.pack()

add_button = Button(frame, text = "Add Torrent File", command = get_torrent_file)
add_button.pack(side = LEFT)
#upload_button.place(x = window_size[0] / 2.5, y = window_size[1] / 2.5)

rem_button = Button(frame, text = "Remove Torrent File", command = remove_torrent_file)
rem_button.pack(side = LEFT)
#rem_button.place(x = window_size[0] / 2.5, y = window_size[1] / 2.5)

pause_button = Button(frame, text = "Pause", command = pause_download)
pause_button.pack(side = LEFT)

resume_button = Button(frame, text = "Resume", command = resume_download)
resume_button.pack(side = LEFT)
window.grid_columnconfigure(1, weight = 1)

#menu

menus = Menu(window)

#File Menu
file = Menu(menus, tearoff=0)
file.add_command(label = "New", command = create_torrent_file)
file.add_command(label = "Open", command = get_torrent_file)
file.add_command(label = "Open URL..", command = get_torrentURL_file)
file.add_command(label = "Start All", command = resume_all_download)
file.add_command(label = "Pause All", command = pause_all_download)
file.add_command(label = "Exit", command = window.quit)
menus.add_cascade(label = "File", menu = file)

#Edit Menu
#add command parameter to associate a menu option with a python function
edit = Menu(menus, tearoff = 0)
edit.add_command(label = "Select All", command = select_all_torrent)
edit.add_command(label = "Deselect All", command = deselect_all_torrent)
edit.add_command(label = "Preferences", command = customize_window)
menus.add_cascade(label = "Edit", menu = edit)

#Help Menu
help = Menu(menus, tearoff = 0)
help.add_command(label = "About", command = about)
menus.add_cascade(label = "Help", menu = help)

window.config(menu = menus)
window.mainloop()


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
