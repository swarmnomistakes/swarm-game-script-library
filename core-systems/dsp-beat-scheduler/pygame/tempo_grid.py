# Swarm Game Script Library | Beat Grid Scheduler Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Register step events by tick offset and call poll(current_time, lookahead) each frame or audio block.
#   2. Zero external dependencies and zero network calls.

class TempoGrid:
    """BPM, tick, and swing conversion math for quantized musical scheduling."""

    def __init__(self, bpm=120.0, ppq=96, beats_per_bar=4, swing=0.0):
        self.bpm = max(20.0, min(400.0, float(bpm)))
        self.ppq = max(1, int(ppq))
        self.beats_per_bar = max(1, int(beats_per_bar))
        self.swing = max(0.0, min(0.5, float(swing)))

    def seconds_per_tick(self):
        return (60.0 / self.bpm) / self.ppq

    def tick_to_seconds(self, tick):
        t = float(tick)
        base = t * self.seconds_per_tick()
        half_beat = self.ppq * 0.5
        if self.swing > 0.0 and abs((t % self.ppq) - half_beat) < 1e-6:
            base += self.swing * half_beat * self.seconds_per_tick()
        return base

    def format_position(self, tick):
        t = max(0, int(tick))
        bar_ticks = self.ppq * self.beats_per_bar
        bar = (t // bar_ticks) + 1
        rem = t % bar_ticks
        beat = (rem // self.ppq) + 1
        sub = rem % self.ppq
        return f"{bar}:{beat}:{sub:02d}"
