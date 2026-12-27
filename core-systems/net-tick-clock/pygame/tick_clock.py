# Swarm Game Script Library | Fixed Tick Network Clock (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use tick_clock.py alongside tick_smoother.py in your pygame project.
# 2. Run headless check: python3 tick_clock.py --smoke-test

import sys


class TickClock:
    def __init__(self, rate_hz=60.0):
        self.tick_rate = max(1.0, float(rate_hz))
        self.fixed_dt = 1.0 / self.tick_rate
        self.accumulator = 0.0
        self.tick_index = 0

    def advance(self, delta, max_steps=8):
        self.accumulator += max(0.0, float(delta))
        steps = 0
        while self.accumulator >= self.fixed_dt and steps < max_steps:
            self.accumulator -= self.fixed_dt
            self.tick_index += 1
            steps += 1
        return steps


def _smoke_test():
    clk = TickClock(20.0)
    steps = clk.advance(0.16)
    assert steps == 3 and clk.tick_index == 3
    print("OK: TickClock smoke test passed")


if __name__ == "__main__":
    if "--smoke-test" in sys.argv:
        _smoke_test()
