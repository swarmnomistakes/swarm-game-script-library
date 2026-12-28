# Swarm Game Script Library | Kinematic Waypoint Follower Helper (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Load 2D waypoints, optionally configure a lookahead distance, and call step(pos, heading, speed, dt) to obtain the updated pose and active target. The same method also accepts separate x and y coordinates followed by heading, speed, and time step.
#   2. Zero external dependencies and zero network calls.

class_name WaypointMath
extends RefCounted

static func wrap_angle(rad: float) -> float:
	var a: float = rad
	while a > PI:
		a -= TAU
	while a < -PI:
		a += TAU
	return a

static func signed_angle_error(current_heading: float, target_heading: float) -> float:
	return wrap_angle(target_heading - current_heading)

static func path_length(points: Array[Vector2]) -> float:
	var total: float = 0.0
	for i in range(1, points.size()):
		total += points[i - 1].distance_to(points[i])
	return total
