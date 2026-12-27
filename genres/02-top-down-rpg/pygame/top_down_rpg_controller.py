# Swarm Game Script Library | Top Down RPG Player Controller (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import TopDownRpgPlayer in your Pygame RPG.
#   2. Headless check: python top_down_rpg_controller.py --smoke-test.

import argparse
import math
from dataclasses import dataclass
from typing import List, Optional, Tuple


@dataclass
class NpcTarget:
    npc_id: str
    x: float
    y: float


class TopDownRpgPlayer:
    def __init__(self, x: float = 0.0, y: float = 0.0, speed: float = 170.0) -> None:
        self.x, self.y, self.speed = x, y, speed
        self.interact_range = 44.0
        self.facing: Tuple[float, float] = (0.0, 1.0)
        self.hp, self.max_hp, self.xp, self.level = 100, 100, 0, 1

    def step(self, ix: float, iy: float, dt: float) -> None:
        mag = math.hypot(ix, iy)
        if mag > 0.0:
            nx, ny = ix / mag, iy / mag
            self.facing = (nx, ny)
        else:
            nx, ny = 0.0, 0.0
        d = max(0.0, float(dt))
        self.x += nx * self.speed * d
        self.y += ny * self.speed * d

    def add_xp(self, amount: int) -> None:
        self.xp += max(0, int(amount))
        while self.xp >= self.level * 100:
            self.xp -= self.level * 100
            self.level += 1
            self.max_hp += 15
            self.hp = self.max_hp

    def find_interactable(self, npcs: List[NpcTarget]) -> Optional[NpcTarget]:
        px = self.x + self.facing[0] * (self.interact_range * 0.5)
        py = self.y + self.facing[1] * (self.interact_range * 0.5)
        best: Optional[NpcTarget] = None
        best_dist = self.interact_range
        for npc in npcs:
            dist = math.hypot(npc.x - px, npc.y - py)
            if dist <= best_dist:
                best_dist, best = dist, npc
        return best


def run_smoke_test() -> None:
    p = TopDownRpgPlayer(0.0, 0.0, speed=100.0)
    p.step(1.0, 1.0, 1.0)
    assert abs(math.hypot(p.x, p.y) - 100.0) < 1e-5
    p.add_xp(120)
    assert p.level == 2 and p.max_hp == 115
    npc = NpcTarget("merchant", p.x + 15.0, p.y + 15.0)
    assert p.find_interactable([npc]) is npc
    print("OK: top_down_rpg_controller")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
