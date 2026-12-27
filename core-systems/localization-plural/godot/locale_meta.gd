# Swarm Game Script Library | Localization Plural Rules Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for plural_selector.gd.

extends RefCounted
class_name LocaleMeta

static func is_rtl(locale_code: String) -> bool:
	var norm: String = locale_code.to_lower().replace("_", "-")
	return norm.begins_with("ar") or norm.begins_with("he") or norm.begins_with("fa") or norm.begins_with("ur")
