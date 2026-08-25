import pygame
from settings import *

class Bullet:

    def __init__(self, x, y):

        self.x = x
        self.y = y

        self.width = 6
        self.height = 18

        self.speed = 12

        self.rect = pygame.Rect(
            self.x,
            self.y,
            self.width,
            self.height
        )

    def update(self):

        self.y -= self.speed

        self.rect.y = self.y

    def draw(self, screen):

        pygame.draw.rect(
            screen,
            (0,255,255),
            self.rect,
            border_radius=3
        )

    def off_screen(self):

        return self.y < -20