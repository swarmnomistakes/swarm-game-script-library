# Swarm Game Script Library | Tower Defense Targeting Engine (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import TowerUnit alongside wave_spawner.py.
#   2. Headless check: python tower_targeting.py --smoke-test.

import argparse
import math
from typing import Any, List, Optional


class TowerUnit:
    def __init__(self, x: float, y: float, attack_range: float = 160.0, damage: float = 20.0, interval: float = 0.75, mode: str = "closest") -> None:
        self.x = x
        self.y = y
        self.attack_range = attack_range
        self.damage = damage
        self.interval = interval
        self.mode = mode
        self._cooldown = 0.0

    def select_target(self, enemies: List[Any]) -> Optional[Any]:
        best = None
        best_metric = float("inf") if self.mode == "closest" else float("-inf")
        for e in enemies:
            if e.hp <= 0:
                continue
            dist = math.hypot(e.x - self.x, e.y - self.y)
            if dist > self.attack_range:
                continue
            if self.mode == "closest" and dist < best_metric:
                best_metric = dist
                best = e
            elif self.mode == "strongest" and e.hp > best_metric:
                best_metric = e.hp
                best = e
        return best

    def tick(self, dt: float, enemies: List[Any]) -> Optional[Any]:
        self._cooldown = max(0.0, self._cooldown - max(0.0, dt))
        if self._cooldown > 0.0:
            return None
        target = self.select_target(enemies)
        if target is None:
            return None
        self._cooldown = self.interval
        target.hp = max(0.0, target.hp - self.damage)
        return target


def run_smoke_test() -> None:
    class Dummy:
        def __init__(self, x, y, hp): self.x, self.y, self.hp = x, y, hp
    e1, e2 = Dummy(100, 0, 50), Dummy(50, 0, 30)
    tower = TowerUnit(0, 0, attack_range=150, damage=15, mode="closest")
    assert tower.tick(0.1, [e1, e2]) is e2 and e2.hp == 15
    print("OK: tower_targeting")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
