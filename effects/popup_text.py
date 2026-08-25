import pygame
import random

class PopupText:

    def __init__(self, x, y, text):

        self.x = x
        self.y = y

        self.text = text

        self.timer = 180

        self.font = pygame.font.Font(None, 36)

        self.color = random.choice([(255,255,0),(255,120,120),(0,255,255),(255,120,255),(0,255,0),(255,255,255)])

    def update(self):

        self.y -= 0.35

        self.timer -= 1

    def draw(self, screen):

        image = self.font.render(self.text, True, self.color)

        screen.blit(image, (self.x, self.y))

    def finished(self):

        return self.timer <= 0