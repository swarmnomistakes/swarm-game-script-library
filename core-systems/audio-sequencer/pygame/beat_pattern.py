# Swarm Game Script Library | Audio Step Sequencer Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for step_sequencer.py.

class BeatPattern:
    def __init__(self, length=16):
        n = max(1, length)
        self.steps = [False] * n
        self.velocities = [0.0] * n

    def toggle(self, idx, velocity=1.0):
        if 0 <= idx < len(self.steps):
            if self.steps[idx]:
                self.steps[idx] = False
                self.velocities[idx] = 0.0
            else:
                self.set_velocity(idx, velocity)

    def set_velocity(self, idx, velocity):
        if 0 <= idx < len(self.velocities):
            clamped = max(0.0, min(1.0, float(velocity)))
            self.velocities[idx] = clamped
            self.steps[idx] = clamped > 0.0

    def get_velocity(self, idx):
        return self.velocities[idx] if 0 <= idx < len(self.velocities) else 0.0

    def is_active(self, idx):
        return 0 <= idx < len(self.steps) and self.steps[idx]
