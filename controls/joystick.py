import pygame
import math

class Joystick:

    def __init__(self):

        self.radius = 60
        self.knob_radius = 25

        self.active = False

        self.base_x = 0
        self.base_y = 0

        self.knob_x = 0
        self.knob_y = 0

        self.dx = 0
        self.dy = 0

    def start(self, x, y):

        self.active = True

        self.base_x = x
        self.base_y = y

        self.knob_x = x
        self.knob_y = y

    def move(self, x, y):

        if not self.active:
            return

        dx = x - self.base_x
        dy = y - self.base_y

        distance = math.hypot(dx, dy)

        if distance > self.radius:

            angle = math.atan2(dy, dx)

            dx = math.cos(angle) * self.radius
            dy = math.sin(angle) * self.radius

        self.knob_x = self.base_x + dx
        self.knob_y = self.base_y + dy

        self.dx = dx / self.radius
        self.dy = dy / self.radius

    def stop(self):

        self.active = False

        self.dx = 0
        self.dy = 0

    def draw(self, screen):

        if not self.active:
            return

        pygame.draw.circle(
            screen,
            (90, 90, 90),
            (int(self.base_x), int(self.base_y)),
            self.radius,
            4
        )

        pygame.draw.circle(
            screen,
            (0, 180, 255),
            (int(self.knob_x), int(self.knob_y)),
            self.knob_radius
        )