# Swarm Game Script Library | Delta State Compressor (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use delta_encoder.py alongside delta_quantize.py in your pygame project.
# 2. Run headless check: python3 delta_encoder.py --smoke-test

import sys

REMOVED_KEY = "__removed"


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
    removed = [k for k in prev_state.keys() if k not in next_state]
    if REMOVED_KEY in prev_state or REMOVED_KEY in next_state:
        if REMOVED_KEY in diff or removed:
            return {REMOVED_KEY: {"swarmDeltaEncoding": "escaped-v1", "changes": diff, "removed": removed}}
        return diff
    if removed:
        diff[REMOVED_KEY] = removed
    return diff


def apply_delta(base_state, diff):
    out = dict(base_state)
    diff = diff or {}
    meta = diff.get(REMOVED_KEY)
    if (isinstance(meta, dict) and set(meta) == {"swarmDeltaEncoding", "changes", "removed"}
            and meta["swarmDeltaEncoding"] == "escaped-v1"):
        out.update(meta["changes"])
        for rk in meta["removed"]:
            out.pop(rk, None)
        return out
    for key, val in diff.items():
        if key == REMOVED_KEY and isinstance(val, (list, tuple)):
            continue
        out[key] = val
    if isinstance(meta, (list, tuple)):
        for rk in meta:
            out.pop(rk, None)
    return out


def _smoke_test():
    d = encode_delta({"x": 1.0, "hp": 100}, {"x": 2.0})
    assert d["x"] == 2.0 and "hp" in d[REMOVED_KEY]
    res = apply_delta({"x": 1.0, "hp": 100}, d)
    assert res == {"x": 2.0}
    print("OK: DeltaEncoder smoke test passed")


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    _smoke_test()
