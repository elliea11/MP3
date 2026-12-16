import tkinter as tk

window = tk.Tk()

import pygame
from PIL import Image

playlist = [
    {
        "title": "Hate That I Made You Love Me",
        "artist": "Ariana Grande",
        "file": "music/song1.mp3",
        "art": "album_art/cover1.jpg"
    },
    {
        "title": "We Can't Be Friends",
        "artist": "Ariana Grande",
        "file": "music/song2.mp3",
        "art": "album_art/cover2.jpg"
    },
    {
        "title": "The Boy Is Mine",
        "artist": "Ariana Grande",
        "file": "music/song3.mp3",
        "art": "album_art/cover3.jpg"
    }
]


pygame.init()
pygame.mixer.init()


current_song = 0

def play():
    pygame.mixer.music.load(playlist[current_song]["file"])
    pygame.mixer.music.play()

print("Now playing:", playlist[current_song]["title"])
print("Artist:", playlist[current_song]["artist"])

label = tk.Label(
    window,
    text="Welcome!",
    font=("Arial", 18, "bold"),
    fg="white",          # text color
    bg="#2b6cb0",        # background color
    padx=20, pady=10,    # space inside the label
)
label.pack(pady=10)

play()








