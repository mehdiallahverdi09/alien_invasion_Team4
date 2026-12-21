"""Bonus 1: Sideways Shooter rejimi.

Gəmi ekranın SOL kənarında durur, yuxarı-aşağı hərəkət edir,
Space ilə güllələr SAĞA doğru uçur və sağ kənarı keçəndə silinir.
İşə salmaq üçün: python sideways_shooter.py
"""
import os
import sys

import pygame
from pygame.sprite import Group, Sprite

from settings import Settings

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class SidewaysShip:
    """Sol kənarda duran, yuxarı-aşağı gedən gəmi."""

    def __init__(self, ai_settings: Settings, screen) -> None:
        self.screen = screen
        self.ai_settings = ai_settings
        self.image = pygame.image.load(
            os.path.join(BASE_DIR, "images", "ship.png"))
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()
        self.rect.midleft = self.screen_rect.midleft
        self.y = float(self.rect.centery)
        self.moving_up = False
        self.moving_down = False

    def update(self) -> None:
        speed = self.ai_settings.ship_speed_factor
        if self.moving_up:
            self.y -= speed
        if self.moving_down:
            self.y += speed
        half = self.rect.height / 2
        self.y = max(half, min(self.y, self.screen_rect.bottom - half))
        self.rect.centery = self.y

    def blitme(self) -> None:
        self.screen.blit(self.image, self.rect)


class SidewaysBullet(Sprite):
    """Sağa doğru uçan güllə (rect.x artır)."""

    def __init__(self, ai_settings: Settings, screen, ship: SidewaysShip) -> None:
        super().__init__()
        self.screen = screen
        self.rect = pygame.Rect(
            0, 0, ai_settings.bullet_height, ai_settings.bullet_width)
        self.rect.centery = ship.rect.centery
        self.rect.left = ship.rect.right
        self.x = float(self.rect.x)
        self.color = ai_settings.bullet_color
        self.speed_factor = ai_settings.bullet_speed_factor

    def update(self) -> None:
        self.x += self.speed_factor
        self.rect.x = self.x

    def draw_bullet(self) -> None:
        pygame.draw.rect(self.screen, self.color, self.rect)


def check_events(ai_settings, screen, ship, bullets) -> None:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                ship.moving_up = True
            elif event.key == pygame.K_DOWN:
                ship.moving_down = True
            elif event.key == pygame.K_SPACE:
                if len(bullets) < ai_settings.bullets_allowed:
                    bullets.add(SidewaysBullet(ai_settings, screen, ship))
            elif event.key == pygame.K_q:
                sys.exit()
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_UP:
                ship.moving_up = False
            elif event.key == pygame.K_DOWN:
                ship.moving_down = False


def update_bullets(bullets, screen_rect) -> None:
    bullets.update()
    for bullet in bullets.copy():
        if bullet.rect.left >= screen_rect.right:
            bullets.remove(bullet)


def run_game() -> None:
    pygame.init()
    ai_settings = Settings()
    screen = pygame.display.set_mode(
        (ai_settings.screen_width, ai_settings.screen_height))
    pygame.display.set_caption(ai_settings.caption + " - Sideways")
    ship = SidewaysShip(ai_settings, screen)
    bullets = Group()
    clock = pygame.time.Clock()
    while True:
        check_events(ai_settings, screen, ship, bullets)
        ship.update()
        update_bullets(bullets, screen.get_rect())
        screen.fill(ai_settings.bg_color)
        for bullet in bullets.sprites():
            bullet.draw_bullet()
        ship.blitme()
        pygame.display.flip()
        clock.tick(ai_settings.fps)


if __name__ == "__main__":
    run_game()
