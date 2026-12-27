# Swarm Game Script Library | Hitscan Weapon Module (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import HitscanWeapon alongside fps_raycaster.py.
#   2. Headless check: python hitscan_weapon.py --smoke-test.

import argparse
import math
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Target:
    target_id: str
    x: float
    y: float
    radius: float = 0.4
    hp: float = 100.0


class HitscanWeapon:
    def __init__(self, damage: float = 25.0, mag_size: int = 12, fire_rate: float = 0.2, reload_time: float = 1.2) -> None:
        self.damage = damage
        self.mag_size = max(1, mag_size)
        self.ammo = self.mag_size
        self.fire_rate = fire_rate
        self.reload_time = reload_time
        self._cooldown = 0.0
        self._reload_timer = 0.0

    def tick(self, dt: float) -> None:
        self._cooldown = max(0.0, self._cooldown - dt)
        if self._reload_timer > 0.0:
            self._reload_timer = max(0.0, self._reload_timer - dt)
            if self._reload_timer == 0.0:
                self.ammo = self.mag_size

    def reload(self) -> None:
        if self._reload_timer == 0.0 and self.ammo < self.mag_size:
            self._reload_timer = self.reload_time

    def try_fire(self, ox: float, oy: float, angle: float, targets: List[Target]) -> Optional[Target]:
        if self._cooldown > 0.0 or self._reload_timer > 0.0 or self.ammo <= 0:
            return None
        self.ammo -= 1
        self._cooldown = self.fire_rate
        dx, dy = math.cos(angle), math.sin(angle)
        hit_target: Optional[Target] = None
        best_dist = float("inf")
        for t in targets:
            vx, vy = t.x - ox, t.y - oy
            proj = vx * dx + vy * dy
            if proj <= 0.0 or proj >= best_dist:
                continue
            if abs(vx * dy - vy * dx) <= t.radius:
                best_dist = proj
                hit_target = t
        if hit_target is not None:
            hit_target.hp = max(0.0, hit_target.hp - self.damage)
        return hit_target


def run_smoke_test() -> None:
    w = HitscanWeapon(damage=30.0, mag_size=5)
    t = Target("bot_1", 4.0, 0.0, radius=0.5, hp=100.0)
    assert w.try_fire(0.0, 0.0, 0.0, [t]) is t and t.hp == 70.0 and w.ammo == 4
    print("OK: hitscan_weapon")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
