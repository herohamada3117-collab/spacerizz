import pygame
from settings import *

class PauseMenu:

    def __init__(self):

        self.options = [
            "resume",
            "restart",
            "main menu",
            "quit"
        ]

        self.selected = 0

        self.title_font = pygame.font.Font(None, 80)
        self.option_font = pygame.font.Font(None, 50)

    def handle_event(self, event):

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP:
                self.selected = (self.selected - 1) % len(self.options)

            elif event.key == pygame.K_DOWN:
                self.selected = (self.selected + 1) % len(self.options)

            elif event.key == pygame.K_RETURN:
                return self.options[self.selected]

        return None

    def draw(self, screen):

        title = self.title_font.render(
            "PAUSED",
            True,
            WHITE
        )

        screen.blit(
            title,
            (
                WIDTH//2 - title.get_width()//2,
                120
            )
        )

        for i, option in enumerate(self.options):

            color = GREEN if i == self.selected else WHITE

            text = self.option_font.render(
                option,
                True,
                color
            )

            screen.blit(
                text,
                (
                    WIDTH//2 - text.get_width()//2,
                    260 + i * 70
                )
            )