# Swarm Game Script Library | 2D Platformer Player Controller (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import PlatformerPlayer and PlatformRect in your Pygame platformer.
#   2. Headless check: python platformer_controller.py --smoke-test.

import argparse
from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class PlatformRect:
    x: float
    y: float
    w: float
    h: float


class PlatformerPlayer:
    def __init__(self, x: float = 0.0, y: float = 0.0, w: float = 28.0, h: float = 40.0) -> None:
        self.x, self.y, self.w, self.h = x, y, w, h
        self.vx, self.vy = 0.0, 0.0
        self.move_speed, self.accel, self.gravity, self.jump_speed = 260.0, 1800.0, 1100.0, 460.0
        self.coyote_time, self.buffer_time = 0.12, 0.12
        self.on_ground, self._coyote, self._buffer = False, 0.0, 0.0

    def step(self, move_x: float, jump_pressed: bool, jump_held: bool, platforms: List[PlatformRect], dt: float) -> None:
        d = max(0.0, float(dt))
        target_vx = max(-1.0, min(1.0, move_x)) * self.move_speed
        dv = self.accel * d
        if abs(target_vx - self.vx) <= dv:
            self.vx = target_vx
        else:
            self.vx += (1.0 if target_vx > self.vx else -1.0) * dv
        self._coyote = self.coyote_time if self.on_ground else max(0.0, self._coyote - d)
        self._buffer = self.buffer_time if jump_pressed else max(0.0, self._buffer - d)
        if self._buffer > 0.0 and self._coyote > 0.0:
            self.vy, self.on_ground, self._buffer, self._coyote = -self.jump_speed, False, 0.0, 0.0
        if not jump_held and self.vy < -120.0:
            self.vy *= 0.55
        self.vy += self.gravity * d
        self.x += self.vx * d
        prev_bottom = self.y + self.h
        self.y += self.vy * d
        self.on_ground = False
        for p in platforms:
            if self.x + self.w > p.x and self.x < p.x + p.w and self.vy >= 0.0 and prev_bottom <= p.y + 4.0 and self.y + self.h >= p.y:
                self.y, self.vy, self.on_ground = p.y - self.h, 0.0, True


def run_smoke_test() -> None:
    floor = [PlatformRect(0.0, 200.0, 400.0, 32.0)]
    p = PlatformerPlayer(20.0, 160.0)
    p.step(0.0, False, False, floor, 0.05)
    assert p.on_ground is True
    p.step(1.0, True, True, floor, 0.016)
    assert p.vy < 0.0 and p.on_ground is False
    print("OK: platformer_controller")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
