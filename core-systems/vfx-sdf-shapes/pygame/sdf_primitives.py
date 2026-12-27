# Swarm Game Script Library | 2D SDF Shape Math (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use sdf_primitives.py alongside sdf_ops.py in your pygame project.
# 2. Run headless check: python3 sdf_primitives.py --smoke-test

import math
import sys


def sd_circle(px, py, r):
    return math.hypot(px, py) - r


def sd_box(px, py, bx, by):
    dx = abs(px) - bx
    dy = abs(py) - by
    return math.hypot(max(dx, 0.0), max(dy, 0.0)) + min(max(dx, dy), 0.0)


def _smoke_test():
    assert abs(sd_circle(3.0, 4.0, 5.0)) < 1e-6
    assert sd_box(0.0, 0.0, 2.0, 2.0) == -2.0
    print("OK: SdfPrimitives smoke test passed")


if __name__ == "__main__":
    if "--smoke-test" in sys.argv:
        _smoke_test()
