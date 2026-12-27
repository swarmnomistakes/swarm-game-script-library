# Swarm Game Script Library | Replay Input Logger (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use input_recorder.py alongside input_rle.py in your pygame project.
# 2. Run headless check: python3 input_recorder.py --smoke-test

import sys


def encode_rle(frames):
    if not frames:
        return []
    out = []
    cur = frames[0]
    run = 1
    for m in frames[1:]:
        if m == cur:
            run += 1
        else:
            out.append((cur, run))
            cur = m
            run = 1
    out.append((cur, run))
    return out


class InputRecorder:
    def __init__(self):
        self.frames = []

    def record(self, mask):
        self.frames.append(int(mask))

    def export_rle(self):
        return encode_rle(self.frames)


def _smoke_test():
    rec = InputRecorder()
    for m in [1, 1, 1, 2, 0, 0]:
        rec.record(m)
    assert rec.export_rle() == [(1, 3), (2, 1), (0, 2)]
    print("OK: InputRecorder smoke test passed")


if __name__ == "__main__":
    if "--smoke-test" in sys.argv:
        _smoke_test()
