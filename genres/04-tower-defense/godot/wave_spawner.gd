# Swarm Game Script Library | Tower Defense Wave Spawner (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach wave_spawner.gd to a Node2D and assign enemy_scene in the Inspector.
#   2. Call start_next_wave() and connect wave_started and wave_cleared signals.

class_name SwarmTdWaveSpawner
extends Node2D

signal wave_started(wave_number: int, enemy_count: int)
signal enemy_spawned(enemy_node: Node)
signal wave_cleared(wave_number: int)

@export var enemy_scene: PackedScene
@export var base_enemy_count: int = 5
@export var enemies_per_wave_growth: int = 3
@export var spawn_interval: float = 0.8

var current_wave: int = 0
var remaining_to_spawn: int = 0
var alive_enemies: int = 0
var _spawn_timer: float = 0.0

func start_next_wave() -> void:
	current_wave += 1
	remaining_to_spawn = base_enemy_count + (current_wave - 1) * enemies_per_wave_growth
	_spawn_timer = 0.0
	wave_started.emit(current_wave, remaining_to_spawn)

func _process(delta: float) -> void:
	if remaining_to_spawn <= 0:
		return
	_spawn_timer -= delta
	if _spawn_timer <= 0.0:
		_spawn_timer = spawn_interval
		remaining_to_spawn -= 1
		alive_enemies += 1
		if enemy_scene != null:
			var inst: Node = enemy_scene.instantiate()
			add_child(inst)
			enemy_spawned.emit(inst)

func notify_enemy_defeated() -> void:
	alive_enemies = maxi(0, alive_enemies - 1)
	if alive_enemies == 0 and remaining_to_spawn == 0:
		wave_cleared.emit(current_wave)
