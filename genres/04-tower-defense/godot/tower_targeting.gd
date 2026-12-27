# Swarm Game Script Library | Tower Defense Targeting Controller (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach tower_targeting.gd to a tower Node2D and place enemies in the 'td_enemies' group.
#   2. Connect target_fired(target, damage) to spawn projectiles or apply instant hits.

class_name SwarmTdTowerTargeting
extends Node2D

signal target_fired(target: Node2D, damage: float)

enum TargetMode { CLOSEST, STRONGEST }

@export var attack_range: float = 220.0
@export var fire_interval: float = 0.75
@export var damage: float = 20.0
@export var enemy_group: StringName = &"td_enemies"
@export var mode: TargetMode = TargetMode.CLOSEST

var _cooldown: float = 0.0

func _process(delta: float) -> void:
	if _cooldown > 0.0:
		_cooldown -= delta
		return
	var target: Node2D = select_target()
	if target != null:
		_cooldown = fire_interval
		if target.has_method("apply_damage"):
			target.call("apply_damage", damage)
		target_fired.emit(target, damage)

func select_target() -> Node2D:
	var best: Node2D = null
	var best_score: float = INF if mode == TargetMode.CLOSEST else -INF
	for node in get_tree().get_nodes_in_group(enemy_group):
		var enemy := node as Node2D
		if enemy == null:
			continue
		var dist: float = global_position.distance_to(enemy.global_position)
		if dist > attack_range:
			continue
		if mode == TargetMode.CLOSEST and dist < best_score:
			best_score = dist
			best = enemy
		elif mode == TargetMode.STRONGEST:
			var hp: float = float(enemy.get("health")) if enemy.get("health") != null else 1.0
			if hp > best_score:
				best_score = hp
				best = enemy
	return best
