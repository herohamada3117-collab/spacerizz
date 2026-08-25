import pygame
from settings import *

class HUD:

    def __init__(self):

        self.font = pygame.font.Font(None, 36)

    def draw(self, screen, score, mode,wave):


        # Score
        score_text = self.font.render(
            f"Score : {score}",
            True,
            WHITE
        )

        # Mode
        mode_text = self.font.render(
            f"Mode : {mode}",
            True,
            WHITE
        )
        #wave
        wave_text = self.font.render(
            f"wave: {wave}",True,WHITE
        )
        screen.blit(wave_text,(20,140))
        screen.blit(score_text, (20, 60))
        screen.blit(mode_text, (20, 100))