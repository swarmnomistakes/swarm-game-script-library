# Swarm Game Script Library | Procedural SFX Envelope and Osc (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use adsr_envelope.py alongside oscillator_math.py in your pygame project.
# 2. Run headless check: python3 adsr_envelope.py --smoke-test

import sys


def evaluate_adsr(t, duration, attack=0.01, decay=0.08, sustain=0.6, release=0.1):
    if t < 0.0 or t > duration + release:
        return 0.0
    if t < attack:
        return t / max(0.0001, attack)
    if t < attack + decay:
        return 1.0 + (sustain - 1.0) * ((t - attack) / max(0.0001, decay))
    if t <= duration:
        return sustain
    return sustain * (1.0 - (t - duration) / max(0.0001, release))


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    assert abs(evaluate_adsr(0.005, 0.2) - 0.5) < 0.01
    assert evaluate_adsr(0.15, 0.2) == 0.6
    print("adsr_envelope smoke test ok")
