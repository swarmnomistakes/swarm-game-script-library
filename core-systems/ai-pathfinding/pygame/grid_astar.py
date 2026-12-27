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
            nxt = (nx, ny)
            tent = g[cur] + 1
            if tent < g.get(nxt, 10**9):
                came[nxt] = cur
                g[nxt] = tent
                h = abs(nx - goal[0]) + abs(ny - goal[1])
                heapq.heappush(open_heap, (tent + h, nxt))
    return []


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    p = find_path((0, 0), (2, 2), 5, 5, {(1, 0), (1, 1)})
    assert p[0] == (0, 0) and p[-1] == (2, 2)
    print("grid_astar smoke test ok")
