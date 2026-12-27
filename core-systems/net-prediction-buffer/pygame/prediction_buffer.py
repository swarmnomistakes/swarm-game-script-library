# Swarm Game Script Library | Client Prediction Ring Buffer (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use prediction_buffer.py alongside reconcile_helper.py in your pygame project.
# 2. Run headless check: python3 prediction_buffer.py --smoke-test

import sys


class PredictionBuffer:
    def __init__(self, max_history=120):
        self.max_history = max(8, int(max_history))
        self.entries = {}

    def record(self, tick, input_data, state_data):
        self.entries[int(tick)] = (input_data, state_data)
        cutoff = int(tick) - self.max_history
        stale = [k for k in self.entries if k < cutoff]
        for k in stale:
            del self.entries[k]

    def pending_after(self, ack_tick):
        return [
            (t, self.entries[t][0])
            for t in sorted(k for k in self.entries if k > ack_tick)
        ]


def _smoke_test():
    pb = PredictionBuffer(10)
    for t in range(1, 5):
        pb.record(t, {"dx": t}, {"x": t * 2})
    pend = pb.pending_after(2)
    assert [p[0] for p in pend] == [3, 4]
    print("OK: PredictionBuffer smoke test passed")


if __name__ == "__main__":
    if "--smoke-test" in sys.argv:
        _smoke_test()
