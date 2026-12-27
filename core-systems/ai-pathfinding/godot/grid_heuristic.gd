# Swarm Game Script Library | Grid A* Pathfinding Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for grid_astar.gd.

extends RefCounted
class_name GridHeuristic

static func manhattan(a: Vector2i, b: Vector2i) -> int:
	return absi(a.x - b.x) + absi(a.y - b.y)

static func neighbors4(p: Vector2i, width: int, height: int) -> Array[Vector2i]:
	var out: Array[Vector2i] = []
	for d in [Vector2i.RIGHT, Vector2i.LEFT, Vector2i.DOWN, Vector2i.UP]:
		var n: Vector2i = p + d
		if n.x >= 0 and n.y >= 0 and n.x < width and n.y < height:
			out.append(n)
	return out
