# Swarm Game Script Library | Inventory Item Data Resource (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Create custom .tres items using SwarmItemData in the Godot Inspector.
#   2. Pass SwarmItemData instances into SwarmInventoryManager.add_item().

class_name SwarmItemData
extends Resource

@export var item_id: String = ""
@export var display_name: String = ""
@export var max_stack: int = 99
@export var weight: float = 0.5
@export var value: int = 10
@export var category: String = "misc"
