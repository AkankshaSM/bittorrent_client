from torrent_file_reader import *
from connection import connection
from peerManager import *
from piece_manager import global_piece_manager
try:
    from tkinter import messagebox, Toplevel, Tk, Frame, Menu, Button, LEFT, TOP, RIGHT, Y, X, Label, filedialog, RIDGE, BOTH, messagebox, HORIZONTAL, IntVar
    from tkinter.ttk import Progressbar
    from hashlib import sha1
    from time import time
    #from PyQt5.QtWidgets import QMessageBox
    #import Dialog
except:
    from Tkinter import Toplevel, Tk, Frame, Menu, Button, LEFT, TOP, RIGHT, Y, X, Label
    from tkFileDialog import askopenfilename as filedialog
    import tkMessageBox as messagebox

torrent_reader = torrent_file_reader()
#associative array/dictonary of progressbars of the particular torrent file
torrent = {}
peer_list = []

def get_peer_id():
    seed = str(time())
    return sha1(seed.encode('utf-8')).digest()

peer_id = get_peer_id()



def display_all():
    #for i in torrent_bar
    #   display()
    pass

def display_downloading():
    #for i in torrent_bar && downloading  < 100%
    #   display()
    pass

def display_completed():
    #for i in torrent_bar && downloading  == 100%
    #   display()
    pass

def display_active():
    #for i in torrent_bar && downloading status
    #   display()
    pass

def display_inactive():
    #for i in torrent_bar && downloading paused
    #   display()
    pass


def display():
    #display the torrent bar given in argument(pass the argument as the torrent bar)
    pass


def start(progress):
    conn = connection(peer_id)
    event = "started"
    peer_list.extend(conn.start(torrent_reader, event))
    piece_bunch = global_piece_manager(torrent_reader)
    pieces = piece_bunch.make_pieces(torrent_reader)
    print("Made piecs")
    piece_bunch.load_files()
    print("Loaded file")
    start_download(peer_list, piece_bunch, pieces, progress)

def get_torrent_file():
    global all
    #open browser and select file
    window.filename = filedialog.askopenfilename(initialdir="/", title="Select a .torrent file to open", filetypes=(("Torrent files", "*.torrent"), ("all files", "*.*")))
    if window.filename == "" :
        return
    try:
        torrent_reader.read_info(window.filename)
        #open save to folder
        window.savePath = filedialog.askdirectory(title="Choose where to download " + torrent_reader.name + " to:")
        if window.savePath == "" :
            return
        all.set(1)
        label1 = Label(window, text=torrent_reader.name, font="Times 12").place(x=100, y=50)
        progress = IntVar()
        try:
            torrent[torrent_reader.name] = Progressbar(window, orient=HORIZONTAL, length=200, variable=progress, mode='determinate')
            # Pack progressbar in window
            torrent[torrent_reader.name].pack()
            torrent[torrent_reader.name]["maximum"] = torrent_reader.num_pieces
        except Exception as e:
            print(e)
        print(window.savePath)
        try:
            for i in range(len(torrent_reader.file_names)):
                # checking type because torrent_reader.file_names is of form {relative_file_path:file_length} ::: {str:int}
                if isinstance(torrent_reader.file_names[i], str):
                    torrent_reader.file_names[i] = window.savePath + "/" + torrent_reader.file_names[i]
            for path in torrent_reader.file_names:
                print("path:", path)

            root = window.savePath + "/" + torrent_reader.name
            # if it's a multiple file torrent
            if len(torrent_reader.file_names) > 2:
                if not os.path.exists(root):
                    try:
                        os.mkdir(root, 0o0766)
                    except Exception as e:
                        print("EERROOR",e)
                for i in range (len(torrent_reader.file_names)):
                    if i % 2 != 0:
                        continue
                    if not os.path.exists(os.path.dirname(torrent_reader.file_names[i])):
                        os.mkdir(os.path.dirname(torrent_reader.file_names[i]), 0o0766)
            assert (len(torrent_reader.file_names) > 0)
        except Exception as e:
            print("error", e)
        try:
            start(progress)
        except Exception as e:
            print("helloooooooo")
            print(e)

    except Exception as e:
        #print("exception in bittprret file",e)
        #display the error box
        messagebox.showerror("Bittorrent", "Unable to load " + window.filename + ":\ntorrent is not valid bencoding!")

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

def start_download(peer_list, piece_bunch, pieces, progress):
    #resume selected torrent downloading file
    peer = peerManager(peer_list, peer_id, piece_bunch, pieces, progress, torrent_reader)


def stop_download():
    #resume selected torrent downloading file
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
    messagebox.showinfo("About", "Bit Torrent Project \n Copyright A & A")

window = Tk()
window.title("Bittorrent Client")
window_size =[600, 550]
window.geometry(str(window_size[0]) + 'x' + str(window_size[1]))
window.minsize(width = window_size[0], height = window_size[1])
window.maxsize(width = window_size[0], height = window_size[1])
window.configure(background = "white")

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

#create frame_btns
frame_btns = Frame(window)
frame_btns.pack(side = TOP)

add_button = Button(frame_btns, text = "Add Torrent File", command = get_torrent_file)
add_button.pack(side = LEFT)
#upload_button.place(x = window_size[0] / 2.5, y = window_size[1] / 2.5)

rem_button = Button(frame_btns, text = "Remove Torrent File", command = remove_torrent_file)
rem_button.pack(side = LEFT)
#rem_button.place(x = window_size[0] / 2.5, y = window_size[1] / 2.5)

pause_button = Button(frame_btns, text = "Pause", command = pause_download)
pause_button.pack(side = LEFT)

resume_button = Button(frame_btns, text = "Resume", command = resume_download)
resume_button.pack(side = LEFT)

start_button = Button(frame_btns, text = "Start", command = start_download)
start_button.pack(side = LEFT)

stop_button = Button(frame_btns, text = "Stop", command = stop_download)
stop_button.pack(side = LEFT)

window.grid_columnconfigure(1, weight = 1)

#create frame_details
all = IntVar()
all.set(0)
downloading = 0
completed = 0
active = 0
inactive = 0

frame_details = Frame(window)
frame_details.pack(fill = Y, side = LEFT)
frame_details.bind("<Button>", get_torrent_file)
frame_details.configure(background = "white")
All = Button(frame_details, text = "All: " + str(all.get()), command = display_all, relief = RIDGE, bg = "white", bd = 0)
All.pack(fill = BOTH,side = TOP)
Downloading = Button(frame_details, text = "Downloading: " + str(downloading), command = display_downloading, relief = RIDGE, bg = "white", bd = 0)
Downloading.pack(fill = BOTH, side = TOP)
Completed = Button(frame_details, text = "Completed: " + str(completed), command = display_completed, relief = RIDGE, bg = "white", bd = 0)
Completed.pack(fill = BOTH, side = TOP)
Active = Button(frame_details, text = "Active: " + str(active), command = display_active, relief = RIDGE, bg = "white", bd = 0)
Active.pack(fill = BOTH, side = TOP)
Inactive = Button(frame_details, text = "Inactive: " + str(inactive), command = display_inactive, relief = RIDGE, bg = "white", bd = 0)
Inactive.pack(fill = BOTH, side = TOP)
window.update()

window.mainloop()
