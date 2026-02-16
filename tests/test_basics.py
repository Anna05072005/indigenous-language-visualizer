import os

DATA="data/blackfoot.csv"
IMG="assets/images"
SND="assets/sounds"

def test_assets():
    with open(DATA) as f:
        words=[x.strip() for x in f if x.strip()]

    for w in words:
        assert os.path.exists(f"{IMG}/{w}.png")
        assert os.path.exists(f"{SND}/{w}.wav")
