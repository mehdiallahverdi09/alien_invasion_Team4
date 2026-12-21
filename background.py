import math
import random

import pygame


class Background:
    """Dəniz mənzərəsi: dərinliyə doğru tünd olan su, işıq şüaları, qum, qayalar,
    yosunlar və yuxarı qalxan qabarcıqlar."""

    def __init__(self, ai_settings, screen) -> None:
        self.screen = screen
        self.w = ai_settings.screen_width
        self.h = ai_settings.screen_height
        self.base = self._build_base().convert()
        self.bubbles = [self._new_bubble(initial=True) for _ in range(28)]

    # ---------- sabit şəkil (bir dəfə çəkilir) ----------
    def _build_base(self) -> pygame.Surface:
        w, h = self.w, self.h
        surf = pygame.Surface((w, h))

        top, bottom = (50, 160, 215), (4, 22, 62)
        for y in range(h):
            t = y / h
            color = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
            pygame.draw.line(surf, color, (0, y), (w, y))

        # günəş şüaları
        rays = pygame.Surface((w, h), pygame.SRCALPHA)
        for x in range(-120, w, 150):
            pygame.draw.polygon(rays, (255, 255, 255, 16),
                                [(x, 0), (x + 70, 0), (x + 290, h), (x + 130, h)])
        surf.blit(rays, (0, 0))

        # dəniz dibi (qum)
        sand_top = h - 48
        back = [(0, h)] + [(x, sand_top - 6 + int(8 * math.sin(x / 70)))
                           for x in range(0, w + 20, 20)] + [(w, h)]
        front = [(0, h)] + [(x, sand_top + 8 + int(7 * math.sin(x / 50 + 2)))
                            for x in range(0, w + 20, 20)] + [(w, h)]
        pygame.draw.polygon(surf, (150, 130, 85), back)
        pygame.draw.polygon(surf, (196, 172, 112), front)

        # yosunlar
        for x, height in [(60, 90), (210, 70), (350, 105), (570, 80),
                          (700, 100), (860, 75), (950, 60)]:
            pts = []
            for i in range(0, height, 6):
                pts.append((x + math.sin(i * 0.12 + x) * 8, sand_top + 14 - i))
            pygame.draw.lines(surf, (20, 110, 70), False, pts, 6)
            pygame.draw.lines(surf, (45, 165, 95), False, [(px + 1, py) for px, py in pts], 3)

        # qayalar
        for x, r in [(130, 26), (450, 18), (790, 30), (930, 17)]:
            rect = pygame.Rect(x - r, sand_top + 4, r * 2, int(r * 1.3))
            pygame.draw.ellipse(surf, (70, 82, 98), rect)
            pygame.draw.ellipse(surf, (105, 118, 135),
                                rect.inflate(-r // 2, -r // 2).move(-r // 6, -r // 6))
        return surf

    # ---------- qabarcıqlar ----------
    def _new_bubble(self, initial: bool = False) -> list:
        x = random.randint(0, self.w)
        y = random.randint(0, self.h) if initial else self.h + random.randint(0, 60)
        return [x, float(y), random.randint(2, 6), random.uniform(30, 85)]  # sürət: piksel/saniyə

    def update(self, dt: float) -> None:
        for i, b in enumerate(self.bubbles):
            b[1] -= b[3] * dt
            b[0] += math.sin(b[1] / 25) * 15 * dt
            if b[1] < -b[2]:
                self.bubbles[i] = self._new_bubble()

    def draw(self, screen) -> None:
        screen.blit(self.base, (0, 0))
        for x, y, r, _ in self.bubbles:
            pygame.draw.circle(screen, (190, 228, 255), (int(x), int(y)), r, 1)
            pygame.draw.circle(screen, (235, 247, 255), (int(x - r * 0.3), int(y - r * 0.3)),
                               max(1, r // 3))
