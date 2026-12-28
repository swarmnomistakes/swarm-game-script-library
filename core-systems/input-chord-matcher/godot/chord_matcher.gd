# Swarm Game Script Library | Chord Combo Matcher (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Register chords with register_chord(combo_id, tokens, window, cooldown) or sequences with register_sequence(combo_id, sequence, window, cooldown), then record button presses via press(token_name, timestamp) and read matched combo ids. Returns an array containing the longest matched combo id, or an empty array when nothing matches.
#   2. Zero external dependencies and zero network calls.

class_name ChordMatcher
extends RefCounted

var max_history: int = 16
var history: Array[ComboToken] = []
var combos: Array[Dictionary] = []
var _last_fired: Dictionary = {}

func register_sequence(combo_id: String, sequence: Array[String], window: float = 0.6, cooldown: float = 0.0) -> void:
	combos.append({"id": combo_id, "kind": "seq", "tokens": sequence.duplicate(), "window": window, "cooldown": maxf(0.0, cooldown)})

func register_chord(combo_id: String, tokens: Array[String], window: float = 0.12, cooldown: float = 0.0) -> void:
	var uniq: Array[String] = []
	for t in tokens:
		if not uniq.has(t):
			uniq.append(t)
	combos.append({"id": combo_id, "kind": "chord", "tokens": uniq, "window": window, "cooldown": maxf(0.0, cooldown)})

func _on_cooldown(combo: Dictionary, ts: float) -> bool:
	var cd: float = float(combo.get("cooldown", 0.0))
	if cd <= 0.0 or not _last_fired.has(combo["id"]):
		return false
	return (ts - float(_last_fired[combo["id"]])) < cd

func press(token_name: String, timestamp: float) -> Array[String]:
	var token: String = token_name
	history.append(ComboToken.new(token, timestamp))
	while history.size() > max_history:
		history.pop_front()
	var ordered: Array[Dictionary] = combos.duplicate()
	ordered.sort_custom(func(a, b): return (a["tokens"] as Array).size() > (b["tokens"] as Array).size())
	for combo in ordered:
		if _on_cooldown(combo, timestamp):
			continue
		var toks: Array = combo["tokens"]
		if combo["kind"] == "seq":
			if toks.size() > 0 and history.size() >= toks.size():
				var start: int = history.size() - toks.size()
				var ok: bool = true
				for j in range(toks.size()):
					if history[start + j].token_name != toks[j]:
						ok = false
						break
				if ok and (history[history.size() - 1].timestamp - history[start].timestamp) <= float(combo["window"]):
					for _k in range(toks.size()):
						history.remove_at(start)
					_last_fired[combo["id"]] = timestamp
					var result: Array[String] = [str(combo["id"])]
					return result
		else:
			if not toks.has(token):
				continue
			var matched: Dictionary = {}
			for idx in range(history.size() - 1, -1, -1):
				var item: ComboToken = history[idx]
				if timestamp - item.timestamp > float(combo["window"]):
					break
				if toks.has(item.token_name) and not matched.has(item.token_name):
					matched[item.token_name] = idx
					if matched.size() == toks.size():
						break
			if matched.size() == toks.size():
				for r in range(history.size() - 1, -1, -1):
					if toks.has(history[r].token_name) and timestamp - history[r].timestamp <= float(combo["window"]):
						history.remove_at(r)
				_last_fired[combo["id"]] = timestamp
				var result: Array[String] = [str(combo["id"])]
				return result
	var none: Array[String] = []
	return none
