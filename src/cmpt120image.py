import pygame
import numpy

def init():
    pygame.init()
    return True

def get_image(filename):
    image = pygame.image.load(filename)
    return pygame.surfarray.array3d(image).transpose(1, 0, 2).tolist()

def save_image(pixels, filename):
    nparray = numpy.asarray(pixels).transpose(1, 0, 2)
    screen = pygame.display.set_mode((nparray.shape[0], nparray.shape[1]))
    pygame.surfarray.blit_array(screen, nparray)
    pygame.image.save(screen, filename)

def show_image(pixels):
    nparray = numpy.asarray(pixels).transpose(1, 0, 2)
    surf = pygame.surfarray.make_surface(nparray)
    screen = pygame.display.set_mode((nparray.shape[0], nparray.shape[1]))
    screen.blit(surf, (0, 0))
    pygame.display.update()

def get_black_image(width, height):
    return [[[0,0,0] for _ in range(width)] for _ in range(height)]

def get_white_image(width, height):
    return [[[255,255,255] for _ in range(width)] for _ in range(height)]
