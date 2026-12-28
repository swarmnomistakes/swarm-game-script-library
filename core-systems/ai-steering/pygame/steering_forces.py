# Swarm Game Script Library | AI Steering Forces (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use steering_forces.py alongside flock_separation.py in your pygame project.
# 2. Run headless check: python3 steering_forces.py --smoke-test

import math
import sys


def seek(pos, vel, target, max_speed):
    dx, dy = target[0] - pos[0], target[1] - pos[1]
    length = math.hypot(dx, dy) or 1.0
    return ((dx / length) * max_speed - vel[0], (dy / length) * max_speed - vel[1])


def flee(pos, vel, threat, max_speed):
    return seek(pos, vel, (pos[0] * 2.0 - threat[0], pos[1] * 2.0 - threat[1]), max_speed)


def arrive(pos, vel, target, max_speed, slow_radius=80.0):
    dx, dy = target[0] - pos[0], target[1] - pos[1]
    dist = math.hypot(dx, dy)
    if dist < 0.001:
        return (-vel[0], -vel[1])
    speed = max_speed * min(1.0, dist / max(0.001, slow_radius))
    return ((dx / dist) * speed - vel[0], (dy / dist) * speed - vel[1])


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    fx, fy = seek((0, 0), (0, 0), (10, 0), 5.0)
    assert abs(fx - 5.0) < 0.01 and abs(fy) < 0.01
    rx, ry = flee((0, 0), (0, 0), (10, 0), 5.0)
    assert abs(rx + 5.0) < 0.01 and abs(ry) < 0.01
    print("steering_forces smoke test ok")
