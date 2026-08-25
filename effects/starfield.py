import random
import pygame

from settings import *


class Star:

    def __init__(self):

        self.reset()

        self.y = random.randint(0, HEIGHT)

    def reset(self):

        self.x = random.randint(0, WIDTH)
        self.y = 0

        self.radius = random.choice([1, 2, 3])

        self.speed = random.uniform(1, 6)

        self.color = random.choice([
            (255,255,255),
            (180,220,255),
            (255,240,180)
        ])

    def update(self):

        self.y += self.speed

        if self.y > HEIGHT:

            self.x = random.randint(0, WIDTH)
            self.y = -5

    def draw(self, screen):

        pygame.draw.circle(
            screen,
            self.color,
            (int(self.x), int(self.y)),
            self.radius
        )


class starfield:

    def __init__(self):

        self.stars = [Star() for _ in range(180)]

    def update(self):

        for star in self.stars:
            star.update()

    def draw(self, screen):

        for star in self.stars:
            star.draw(screen)