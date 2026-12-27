# Swarm Game Script Library | Adjacency Tile Solver (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use tile_solver.py alongside adjacency_rules.py in your pygame project.
# 2. Run headless check: python3 tile_solver.py --smoke-test

import sys


def lowest_entropy_index(candidates):
    best_idx = -1
    best_count = 10**9
    for idx, opts in enumerate(candidates):
        if 1 < len(opts) < best_count:
            best_count = len(opts)
            best_idx = idx
    return best_idx


def _smoke_test():
    idx = lowest_entropy_index([["a"], ["a", "b", "c"], ["a", "b"]])
    assert idx == 2
    print("OK: TileSolver smoke test passed")


if __name__ == "__main__":
    if "--smoke-test" in sys.argv:
        _smoke_test()
