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
            for t in sorted(self.entries.keys())
            if t > int(ack_tick)
        ]

    def reconcile(self, ack_tick, authoritative_state, simulate_step):
        ack = int(ack_tick)
        for k in [t for t in self.entries if t <= ack]:
            del self.entries[k]
        state = authoritative_state
        for t, inp in self.pending_after(ack):
            state = simulate_step(state, inp)
            self.entries[t] = (inp, state)
        return state


def _smoke_test():
    buf = PredictionBuffer(16)
    buf.record(1, 2, 2)
    buf.record(2, 3, 5)
    buf.record(3, 4, 9)
    final_state = buf.reconcile(1, 10, lambda s, inp: s + inp)
    assert final_state == 17 and 1 not in buf.entries
    print("OK: PredictionBuffer smoke test passed")


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    _smoke_test()
