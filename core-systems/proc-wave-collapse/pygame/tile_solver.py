# Swarm Game Script Library | Adjacency Tile Solver (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use tile_solver.py alongside adjacency_rules.py in your pygame project.
# 2. Run headless check: python3 tile_solver.py --smoke-test

from collections import deque
import random
import sys


def lowest_entropy_index(candidates):
    best_idx = -1
    best_count = 10**9
    for idx, opts in enumerate(candidates):
        if 1 < len(opts) < best_count:
            best_count = len(opts)
            best_idx = idx
    return best_idx


def has_contradiction(candidates):
    return any(len(opts) == 0 for opts in candidates)


def solve_grid(width, height, all_tiles, adjacency, seed=1):
    if (not isinstance(width, int) or not isinstance(height, int)
            or isinstance(width, bool) or isinstance(height, bool)
            or width <= 0 or height <= 0 or not all_tiles or adjacency is None):
        return {"ok": False, "grid": []}
    adjacency = {
        tile: [n for n in adjacency.get(tile, ()) if tile in adjacency.get(n, ())]
        for tile in all_tiles
    }
    rng = random.Random(seed)
    cells = [list(all_tiles) for _ in range(width * height)]
    init_queue = deque(range(len(cells)))
    while init_queue:
        cur = init_queue.popleft()
        cx, cy = cur % width, cur // width
        allowed = set()
        for t in cells[cur]:
            allowed.update(adjacency.get(t, ()))
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = cx + dx, cy + dy
            if not (0 <= nx < width and 0 <= ny < height):
                continue
            nidx = ny * width + nx
            filtered = [opt for opt in cells[nidx] if opt in allowed]
            if not filtered:
                return {"ok": False, "grid": [], "contradiction": nidx}
            if len(filtered) < len(cells[nidx]):
                cells[nidx] = filtered
                init_queue.append(nidx)
    while True:
        if has_contradiction(cells):
            return {"ok": False, "grid": [], "contradiction": next(i for i, c in enumerate(cells) if not c)}
        idx = lowest_entropy_index(cells)
        if idx == -1:
            break
        cells[idx] = [rng.choice(cells[idx])]
        queue = deque([idx])
        while queue:
            cur = queue.popleft()
            cx, cy = cur % width, cur // width
            allowed = set()
            for t in cells[cur]:
                allowed.update(adjacency.get(t, ()))
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = cx + dx, cy + dy
                if not (0 <= nx < width and 0 <= ny < height):
                    continue
                nidx = ny * width + nx
                filtered = [opt for opt in cells[nidx] if opt in allowed]
                if not filtered:
                    return {"ok": False, "grid": [], "contradiction": nidx}
                if len(filtered) < len(cells[nidx]):
                    cells[nidx] = filtered
                    queue.append(nidx)
    return {"ok": True, "grid": [c[0] for c in cells]}


def _smoke_test():
    assert lowest_entropy_index([["a"], ["a", "b", "c"], ["a", "b"]]) == 2
    ok_res = solve_grid(3, 3, ["g", "s", "w"], {"g": ["g", "s"], "s": ["g", "s", "w"], "w": ["s", "w"]}, seed=3)
    assert ok_res["ok"] and len(ok_res["grid"]) == 9
    bad_res = solve_grid(2, 1, ["a"], {"a": []}, seed=1)
    assert not bad_res["ok"]
    print("OK: TileSolver smoke test passed")


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    _smoke_test()
