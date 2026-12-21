import os
import sys

import pygame

from bullet import Bullet
from fish import Fish
from menu import GOLD, draw_help

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
shoot_sound = None
FOCUS_LOST = getattr(pygame, "WINDOWFOCUSLOST", None)  # pygame 2


# ---------- oyun vəziyyəti: menyu / oyun / pauza / oyun bitdi ----------
def quit_game(stats) -> None:
    """Çıxmazdan əvvəl rekordu yadda saxlayır."""
    stats.commit_score()
    pygame.quit()
    sys.exit()


def start_new_game(stats, ship, bullets, fishes) -> None:
    """Yeni oyun: sayğacları sıfırlayır, ekranı təmizləyir, qayığı yerinə qoyur."""
    stats.reset_stats()
    bullets.empty()
    fishes.empty()
    ship.reset()
    stats.state = "playing"


def pause_game(stats, ship, pause_menu) -> None:
    """Oyunu pauza edir (basılı qalmış düymələr sıfırlanır)."""
    ship.moving_up = ship.moving_down = ship.turbo = False
    pause_menu.selected = 0
    stats.state = "paused"


def game_over(stats, ship, gameover_menu) -> None:
    """Balıq sola çatdı: oyun bitir, nəticə rekorddursa yadda saxlanır."""
    ship.moving_up = ship.moving_down = ship.turbo = False
    stats.new_record = stats.commit_score()
    gameover_menu.selected = 0
    stats.state = "gameover"


def run_menu_action(action, stats, ship, bullets, fishes, menus) -> None:
    """Menyuda seçilən əməliyyatı icra edir."""
    if action in ("play", "retry"):
        start_new_game(stats, ship, bullets, fishes)
    elif action == "resume":
        stats.state = "playing"
    elif action == "menu":
        stats.commit_score()
        menus["main"].selected = 0
        stats.state = "menu"
    elif action == "help":
        stats.state = "help"
    elif action == "quit":
        quit_game(stats)


# ---------- klaviatura ----------
def check_keydown_events(event, ai_settings, screen, stats, ship, bullets, menus) -> None:
    """Oyun zamanı düymələr basıldıqda."""
    if event.key in (pygame.K_UP, pygame.K_w):
        ship.moving_up = True
    elif event.key in (pygame.K_DOWN, pygame.K_s):
        ship.moving_down = True
    elif event.key in (pygame.K_LSHIFT, pygame.K_RSHIFT):
        ship.turbo = True
    elif event.key == pygame.K_SPACE:
        fire_bullet(ai_settings, screen, ship, bullets)
    elif event.key in (pygame.K_p, pygame.K_ESCAPE):
        pause_game(stats, ship, menus["pause"])
    elif event.key == pygame.K_q:
        quit_game(stats)


def check_keyup_events(event, ship) -> None:
    """Oyun zamanı düymələr buraxıldıqda."""
    if event.key in (pygame.K_UP, pygame.K_w):
        ship.moving_up = False
    elif event.key in (pygame.K_DOWN, pygame.K_s):
        ship.moving_down = False
    elif event.key in (pygame.K_LSHIFT, pygame.K_RSHIFT):
        ship.turbo = False


def check_events(ai_settings, screen, stats, ship, bullets, fishes, sb, menus) -> None:
    """Hadisələri cari oyun vəziyyətinə görə yönləndirir."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game(stats)

        # pəncərədən başqa yerə keçəndə oyun avtomatik pauza olur
        if FOCUS_LOST is not None and event.type == FOCUS_LOST and stats.state == "playing":
            pause_game(stats, ship, menus["pause"])
            continue

        if stats.state == "playing":
            if event.type == pygame.KEYDOWN:
                check_keydown_events(event, ai_settings, screen, stats, ship, bullets, menus)
            elif event.type == pygame.KEYUP:
                check_keyup_events(event, ship)
            elif (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1
                  and sb.pause_rect.collidepoint(event.pos)):
                pause_game(stats, ship, menus["pause"])

        elif stats.state == "paused":
            if event.type == pygame.KEYDOWN and event.key in (pygame.K_p, pygame.K_ESCAPE):
                stats.state = "playing"
            else:
                action = menus["pause"].handle_event(event)
                run_menu_action(action, stats, ship, bullets, fishes, menus)

        elif stats.state == "menu":
            action = menus["main"].handle_event(event)
            run_menu_action(action, stats, ship, bullets, fishes, menus)

        elif stats.state == "gameover":
            action = menus["gameover"].handle_event(event)
            run_menu_action(action, stats, ship, bullets, fishes, menus)

        elif stats.state == "help":
            if event.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
                stats.state = "menu"


# ---------- torpeda və balıqlar ----------
def fire_bullet(ai_settings, screen, ship, bullets) -> None:
    """Limitə çatılmayıbsa yeni torpeda atır."""
    if len(bullets) < ai_settings.bullets_allowed:
        bullets.add(Bullet(ai_settings, screen, ship))
        play_shoot_sound(ai_settings)


def play_shoot_sound(ai_settings) -> None:
    """Atəş səsini çalır. Səs cihazı yoxdursa oyun dayanmır."""
    global shoot_sound
    try:
        if shoot_sound is None:
            shoot_sound = pygame.mixer.Sound(
                os.path.join(BASE_DIR, ai_settings.shoot_sound_path))
        shoot_sound.play()
    except pygame.error:
        pass


def update_bullets(screen, bullets, fishes, stats, dt) -> None:
    """Torpedaları yeniləyir, ekrandan çıxanları silir, balıq vurulmasını yoxlayır."""
    bullets.update(dt)
    screen_right = screen.get_rect().right
    for bullet in bullets.copy():
        if bullet.rect.left >= screen_right:
            bullets.remove(bullet)
    check_bullet_fish_collisions(bullets, fishes, stats)


def check_bullet_fish_collisions(bullets, fishes, stats) -> None:
    """Torpeda balığa dəyəndə ikisi də silinir, rəng yazılır, say artır."""
    collisions = pygame.sprite.groupcollide(bullets, fishes, True, True)
    now = pygame.time.get_ticks()
    for hit_fishes in collisions.values():
        for fish in hit_fishes:
            stats.register_hit(fish, now)


def update_fishes(ai_settings, screen, fishes, stats, ship, gameover_menu, dt) -> None:
    """Yeni balıqlar yaradır, hərəkət etdirir. Balıq sola çatsa oyun bitir."""
    stats.spawn_timer += dt
    if stats.spawn_timer >= ai_settings.fish_spawn_interval:
        stats.spawn_timer -= ai_settings.fish_spawn_interval
        fishes.add(Fish(ai_settings, screen))

    fishes.update(dt)
    for fish in fishes:
        if fish.rect.left <= 0:
            game_over(stats, ship, gameover_menu)
            return


# ---------- ekran ----------
def update_screen(ai_settings, screen, stats, ship, bullets, fishes, sb, bg,
                  decor, menus) -> None:
    """Cari vəziyyətə uyğun ekranı çəkir və yeni kadrı göstərir."""
    bg.draw(screen)

    if stats.state == "menu":
        decor.draw()

    if stats.state in ("playing", "paused", "gameover"):
        for fish in fishes.sprites():
            fish.draw_fish()
        for bullet in bullets.sprites():
            bullet.draw_bullet()
        ship.blitme()
        sb.show()

    if stats.state == "paused":
        menus["pause"].draw()
    elif stats.state == "gameover":
        lines = [(f"Nəticə: {stats.hits}", (255, 255, 255), None),
                 (f"Rekord: {stats.high_score}", GOLD, "star"),
                 ("Yeni rekord!" if stats.new_record else "", (120, 255, 150), None)]
        menus["gameover"].draw(lines)
    elif stats.state == "menu":
        menus["main"].draw([(f"Rekord: {stats.high_score}", GOLD, "star")])
    elif stats.state == "help":
        draw_help(screen, ai_settings)

    pygame.display.flip()
