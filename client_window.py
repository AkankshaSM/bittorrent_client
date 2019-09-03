import tkinter

def get_torrent_file():
    #open browser and select file
    pass

window = tkinter.Tk()
window.title("Bittorrent Client")
window_size =[500, 550]
window.geometry(str(window_size[0]) + 'x' + str(window_size[1]))
window.minsize(width = window_size[0], height = window_size[1])
window.maxsize(width = window_size[0], height = window_size[1])
window.configure(background = "white")
upload_button = tkinter.Button(window, text = "Add Torrent File", command = get_torrent_file)
upload_button.place(x = window_size[0] / 2.5, y = window_size[1] / 2.5)
window.grid_columnconfigure(1, weight = 1)
window.mainloop()