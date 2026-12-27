# Swarm Game Script Library | Branching Dialogue Graph (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use dialogue_runner.gd alongside dialogue_conditions.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name DialogueRunner

var nodes: Dictionary = {}
var current_id: String = ""

func load_nodes(node_map: Dictionary, start_id: String) -> void:
	nodes = node_map.duplicate(true)
	current_id = start_id

func current_node() -> Dictionary:
	return nodes.get(current_id, {})

func available_choices(flags: Dictionary) -> Array[Dictionary]:
	var out: Array[Dictionary] = []
	var node: Dictionary = current_node()
	for choice in node.get("choices", []):
		if DialogueConditions.matches(choice.get("require", {}), flags):
			out.append(choice)
	return out

func choose(next_id: String) -> bool:
	if not nodes.has(next_id):
		return false
	current_id = next_id
	return true
