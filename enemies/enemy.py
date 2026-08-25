import pygame
import random

from settings import *

class Enemy:

    def __init__(self):

        self.width = 50
        self.height = 50

        self.x = random.randint(
            0,
            WIDTH - self.width
        )

        self.y = -self.height

        self.speed = random.randint(5,7)

        self.color = (255,80,80)

        self.rect = pygame.Rect(
            self.x,
            self.y,
            self.width,
            self.height
        )

    def update(self):

        self.y += self.speed

        self.rect.x = self.x
        self.rect.y = self.y

    def draw(self,screen):

        pygame.draw.rect(
            screen,
            self.color,
            self.rect,
            border_radius=6
        )

    def off_screen(self):

        return self.y > HEIGHT