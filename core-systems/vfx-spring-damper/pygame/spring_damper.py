# Swarm Game Script Library | Critical Spring Damper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use spring_damper.py alongside spring_vec2.py in your pygame project.
# 2. Run headless check: python3 spring_damper.py --smoke-test

import sys


def step_spring(current, target, velocity, smooth_time, dt):
    st = max(0.0001, float(smooth_time))
    omega = 2.0 / st
    x = omega * dt
    exp = 1.0 / (1.0 + x + 0.48 * x * x + 0.235 * x * x * x)
    change = current - target
    temp = (velocity + omega * change) * dt
    new_val = target + (change + temp) * exp
    new_vel = (velocity - omega * temp) * exp
    return new_val, new_vel


def _smoke_test():
    v, vel = 0.0, 0.0
    for _ in range(120):
        v, vel = step_spring(v, 10.0, vel, 0.15, 1.0 / 60.0)
    assert abs(v - 10.0) < 0.01
    print("OK: SpringDamper smoke test passed")


if __name__ == "__main__":
    if "--smoke-test" in sys.argv:
        _smoke_test()
