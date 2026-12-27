# Swarm Game Script Library | Camera Follow and Shake Rig Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for camera_follow.py.

import random


class CameraShake:
    def __init__(self, max_offset=12.0, decay=1.6):
        self.trauma = 0.0
        self.max_offset = max_offset
        self.decay = decay

    def add_trauma(self, amount):
        self.trauma = max(0.0, min(1.0, self.trauma + amount))

    def tick(self, dt):
        self.trauma = max(0.0, self.trauma - self.decay * dt)
        p = self.trauma * self.trauma
        return ((random.random() * 2 - 1) * self.max_offset * p, (random.random() * 2 - 1) * self.max_offset * p)
