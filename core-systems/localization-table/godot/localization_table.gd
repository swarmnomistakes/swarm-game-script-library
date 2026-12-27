# Swarm Game Script Library | Localization String Table (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use localization_table.gd alongside locale_formatter.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name LocalizationTable

var active_locale: String = "en"
var fallback_locale: String = "en"
var tables: Dictionary = {}

func set_locale_dict(locale: String, mapping: Dictionary) -> void:
	tables[locale] = mapping.duplicate()

func translate(key: String, vars: Dictionary = {}) -> String:
	var template: String = key
	if tables.has(active_locale) and tables[active_locale].has(key):
		template = str(tables[active_locale][key])
	elif tables.has(fallback_locale) and tables[fallback_locale].has(key):
		template = str(tables[fallback_locale][key])
	return LocaleFormatter.format_tokens(template, vars)
