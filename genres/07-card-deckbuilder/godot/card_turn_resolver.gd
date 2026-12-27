# Swarm Game Script Library | Card Turn and Effect Resolver (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach card_turn_resolver.gd to a combat Node.
#   2. Call start_turn(), resolve_card(card_dict), and apply_enemy_attack(amount).

class_name SwarmCardTurnResolver
extends Node

signal combat_state_changed(player_hp: int, enemy_hp: int, energy: int, block: int)

@export var max_energy: int = 3
@export var player_hp: int = 60
@export var enemy_hp: int = 50

var energy: int = 3
var player_block: int = 0
var turn_number: int = 0

func start_turn() -> void:
	turn_number += 1
	energy = max_energy
	player_block = 0
	combat_state_changed.emit(player_hp, enemy_hp, energy, player_block)

func resolve_card(card: Dictionary) -> bool:
	var cost: int = int(card.get("cost", 1))
	if cost > energy:
		return false
	energy -= cost
	enemy_hp = maxi(0, enemy_hp - maxi(0, int(card.get("damage", 0))))
	player_block += maxi(0, int(card.get("block", 0)))
	combat_state_changed.emit(player_hp, enemy_hp, energy, player_block)
	return true

func apply_enemy_attack(raw_damage: int) -> int:
	var absorbed: int = mini(player_block, maxi(0, raw_damage))
	player_block -= absorbed
	var remaining: int = maxi(0, raw_damage - absorbed)
	player_hp = maxi(0, player_hp - remaining)
	combat_state_changed.emit(player_hp, enemy_hp, energy, player_block)
	return remaining
