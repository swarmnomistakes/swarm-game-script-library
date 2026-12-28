# Swarm Game Script Library | Localization String Table Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for localization_table.gd.

extends RefCounted
class_name LocaleFormatter

static func format_tokens(template: String, vars: Dictionary) -> String:
	if vars.is_empty():
		return template
	var out: String = ""
	var i: int = 0
	var n: int = template.length()
	var open_brace: String = "{"
	var close_brace: String = "}"
	while i < n:
		if template[i] == open_brace:
			var close: int = template.find(close_brace, i + 1)
			if close != -1:
				var key: String = template.substr(i + 1, close - i - 1)
				if vars.has(key):
					out += str(vars[key])
					i = close + 1
					continue
		out += template[i]
		i += 1
	return out
