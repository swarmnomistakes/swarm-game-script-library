# Swarm Game Script Library | Critical Spring Damper Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for spring_damper.py.

import math


def step_spring_vec2(pos, target, vel, smooth_time, dt, step_fn):
    nx, nvx = step_fn(pos[0], target[0], vel[0], smooth_time, dt)
    ny, nvy = step_fn(pos[1], target[1], vel[1], smooth_time, dt)
    return (nx, ny), (nvx, nvy)


def is_settled(pos, target, vel=(0.0, 0.0), eps=0.001, vel_eps=0.01):
    return math.hypot(pos[0] - target[0], pos[1] - target[1]) <= eps and math.hypot(vel[0], vel[1]) <= vel_eps
