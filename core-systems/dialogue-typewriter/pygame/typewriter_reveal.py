# Swarm Game Script Library | Dialogue Typewriter Reveal (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use typewriter_reveal.py alongside dialogue_history.py in your pygame project.
# 2. Run headless check: python3 typewriter_reveal.py --smoke-test

import sys


class TypewriterReveal:
    def __init__(self, chars_per_sec=40.0):
        self.text = ""
        self.speed = max(1.0, chars_per_sec)
        self.progress = 0.0

    def start(self, text):
        self.text = text
        self.progress = 0.0

    def tick(self, dt):
        self.progress = min(len(self.text), self.progress + self.speed * dt)
        return self.text[:int(self.progress)]


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    tw = TypewriterReveal(10.0)
    tw.start("Hello")
    assert tw.tick(0.2) == "He"
    print("typewriter_reveal smoke test ok")
