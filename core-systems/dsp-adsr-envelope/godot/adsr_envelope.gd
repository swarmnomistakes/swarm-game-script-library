# Swarm Game Script Library | ADSR Envelope Generator (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Call trigger() on note-on, gate_off() on note-off, and step() once per audio sample to obtain gain in [0, 1].
#   2. Zero external dependencies and zero network calls.

class_name DspAdsrEnvelope
extends RefCounted

var sample_rate: float = 44100.0
var attack: float = 0.01
var decay: float = 0.1
var sustain: float = 0.7
var release: float = 0.2
var stage: String = "idle"
var value: float = 0.0

func trigger() -> void:
	stage = "attack"

func gate_off() -> void:
	if stage != "idle":
		stage = "release"

func step() -> float:
	match stage:
		"idle":
			value = 0.0
		"attack":
			value += 1.0 / maxf(1.0, attack * sample_rate)
			if value >= 1.0:
				value = 1.0
				stage = "decay"
		"decay":
			value -= (1.0 - sustain) / maxf(1.0, decay * sample_rate)
			if value <= sustain:
				value = sustain
				stage = "sustain"
		"sustain":
			value = sustain
		"release":
			value -= 1.0 / maxf(1.0, release * sample_rate)
			if value <= 0.0:
				value = 0.0
				stage = "idle"
	return value
