# Swarm Game Script Library | AI Vision Cone and Threat Memory Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for vision_cone.gd.

extends RefCounted
class_name ThreatMemory

var _scores: Dictionary = {}

func add_threat(actor_id: String, amount: float) -> void:
	_scores[actor_id] = float(_scores.get(actor_id, 0.0)) + maxf(0.0, amount)

func decay(delta: float, rate: float = 5.0) -> void:
	for k in _scores.keys().duplicate():
		var v: float = float(_scores[k]) - rate * delta
		if v <= 0.0:
			_scores.erase(k)
		else:
			_scores[k] = v

func top_threat() -> String:
	var best_id: String = ""
	var best_val: float = 0.0
	for k in _scores.keys():
		if float(_scores[k]) > best_val:
			best_val = float(_scores[k])
			best_id = str(k)
	return best_id
