# Swarm Game Script Library | Fixed Tick Network Clock Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for tick_clock.py.

class TickSmoother:
    def __init__(self):
        self.offset = 0.0

    def update(self, measured_error, gain=0.1):
        g = max(0.0, min(1.0, float(gain)))
        self.offset += (float(measured_error) - self.offset) * g
        return self.offset
