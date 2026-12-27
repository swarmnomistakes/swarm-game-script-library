# Swarm Game Script Library | Turn Based Grid Roguelike Baseline (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach grid_roguelike.gd to a Node and call generate_floor(seed_val).
#   2. Call step_player(Vector2i(1, 0)) to advance player and enemy turns.

class_name SwarmGridRoguelike
extends Node

signal turn_resolved(turn_count: int, player_pos: Vector2i, player_hp: int)

@export var width: int = 24
@export var height: int = 16

var tiles: Array = []
var player_pos: Vector2i = Vector2i(2, 2)
var player_hp: int = 20
var enemies: Array[Dictionary] = []
var turn_count: int = 0

func generate_floor(seed_value: int = 1337) -> void:
	var rng := RandomNumberGenerator.new()
	rng.seed = seed_value
	tiles.clear()
	for y in range(height):
		var row: Array[int] = []
		for x in range(width):
			row.append(1 if (x == 0 or y == 0 or x == width - 1 or y == height - 1) else 0)
		tiles.append(row)
	for i in range(int(width * height * 0.14)):
		tiles[rng.randi_range(2, height - 3)][rng.randi_range(2, width - 3)] = 1
	player_pos = Vector2i(2, 2)
	tiles[2][2] = 0
	player_hp = 20
	turn_count = 0
	enemies = [{"pos": Vector2i(width - 3, height - 3), "hp": 10}]
	tiles[height - 3][width - 3] = 0

func is_walkable(cell: Vector2i) -> bool:
	return cell.x >= 0 and cell.y >= 0 and cell.x < width and cell.y < height and int(tiles[cell.y][cell.x]) == 0

func step_player(delta_cell: Vector2i) -> void:
	if player_hp <= 0:
		return
	var target: Vector2i = player_pos + delta_cell
	for e in enemies:
		if int(e["hp"]) > 0 and e["pos"] == target:
			e["hp"] = int(e["hp"]) - 5
			_step_enemies()
			turn_count += 1
			turn_resolved.emit(turn_count, player_pos, player_hp)
			return
	if is_walkable(target):
		player_pos = target
	_step_enemies()
	turn_count += 1
	turn_resolved.emit(turn_count, player_pos, player_hp)

func _step_enemies() -> void:
	for e in enemies:
		if int(e["hp"]) <= 0:
			continue
		var ep: Vector2i = e["pos"]
		var candidate: Vector2i = ep + (Vector2i(signi(player_pos.x - ep.x), 0) if absi(player_pos.x - ep.x) >= absi(player_pos.y - ep.y) else Vector2i(0, signi(player_pos.y - ep.y)))
		if candidate == player_pos:
			player_hp = maxi(0, player_hp - 3)
		elif is_walkable(candidate):
			e["pos"] = candidate
