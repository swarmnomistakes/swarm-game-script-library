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
        t = float(tick_time)
        entry = (t, float(x), float(y))
        inserted = False
        for i, item in enumerate(self.items):
            if item[0] == t:
                self.items[i] = entry
                inserted = True
                break
            if t < item[0]:
                self.items.insert(i, entry)
                inserted = True
                break
        if not inserted:
            self.items.append(entry)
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
            a = self.items[i]
            b = self.items[i + 1]
            if a[0] <= render_time <= b[0]:
                span = b[0] - a[0]
                if span == 0.0:
                    return (b[1], b[2])
                alpha = (render_time - a[0]) / span
                return (a[1] + (b[1] - a[1]) * alpha, a[2] + (b[2] - a[2]) * alpha)
        return (self.items[-1][1], self.items[-1][2])


def _smoke_test():
    buf = SnapshotBuffer(4)
    buf.push(2.0, 20.0, 0.0)
    buf.push(1.0, 10.0, 0.0)
    assert abs(buf.sample(1.5)[0] - 15.0) < 1e-6
    print("OK: SnapshotBuffer smoke test passed")


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    _smoke_test()
