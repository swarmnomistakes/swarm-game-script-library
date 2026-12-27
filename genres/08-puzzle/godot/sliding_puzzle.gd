# Swarm Game Script Library | Sliding Tile Puzzle Baseline (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach sliding_puzzle.gd to a Node and call reset_board(4) or shuffle_board(80).
#   2. Call try_move_tile(index) from button or click handlers.

class_name SwarmSlidingPuzzle
extends Node

signal board_changed(tiles: Array, moves: int)
signal puzzle_solved(moves: int)

@export var grid_size: int = 4

var tiles: Array[int] = []
var moves: int = 0

func _ready() -> void:
	reset_board(grid_size)

func reset_board(size_val: int = 4) -> void:
	grid_size = clampi(size_val, 2, 8)
	tiles.clear()
	for i in range(1, grid_size * grid_size):
		tiles.append(i)
	tiles.append(0)
	moves = 0
	board_changed.emit(tiles, moves)

func shuffle_board(steps: int = 80) -> void:
	reset_board(grid_size)
	for i in range(maxi(10, steps)):
		var blank: int = tiles.find(0)
		var neighbors: Array[int] = _adjacent_indices(blank)
		var pick: int = neighbors[randi() % neighbors.size()]
		var tmp: int = tiles[blank]
		tiles[blank] = tiles[pick]
		tiles[pick] = tmp
	moves = 0
	board_changed.emit(tiles, moves)

func try_move_tile(index: int) -> bool:
	var blank: int = tiles.find(0)
	if index < 0 or index >= tiles.size() or not _adjacent_indices(blank).has(index):
		return false
	tiles[blank] = tiles[index]
	tiles[index] = 0
	moves += 1
	board_changed.emit(tiles, moves)
	if is_solved():
		puzzle_solved.emit(moves)
	return true

func is_solved() -> bool:
	for i in range(tiles.size() - 1):
		if tiles[i] != i + 1:
			return false
	return tiles[tiles.size() - 1] == 0

func _adjacent_indices(idx: int) -> Array[int]:
	var row: int = idx / grid_size
	var col: int = idx % grid_size
	var out: Array[int] = []
	if row > 0: out.append((row - 1) * grid_size + col)
	if row < grid_size - 1: out.append((row + 1) * grid_size + col)
	if col > 0: out.append(row * grid_size + (col - 1))
	if col < grid_size - 1: out.append(row * grid_size + (col + 1))
	return out
