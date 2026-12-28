# Swarm Game Script Library | Audio Mixer Bus and Ducking (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use mixer_ducking.gd alongside db_converter.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name MixerDucking

var current_gain: float = 1.0
var target_gain: float = 1.0
var speed: float = 6.0

func set_ducked(ducked: bool, duck_level: float = 0.35) -> void:
	target_gain = duck_level if ducked else 1.0

func process_sidechain(input_level: float, threshold: float = 0.25, duck_level: float = 0.35) -> void:
	set_ducked(input_level >= threshold, duck_level)

func tick(delta: float) -> float:
	current_gain = move_toward(current_gain, target_gain, speed * delta)
	return current_gain
