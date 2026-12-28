# Swarm Game Script Library | Grid A* Pathfinding Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for grid_astar.gd.

extends RefCounted
class_name GridHeuristic

static func manhattan(a: Vector2i, b: Vector2i) -> int:
	return absi(a.x - b.x) + absi(a.y - b.y)

static func in_bounds(p: Vector2i, width: int, height: int) -> bool:
	return p.x >= 0 and p.y >= 0 and p.x < width and p.y < height

static func is_blocked(p: Vector2i, width: int, height: int, blocked: Dictionary) -> bool:
	return (not in_bounds(p, width, height)) or blocked.has(p)

static func is_walkable(p: Vector2i, width: int, height: int, blocked: Dictionary) -> bool:
	return not is_blocked(p, width, height, blocked)

static func neighbors4(p: Vector2i, width: int, height: int) -> Array[Vector2i]:
	var out: Array[Vector2i] = []
	for d in [Vector2i.RIGHT, Vector2i.LEFT, Vector2i.DOWN, Vector2i.UP]:
		var n: Vector2i = p + d
		if in_bounds(n, width, height):
			out.append(n)
	return out
