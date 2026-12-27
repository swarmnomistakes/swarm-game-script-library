# Swarm Game Script Library | Tower Defense Wave Spawner (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import WaveSpawner in your Pygame tower defense game.
#   2. Headless check: python wave_spawner.py --smoke-test.

import argparse
from dataclasses import dataclass
from typing import List


@dataclass
class EnemyUnit:
    enemy_id: int
    x: float
    y: float
    hp: float
    speed: float


class WaveSpawner:
    def __init__(self, base_count: int = 5, growth: int = 3, interval: float = 0.8) -> None:
        self.base_count = max(1, base_count)
        self.growth = max(1, growth)
        self.interval = max(0.05, interval)
        self.wave = 0
        self.pending = 0
        self._timer = 0.0
        self._next_id = 1

    def start_next_wave(self) -> int:
        self.wave += 1
        self.pending = self.base_count + (self.wave - 1) * self.growth
        self._timer = 0.0
        return self.pending

    def tick(self, dt: float) -> List[EnemyUnit]:
        spawned: List[EnemyUnit] = []
        if self.pending <= 0:
            return spawned
        self._timer -= max(0.0, dt)
        while self.pending > 0 and self._timer <= 0.0:
            self.pending -= 1
            self._timer += self.interval
            spawned.append(EnemyUnit(self._next_id, 0.0, 0.0, 40.0 + self.wave * 15.0, 60.0 + self.wave * 4.0))
            self._next_id += 1
        return spawned


def run_smoke_test() -> None:
    spawner = WaveSpawner(base_count=3, growth=2, interval=0.5)
    assert spawner.start_next_wave() == 3
    assert len(spawner.tick(1.1)) == 3 and spawner.pending == 0
    print("OK: wave_spawner")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
