# Swarm Game Script Library | BSP Dungeon Splitter Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for bsp_dungeon.gd.

extends RefCounted
class_name CorridorCarver

static func l_path(a: Vector2i, b: Vector2i) -> Array[Vector2i]:
	var pts: Array[Vector2i] = []
	var cx: int = a.x
	var step_x: int = 1 if b.x >= a.x else -1
	while cx != b.x:
		pts.append(Vector2i(cx, a.y))
		cx += step_x
	var cy: int = a.y
	var step_y: int = 1 if b.y >= a.y else -1
	while cy != b.y:
		pts.append(Vector2i(b.x, cy))
		cy += step_y
	pts.append(b)
	return pts
