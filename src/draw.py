from . import cmpt120image as ci
import random

def recolor_image(img, color):
    h = len(img)
    w = len(img[0])
    out = ci.get_black_image(w, h)
    for r in range(h):
        for c in range(w):
            out[r][c] = color if img[r][c] != [255,255,255] else img[r][c]
    return out

def minify(img):
    h = len(img)
    w = len(img[0])
    nh = h // 2
    nw = w // 2
    out = ci.get_black_image(nw, nh)
    for r in range(0, h-1, 2):
        for c in range(0, w-1, 2):
            p = [img[r][c], img[r][c+1], img[r+1][c], img[r+1][c+1]]
            out[r//2][c//2] = [
                sum(x[0] for x in p)//4,
                sum(x[1] for x in p)//4,
                sum(x[2] for x in p)//4
            ]
    return out

def mirror(img):
    h = len(img)
    w = len(img[0])
    out = ci.get_black_image(w, h)
    for r in range(h):
        out[r] = img[r][::-1]
    return out

def draw_item(canvas, item, row, col):
    for r in range(len(item)):
        for c in range(len(item[0])):
            if item[r][c] != [255,255,255]:
                canvas[row+r][col+c] = item[r][c]
    return canvas

def distribute_items(canvas, item, n):
    for _ in range(n):
        r = random.randint(0, len(canvas)-len(item))
        c = random.randint(0, len(canvas[0])-len(item[0]))
        draw_item(canvas, item, r, c)
    return canvas
