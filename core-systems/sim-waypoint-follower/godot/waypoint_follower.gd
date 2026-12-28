# Swarm Game Script Library | Kinematic Waypoint Follower (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Load 2D waypoints, optionally configure a lookahead distance, and call step(pos, heading, speed, dt) to obtain the updated pose and active target. The same method also accepts separate x and y coordinates followed by heading, speed, and time step.
#   2. Zero external dependencies and zero network calls.

class_name WaypointFollower
extends RefCounted

var waypoints: Array[Vector2] = []
var arrival_radius: float = 0.5
var max_turn_rate: float = 3.0
var mode: String = "loop"
var lookahead_distance: float = 0.0
var index: int = 0
var _direction: int = 1
var finished: bool = false

func _advance() -> void:
	var n: int = waypoints.size()
	if n <= 1:
		if mode == "once":
			finished = true
		return
	if mode == "loop":
		index = (index + 1) % n
	elif mode == "once":
		if index + 1 >= n:
			finished = true
		else:
			index += 1
	else:
		var nxt: int = index + _direction
		if nxt >= n or nxt < 0:
			_direction *= -1
			nxt = index + _direction
		index = nxt

func compute_lookahead_target(pos: Vector2) -> Vector2:
	var wp: Vector2 = waypoints[index]
	if lookahead_distance <= 0.0:
		return wp
	var dist: float = pos.distance_to(wp)
	if dist >= lookahead_distance:
		return wp
	var rem: float = lookahead_distance - dist
	var cur_idx: int = index
	var cur_dir: int = _direction
	var n: int = waypoints.size()
	var a: Vector2 = wp
	for _s in range(n):
		var nxt_idx: int = cur_idx
		if mode == "loop":
			nxt_idx = (cur_idx + 1) % n
		elif mode == "once":
			if cur_idx + 1 >= n:
				return a
			nxt_idx = cur_idx + 1
		else:
			nxt_idx = cur_idx + cur_dir
			if nxt_idx >= n or nxt_idx < 0:
				cur_dir *= -1
				nxt_idx = cur_idx + cur_dir
		var b: Vector2 = waypoints[nxt_idx]
		var seg: float = a.distance_to(b)
		if seg >= rem and seg > 1e-6:
			return a.lerp(b, rem / seg)
		rem -= seg
		a = b
		cur_idx = nxt_idx
	return a

# Accepts the original step(pos, heading, speed, dt), or separate x and y coordinates.
func step(pos: Variant, heading: float, speed: float, dt: float, scalar_dt: float = 0.0) -> Dictionary:
	var start: Vector2
	var h: float = heading
	var v: float = speed
	var d: float = dt
	if pos is Vector2 or pos is Vector2i:
		start = Vector2(pos)
	else:
		start = Vector2(float(pos), heading)
		h = speed
		v = dt
		d = scalar_dt
	if waypoints.is_empty() or finished:
		return _result(start, h, start)
	var wp: Vector2 = waypoints[index]
	if d <= 0.0:
		return _result(start, h, wp)
	if start.distance_to(wp) <= arrival_radius:
		_advance()
		if finished:
			return _result(start, h, wp)
	var target: Vector2 = compute_lookahead_target(start)
	var desired: float = (target - start).angle()
	var err: float = WaypointMath.signed_angle_error(h, desired)
	var max_delta: float = max_turn_rate * d
	var new_heading: float = WaypointMath.wrap_angle(h + clampf(err, -max_delta, max_delta))
	var next_pos: Vector2 = start + Vector2(cos(new_heading), sin(new_heading)) * v * d
	if mode == "once" and index == waypoints.size() - 1:
		var final_wp: Vector2 = waypoints[index]
		if next_pos.distance_to(final_wp) <= arrival_radius:
			finished = true
		else:
			var movement: Vector2 = next_pos - start
			var length2: float = movement.length_squared()
			if length2 > 0.0:
				var t: float = clampf((final_wp - start).dot(movement) / length2, 0.0, 1.0)
				var closest: Vector2 = start + movement * t
				if closest.distance_to(final_wp) <= arrival_radius:
					next_pos = closest
					finished = true
		if finished:
			target = final_wp
	return _result(next_pos, new_heading, target)

func _result(position: Vector2, heading: float, target: Vector2) -> Dictionary:
	return {"position": position, "x": position.x, "y": position.y, "heading": heading, "index": index, "target_index": index, "finished": finished or waypoints.is_empty(), "target": target}
