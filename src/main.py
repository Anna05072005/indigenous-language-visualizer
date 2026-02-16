import random
import pygame
from . import draw
from . import cmpt120image as img

DATA = "data/blackfoot.csv"
IMAGES = "assets/images"
SOUNDS = "assets/sounds"

def load_words():
    with open(DATA, "r", encoding="utf-8") as f:
        return [x.strip() for x in f if x.strip()]

def init_audio():
    pygame.mixer.init()

def play_sound(word):
    path = f"{SOUNDS}/{word}.wav"
    pygame.mixer.music.load(path)
    pygame.mixer.music.play()

def show_image(word):
    path = f"{IMAGES}/{word}.png"
    pixels = img.get_image(path)
    pixels = draw.minify(pixels)
    pixels = draw.recolor_image(pixels, [random.randint(0,255), random.randint(0,255), random.randint(0,255)])
    pixels = draw.mirror(pixels)
    img.show_image(pixels)

def show_word(word):
    show_image(word)
    play_sound(word)
    input()

def main():
    words = load_words()
    init_audio()

    while True:
        for i, w in enumerate(words, 1):
            print(i, w)
        print("r=random  q=quit")

        c = input().strip().lower()

        if c == "q":
            break
        if c == "r":
            show_word(random.choice(words))
        elif c.isdigit():
            idx = int(c)
            if 1 <= idx <= len(words):
                show_word(words[idx - 1])

if __name__ == "__main__":
    main()







