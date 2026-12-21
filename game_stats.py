from highscore import load_high_score, save_high_score


class GameStats:
    """Oyun vəziyyəti, vurulan say, son vurulan rəng və rekord."""

    def __init__(self, ai_settings) -> None:
        self.ai_settings = ai_settings
        # "menu", "playing", "paused", "gameover", "help"
        self.state = "menu"
        self.high_score = load_high_score()
        self.reset_stats()

    def reset_stats(self) -> None:
        self.hits = 0
        self.color_counts = {name: 0 for name, _ in self.ai_settings.fish_colors}
        self.last_color_name = None
        self.last_color = None
        self.last_hit_ticks = 0
        self.spawn_timer = 0.0
        self.new_record = False

    def register_hit(self, fish, now_ticks: int) -> None:
        """Bir balıq vurulanda sayğacı artırır və rəngi yadda saxlayır."""
        self.hits += 1
        self.color_counts[fish.color_name] += 1
        self.last_color_name = fish.color_name
        self.last_color = fish.color
        self.last_hit_ticks = now_ticks

    def commit_score(self) -> bool:
        """Cari say rekordu keçibsə, yadda saxlayır. Yeni rekord olubsa True qaytarır."""
        if self.hits > self.high_score:
            self.high_score = self.hits
            save_high_score(self.high_score)
            return True
        return False
