import os

import pygame

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class Ship:
    """Ekranın SOL kənarında duran, yuxarı-aşağı hərəkət edən qayıq."""

    def __init__(self, ai_settings, screen) -> None:
        self.screen = screen
        self.ai_settings = ai_settings
        self.screen_rect = screen.get_rect()

        image = pygame.image.load(os.path.join(BASE_DIR, "images", "ship.png"))
        w, h = image.get_size()
        new_w = ai_settings.ship_width
        self.image = pygame.transform.scale(
            image, (new_w, int(new_w * h / w))).convert_alpha()
        self.rect = self.image.get_rect()
        self.reset()

    def reset(self) -> None:
        """Qayığı başlanğıc yerinə (solda, ortada) qaytarır, hərəkəti dayandırır."""
        self.rect.left = self.ai_settings.ship_margin_left
        self.rect.centery = (self.ai_settings.hud_height + self.screen_rect.bottom) // 2
        self.y = float(self.rect.centery)
        self.moving_up = False
        self.moving_down = False
        self.turbo = False

    def update(self, dt: float) -> None:
        """dt — son kadrdan keçən vaxt (saniyə). Sürət kadr tezliyindən asılı deyil."""
        speed = self.ai_settings.ship_speed
        if self.turbo:
            speed *= self.ai_settings.turbo_multiplier
        if self.moving_up:
            self.y -= speed * dt
        if self.moving_down:
            self.y += speed * dt

        half = self.rect.height / 2
        top_limit = self.ai_settings.hud_height + half
        bottom_limit = self.screen_rect.bottom - half
        self.y = max(top_limit, min(self.y, bottom_limit))
        self.rect.centery = round(self.y)

    def blitme(self) -> None:
        self.screen.blit(self.image, self.rect)
