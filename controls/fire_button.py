import pygame

class FireButton:

    def __init__(self, width, height):

        self.radius = 45

        self.x = width - 90
        self.y = height - 90

    def is_pressed(self, x, y):

        dx = x - self.x
        dy = y - self.y

        return dx * dx + dy * dy <= self.radius * self.radius

    def draw(self, screen):

        pygame.draw.circle(
            screen,
            (220, 50, 50),
            (self.x, self.y),
            self.radius
        )

        pygame.draw.circle(
            screen,
            (255,255,255),
            (self.x, self.y),
            self.radius,
            3
        )