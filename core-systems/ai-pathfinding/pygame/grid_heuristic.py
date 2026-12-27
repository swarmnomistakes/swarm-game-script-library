# Swarm Game Script Library | Grid A* Pathfinding Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for grid_astar.py.

def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])
