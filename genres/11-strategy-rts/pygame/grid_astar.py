# Swarm Game Script Library | RTS Grid AStar Pathfinder (Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Import GridAStar alongside rts_selection.py.
#   2. Headless check: python grid_astar.py --smoke-test.

import argparse
import heapq
from typing import Dict, List, Set, Tuple

Cell = Tuple[int, int]


class GridAStar:
    def __init__(self, width: int = 16, height: int = 16) -> None:
        self.width, self.height = max(1, width), max(1, height)
        self.blocked: Set[Cell] = set()

    def set_blocked(self, cell: Cell, is_blocked: bool) -> None:
        if is_blocked:
            self.blocked.add(cell)
        else:
            self.blocked.discard(cell)

    def find_path(self, start: Cell, goal: Cell) -> List[Cell]:
        open_heap: List[Tuple[int, Cell]] = [(0, start)]
        came_from: Dict[Cell, Cell] = {}
        g_score: Dict[Cell, int] = {start: 0}
        while open_heap:
            _, cur = heapq.heappop(open_heap)
            if cur == goal:
                path = [cur]
                while cur in came_from:
                    cur = came_from[cur]
                    path.append(cur)
                path.reverse()
                return path
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = cur[0] + dx, cur[1] + dy
                nxt = (nx, ny)
                if nx < 0 or ny < 0 or nx >= self.width or ny >= self.height or nxt in self.blocked:
                    continue
                tg = g_score[cur] + 1
                if nxt not in g_score or tg < g_score[nxt]:
                    came_from[nxt] = cur
                    g_score[nxt] = tg
                    heapq.heappush(open_heap, (tg + abs(nx - goal[0]) + abs(ny - goal[1]), nxt))
        return []


def run_smoke_test() -> None:
    pf = GridAStar(8, 8)
    pf.set_blocked((1, 0), True)
    pf.set_blocked((1, 1), True)
    path = pf.find_path((0, 0), (2, 0))
    assert path[0] == (0, 0) and path[-1] == (2, 0) and (1, 0) not in path
    print("OK: grid_astar")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.parse_args()
    run_smoke_test()
