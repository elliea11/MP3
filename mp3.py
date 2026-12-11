import pygame
from PIL import Image

playlist = [
    {
        "title": "Song 1",
        "artist": "Artist 1",
        "file": "music/song1.mp3",
        "art": "album_art/cover1.jpg"
    },
    {
        "title": "Song 2",
        "artist": "Artist 2",
        "file": "music/song2.mp3",
        "art": "album_art/cover2.jpg"
    },
    {
        "title": "Song 3",
        "artist": "Artist 3",
        "file": "music/song3.mp3",
        "art": "album_art/cover3.jpg"
    }
]


pygame.init()
pygame.mixer.init()


current_song = 0


pygame.mixer.music.load(playlist[current_song]["file"])
pygame.mixer.music.play()

print("Now playing:", playlist[current_song]["title"])
print("Artist:", playlist[current_song]["artist"])