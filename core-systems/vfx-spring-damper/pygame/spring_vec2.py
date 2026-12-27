# Swarm Game Script Library | Critical Spring Damper Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for spring_damper.py.

import math


def is_settled(pos, target, eps=0.001):
    return math.hypot(pos[0] - target[0], pos[1] - target[1]) <= eps
