# Swarm Game Script Library | Audio Step Sequencer Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for step_sequencer.py.

class BeatPattern:
    def __init__(self, length=16):
        self.steps = [False] * max(1, length)

    def toggle(self, idx):
        if 0 <= idx < len(self.steps):
            self.steps[idx] = not self.steps[idx]
