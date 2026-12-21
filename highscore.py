"""Rekordun fayla yazılması və oxunması (highscore.json)."""
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCORE_FILE = os.path.join(BASE_DIR, "highscore.json")


def load_high_score() -> int:
    """Faylı oxuyur. Fayl yoxdursa və ya xarabdırsa 0 qaytarır."""
    try:
        with open(SCORE_FILE, encoding="utf-8") as f:
            return max(0, int(json.load(f).get("high_score", 0)))
    except (OSError, ValueError, AttributeError, TypeError):
        return 0


def save_high_score(score: int) -> None:
    """Rekordu yazır. Yazmaq mümkün deyilsə oyun dayanmır."""
    try:
        with open(SCORE_FILE, "w", encoding="utf-8") as f:
            json.dump({"high_score": int(score)}, f)
    except OSError:
        pass
