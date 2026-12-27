# Swarm Game Script Library | RTS Unit Selection and Commands (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import RtsUnit and RtsSelectionController in your Pygame RTS.
#   2. Headless check: python rts_selection.py --smoke-test.

import argparse
import math
from dataclasses import dataclass
from typing import List


@dataclass
class RtsUnit:
    unit_id: int
    x: float
    y: float
    target_x: float = 0.0
    target_y: float = 0.0


class RtsSelectionController:
    def __init__(self) -> None:
        self.selected: List[RtsUnit] = []

    def select_box(self, x1: float, y1: float, x2: float, y2: float, units: List[RtsUnit]) -> List[RtsUnit]:
        lo_x, hi_x, lo_y, hi_y = min(x1, x2), max(x1, x2), min(y1, y2), max(y1, y2)
        self.selected = [u for u in units if lo_x <= u.x <= hi_x and lo_y <= u.y <= hi_y]
        return self.selected

    def issue_move(self, dest_x: float, dest_y: float, spacing: float = 28.0) -> int:
        count = len(self.selected)
        cols = max(1, int(math.ceil(math.sqrt(count)))) if count > 0 else 1
        for i, unit in enumerate(self.selected):
            unit.target_x = dest_x + ((i % cols) - (cols - 1) * 0.5) * spacing
            unit.target_y = dest_y + (i // cols) * spacing
        return count


def run_smoke_test() -> None:
    units = [RtsUnit(1, 10, 10), RtsUnit(2, 20, 20), RtsUnit(3, 200, 200)]
    ctrl = RtsSelectionController()
    assert len(ctrl.select_box(0, 0, 50, 50, units)) == 2 and ctrl.issue_move(100, 100) == 2
    assert units[0].target_x != units[1].target_x
    print("OK: rts_selection")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
