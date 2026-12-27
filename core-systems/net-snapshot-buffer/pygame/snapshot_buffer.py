# Swarm Game Script Library | Network Snapshot Buffer (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use snapshot_buffer.py alongside snapshot_lerp.py in your pygame project.
# 2. Run headless check: python3 snapshot_buffer.py --smoke-test

import sys


class SnapshotBuffer:
    def __init__(self, capacity=32):
        self.capacity = max(2, int(capacity))
        self.items = []

    def push(self, tick_time, x, y):
        self.items.append((float(tick_time), float(x), float(y)))
        while len(self.items) > self.capacity:
            self.items.pop(0)

    def sample(self, render_time):
        if not self.items:
            return (0.0, 0.0)
        if render_time <= self.items[0][0]:
            return (self.items[0][1], self.items[0][2])
        if render_time >= self.items[-1][0]:
            return (self.items[-1][1], self.items[-1][2])
        for i in range(len(self.items) - 1):
            t0, x0, y0 = self.items[i]
            t1, x1, y1 = self.items[i + 1]
            if t0 <= render_time <= t1:
                alpha = (render_time - t0) / max(0.0001, t1 - t0)
                return (x0 + (x1 - x0) * alpha, y0 + (y1 - y0) * alpha)
        return (self.items[-1][1], self.items[-1][2])


def _smoke_test():
    buf = SnapshotBuffer(4)
    buf.push(0.0, 0.0, 0.0)
    buf.push(1.0, 10.0, 20.0)
    x, y = buf.sample(0.5)
    assert abs(x - 5.0) < 1e-6 and abs(y - 10.0) < 1e-6
    print("OK: SnapshotBuffer smoke test passed")


if __name__ == "__main__":
    if "--smoke-test" in sys.argv:
        _smoke_test()
