import pygame

from fonts import get_font


class Scoreboard:
    """Yuxarıdakı panel: vurulan say, rekord, son vurulan rəng, hər rəngin sayı və Pauza düyməsi."""

    def __init__(self, ai_settings, screen, stats) -> None:
        self.ai_settings = ai_settings
        self.screen = screen
        self.stats = stats
        self.screen_rect = screen.get_rect()
        self.big_font = get_font(30, bold=True)
        self.mid_font = get_font(25, bold=True)
        self.rec_font = get_font(21, bold=True)
        self.small_font = get_font(16)
        self.panel = pygame.Surface(
            (ai_settings.screen_width, ai_settings.hud_height), pygame.SRCALPHA)
        self.panel.fill((3, 20, 50, 185))
        self.pause_rect = pygame.Rect(ai_settings.screen_width - 118, 10, 104, 38)
        self._cache = {}  # eyni yazını hər kadr yenidən çəkməmək üçün

    def _text(self, font, text, color):
        key = (id(font), text, color)
        img = self._cache.get(key)
        if img is None:
            if len(self._cache) > 300:
                self._cache.clear()
            img = font.render(text, True, color)
            self._cache[key] = img
        return img

    def show(self) -> None:
        ai = self.ai_settings
        stats = self.stats
        screen = self.screen

        screen.blit(self.panel, (0, 0))
        pygame.draw.line(screen, (80, 120, 180),
                         (0, ai.hud_height), (ai.screen_width, ai.hud_height), 2)

        # 1) Vurulan say (solda)
        screen.blit(self._text(self.big_font, f"Vurulan: {stats.hits}", ai.text_color), (15, 8))

        # 2) Son vurulan rəng (vurulan rəngdə, 2 saniyə görünür)
        now = pygame.time.get_ticks()
        if stats.last_color_name and now - stats.last_hit_ticks < ai.message_ms:
            msg = self._text(self.mid_font, f"{stats.last_color_name} balıq vuruldu!",
                             stats.last_color)
            screen.blit(msg, msg.get_rect(midtop=(self.screen_rect.centerx - 20, 12)))

        # 3) Rekord (sağda, Pauza düyməsinin solunda)
        record = max(stats.high_score, stats.hits)
        rec = self._text(self.rec_font, f"Rekord: {record}", (255, 205, 70))
        screen.blit(rec, rec.get_rect(topright=(self.pause_rect.left - 14, 15)))

        # 4) Pauza düyməsi
        hovered = self.pause_rect.collidepoint(pygame.mouse.get_pos())
        fill = (255, 196, 54) if hovered else (16, 62, 108)
        fg = (25, 35, 55) if hovered else (255, 255, 255)
        pygame.draw.rect(screen, fill, self.pause_rect, border_radius=10)
        pygame.draw.rect(screen, (150, 200, 245), self.pause_rect, 2, border_radius=10)
        bx, by = self.pause_rect.left + 16, self.pause_rect.centery
        pygame.draw.rect(screen, fg, (bx, by - 8, 5, 16), border_radius=1)
        pygame.draw.rect(screen, fg, (bx + 9, by - 8, 5, 16), border_radius=1)
        label = self._text(self.small_font, "Pauza", fg)
        screen.blit(label, label.get_rect(midleft=(bx + 24, by)))

        # 5) Hər rəngin sayı (alt cərgə)
        slot_w = ai.screen_width // len(ai.fish_colors)
        for i, (name, rgb) in enumerate(ai.fish_colors):
            x = i * slot_w + 15
            pygame.draw.circle(screen, rgb, (x + 8, 66), 8)
            screen.blit(self._text(self.small_font, f"{name}: {stats.color_counts[name]}",
                                   ai.text_color), (x + 24, 56))
