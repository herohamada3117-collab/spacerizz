import pygame

class Explosion:

    def __init__(self, x, y):

        self.x = x
        self.y = y

        self.radius = 5

        self.max_radius = 40

        self.finished = False

    def update(self):

        self.radius += 2

        if self.radius >= self.max_radius:

            self.finished = True

    def draw(self, screen):

        pygame.draw.circle(
            screen,
            (255,180,0),
            (int(self.x), int(self.y)),
            self.radius,
            3
        )