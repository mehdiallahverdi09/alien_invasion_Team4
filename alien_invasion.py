import pygame
from pygame.sprite import Group

import game_functions as gf
from background import Background
from game_stats import GameStats
from menu import Menu
from menu_decor import MenuDecor
from scoreboard import Scoreboard
from settings import Settings
from ship import Ship


def create_screen(ai_settings):
    size = (ai_settings.screen_width, ai_settings.screen_height)
    try:
        return pygame.display.set_mode(size, pygame.SCALED, vsync=1)
    except pygame.error:
        return pygame.display.set_mode(size)


def run_game() -> None:
    pygame.init()
    ai_settings = Settings()
    screen = create_screen(ai_settings)
    pygame.display.set_caption(ai_settings.caption)

    stats = GameStats(ai_settings)
    sb = Scoreboard(ai_settings, screen, stats)
    bg = Background(ai_settings, screen)
    decor = MenuDecor(ai_settings, screen)
    ship = Ship(ai_settings, screen)
    bullets = Group()
    fishes = Group()
    clock = pygame.time.Clock()

    menus = {
        "main": Menu(
            ai_settings, screen, "Salyan Fish-hunting",
            [("Oyna", "play", "play"), ("Necə oynanır?", "help", "help"),
             ("Çıxış", "quit", "quit")],
            subtitle="Balıqları silahla vur!", buttons_top=300),
        "pause": Menu(
            ai_settings, screen, "Pauza",
            [("Davam et", "resume", "play"), ("Menyu", "menu", "menu"),
             ("Çıxış", "quit", "quit")],
            subtitle="P və ya Esc — davam et", dim=True, buttons_top=300, title_y=170),
        "gameover": Menu(
            ai_settings, screen, "Oyun bitdi!",
            [("Yenidən", "retry", "retry"), ("Menyu", "menu", "menu"),
             ("Çıxış", "quit", "quit")],
            subtitle="Balıq sola çatdı!", dim=True, buttons_top=395, title_y=105),
    }

    while True:
        # dt — son kadrdan keçən vaxt. Hərəkət vaxta görə hesablanır, ona görə
        # kompüter yavaş olsa belə oyun eyni sürətlə gedir və hərəkət axıcı qalır.
        dt = min(clock.tick(ai_settings.fps) / 1000, 0.05)

        gf.check_events(ai_settings, screen, stats, ship, bullets, fishes, sb, menus)

        if stats.state == "playing":
            ship.update(dt)
            gf.update_bullets(screen, bullets, fishes, stats, dt)
            gf.update_fishes(ai_settings, screen, fishes, stats, ship,
                             menus["gameover"], dt)
        if stats.state in ("menu", "help", "playing"):
            bg.update(dt)  # pauza və oyun bitəndə qabarcıqlar da dayanır
        if stats.state == "menu":
            decor.update(dt)

        gf.update_screen(ai_settings, screen, stats, ship, bullets, fishes,
                         sb, bg, decor, menus)


if __name__ == "__main__":
    run_game()
