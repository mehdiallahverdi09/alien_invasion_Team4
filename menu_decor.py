import math
import os
import random

import pygame

from fish import make_fish_image

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class MenuDecor:
    """Əsas menyunun arxasında üzən balıqlar və yellənən qayıq (yalnız bəzək)."""

    def __init__(self, ai_settings, screen) -> None:
        self.screen = screen
        self.w = ai_settings.screen_width
        self.h = ai_settings.screen_height
        self.colors = [rgb for _, rgb in ai_settings.fish_colors]
        self.t = 0.0

        img = pygame.image.load(os.path.join(BASE_DIR, "images", "ship.png"))
        w, h = img.get_size()
        self.sub = pygame.transform.scale(img, (150, int(150 * h / w))).convert_alpha()

        self.fishes = [self._new_fish(initial=True) for _ in range(9)]

    def _new_fish(self, initial: bool = False) -> dict:
        width = random.randint(46, 100)
        img = make_fish_image(width, int(width * 0.55), random.choice(self.colors))
        x = random.randint(0, self.w) if initial else self.w + random.randint(20, 300)
        return {"img": img, "x": float(x),
                "y": random.randint(120, self.h - 120),
                "speed": random.uniform(25, 75),
                "phase": random.uniform(0, 6.28)}

    def update(self, dt: float) -> None:
        self.t += dt
        for i, f in enumerate(self.fishes):
            f["x"] -= f["speed"] * dt
            if f["x"] < -f["img"].get_width():
                self.fishes[i] = self._new_fish()

    def draw(self) -> None:
        for f in self.fishes:
            y = f["y"] + math.sin(self.t * 1.5 + f["phase"]) * 6
            self.screen.blit(f["img"], (round(f["x"]), round(y)))
        # yellənən qayıq (sol altda)
        y = self.h - 200 + math.sin(self.t * 1.2) * 8
        self.screen.blit(self.sub, (24, round(y)))
