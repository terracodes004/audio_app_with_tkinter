from pygame.mixer import music
from tkinter.filedialog import *
import os
from pygame.mixer import Sound
index = 0
files = None
song = None
folder = None
song_playing = None
playing = False
recent = open("rcf.txt","r").read().split(",")
write = open("rcf.txt","a")
def open_file(type, name):
    global playing, song, song_playing, files, proceed, recent, write
    if type == "file":
        file = askopenfilename(defaultextension="*.mp4", title="Open Audio file", filetypes=[("Mp3 files", "*.mp3"),("ogg files", "*.ogg"),("Wav files", "*.wav"), ("All files", "*.*")])
        try:
            files = [file]

            song = music.load(files[0])
            music.play()
            print(music.get_pos())
            song_playing = files[0]
            song = Sound(song_playing)
            if(open("rcf.txt","r").read()!=""):
                print(f",{files[0]}")
                write.write(f",{files[0]}")
                write.close()
            else:
                print(f",{file[0]}")
                write.write(f"{files[0]}")
                write.close()
            recent.append(files[0])
            write = open("rcf.txt","a")

            playing = True

            proceed = 1
        except:
            proceed = 0
    else:
        folder = askdirectory(title="Files Playlist")
        files = []
        try:
            for li in os.listdir(folder):
                if li.endswith(".mp3") or li.endswith(".ogg") or li.endswith(".wav"):
                    files.append(f"{folder}/{li}")
                    # music.queue(f"{folder}/{li}")
            song = music.load(files[0])
            music.play()
            
            song = Sound(files[0])

            playing = True
            proceed = 1
        except:
            print("No folder")
            proceed = 0
    if proceed:
        name.config(text=files[0])
        song_playing = files[0]

