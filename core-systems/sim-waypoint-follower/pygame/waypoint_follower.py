# Swarm Game Script Library | Kinematic Waypoint Follower (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Load 2D waypoints, optionally configure a lookahead distance, and call step(x, y, heading, speed, dt) to obtain the updated pose and active target.
#   2. Zero external dependencies and zero network calls.

import math
import sys
from waypoint_math import WaypointMath


class WaypointFollower:
    """Kinematic 2D waypoint follower with pure-pursuit lookahead, loop/ping-pong/once modes, and turn-rate clamping."""

    def __init__(self, waypoints=None, arrival_radius=0.5, max_turn_rate=3.0, mode="loop", lookahead_distance=0.0):
        self.waypoints = [(float(p[0]), float(p[1])) for p in (waypoints or [])]
        self.arrival_radius = max(0.01, float(arrival_radius))
        self.max_turn_rate = max(0.01, float(max_turn_rate))
        self.mode = mode if mode in ("loop", "ping_pong", "once") else "loop"
        self.lookahead_distance = max(0.0, float(lookahead_distance))
        self.index = 0
        self._direction = 1
        self.finished = False

    def _advance(self):
        n = len(self.waypoints)
        if n <= 1:
            if self.mode == "once":
                self.finished = True
            return
        if self.mode == "loop":
            self.index = (self.index + 1) % n
        elif self.mode == "once":
            if self.index + 1 >= n:
                self.finished = True
            else:
                self.index += 1
        else:
            nxt = self.index + self._direction
            if nxt >= n or nxt < 0:
                self._direction *= -1
                nxt = self.index + self._direction
            self.index = nxt

    def compute_lookahead_target(self, x, y):
        tx, ty = self.waypoints[self.index]
        if self.lookahead_distance <= 0.0:
            return (tx, ty)
        dist = WaypointMath.distance(x, y, tx, ty)
        if dist >= self.lookahead_distance:
            return (tx, ty)
        rem = self.lookahead_distance - dist
        cur_idx = self.index
        cur_dir = self._direction
        n = len(self.waypoints)
        ax, ay = tx, ty
        for _ in range(n):
            if self.mode == "loop":
                nxt_idx = (cur_idx + 1) % n
            elif self.mode == "once":
                if cur_idx + 1 >= n:
                    return (ax, ay)
                nxt_idx = cur_idx + 1
            else:
                nxt_idx = cur_idx + cur_dir
                if nxt_idx >= n or nxt_idx < 0:
                    cur_dir *= -1
                    nxt_idx = cur_idx + cur_dir
            bx, by = self.waypoints[nxt_idx]
            seg = WaypointMath.distance(ax, ay, bx, by)
            if seg >= rem and seg > 1e-9:
                t = rem / seg
                return (ax + (bx - ax) * t, ay + (by - ay) * t)
            rem -= seg
            ax, ay = bx, by
            cur_idx = nxt_idx
        return (ax, ay)

    def step(self, x, y, heading, speed, dt):
        x, y, heading, speed, dt = float(x), float(y), float(heading), float(speed), max(0.0, float(dt))
        if not self.waypoints or self.finished:
            return {"x": x, "y": y, "heading": heading, "index": self.index, "finished": True, "target": (x, y)}
        tx, ty = self.waypoints[self.index]
        if WaypointMath.distance(x, y, tx, ty) <= self.arrival_radius:
            self._advance()
            if self.finished:
                return {"x": x, "y": y, "heading": heading, "index": self.index, "finished": True, "target": (tx, ty)}
        target = self.compute_lookahead_target(x, y)
        desired = math.atan2(target[1] - y, target[0] - x)
        err = WaypointMath.signed_angle_error(heading, desired)
        max_delta = self.max_turn_rate * dt
        delta = max(-max_delta, min(max_delta, err))
        new_heading = WaypointMath.wrap_angle(heading + delta)
        nx = x + math.cos(new_heading) * speed * dt
        ny = y + math.sin(new_heading) * speed * dt
        if self.mode == "once" and self.index == len(self.waypoints) - 1:
            fx, fy = self.waypoints[-1]
            if WaypointMath.distance(nx, ny, fx, fy) <= self.arrival_radius:
                self.finished = True
            else:
                mx, my = nx - x, ny - y
                length2 = mx * mx + my * my
                if length2 > 0.0:
                    t = max(0.0, min(1.0, ((fx - x) * mx + (fy - y) * my) / length2))
                    cx, cy = x + mx * t, y + my * t
                    if WaypointMath.distance(cx, cy, fx, fy) <= self.arrival_radius:
                        nx, ny = cx, cy
                        self.finished = True
            if self.finished:
                target = (fx, fy)
        return {"x": nx, "y": ny, "heading": new_heading, "index": self.index, "finished": self.finished, "target": target}


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    wf = WaypointFollower([(1, 0)], mode="once")
    r = wf.step(1, 0, 0, 10, 0.1)
    assert r["finished"] is True and r["x"] == 1.0 and r["y"] == 0.0
    print("OK: WaypointFollower smoke test passed")
