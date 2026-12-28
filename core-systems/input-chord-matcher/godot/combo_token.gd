# Swarm Game Script Library | Chord Combo Matcher Helper (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Register chords with register_chord(combo_id, tokens, window, cooldown) or sequences with register_sequence(combo_id, sequence, window, cooldown), then record button presses via press(token_name, timestamp) and read matched combo ids. Returns an array containing the longest matched combo id, or an empty array when nothing matches.
#   2. Zero external dependencies and zero network calls.

class_name ComboToken
extends RefCounted

var token_name: String = ""
var timestamp: float = 0.0

func _init(p_name: String, p_timestamp: float) -> void:
	token_name = p_name
	timestamp = p_timestamp
