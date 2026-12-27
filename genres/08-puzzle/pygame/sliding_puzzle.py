# Swarm Game Script Library | Sliding Tile Puzzle Baseline (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import SlidingPuzzle in your Pygame puzzle game.
#   2. Headless check: python sliding_puzzle.py --smoke-test.

import argparse
import random
from typing import List, Optional


class SlidingPuzzle:
    def __init__(self, size: int = 4, seed: Optional[int] = None) -> None:
        self.size = max(2, min(8, int(size)))
        self._rng = random.Random(seed)
        self.tiles: List[int] = []
        self.moves = 0
        self.reset()

    def reset(self) -> None:
        self.tiles = list(range(1, self.size * self.size)) + [0]
        self.moves = 0

    def _adjacent(self, idx: int) -> List[int]:
        r, c = divmod(idx, self.size)
        out: List[int] = []
        if r > 0: out.append((r - 1) * self.size + c)
        if r < self.size - 1: out.append((r + 1) * self.size + c)
        if c > 0: out.append(r * self.size + (c - 1))
        if c < self.size - 1: out.append(r * self.size + (c + 1))
        return out

    def shuffle(self, steps: int = 80) -> None:
        self.reset()
        for _ in range(max(10, steps)):
            blank = self.tiles.index(0)
            pick = self._rng.choice(self._adjacent(blank))
            self.tiles[blank], self.tiles[pick] = self.tiles[pick], self.tiles[blank]
        self.moves = 0

    def try_move(self, index: int) -> bool:
        if index < 0 or index >= len(self.tiles):
            return False
        blank = self.tiles.index(0)
        if index not in self._adjacent(blank):
            return False
        self.tiles[blank], self.tiles[index] = self.tiles[index], self.tiles[blank]
        self.moves += 1
        return True

    def is_solved(self) -> bool:
        return self.tiles[:-1] == list(range(1, self.size * self.size)) and self.tiles[-1] == 0


def run_smoke_test() -> None:
    p = SlidingPuzzle(size=3, seed=7)
    assert p.is_solved() and p.try_move(7) and not p.is_solved()
    assert p.try_move(8) and p.is_solved() and p.moves == 2
    print("OK: sliding_puzzle")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
