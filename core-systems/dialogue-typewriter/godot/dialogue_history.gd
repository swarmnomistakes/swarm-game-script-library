# Swarm Game Script Library | Dialogue Typewriter Reveal Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for typewriter_reveal.gd.

extends RefCounted
class_name DialogueHistory

var max_lines: int = 50
var entries: Array[Dictionary] = []

func record(speaker: String, line: String) -> void:
	entries.append({"speaker": speaker, "line": line})
	if entries.size() > max_lines:
		entries.pop_front()
