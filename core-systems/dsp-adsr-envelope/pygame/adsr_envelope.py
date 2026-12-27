# Swarm Game Script Library | ADSR Envelope Generator (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Call trigger() on note-on, gate_off() on note-off, and step() once per audio sample to obtain gain in [0, 1].
#   2. Zero external dependencies and zero network calls.

import sys
from adsr_curve import AdsrCurve


class DspAdsrEnvelope:
    """Sample-accurate ADSR envelope generator with linear and exponential modes."""

    def __init__(self, sample_rate=44100, attack=0.01, decay=0.1, sustain=0.7, release=0.2, exponential=False):
        self.sample_rate = max(1, int(sample_rate))
        self.attack = max(0.0005, float(attack))
        self.decay = max(0.0005, float(decay))
        self.sustain = max(0.0, min(1.0, float(sustain)))
        self.release = max(0.0005, float(release))
        self.exponential = bool(exponential)
        self.stage = "idle"
        self.value = 0.0

    def trigger(self):
        self.stage = "attack"

    def gate_off(self):
        if self.stage != "idle":
            self.stage = "release"

    def step(self):
        if self.stage == "idle":
            self.value = 0.0
        elif self.stage == "attack":
            if self.exponential:
                c = AdsrCurve.time_to_coeff(self.attack, self.sample_rate)
                self.value = 1.0 - (1.0 - self.value) * c
            else:
                self.value += 1.0 / max(1.0, self.attack * self.sample_rate)
            if self.value >= 0.999:
                self.value = 1.0
                self.stage = "decay"
        elif self.stage == "decay":
            if self.exponential:
                c = AdsrCurve.time_to_coeff(self.decay, self.sample_rate)
                self.value = self.sustain + (self.value - self.sustain) * c
            else:
                self.value -= (1.0 - self.sustain) / max(1.0, self.decay * self.sample_rate)
            if self.value <= self.sustain + 0.001:
                self.value = self.sustain
                self.stage = "sustain"
        elif self.stage == "sustain":
            self.value = self.sustain
        elif self.stage == "release":
            if self.exponential:
                c = AdsrCurve.time_to_coeff(self.release, self.sample_rate)
                self.value *= c
            else:
                self.value -= 1.0 / max(1.0, self.release * self.sample_rate)
            if self.value <= 0.0005:
                self.value = 0.0
                self.stage = "idle"
        return self.value


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    env = DspAdsrEnvelope(sample_rate=1000, attack=0.01, decay=0.02, sustain=0.5, release=0.02)
    env.trigger()
    vals = [env.step() for _ in range(40)]
    assert env.stage == "sustain" and abs(env.value - 0.5) < 0.05
    env.gate_off()
    for _ in range(40):
        env.step()
    assert env.stage == "idle" and env.value == 0.0
    print("OK dsp-adsr-envelope", round(max(vals), 3))
