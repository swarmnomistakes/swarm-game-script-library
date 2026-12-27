# Swarm Game Script Library | RTS Grid AStar Pathfinder (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach grid_astar_pathfinder.gd to a map manager Node.
#   2. Call configure_grid(width, height), set_blocked(cell, true), and find_path(start, goal).

class_name SwarmGridAStar
extends Node

@export var grid_width: int = 32
@export var grid_height: int = 32

var _astar: AStarGrid2D = AStarGrid2D.new()

func _ready() -> void:
	configure_grid(grid_width, grid_height)

func configure_grid(width: int, height: int) -> void:
	grid_width = maxi(1, width)
	grid_height = maxi(1, height)
	_astar.region = Rect2i(0, 0, grid_width, grid_height)
	_astar.cell_size = Vector2(1, 1)
	_astar.diagonal_mode = AStarGrid2D.DIAGONAL_MODE_ONLY_IF_NO_OBSTACLES
	_astar.update()

func set_blocked(cell: Vector2i, blocked: bool) -> void:
	if cell.x >= 0 and cell.y >= 0 and cell.x < grid_width and cell.y < grid_height:
		_astar.set_point_solid(cell, blocked)

func find_path(start: Vector2i, goal: Vector2i) -> Array[Vector2i]:
	return _astar.get_id_path(start, goal)
