# Swarm Game Script Library | Lap and Checkpoint Tracker (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import LapTracker alongside arcade_vehicle.py.
#   2. Headless check: python lap_tracker.py --smoke-test.

import argparse


class LapTracker:
    def __init__(self, total_checkpoints: int = 4, total_laps: int = 3) -> None:
        self.total_checkpoints = max(1, total_checkpoints)
        self.total_laps = max(1, total_laps)
        self.current_lap, self.next_checkpoint = 1, 0
        self.total_time, self.lap_time, self.best_lap = 0.0, 0.0, float("inf")
        self.finished = False

    def tick(self, dt: float) -> None:
        if not self.finished:
            d = max(0.0, float(dt))
            self.total_time += d
            self.lap_time += d

    def pass_checkpoint(self, index: int) -> bool:
        if self.finished or index != self.next_checkpoint:
            return False
        self.next_checkpoint += 1
        if self.next_checkpoint >= self.total_checkpoints:
            self.next_checkpoint = 0
            self.best_lap = min(self.best_lap, self.lap_time)
            self.lap_time = 0.0
            if self.current_lap >= self.total_laps:
                self.finished = True
            else:
                self.current_lap += 1
        return True


def run_smoke_test() -> None:
    tracker = LapTracker(total_checkpoints=2, total_laps=2)
    tracker.tick(5.0)
    assert tracker.pass_checkpoint(0) and tracker.pass_checkpoint(1) and tracker.current_lap == 2
    tracker.tick(4.0)
    assert tracker.pass_checkpoint(0) and tracker.pass_checkpoint(1) and tracker.finished
    print("OK: lap_tracker")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
