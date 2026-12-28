# Swarm Game Script Library | Localization Plural Rules Helper (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for plural_selector.gd.

extends RefCounted
class_name LocaleMeta

const RTL_LANGS: PackedStringArray = ["ar", "he", "fa", "ur", "iw", "ps", "sd", "ug", "yi"]

static func normalize_locale(locale_code: String) -> String:
	return locale_code.strip_edges().to_lower().replace("_", "-")

static func is_rtl(locale_code: String) -> bool:
	var norm: String = normalize_locale(locale_code)
	if norm == "":
		return false
	var parts: PackedStringArray = norm.split("-", false)
	if parts.is_empty():
		return false
	return RTL_LANGS.has(parts[0])
