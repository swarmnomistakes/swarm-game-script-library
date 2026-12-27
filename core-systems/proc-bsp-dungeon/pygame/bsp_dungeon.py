# Swarm Game Script Library | BSP Dungeon Splitter (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use bsp_dungeon.py alongside corridor_carver.py in your pygame project.
# 2. Run headless check: python3 bsp_dungeon.py --smoke-test

import random
import sys


def generate_rooms(width, height, min_size=8, seed=42):
    rng = random.Random(seed)
    leaves = [(1, 1, max(4, width - 2), max(4, height - 2))]
    i = 0
    while i < len(leaves):
        x, y, w, h = leaves[i]
        if h > w and h >= min_size * 2:
            cut = rng.randint(min_size, h - min_size)
            leaves[i] = (x, y, w, cut)
            leaves.append((x, y + cut, w, h - cut))
        elif w >= min_size * 2:
            cut = rng.randint(min_size, w - min_size)
            leaves[i] = (x, y, cut, h)
            leaves.append((x + cut, y, w - cut, h))
        else:
            i += 1
    return leaves


def _smoke_test():
    rooms = generate_rooms(40, 30, 8, 7)
    assert len(rooms) >= 4
    print("OK: BspDungeon smoke test passed")


if __name__ == "__main__":
    if "--smoke-test" in sys.argv:
        _smoke_test()
