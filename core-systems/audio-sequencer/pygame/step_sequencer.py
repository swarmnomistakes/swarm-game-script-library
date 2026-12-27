# Swarm Game Script Library | Audio Step Sequencer (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use step_sequencer.py alongside beat_pattern.py in your pygame project.
# 2. Run headless check: python3 step_sequencer.py --smoke-test

import sys


class StepSequencer:
    def __init__(self, bpm=120.0, total_steps=16):
        self.bpm = max(1.0, bpm)
        self.total_steps = max(1, total_steps)
        self.step = 0
        self.accum = 0.0

    def step_duration(self):
        return 60.0 / self.bpm / 4.0

    def tick(self, dt):
        fired = []
        self.accum += dt
        dur = self.step_duration()
        while self.accum >= dur:
            self.accum -= dur
            fired.append(self.step)
            self.step = (self.step + 1) % self.total_steps
        return fired


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    seq = StepSequencer(120.0, 4)
    assert seq.tick(0.25) == [0, 1]
    print("step_sequencer smoke test ok")
