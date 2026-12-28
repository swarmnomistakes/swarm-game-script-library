# Swarm Game Script Library | Grid A* Pathfinding Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for grid_astar.py.

def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def in_bounds(pos, width, height):
    return 0 <= pos[0] < width and 0 <= pos[1] < height


def is_blocked(pos, width, height, blocked=None):
    if not in_bounds(pos, width, height):
        return True
    return pos in (blocked or ())


def is_walkable(pos, width, height, blocked=None):
    return not is_blocked(pos, width, height, blocked)
