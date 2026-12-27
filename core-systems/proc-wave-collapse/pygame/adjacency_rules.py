# Swarm Game Script Library | Adjacency Tile Solver Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for tile_solver.py.

def filter_allowed(cell_opts, neighbor_allowed):
    allowed = set(neighbor_allowed)
    return [opt for opt in cell_opts if opt in allowed]
