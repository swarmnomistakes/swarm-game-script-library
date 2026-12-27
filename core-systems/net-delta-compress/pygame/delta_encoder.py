# Swarm Game Script Library | Delta State Compressor (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use delta_encoder.py alongside delta_quantize.py in your pygame project.
# 2. Run headless check: python3 delta_encoder.py --smoke-test

import sys


def encode_delta(prev_state, next_state, eps=0.001):
    diff = {}
    for key, val in next_state.items():
        if key not in prev_state:
            diff[key] = val
        elif isinstance(val, (int, float)) and isinstance(prev_state[key], (int, float)):
            if abs(val - prev_state[key]) > eps:
                diff[key] = val
        elif prev_state[key] != val:
            diff[key] = val
    return diff


def apply_delta(base_state, diff):
    out = dict(base_state)
    out.update(diff)
    return out


def _smoke_test():
    a = {"x": 1.0, "y": 2.0, "hp": 10}
    b = {"x": 1.0001, "y": 5.0, "hp": 10}
    d = encode_delta(a, b)
    assert d == {"y": 5.0}
    assert apply_delta(a, d)["y"] == 5.0
    print("OK: DeltaEncoder smoke test passed")


if __name__ == "__main__":
    if "--smoke-test" in sys.argv:
        _smoke_test()
