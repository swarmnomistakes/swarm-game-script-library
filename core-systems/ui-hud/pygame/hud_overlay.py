# Swarm Game Script Library | Pygame HUD Overlay (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import HudOverlay and call hud.tick(dt) and hud.draw(screen) each frame.
#   2. Headless check: SDL_VIDEODRIVER=dummy python hud_overlay.py --smoke-test.

import argparse
from typing import Tuple


class HudOverlay:
    def __init__(self, max_health: float = 100.0) -> None:
        self.max_health = max(1.0, float(max_health))
        self.health = self.max_health
        self.score = 0
        self.paused = False
        self.toast_text = ""
        self.toast_timer = 0.0

    def set_health(self, current: float, max_health: float = -1.0) -> None:
        if max_health > 0.0:
            self.max_health = float(max_health)
        self.health = max(0.0, min(self.max_health, float(current)))

    def add_score(self, delta: int) -> None:
        self.score = max(0, self.score + int(delta))

    def show_toast(self, message: str, duration: float = 2.0) -> None:
        self.toast_text = str(message)
        self.toast_timer = max(0.1, float(duration))

    def toggle_pause(self) -> bool:
        self.paused = not self.paused
        return self.paused

    def tick(self, dt: float) -> None:
        if self.toast_timer > 0.0:
            self.toast_timer = max(0.0, self.toast_timer - max(0.0, float(dt)))
            if self.toast_timer == 0.0:
                self.toast_text = ""

    def health_ratio(self) -> float:
        return self.health / self.max_health

    def draw(self, surface: object, bar_pos: Tuple[int, int] = (16, 16)) -> None:
        import pygame
        x, y = bar_pos
        pygame.draw.rect(surface, (15, 23, 42), pygame.Rect(x, y, 204, 24))
        fill_w = int(200 * self.health_ratio())
        color = (34, 197, 94) if self.health_ratio() > 0.35 else (239, 68, 68)
        pygame.draw.rect(surface, color, pygame.Rect(x + 2, y + 2, fill_w, 20))
        font = pygame.font.SysFont(None, 26)
        surface.blit(font.render(f"Score: {self.score}", True, (248, 250, 252)), (x, y + 32))


def run_smoke_test() -> None:
    hud = HudOverlay(max_health=100.0)
    hud.set_health(45.0)
    hud.add_score(250)
    hud.show_toast("Level Up", 1.0)
    hud.tick(0.5)
    assert hud.toast_text == "Level Up"
    hud.tick(0.6)
    assert hud.toast_text == "" and hud.score == 250
    print("OK: hud_overlay")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
