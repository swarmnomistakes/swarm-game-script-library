# Swarm Game Script Library | Ambient Audio Crossfade Params (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use ambient_layer_fader.py alongside lfo_modulator.py in your pygame project.
# 2. Run headless check: python3 ambient_layer_fader.py --smoke-test

import sys


class AmbientLayerFader:
    def __init__(self):
        self.weights = {}

    def fade_toward(self, layer_id, target, dt, rate=0.5):
        cur = self.weights.get(layer_id, 0.0)
        t = max(0.0, min(1.0, target))
        diff = t - cur
        step = rate * dt
        nxt = t if abs(diff) <= step else cur + (step if diff > 0 else -step)
        self.weights[layer_id] = nxt
        return nxt


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    f = AmbientLayerFader()
    assert abs(f.fade_toward("rain", 1.0, 1.0, 0.5) - 0.5) < 0.01
    print("ambient_layer_fader smoke test ok")
