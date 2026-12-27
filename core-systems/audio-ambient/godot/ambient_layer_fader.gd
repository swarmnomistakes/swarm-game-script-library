# Swarm Game Script Library | Ambient Audio Crossfade Params (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use ambient_layer_fader.gd alongside lfo_modulator.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name AmbientLayerFader

var weights: Dictionary = {}

func set_weight(layer_id: String, value: float) -> void:
	weights[layer_id] = clampf(value, 0.0, 1.0)

func fade_toward(layer_id: String, target: float, delta: float, rate: float = 0.5) -> float:
	var cur: float = float(weights.get(layer_id, 0.0))
	cur = move_toward(cur, clampf(target, 0.0, 1.0), rate * delta)
	weights[layer_id] = cur
	return cur
