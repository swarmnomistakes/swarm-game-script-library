# Swarm Game Script Library | Dialogue Typewriter Reveal (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use typewriter_reveal.gd alongside dialogue_history.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name TypewriterReveal

var full_text: String = ""
var chars_per_sec: float = 40.0
var _progress: float = 0.0

func start(text: String, speed: float = 40.0) -> void:
	full_text = text
	chars_per_sec = maxf(1.0, speed)
	_progress = 0.0

func tick(delta: float) -> String:
	_progress = minf(float(full_text.length()), _progress + chars_per_sec * delta)
	return full_text.substr(0, int(_progress))

func skip() -> String:
	_progress = float(full_text.length())
	return full_text

func is_done() -> bool:
	return int(_progress) >= full_text.length()
