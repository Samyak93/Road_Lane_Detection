from tkinter import *
from tkvideo import tkvideo

def get(file):
    # create instance fo window
    root = Toplevel()
    # set window title
    root.title('Road Sign Detection')
    # create label
    video_label = Label(root)
    video_label.pack()
    # read video to display on label
    player = tkvideo(file, video_label,
                     loop = 0, size = (700, 500))
    player.play()
    root.mainloop()

