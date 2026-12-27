# Swarm Game Script Library | Kinematic Waypoint Follower (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Load 2D waypoints and call step(x, y, heading, speed, dt) to obtain updated pose and active target.
#   2. Zero external dependencies and zero network calls.

class_name WaypointFollower
extends RefCounted

var waypoints: Array[Vector2] = []
var arrival_radius: float = 0.5
var max_turn_rate: float = 3.0
var mode: String = "loop"
var index: int = 0
var _direction: int = 1
var finished: bool = false

func _advance() -> void:
	var n: int = waypoints.size()
	if n <= 1:
		finished = true
		return
	if mode == "loop":
		index = (index + 1) % n
	elif mode == "ping_pong":
		var nxt: int = index + _direction
		if nxt >= n or nxt < 0:
			_direction *= -1
			nxt = index + _direction
		index = nxt
	elif index + 1 < n:
		index += 1
	else:
		finished = true

func step(pos: Vector2, heading: float, speed: float, dt: float) -> Dictionary:
	if waypoints.is_empty() or finished or dt <= 0.0:
		return {"position": pos, "heading": heading, "target_index": index, "finished": finished}
	var target: Vector2 = waypoints[index]
	if pos.distance_to(target) <= arrival_radius:
		_advance()
		target = waypoints[index]
	var desired: float = (target - pos).angle()
	var err: float = WaypointMath.signed_angle_error(heading, desired)
	var max_step: float = max_turn_rate * dt
	var new_heading: float = WaypointMath.wrap_angle(heading + clampf(err, -max_step, max_step))
	var next_pos: Vector2 = pos + Vector2(cos(new_heading), sin(new_heading)) * speed * dt
	return {"position": next_pos, "heading": new_heading, "target_index": index, "finished": finished}
