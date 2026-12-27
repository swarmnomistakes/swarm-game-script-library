# Swarm Game Script Library | Localization String Table Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for localization_table.gd.

extends RefCounted
class_name LocaleFormatter

static func format_tokens(template: String, vars: Dictionary) -> String:
	var out: String = template
	for k in vars.keys():
		out = out.replace("{" + str(k) + "}", str(vars[k]))
	return out
