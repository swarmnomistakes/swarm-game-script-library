# Swarm Game Script Library | Beat Grid Scheduler (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Register step events with schedule(tick, label) and call poll(current_time, lookahead) each frame or audio block. Swing continuously remaps time within each beat while preserving whole-beat times.
#   2. Zero external dependencies and zero network calls.

import sys
from tempo_grid import TempoGrid


class BeatScheduler:
    """Lookahead quantized beat-grid event scheduler."""

    def __init__(self, bpm=120.0, ppq=96, beats_per_bar=4, swing=0.0):
        self.grid = TempoGrid(bpm, ppq, beats_per_bar, swing)
        self._events = []

    def schedule(self, tick, label, payload=None):
        t = max(0, int(tick))
        self._events.append({"tick": t, "time": self.grid.tick_to_seconds(t), "label": str(label), "payload": payload, "fired": False})
        self._events.sort(key=lambda e: e["time"])

    def poll(self, current_time, lookahead=0.05):
        window_end = float(current_time) + max(0.0, float(lookahead))
        due = []
        for ev in self._events:
            if not ev["fired"] and ev["time"] <= window_end:
                ev["fired"] = True
                due.append(ev)
        return due

    def reset(self):
        for ev in self._events:
            ev["fired"] = False


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    sched = BeatScheduler(bpm=120.0, ppq=96)
    sched.schedule(0, "kick")
    sched.schedule(96, "snare")
    first = sched.poll(0.0, lookahead=0.05)
    second = sched.poll(0.5, lookahead=0.05)
    assert len(first) == 1 and first[0]["label"] == "kick"
    assert len(second) == 1 and second[0]["label"] == "snare"
    print("OK dsp-beat-scheduler", sched.grid.format_position(96))
