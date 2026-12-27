# Swarm Game Script Library | Audio Mixer Bus and Ducking Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for mixer_ducking.py.

import math


def linear_to_db(linear):
    return 20.0 * math.log10(max(0.0001, linear))
