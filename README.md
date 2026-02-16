# Indigenous Language Vocabulary Visualizer

## Overview

This project is an interactive vocabulary learning tool that connects Indigenous language words with images and audio pronunciation.

A Python program loads a vocabulary list from a CSV file, displays the matching icon for a selected word, and plays the corresponding `.wav` audio file. The objective is to demonstrate a complete mini-application workflow including data loading, asset management (images + audio), and simple user interaction.

---

## Dataset

- File: `data/blackfoot.csv`
- Format: one word per line (used as the key for matching assets)

For each word in the CSV, the project expects:
- Image: `assets/images/<word>.png`
- Audio: `assets/sounds/<word>.wav`

---

## Project Structure

```
indigenous-language-visualizer/
├── assets/
│ ├── images/
│ │ ├── apples.png
│ │ ├── bread.png
│ │ ├── burger.png
│ │ ├── child.png
│ │ ├── coffee.png
│ │ ├── dog.png
│ │ ├── door.png
│ │ ├── eggs.png
│ │ ├── fish.png
│ │ ├── oranges.png
│ │ ├── salt.png
│ │ └── tipi.png
│ └── sounds/
│ ├── apples.wav
│ ├── bread.wav
│ ├── burger.wav
│ ├── child.wav
│ ├── coffee.wav
│ ├── dog.wav
│ ├── door.wav
│ ├── eggs.wav
│ ├── fish.wav
│ ├── oranges.wav
│ ├── salt.wav
│ └── tipi.wav
├── data/
│ └── blackfoot.csv
├── src/
│ ├── init.py
│ ├── main.py
│ ├── draw.py
│ └── cmpt120image.py
├── tests/
│ └── test_assets.py
├── requirements.txt
└── README.md
```

---

## Methodology

- Load vocabulary words from a CSV file
- Present an interactive menu to select a word (by number) or choose a random word
- Load and display the selected word’s image using a lightweight image utility
- Apply simple image transformations (minify, recolor, mirror) before display
- Play the matching audio pronunciation using Pygame’s mixer module

---

## Results

The program successfully:
- loads the vocabulary list from `data/blackfoot.csv`
- displays the correct image for a chosen word
- plays the matching pronunciation audio
- applies transformations (smaller image size, recolor, mirror) to the displayed icon

---

## How to Run

From the project root directory:

```bash
pip install -r requirements.txt
python -m src.main
```

---

## Technologies
- Python
- Pygame
- NumPy

---

## Author

Anna Cherkashina  
BSc Data Science, Simon Fraser University
