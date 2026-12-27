# Swarm Game Script Library | Kinematic Waypoint Follower (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Load 2D waypoints and call step(x, y, heading, speed, dt) to obtain updated pose and active target.
#   2. Zero external dependencies and zero network calls.

import math
import sys
from waypoint_math import WaypointMath


class WaypointFollower:
    """Kinematic 2D waypoint follower with loop/ping-pong modes and turn-rate clamping."""

    def __init__(self, waypoints=None, arrival_radius=0.5, max_turn_rate=3.0, mode="loop"):
        self.waypoints = [(float(p[0]), float(p[1])) for p in (waypoints or [])]
        self.arrival_radius = max(0.01, float(arrival_radius))
        self.max_turn_rate = max(0.01, float(max_turn_rate))
        self.mode = mode if mode in ("loop", "ping_pong", "once") else "loop"
        self.index = 0
        self._direction = 1
        self.finished = False

    def _advance(self):
        n = len(self.waypoints)
        if n <= 1:
            self.finished = True
            return
        if self.mode == "loop":
            self.index = (self.index + 1) % n
        elif self.mode == "ping_pong":
            nxt = self.index + self._direction
            if nxt >= n or nxt < 0:
                self._direction *= -1
                nxt = self.index + self._direction
            self.index = nxt
        else:
            if self.index + 1 < n:
                self.index += 1
            else:
                self.finished = True

    def step(self, x, y, heading, speed, dt):
        if not self.waypoints or self.finished or dt <= 0.0:
            return {"x": x, "y": y, "heading": heading, "target_index": self.index, "finished": self.finished}
        tx, ty = self.waypoints[self.index]
        if WaypointMath.distance(x, y, tx, ty) <= self.arrival_radius:
            self._advance()
            tx, ty = self.waypoints[self.index]
        desired = math.atan2(ty - y, tx - x)
        err = WaypointMath.signed_angle_error(heading, desired)
        max_step = self.max_turn_rate * dt
        delta = max(-max_step, min(max_step, err))
        new_heading = WaypointMath.wrap_angle(heading + delta)
        nx = x + math.cos(new_heading) * speed * dt
        ny = y + math.sin(new_heading) * speed * dt
        return {"x": nx, "y": ny, "heading": new_heading, "target_index": self.index, "finished": self.finished}


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    wf = WaypointFollower([(5.0, 0.0), (5.0, 5.0)], arrival_radius=0.5, mode="once")
    pose = {"x": 0.0, "y": 0.0, "heading": 0.0}
    for _ in range(100):
        pose = wf.step(pose["x"], pose["y"], pose["heading"], 2.0, 0.1)
    assert wf.finished, "Expected waypoint follower to finish"
    print("OK sim-waypoint-follower", round(pose["x"], 2), round(pose["y"], 2))
