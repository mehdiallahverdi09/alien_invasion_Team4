import math

import pygame

from fonts import get_font


class Button:
    """Menyuda basıla bilən düymə: ikon + yazı. Seçiləndə böyüyür və qızılı rəngə çalır."""

    def __init__(self, text: str, center: tuple, icon=None, size=(330, 56)) -> None:
        self.text = text
        self.icon = icon
        self.rect = pygame.Rect(0, 0, *size)  # kliklənən (sabit) sahə
        self.rect.center = center
        self.font = get_font(25, bold=True)
        self.icon_font = get_font(20, bold=True)

    def draw(self, screen, selected: bool) -> None:
        r = self.rect.inflate(18, 6) if selected else self.rect

        # kölgə
        shadow = r.move(0, 5)
        pygame.draw.rect(screen, (0, 12, 35), shadow, border_radius=16)

        if selected:
            fill, border = (255, 196, 54), (255, 255, 255)
            top_light = (255, 226, 130)
            text_color = (25, 35, 55)
        else:
            fill, border = (16, 62, 108), (105, 168, 225)
            top_light = (34, 92, 150)
            text_color = (255, 255, 255)

        pygame.draw.rect(screen, fill, r, border_radius=16)
        # yuxarı hissədə işıqlı zolaq (şüşə effekti)
        glow = pygame.Rect(r.left + 6, r.top + 4, r.width - 12, r.height // 2 - 4)
        pygame.draw.rect(screen, top_light, glow, border_radius=11)
        pygame.draw.rect(screen, border, r, 3, border_radius=16)

        text_cx = r.centerx + (18 if self.icon else 0)
        img = self.font.render(self.text, True, text_color)
        screen.blit(img, img.get_rect(center=(text_cx, r.centery)))
        if self.icon:
            self._draw_icon(screen, text_color, r.left + 38, r.centery)

    def _draw_icon(self, screen, color, cx: int, cy: int) -> None:
        k = self.icon
        if k == "play":
            pygame.draw.polygon(screen, color, [(cx - 7, cy - 11), (cx - 7, cy + 11), (cx + 11, cy)])
        elif k == "pause":
            pygame.draw.rect(screen, color, (cx - 9, cy - 10, 6, 20), border_radius=2)
            pygame.draw.rect(screen, color, (cx + 3, cy - 10, 6, 20), border_radius=2)
        elif k == "help":
            pygame.draw.circle(screen, color, (cx, cy), 12, 3)
            q = self.icon_font.render("?", True, color)
            screen.blit(q, q.get_rect(center=(cx, cy + 1)))
        elif k == "quit":
            pygame.draw.line(screen, color, (cx - 9, cy - 9), (cx + 9, cy + 9), 4)
            pygame.draw.line(screen, color, (cx - 9, cy + 9), (cx + 9, cy - 9), 4)
        elif k == "menu":
            pygame.draw.polygon(screen, color, [(cx - 13, cy), (cx, cy - 12), (cx + 13, cy)])
            pygame.draw.rect(screen, color, (cx - 8, cy, 16, 11))
        elif k == "retry":
            rect = pygame.Rect(cx - 10, cy - 10, 20, 20)
            pygame.draw.arc(screen, color, rect, 0.7, 2 * math.pi - 0.3, 3)
            pygame.draw.polygon(screen, color, [(cx + 12, cy - 8), (cx + 12, cy + 3), (cx + 2, cy - 3)])
