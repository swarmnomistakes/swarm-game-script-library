# Swarm Game Script Library | Survival Vitals and Day Cycle (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach survival_vitals.gd to a player or world Node.
#   2. Connect vitals_changed and day_changed signals to your HUD.

class_name SwarmSurvivalVitals
extends Node

signal vitals_changed(health: float, hunger: float, thirst: float)
signal day_changed(day_number: int, is_night: bool)
signal player_died()

@export var max_health: float = 100.0
@export var hunger_drain_per_sec: float = 0.8
@export var thirst_drain_per_sec: float = 1.2
@export var starvation_damage_per_sec: float = 2.5
@export var day_length_sec: float = 120.0

var health: float = 100.0
var hunger: float = 100.0
var thirst: float = 100.0
var day_number: int = 1
var time_of_day: float = 0.25
var _was_night: bool = false

func _process(delta: float) -> void:
	if health <= 0.0:
		return
	hunger = maxf(0.0, hunger - hunger_drain_per_sec * delta)
	thirst = maxf(0.0, thirst - thirst_drain_per_sec * delta)
	if hunger <= 0.0 or thirst <= 0.0:
		health = maxf(0.0, health - starvation_damage_per_sec * delta)
	time_of_day += delta / maxf(1.0, day_length_sec)
	if time_of_day >= 1.0:
		time_of_day -= 1.0
		day_number += 1
	var is_night: bool = time_of_day < 0.2 or time_of_day >= 0.75
	if is_night != _was_night:
		_was_night = is_night
		day_changed.emit(day_number, is_night)
	vitals_changed.emit(health, hunger, thirst)
	if health <= 0.0:
		player_died.emit()

func consume_supplies(food_val: float, water_val: float, heal_val: float = 0.0) -> void:
	hunger = clampf(hunger + food_val, 0.0, 100.0)
	thirst = clampf(thirst + water_val, 0.0, 100.0)
	health = clampf(health + heal_val, 0.0, max_health)
	vitals_changed.emit(health, hunger, thirst)
