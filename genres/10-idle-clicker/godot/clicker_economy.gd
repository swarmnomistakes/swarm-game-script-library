# Swarm Game Script Library | Idle Clicker Economy (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach clicker_economy.gd to a Node and register generators via add_generator().
#   2. Connect currency_changed signal to your HUD.

class_name SwarmClickerEconomy
extends Node

signal currency_changed(currency: float, per_second: float)

@export var click_power: float = 1.0
@export var prestige_multiplier: float = 1.0

var currency: float = 0.0
var lifetime_earned: float = 0.0
var generators: Dictionary = {}

func add_generator(gen_id: String, base_cost: float, rate: float, growth: float = 1.15) -> void:
	generators[gen_id] = {"base_cost": maxf(1.0, base_cost), "rate": maxf(0.0, rate), "growth": maxf(1.01, growth), "count": 0}

func get_generator_cost(gen_id: String) -> float:
	if not generators.has(gen_id):
		return INF
	var g: Dictionary = generators[gen_id]
	return float(g["base_cost"]) * pow(float(g["growth"]), float(g["count"]))

func get_income_per_second() -> float:
	var total: float = 0.0
	for g in generators.values():
		total += float(g["rate"]) * float(g["count"])
	return total * prestige_multiplier

func click() -> float:
	var gain: float = click_power * prestige_multiplier
	currency += gain
	lifetime_earned += gain
	currency_changed.emit(currency, get_income_per_second())
	return gain

func buy_generator(gen_id: String) -> bool:
	var cost: float = get_generator_cost(gen_id)
	if currency < cost or cost == INF:
		return false
	currency -= cost
	generators[gen_id]["count"] = int(generators[gen_id]["count"]) + 1
	currency_changed.emit(currency, get_income_per_second())
	return true

func _process(delta: float) -> void:
	var cps: float = get_income_per_second()
	if cps > 0.0:
		var gain: float = cps * delta
		currency += gain
		lifetime_earned += gain
		currency_changed.emit(currency, cps)
