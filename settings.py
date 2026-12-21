"""Oyunun bütün ayarları bir yerdə: Settings sinfi."""


class Settings:
    """Oyunun statik ayarlarını saxlayan sinif."""

    def __init__(self) -> None:
        """Ayarları başlanğıc qiymətlərlə doldurur."""
        # Ekran
        self.screen_width = 1000
        self.screen_height = 650
        self.bg_color = (10, 40, 90)
        self.caption = "Sualtı Qayıq Müdafiəsi"
        self.fps = 144  # üst limit; vsync açıqdırsa monitorun tezliyi ilə sinxronlaşır
        self.seabed_height = 55  # dəniz dibi (balıqlar bunun altına düşmür)
        self.hud_height = 90  # yuxarıdakı xal paneli (oyun sahəsi bunun altındadır)

        # Qayıq (solda durur, yuxarı-aşağı gedir)
        self.ship_width = 100  # kiçildi (əvvəl 140)
        self.ship_margin_left = 10
        self.ship_speed = 300  # piksel / saniyə
        self.turbo_multiplier = 2

        # Torpeda (sağa doğru uçur)
        self.bullet_speed = 600  # piksel / saniyə
        self.bullet_width = 6
        self.bullet_height = 18
        self.bullet_color = (255, 80, 60)
        self.bullets_allowed = 5

        # Rəngli balıqlar (sağdan gəlir)
        self.fish_speed_min = 48  # piksel / saniyə
        self.fish_speed_max = 120
        self.fish_width = 80
        self.fish_height = 44
        self.fish_spawn_interval = 0.95  # neçə saniyədən bir yeni balıq çıxır
        self.fish_colors = [
            ("Qırmızı", (230, 40, 40)),
            ("Narıncı", (255, 140, 20)),
            ("Sarı", (250, 220, 40)),
            ("Yaşıl", (60, 200, 80)),
            ("Bənövşəyi", (160, 80, 220)),
            ("Çəhrayı", (255, 120, 190)),
        ]

        # Yazılar
        self.text_color = (255, 255, 255)
        self.message_ms = 2000  # "Vurulan rəng" yazısı neçə ms görünür

        self.shoot_sound_path = "sounds/shoot.wav"

        # Köhnə sideways_shooter.py üçün (kadr başına sürət)
        self.ship_speed_factor = self.ship_speed / self.fps
        self.bullet_speed_factor = self.bullet_speed / self.fps
