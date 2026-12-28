# Swarm Game Script Library | Grid A* Pathfinding (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use grid_astar.py alongside grid_heuristic.py in your pygame project.
# 2. Run headless check: python3 grid_astar.py --smoke-test

import heapq
import sys


def find_path(start, goal, width, height, blocked=None):
    blocked = set(blocked or ())
    if width <= 0 or height <= 0:
        return []
    if not (0 <= start[0] < width and 0 <= start[1] < height):
        return []
    if not (0 <= goal[0] < width and 0 <= goal[1] < height):
        return []
    if start in blocked or goal in blocked:
        return []
    open_heap = [(0, start)]
    came = {}
    g = {start: 0}
    while open_heap:
        _, cur = heapq.heappop(open_heap)
        if cur == goal:
            path = [cur]
            while cur in came:
                cur = came[cur]
                path.append(cur)
            path.reverse()
            return path
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = cur[0] + dx, cur[1] + dy
            if not (0 <= nx < width and 0 <= ny < height) or (nx, ny) in blocked:
                continue
            ng = g[cur] + 1
            if ng < g.get((nx, ny), 10**9):
                came[(nx, ny)] = cur
                g[(nx, ny)] = ng
                f = ng + abs(nx - goal[0]) + abs(ny - goal[1])
                heapq.heappush(open_heap, (f, (nx, ny)))
    return []


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    p = find_path((0, 0), (2, 2), 4, 4, {(1, 0), (1, 1)})
    assert p and p[0] == (0, 0) and p[-1] == (2, 2)
    assert find_path((-1, 0), (2, 2), 4, 4) == []
    assert find_path((0, 0), (2, 2), 4, 4, {(2, 2)}) == []
    print("grid_astar smoke test ok")
