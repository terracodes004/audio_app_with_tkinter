from tkinter import *
import pygame
from tkinter.ttk import Progressbar 
from pygame.locals import *
import func
pygame.init()
import time
from pygame.mixer import Sound

root = Tk("Music_app")
root.geometry("+500+90")
menu = Menu(root)
root.config(menu=menu)
recent_files = open("rcf.txt").read().split(",")
def play_music(path, index = func.index):
    func.song = func.music.load(path)
    func.music.play()
    func.song = Sound(path)
    func.index = index
    func.playing = True
    name.config(text=path)
    func.song_playing = path
    print(func.index, "Garri is good")
    pro_incr()

def playlist_win():
    top = Toplevel(root)
    top.geometry("+550+140")
    top.title("Playlist")
    print(func.files)
    for i in range(0, len(func.files)):
        j = func.files[i]
        
        Button(top, text=j, command= lambda j=j, i=i:play_music(j, i)).pack(expand=1, fill=BOTH)

def opnn(type, namee):
    func.open_file(type, namee)
    pro_incr()
    print(func.song)
    
def pausee():
    playing = func.playing
    print(playing)
    if(playing):
        func.music.pause()
        pause.config(text="▶")
        func.playing = False
        pro.stop()
        print(func.song.get_length())    
        print(func.music.get_pos())
        pro.config(value=func.music.get_pos()/1000)
    else:
        func.music.unpause()
        pause.config(text="||")
        func.playing = True
        pro.start(1000)
        print(func.song.get_length())    
        print(func.music.get_pos()/1000) 
        
def rcf():
    topp = Toplevel(root)
    topp.geometry("+550+140")
    topp.title("Recent Files")
    
    for i in range(0, len(func.recent)):
        j = func.recent[i]
        
        Button(topp, text=j, command= lambda j=j, i=i:play_music(j, i)).pack(expand=1, fill=BOTH)
def next():
    func.music.set_pos(func.song.get_length())
def prev():
    func.index -=1
    play_music(func.files[func.index])
menu.add_command(label="open file" ,command=lambda:opnn("file", name))
menu.add_command(label="open folder", command=lambda:opnn("dir", name))
menu.add_command(label="open recent", command=rcf)
menu.add_command(label="Show Playlist", command=playlist_win)
menu.add_command(label="quit", command=root.quit)

root.config(background="black",bg="black")
pro = Progressbar(root,value=11, orient=HORIZONTAL)
eve = PhotoImage(file="Eleeven.png")
controls = LabelFrame(root)
icon = Label(root, image=eve, background="black")
back = Button(controls, text="<<", relief="groove", padx=12, command=prev)
pause = Button(controls, text="||",  relief="groove", padx=12, command=pausee)
front = Button(controls, text=">>",  relief="groove",command=next, padx=12)
name = Label(controls, text="Select a song")
pro.config(value=1)

icon.pack(expand=1, fill=BOTH)
controls.pack(fill="x", side=BOTTOM)
pro.pack(fill="x",side=BOTTOM)
back.grid(column=0, row=0, sticky=W)
pause.grid(column=1, row=0)
front.grid(column=2, row=0, sticky=E)
name.grid(column=3, row=0)
def pro_incr():
    if func.proceed:
        pro.config(maximum=func.song.get_length(), value=0)
        print(func.song.get_length())    
        print(func.music.get_pos()/1000)

        pro.start(1000)
def roo(ev):
    pos = (ev.x/root.winfo_width())*func.song.get_length()
    print(f"Garri :{root.winfo_vrootwidth()}")
    pro.config(value=pos)
    func.music.set_pos(float(pos))
    bbb()

def bbb(ev=None):
    if func.playing and not func.music.get_busy():
        pro.stop()
pro.bind("<Button-1>", roo)
pro.bind("<Motion>", bbb)
music_event = pygame.USEREVENT + 1
func.music.set_endevent(music_event)
def custom_event():
    
    for ev in pygame.event.get():
        if ev.type == music_event:
            func.index +=1
            print(func.files)
            try:
                play_music(func.files[func.index])
            except:
            
                pro.stop()
    root.after(100, custom_event)
print(root.winfo_vrootwidth())
custom_event()
root.mainloop()