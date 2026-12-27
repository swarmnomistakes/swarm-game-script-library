# Swarm Game Script Library | Combat Damage and I-Frames Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for damage_calculator.py.

class IframeTimer:
    def __init__(self):
        self.remaining = 0.0

    def trigger(self, sec=0.5):
        self.remaining = max(self.remaining, sec)

    def tick(self, dt):
        self.remaining = max(0.0, self.remaining - dt)
