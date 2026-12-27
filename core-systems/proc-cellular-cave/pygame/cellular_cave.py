# Swarm Game Script Library | Cellular Automata Cave (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use cellular_cave.py alongside cave_rules.py in your pygame project.
# 2. Run headless check: python3 cellular_cave.py --smoke-test

import random
import sys


def smooth_pass(grid, w, h):
    out = []
    for y in range(h):
        row = []
        for x in range(w):
            if x == 0 or y == 0 or x == w - 1 or y == h - 1:
                row.append(1)
                continue
            walls = sum(
                grid[y + dy][x + dx]
                for dy in (-1, 0, 1)
                for dx in (-1, 0, 1)
                if not (dx == 0 and dy == 0)
            )
            row.append(1 if walls >= 5 else (0 if walls <= 3 else grid[y][x]))
        out.append(row)
    return out


def generate_cave(w, h, fill=0.45, steps=4, seed=13):
    rng = random.Random(seed)
    grid = [
        [1 if (x in (0, w - 1) or y in (0, h - 1) or rng.random() < fill) else 0 for x in range(w)]
        for y in range(h)
    ]
    for _ in range(steps):
        grid = smooth_pass(grid, w, h)
    return grid


def _smoke_test():
    g = generate_cave(20, 16, 0.45, 3, 5)
    assert len(g) == 16 and len(g[0]) == 20 and g[0][0] == 1
    print("OK: CellularCave smoke test passed")


if __name__ == "__main__":
    if "--smoke-test" in sys.argv:
        _smoke_test()
