# Swarm Game Script Library | Beat Grid Scheduler Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Register step events with schedule(tick, label) and call poll(current_time, lookahead) each frame or audio block. Swing continuously remaps time within each beat while preserving whole-beat times.
#   2. Zero external dependencies and zero network calls.

import math


class TempoGrid:
    """BPM, tick, and continuous monotonic swing conversion math for quantized scheduling."""

    def __init__(self, bpm=120.0, ppq=96, beats_per_bar=4, swing=0.0):
        self.bpm = max(20.0, min(400.0, float(bpm)))
        self.ppq = max(1, int(ppq))
        self.beats_per_bar = max(1, int(beats_per_bar))
        self.swing = max(0.0, min(0.5, float(swing)))

    def seconds_per_tick(self):
        return (60.0 / self.bpm) / self.ppq

    def tick_to_seconds(self, tick):
        t = float(tick)
        beat_sec = 60.0 / self.bpm
        beat_idx = math.floor(t / self.ppq)
        frac = (t - beat_idx * self.ppq) / self.ppq
        if self.swing > 0.0:
            if frac <= 0.5:
                swung_frac = frac * (1.0 + self.swing)
            else:
                swung_frac = 0.5 * (1.0 + self.swing) + (frac - 0.5) * (1.0 - self.swing)
        else:
            swung_frac = frac
        return (beat_idx + swung_frac) * beat_sec

    def format_position(self, tick):
        t = max(0, int(tick))
        bar_ticks = self.ppq * self.beats_per_bar
        bar = (t // bar_ticks) + 1
        rem = t % bar_ticks
        beat = (rem // self.ppq) + 1
        sub = rem % self.ppq
        return f"{bar}:{beat}:{sub:02d}"
