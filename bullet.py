import pygame
from pygame.sprite import Sprite


class Bullet(Sprite):
    """Qayığın ucundan SAĞA doğru uçan torpeda."""

    def __init__(self, ai_settings, screen, ship) -> None:
        super().__init__()
        self.screen = screen

        # Üfüqi torpeda: eni uzun, hündürlüyü qısa
        self.rect = pygame.Rect(
            0, 0, ai_settings.bullet_height, ai_settings.bullet_width)
        self.rect.centery = ship.rect.centery
        self.rect.left = ship.rect.right

        self.x = float(self.rect.x)
        self.color = ai_settings.bullet_color
        self.speed = ai_settings.bullet_speed

    def update(self, dt: float) -> None:
        self.x += self.speed * dt
        self.rect.x = round(self.x)

    def draw_bullet(self) -> None:
        pygame.draw.rect(self.screen, self.color, self.rect)
