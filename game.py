import pygame
import random

from settings import *
from managers.game_state import *

from player.player import Player
from bullets.bullet import Bullet
from enemies.enemy import Enemy

from effects.starfield import starfield
from effects.explosion import Explosion
from effects.popup_text import PopupText

from ui.splash import splash
from ui.menu import menu
from ui.pause import PauseMenu
from ui.hud import HUD

from managers.wave_manager import WaveManager
from controls.joystick import Joystick
from controls.fire_button import FireButton
from resource_path import resource_path


class Game:

    def __init__(self):

        pygame.init()
        pygame.mixer.init()
        self.music_list = [
            "assets/music/music1.ogg",
            "assets/music/music2.ogg",
            "assets/music/music3.ogg",
            "assets/music/music4.ogg",
            "assets/music/music5.ogg",
            "assets/music/music6.ogg",
            "assets/music/Baarishein.ogg"

        ]
        pygame.mixer.music.set_endevent(pygame.USEREVENT +1)
        self.play_random_music()

        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption(TITLE)

        self.clock = pygame.time.Clock()
        self.running = True

        self.starfield = starfield()
        self.splash = splash()
        self.menu = menu()
        self.pause_menu = PauseMenu()
        self.player = Player()
        self.hud = HUD()
        self.wave_manager = WaveManager()
        self.joystick = Joystick()
        self.fire_button = FireButton(WIDTH,HEIGHT)
        self.left_finger = None
        self.right_finger = None

        self.state = SPLASH
        self.current_mode = None

        self.score = 0

        self.enemies = []
        self.bullets = []
        self.explosions = []
        self.popup_messages = []

        self.fire_delay = 200
        self.last_shot = 0

        self.enemy_spawn_delay = 1000
        self.last_enemy_spawn = 0

        self.kill_messages = [
            "DYAMM!",
            "BONI!",
            "MINION!",
            "GODZILLA!",
            "GANJA!",
            "SUPERMAN!",
            "BADDIE!",
            "CHALEGI!",
            "VADA PAV!",
            "delulu"
        ]

    # ---------------- EVENTS ----------------

    def events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.USEREVENT + 1:
                self.play_random_music()

            elif self.state == MENU:

                action = self.menu.handle_event(event)

                if action == "khelo":
                    self.current_mode = "khelo"
                    self.state = GAME

                elif action == "exit":
                    self.running = False

            elif self.state == PAUSE:

                action = self.pause_menu.handle_event(event)

                if action == "resume":
                    pygame.mixer.music.unpause()
                    self.state = GAME

                elif action == "main menu":
                    pygame.mixer.music.stop()
                    self.state = MENU

                elif action == "quit":
                    self.running = False

            elif self.state == GAME:

               if event.type ==    pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.music.pause()
                    self.state = PAUSE
                elif event.key == pygame.K_SPACE:
                    self.shoot()
    #        music

    def play_random_music(self):
        song = random.choice(self.music_list)
        pygame.mixer.music.load(resource_path(song))
        pygame.mixer.music.set_volume(0.6)
        pygame.mixer.music.play()

    # ---------------- SHOOT ----------------

    def shoot(self):

        now = pygame.time.get_ticks()

        if now - self.last_shot > self.fire_delay:

            self.bullets.append(
                Bullet(
                    self.player.x + self.player.width // 2 - 3,
                    self.player.y
                )
            )

            self.last_shot = now

    # ---------------- ENEMY SPAWN ----------------

    def spawn_enemy(self):

        now = pygame.time.get_ticks()

        if (
            now - self.last_enemy_spawn >= self.enemy_spawn_delay
            and self.wave_manager.can_spawn()
        ):

            self.enemies.append(Enemy())
            self.wave_manager.enemy_spawned()

            self.last_enemy_spawn = now

    # ---------------- BULLETS ----------------

    def update_bullets(self):

        for bullet in self.bullets[:]:

            bullet.update()

            if bullet.off_screen():
                self.bullets.remove(bullet)

    # ---------------- ENEMIES ----------------

    def update_enemies(self):

        for enemy in self.enemies[:]:

            enemy.update()

            if enemy.off_screen():

                self.enemies.remove(enemy)
                self.wave_manager.enemy_killed()

    # ---------------- EFFECTS ----------------

    def update_effects(self):

        for explosion in self.explosions[:]:

            explosion.update()

            if explosion.finished:
                self.explosions.remove(explosion)

        for popup in self.popup_messages[:]:

            popup.update()

            if popup.finished():
                self.popup_messages.remove(popup)

    # ---------------- COLLISIONS ----------------

    def check_collisions(self):

        for bullet in self.bullets[:]:

            for enemy in self.enemies[:]:

                if bullet.rect.colliderect(enemy.rect):

                    self.explosions.append(
                        Explosion(
                            enemy.x + enemy.width // 2,
                            enemy.y + enemy.height // 2
                        )
                    )

                    self.popup_messages.append(
                        PopupText(
                            enemy.x,
                            enemy.y,
                            random.choice(self.kill_messages)
                        )
                    )

                    self.bullets.remove(bullet)
                    self.enemies.remove(enemy)

                    self.score += 50
                    self.wave_manager.enemy_killed()

                    return

    # ---------------- UPDATE ----------------

    def update(self):

        self.starfield.update()

        if self.state == SPLASH:

            if self.splash.update():
                self.state = MENU

        elif self.state == GAME:

            self.player.update()
            self.player.x += self.joystick.dx* self.player.speed
            self.player.y += self.joystick.dy* self.player.speed
            self.player.x =max(
                0,
                min(self.player.x,WIDTH - self.player.width)
            )
            self.player.y = max(
                0,
                min(self.player.y,HEIGHT - self.player.height)
            )
            self.player.rect.topleft=(
                self.player.x,
                self.player.y
            )

            self.spawn_enemy()
            self.update_bullets()
            self.update_enemies()
            self.update_effects()
            self.check_collisions()

            self.wave_manager.update()

    # ---------------- DRAW ----------------

    def draw(self):

        self.screen.fill(BACKGROUND)

        self.starfield.draw(self.screen)

        if self.state == SPLASH:

            self.splash.draw(self.screen)

        elif self.state == MENU:

            self.menu.draw(self.screen)

        elif self.state == GAME:

            self.hud.draw(
                self.screen,
                self.score,
                self.current_mode,
                self.wave_manager.wave
            )

            self.player.draw(self.screen)

            for enemy in self.enemies:
                enemy.draw(self.screen)

            for bullet in self.bullets:
                bullet.draw(self.screen)

            for explosion in self.explosions:
                explosion.draw(self.screen)

            for popup in self.popup_messages:
                popup.draw(self.screen)
            self.joystick.draw(self.screen)
            self.fire_button.draw(self.screen)

        elif self.state == PAUSE:

            self.player.draw(self.screen)
            self.pause_menu.draw(self.screen)

        pygame.display.flip()

    # ---------------- MAIN LOOP ----------------

    def run(self):

        while self.running:

            self.clock.tick(FPS)

            self.events()
            self.update()
            self.draw()

        pygame.quit()