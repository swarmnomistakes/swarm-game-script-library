# Swarm Game Script Library | Cellular Automata Cave Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for cellular_cave.py.

def wall_ratio(grid):
    total = sum(len(row) for row in grid)
    if total == 0:
        return 0.0
    walls = sum(sum(row) for row in grid)
    return walls / float(total)
