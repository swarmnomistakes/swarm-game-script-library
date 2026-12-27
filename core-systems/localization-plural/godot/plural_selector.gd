# Swarm Game Script Library | Localization Plural Rules (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use plural_selector.gd alongside locale_meta.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name PluralSelector

static func pick(count: int, singular: String, plural: String) -> String:
	return singular if count == 1 else plural
