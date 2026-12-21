import random

import pygame
from pygame.sprite import Sprite

_image_cache: dict = {}


def make_fish_image(width: int, height: int, color) -> pygame.Surface:
    """Balığı koda görə çəkir (şəkil faylı lazım deyil). Burnu SOLA baxır.
    Şəkil bir dəfə çəkilib yadda saxlanır (kadr sürəti üçün)."""
    key = (width, height, color)
    if key in _image_cache:
        return _image_cache[key]

    surf = pygame.Surface((width, height), pygame.SRCALPHA)
    dark = tuple(int(c * 0.65) for c in color)
    tail_w = width // 4
    body = pygame.Rect(0, 0, width - tail_w + 6, height)

    mid_y = height // 2
    pygame.draw.polygon(surf, dark, [(body.right - 6, mid_y), (width, 0), (width, height)])
    pygame.draw.ellipse(surf, color, body)
    pygame.draw.ellipse(surf, dark, body, 3)
    pygame.draw.polygon(surf, dark, [
        (width // 2 - 6, 4), (width // 2 + 12, 4), (width // 2, height // 2 - 2)])
    eye = (width // 5, height // 3)
    pygame.draw.circle(surf, (255, 255, 255), eye, max(3, height // 7))
    pygame.draw.circle(surf, (0, 0, 0), eye, max(2, height // 14))

    if pygame.display.get_surface() is not None:
        surf = surf.convert_alpha()
    _image_cache[key] = surf
    return surf


class Fish(Sprite):
    """Sağdan sola üzən rəngli balıq. Rəngi və adı təsadüfi seçilir."""

    def __init__(self, ai_settings, screen) -> None:
        super().__init__()
        self.screen = screen
        self.color_name, self.color = random.choice(ai_settings.fish_colors)

        self.image = make_fish_image(
            ai_settings.fish_width, ai_settings.fish_height, self.color)
        self.rect = self.image.get_rect()

        screen_rect = screen.get_rect()
        self.rect.left = screen_rect.right
        top = ai_settings.hud_height + 5
        bottom = screen_rect.bottom - ai_settings.seabed_height - self.rect.height
        self.rect.y = random.randint(top, bottom)

        self.x = float(self.rect.x)
        self.speed = random.uniform(
            ai_settings.fish_speed_min, ai_settings.fish_speed_max)

    def update(self, dt: float) -> None:
        self.x -= self.speed * dt
        self.rect.x = round(self.x)

    def draw_fish(self) -> None:
        self.screen.blit(self.image, self.rect)
