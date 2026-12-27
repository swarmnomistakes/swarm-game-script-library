# Swarm Game Script Library | Camera Follow and Shake Rig (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use camera_follow.py alongside camera_shake.py in your pygame project.
# 2. Run headless check: python3 camera_follow.py --smoke-test

import math
import sys


def step_camera(current, target, dt, smooth=8.0):
    t = 1.0 - math.exp(-max(0.01, smooth) * dt)
    return (current[0] + (target[0] - current[0]) * t, current[1] + (target[1] - current[1]) * t)


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    nx, ny = step_camera((0.0, 0.0), (100.0, 0.0), 0.1, 8.0)
    assert nx > 50.0
    print("camera_follow smoke test ok")
