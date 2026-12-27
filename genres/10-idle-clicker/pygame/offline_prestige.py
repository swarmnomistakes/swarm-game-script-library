# Swarm Game Script Library | Offline Progress and Prestige Calculator (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import OfflinePrestigeCalculator alongside clicker_economy.py.
#   2. Headless check: python offline_prestige.py --smoke-test.

import argparse
import math


class OfflinePrestigeCalculator:
    def __init__(self, max_offline_sec: float = 28800.0, efficiency: float = 0.75, threshold: float = 10000.0, bonus_per_point: float = 0.1) -> None:
        self.max_offline_sec = max(0.0, max_offline_sec)
        self.efficiency = max(0.0, min(1.0, efficiency))
        self.threshold = max(1.0, threshold)
        self.bonus_per_point = bonus_per_point

    def compute_offline_gain(self, last_unix: int, now_unix: int, income_per_sec: float) -> float:
        return max(0.0, min(self.max_offline_sec, float(now_unix - last_unix))) * max(0.0, income_per_sec) * self.efficiency

    def compute_prestige_points(self, lifetime_earned: float) -> int:
        return 0 if lifetime_earned < self.threshold else int(math.floor(math.sqrt(lifetime_earned / self.threshold)))

    def multiplier_for_points(self, points: int) -> float:
        return 1.0 + max(0, int(points)) * self.bonus_per_point


def run_smoke_test() -> None:
    calc = OfflinePrestigeCalculator(max_offline_sec=3600.0, efficiency=0.5, threshold=1000.0, bonus_per_point=0.1)
    assert abs(calc.compute_offline_gain(0, 100, 10.0) - 500.0) < 1e-6
    pts = calc.compute_prestige_points(4000.0)
    assert pts == 2 and abs(calc.multiplier_for_points(pts) - 1.2) < 1e-6
    print("OK: offline_prestige")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
