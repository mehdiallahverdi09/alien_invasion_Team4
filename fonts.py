"""Şrift yükləyicisi. Layihədəki DejaVu şrifti Azərbaycan hərflərini (ə, ı, ş, ç, ğ, ö, ü) hər kompüterdə düzgün göstərir."""
import os

import pygame

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def get_font(size: int, bold: bool = False) -> pygame.font.Font:
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    path = os.path.join(BASE_DIR, "fonts", name)
    if os.path.exists(path):
        return pygame.font.Font(path, size)
    return pygame.font.SysFont("arial,dejavusans,freesans", size, bold=bold)
