import pygame
pygame.mixer.init()

def set_music_volume(volume):
    pygame.mixer.music.set_volume(volume)

def play_music(path):
    pygame.mixer.music.load(path)
    pygame.mixer.music.play(-1)

def play_sound(path):
    sound = pygame.mixer.sound(path)
    sound.play()