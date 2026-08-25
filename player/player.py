import pygame
from settings import *
from resource_path import resource_path

class Player:

    def __init__(self):

        self.width = 60
        self.height = 60

        self.image = pygame.image.load(
            resource_path("assets/player/ship.png")
        ).convert_alpha()

        self.image = pygame.transform.scale(
            self.image,
            (self.width, self.height)
        )

        self.x = WIDTH // 2 - self.width // 2
        self.y = HEIGHT - 120

        self.speed = 10

        self.rect = pygame.Rect(
            self.x,
            self.y,
            self.width,
            self.height
        )

    def move_to(self, x, y):

        self.x = x - self.width // 2
        self.y = y - self.height // 2

        self.x = max(0, min(self.x, WIDTH - self.width))
        self.y = max(0, min(self.y, HEIGHT - self.height))

        self.rect.topleft = (self.x, self.y)

    def update(self):

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.x -= self.speed

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x += self.speed

        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.y -= self.speed

        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.y += self.speed

        self.x = max(0, min(self.x, WIDTH - self.width))
        self.y = max(0, min(self.y, HEIGHT - self.height))

        self.rect.topleft = (self.x, self.y)

    def draw(self, screen):

        screen.blit(self.image, (self.x, self.y))