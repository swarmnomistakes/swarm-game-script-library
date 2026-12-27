# Swarm Game Script Library | BSP Dungeon Splitter Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for bsp_dungeon.py.

def l_path(a, b):
    pts = []
    sx = 1 if b[0] >= a[0] else -1
    x = a[0]
    while x != b[0]:
        pts.append((x, a[1]))
        x += sx
    sy = 1 if b[1] >= a[1] else -1
    y = a[1]
    while y != b[1]:
        pts.append((b[0], y))
        y += sy
    pts.append(b)
    return pts
