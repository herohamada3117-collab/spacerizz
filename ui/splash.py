import pygame
from settings import *


class splash:

    def __init__(self):

        self.timer = 0
        self.duration = FPS * 3      # 3 seconds

        self.title_font = pygame.font.Font(None, 90)
        self.text_font = pygame.font.Font(None, 35)

    def update(self):

        self.timer += 1

        if self.timer >= self.duration:
            return True      # Splash finished

        return False

    def draw(self, screen):

        title = self.title_font.render(
            "SPACE RIZZ",
            True,
            WHITE
        )

        text = self.text_font.render(
            "Made by godzilla boii",
            True,
            (180,180,180)
        )

        screen.blit(
            title,
            (
                WIDTH//2-title.get_width()//2,
                HEIGHT//2-70
            )
        )

        screen.blit(
            text,
            (
                WIDTH//2-text.get_width()//2,
                HEIGHT//2+20
            )
        )