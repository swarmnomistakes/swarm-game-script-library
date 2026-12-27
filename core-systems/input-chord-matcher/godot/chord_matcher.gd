# Swarm Game Script Library | Chord Combo Matcher (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Register chord or sequence definitions, record button presses via press(token, time), and read matched combo ids.
#   2. Zero external dependencies and zero network calls.

class_name ChordMatcher
extends RefCounted

var max_history: int = 16
var history: Array[ComboToken] = []
var combos: Array[Dictionary] = []

func register_sequence(combo_id: String, sequence: Array[String], window: float = 0.6) -> void:
	combos.append({"id": combo_id, "kind": "seq", "tokens": sequence, "window": window})

func register_chord(combo_id: String, tokens: Array[String], window: float = 0.12) -> void:
	combos.append({"id": combo_id, "kind": "chord", "tokens": tokens, "window": window})

func press(token_name: String, timestamp: float) -> Array[String]:
	history.append(ComboToken.new(token_name, timestamp))
	if history.size() > max_history:
		history.pop_front()
	var matched: Array[String] = []
	for c in combos:
		var toks: Array = c["tokens"]
		if c["kind"] == "seq":
			if history.size() >= toks.size():
				var start: int = history.size() - toks.size()
				var ok: bool = true
				for i in range(toks.size()):
					if history[start + i].token_name != toks[i]:
						ok = false
						break
				if ok and (timestamp - history[start].timestamp) <= float(c["window"]):
					matched.append(str(c["id"]))
		else:
			var recent: Dictionary = {}
			for h in history:
				if (timestamp - h.timestamp) <= float(c["window"]):
					recent[h.token_name] = true
			var all_found: bool = true
			for t in toks:
				if not recent.has(t):
					all_found = false
					break
			if all_found:
				matched.append(str(c["id"]))
	return matched
