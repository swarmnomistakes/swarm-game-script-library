# Swarm Game Script Library | Kinematic Waypoint Follower Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Load 2D waypoints, optionally configure a lookahead distance, and call step(x, y, heading, speed, dt) to obtain the updated pose and active target.
#   2. Zero external dependencies and zero network calls.

import math


class WaypointMath:
    """Geometry helpers for 2D waypoint steering and heading wrapping."""

    @staticmethod
    def distance(ax, ay, bx, by):
        return math.hypot(bx - ax, by - ay)

    @staticmethod
    def wrap_angle(rad):
        while rad > math.pi:
            rad -= 2.0 * math.pi
        while rad < -math.pi:
            rad += 2.0 * math.pi
        return rad

    @staticmethod
    def signed_angle_error(current_heading, target_heading):
        return WaypointMath.wrap_angle(target_heading - current_heading)

    @staticmethod
    def path_length(points):
        total = 0.0
        for i in range(1, len(points)):
            total += WaypointMath.distance(points[i - 1][0], points[i - 1][1], points[i][0], points[i][1])
        return total
