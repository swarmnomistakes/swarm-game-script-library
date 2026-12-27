# Swarm Game Script Library | AI Vision Cone and Threat Memory (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use vision_cone.py alongside threat_memory.py in your pygame project.
# 2. Run headless check: python3 vision_cone.py --smoke-test

import math
import sys


def can_see(origin, forward, target, view_range=220.0, half_angle_deg=45.0):
    dx, dy = target[0] - origin[0], target[1] - origin[1]
    dist = math.hypot(dx, dy)
    if dist > view_range:
        return False
    if dist < 0.001:
        return True
    fl = math.hypot(forward[0], forward[1]) or 1.0
    dot = (forward[0] / fl) * (dx / dist) + (forward[1] / fl) * (dy / dist)
    return dot >= math.cos(math.radians(half_angle_deg))


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    assert can_see((0, 0), (1, 0), (50, 0))
    assert not can_see((0, 0), (1, 0), (-50, 0))
    print("vision_cone smoke test ok")
