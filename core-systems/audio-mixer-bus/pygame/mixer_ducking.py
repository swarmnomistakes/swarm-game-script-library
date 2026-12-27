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

    def tick(self, dt):
        diff = self.target - self.current
        step = self.speed * dt
        self.current = self.target if abs(diff) <= step else self.current + (step if diff > 0 else -step)
        return self.current


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    md = MixerDucking(2.0)
    md.set_ducked(True, 0.4)
    assert md.tick(0.5) == 0.4
    print("mixer_ducking smoke test ok")
