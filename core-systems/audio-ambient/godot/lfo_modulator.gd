# Swarm Game Script Library | Ambient Audio Crossfade Params Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for ambient_layer_fader.gd.

extends RefCounted
class_name LfoModulator

var freq_hz: float = 0.25
var _phase: float = 0.0

func tick(delta: float, depth: float = 1.0) -> float:
	_phase = fposmod(_phase + freq_hz * delta, 1.0)
	return sin(_phase * TAU) * depth
