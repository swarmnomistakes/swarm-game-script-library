# Swarm Game Script Library | 2D SDF Shape Math Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for sdf_primitives.py.

def smooth_union(d1, d2, k):
    kk = max(0.0001, float(k))
    h = max(0.0, min(1.0, 0.5 + 0.5 * (d2 - d1) / kk))
    return d2 * (1.0 - h) + d1 * h - kk * h * (1.0 - h)
