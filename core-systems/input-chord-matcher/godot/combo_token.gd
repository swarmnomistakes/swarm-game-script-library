# Swarm Game Script Library | Chord Combo Matcher Helper (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Register chord or sequence definitions, record button presses via press(token, time), and read matched combo ids.
#   2. Zero external dependencies and zero network calls.

class_name ComboToken
extends RefCounted

var token_name: String = ""
var timestamp: float = 0.0

func _init(p_name: String, p_timestamp: float) -> void:
	token_name = p_name
	timestamp = p_timestamp
