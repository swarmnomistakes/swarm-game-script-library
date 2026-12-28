# Swarm Game Script Library | Audio Mixer Bus and Ducking (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use mixer_ducking.py alongside db_converter.py in your pygame project.
# 2. Run headless check: python3 mixer_ducking.py --smoke-test

import sys


class MixerDucking:
    def __init__(self, speed=6.0):
        self.current = 1.0
        self.target = 1.0
        self.speed = speed

    def set_ducked(self, ducked, level=0.35):
        self.target = level if ducked else 1.0

    def process_sidechain(self, input_level, threshold=0.25, duck_level=0.35):
        self.set_ducked(float(input_level) >= float(threshold), duck_level)

    def tick(self, dt):
        diff = self.target - self.current
        step = self.speed * dt
        self.current = self.target if abs(diff) <= step else self.current + (step if diff > 0 else -step)
        return self.current


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    md = MixerDucking(2.0)
    md.process_sidechain(0.5, threshold=0.25, duck_level=0.4)
    assert md.tick(0.5) < 1.0
    print("mixer_ducking smoke test ok")
