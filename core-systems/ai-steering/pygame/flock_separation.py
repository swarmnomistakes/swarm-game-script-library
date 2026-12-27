# Swarm Game Script Library | AI Steering Forces Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for steering_forces.py.

import math


def compute_separation(pos, neighbors, min_dist=36.0):
    px = py = 0.0
    count = 0
    for n in neighbors:
        dx, dy = pos[0] - n[0], pos[1] - n[1]
        d = math.hypot(dx, dy)
        if 0.001 < d < min_dist:
            px += dx / (d * d)
            py += dy / (d * d)
            count += 1
    return (px / count, py / count) if count > 0 else (0.0, 0.0)
