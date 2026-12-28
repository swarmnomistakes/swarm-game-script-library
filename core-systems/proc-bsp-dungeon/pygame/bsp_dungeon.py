# Swarm Game Script Library | BSP Dungeon Splitter (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use bsp_dungeon.py alongside corridor_carver.py in your pygame project.
# 2. Run headless check: python3 bsp_dungeon.py --smoke-test

import random
import sys


def generate_rooms(width, height, min_size=8, seed=42):
    if width < 6 or height < 6 or min_size < 4:
        return []
    rng = random.Random(seed)
    leaves = [(1, 1, width - 2, height - 2)]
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
    return [(x + 1, y + 1, max(2, w - 2), max(2, h - 2)) for (x, y, w, h) in leaves]


def _smoke_test():
    assert generate_rooms(4, 4) == []
    rooms = generate_rooms(40, 30, min_size=8, seed=7)
    assert len(rooms) >= 2
    for i in range(len(rooms)):
        x1, y1, w1, h1 = rooms[i]
        for j in range(i + 1, len(rooms)):
            x2, y2, w2, h2 = rooms[j]
            assert (x1 + w1 < x2) or (x2 + w2 < x1) or (y1 + h1 < y2) or (y2 + h2 < y1)
    print("OK: BspDungeon smoke test passed")


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    _smoke_test()
