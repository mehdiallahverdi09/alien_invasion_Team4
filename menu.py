import math

import pygame

from button import Button
from fonts import get_font

GOLD = (255, 205, 70)


def draw_star(screen, color, cx: int, cy: int, r: int) -> None:
    """Beşguşəli ulduz (rekord nişanı)."""
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + math.cos(ang) * rad, cy + math.sin(ang) * rad))
    pygame.draw.polygon(screen, color, pts)


class Menu:
    """Düymələr siyahısı olan menyu. handle_event() seçilən əməliyyatın adını qaytarır.

    items: [(yazı, əməliyyat, ikon), ...]
    İdarə: ↑/↓ (W/S) ilə seç, Enter/Space ilə təsdiqlə və ya siçanla klik et.
    """

    def __init__(self, ai_settings, screen, title, items, subtitle=None,
                 dim=False, buttons_top=290, title_y=95) -> None:
        self.ai_settings = ai_settings
        self.screen = screen
        self.title = title
        self.subtitle = subtitle
        self.dim = dim
        self.title_y = title_y
        self.items = [(it[0], it[1]) for it in items]
        self.selected = 0

        cx = ai_settings.screen_width // 2
        self.buttons = [Button(it[0], (cx, buttons_top + i * 70),
                               icon=it[2] if len(it) > 2 else None)
                        for i, it in enumerate(items)]
        self.title_font = get_font(48, bold=True)
        self.sub_font = get_font(20)
        self.line_font = get_font(26, bold=True)

        self.overlay = pygame.Surface(
            (ai_settings.screen_width, ai_settings.screen_height), pygame.SRCALPHA)
        self.overlay.fill((0, 10, 30, 165))

        # düymələrin arxasındakı yarımşəffaf lövhə (bir dəfə hazırlanır)
        first, last = self.buttons[0].rect, self.buttons[-1].rect
        self.panel_rect = pygame.Rect(0, 0, 410, last.bottom - first.top + 64)
        self.panel_rect.midtop = (cx, first.top - 32)
        self.panel = pygame.Surface(self.panel_rect.size, pygame.SRCALPHA)
        pygame.draw.rect(self.panel, (0, 18, 50, 150), self.panel.get_rect(), border_radius=24)
        pygame.draw.rect(self.panel, (120, 185, 240, 200), self.panel.get_rect(), 2, border_radius=24)

        self._title_cache = {}

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_UP, pygame.K_w):
                self.selected = (self.selected - 1) % len(self.items)
            elif event.key in (pygame.K_DOWN, pygame.K_s):
                self.selected = (self.selected + 1) % len(self.items)
            elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
                return self.items[self.selected][1]
        elif event.type == pygame.MOUSEMOTION:
            for i, button in enumerate(self.buttons):
                if button.rect.collidepoint(event.pos):
                    self.selected = i
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for i, button in enumerate(self.buttons):
                if button.rect.collidepoint(event.pos):
                    self.selected = i
                    return self.items[i][1]
        return None

    def _title_images(self):
        """Konturlu başlıq şəkli (bir dəfə hazırlanıb saxlanır)."""
        if "img" not in self._title_cache:
            text = self.title_font.render(self.title, True, (255, 255, 255))
            outline = self.title_font.render(self.title, True, (0, 22, 56))
            w, h = text.get_size()
            surf = pygame.Surface((w + 12, h + 12), pygame.SRCALPHA)
            for dx in (-3, 0, 3):
                for dy in (-3, 0, 3, 5):
                    surf.blit(outline, (6 + dx, 6 + dy))
            surf.blit(text, (6, 6))
            self._title_cache["img"] = surf
        return self._title_cache["img"]

    def draw(self, lines=None) -> None:
        """lines: [(yazı, rəng, ikon), ...] — başlığın altında göstərilən əlavə sətirlər."""
        screen = self.screen
        if self.dim:
            screen.blit(self.overlay, (0, 0))
        cx = self.ai_settings.screen_width // 2
        t = pygame.time.get_ticks() / 1000

        title = self._title_images()
        bob = round(math.sin(t * 2.2) * 3)  # yüngül yellənmə
        screen.blit(title, title.get_rect(center=(cx, self.title_y + bob)))

        if self.subtitle:
            sub = self.sub_font.render(self.subtitle, True, (205, 233, 255))
            screen.blit(sub, sub.get_rect(center=(cx, self.title_y + 52)))

        if lines:
            y = self.title_y + 98
            for text, color, icon in lines:
                if text:
                    img = self.line_font.render(text, True, color)
                    rect = img.get_rect(center=(cx, y))
                    if icon == "star":
                        draw_star(screen, color, rect.left - 22, y, 13)
                    screen.blit(img, rect)
                y += 34

        screen.blit(self.panel, self.panel_rect.topleft)
        for i, button in enumerate(self.buttons):
            button.draw(screen, i == self.selected)


def draw_help(screen, ai_settings) -> None:
    """Təlimat ekranı."""
    cx = ai_settings.screen_width // 2
    panel = pygame.Rect(0, 0, 780, 500)
    panel.center = (cx, ai_settings.screen_height // 2 - 10)
    shade = pygame.Surface(panel.size, pygame.SRCALPHA)
    pygame.draw.rect(shade, (0, 15, 45, 220), shade.get_rect(), border_radius=22)
    pygame.draw.rect(shade, (120, 185, 240, 230), shade.get_rect(), 3, border_radius=22)
    screen.blit(shade, panel.topleft)

    title_font, font = get_font(36, bold=True), get_font(20)
    title = title_font.render("Necə oynanır?", True, (255, 255, 255))
    screen.blit(title, title.get_rect(center=(cx, panel.top + 45)))

    lines = [
        "↑ / ↓  (və ya W / S)  —  qayığı yuxarı / aşağı hərəkət etdir",
        "Space  —  torpeda at (eyni anda ən çox 5)",
        "Shift (basılı)  —  turbo, qayıq 2 dəfə sürətli gedir",
        "P, Esc və ya sağ yuxarıdakı Pauza düyməsi  —  pauza",
        "Q  —  oyundan çıx",
        "",
        "Sağdan rəngli balıqlar gəlir. Torpeda ilə vur!",
        "Vurulan balığın rəngi ekranda yazılır, say isə artır.",
        "DİQQƏT: istənilən balıq sol kənara çatsa, oyun bitir!",
        "",
        "Geri qayıtmaq üçün istənilən düyməni sıx.",
    ]
    y = panel.top + 95
    for line in lines:
        if line:
            color = (255, 205, 90) if line.startswith("DİQQƏT") else (225, 240, 255)
            screen.blit(font.render(line, True, color), (panel.left + 40, y))
        y += 34
