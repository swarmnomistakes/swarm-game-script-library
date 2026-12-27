# Swarm Game Script Library | Ambient Audio Crossfade Params Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for ambient_layer_fader.py.

import math


class LfoModulator:
    def __init__(self, freq_hz=0.25):
        self.freq_hz = freq_hz
        self.phase = 0.0

    def tick(self, dt, depth=1.0):
        self.phase = (self.phase + self.freq_hz * dt) % 1.0
        return math.sin(self.phase * math.tau) * depth
