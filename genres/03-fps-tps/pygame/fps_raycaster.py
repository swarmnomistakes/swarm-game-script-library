# Swarm Game Script Library | First Person Raycast Engine (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Run python fps_raycaster.py or import RaycastWorld in your Pygame shooter.
#   2. Headless check: SDL_VIDEODRIVER=dummy python fps_raycaster.py --smoke-test.

import argparse
import math
from typing import List, Optional

DEFAULT_MAP: List[List[int]] = [
    [1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 0, 0, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1],
]


class RaycastWorld:
    def __init__(self, grid: Optional[List[List[int]]] = None) -> None:
        self.grid = grid if grid is not None else [row[:] for row in DEFAULT_MAP]
        self.px = 1.5
        self.py = 1.5
        self.angle = 0.0
        self.move_speed = 3.2
        self.turn_speed = 2.4

    def is_wall(self, x: float, y: float) -> bool:
        gx, gy = int(x), int(y)
        if gy < 0 or gy >= len(self.grid) or gx < 0 or gx >= len(self.grid[0]):
            return True
        return self.grid[gy][gx] > 0

    def move(self, forward: float, strafe: float, turn: float, dt: float) -> None:
        self.angle += turn * self.turn_speed * dt
        dx = (math.cos(self.angle) * forward - math.sin(self.angle) * strafe) * self.move_speed * dt
        dy = (math.sin(self.angle) * forward + math.cos(self.angle) * strafe) * self.move_speed * dt
        if not self.is_wall(self.px + dx, self.py):
            self.px += dx
        if not self.is_wall(self.px, self.py + dy):
            self.py += dy

    def cast_ray(self, ray_angle: float) -> float:
        cos_a, sin_a = math.cos(ray_angle), math.sin(ray_angle)
        dist = 0.05
        while dist < 20.0:
            if self.is_wall(self.px + cos_a * dist, self.py + sin_a * dist):
                return dist
            dist += 0.04
        return 20.0


def run_smoke_test() -> None:
    world = RaycastWorld()
    assert world.cast_ray(0.0) > 1.0
    world.move(1.0, 0.0, 0.0, 0.25)
    assert world.px > 1.5
    print("OK: fps_raycaster")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
