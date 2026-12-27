# Swarm Game Script Library | Stackable Inventory Manager (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach inventory_manager.gd to a player or container Node.
#   2. Call add_item(item_id, amount, max_stack) and remove_item(item_id, amount).

class_name SwarmInventoryManager
extends Node

signal inventory_changed()
signal item_added(item_id: String, amount: int)
signal item_removed(item_id: String, amount: int)

@export var slot_count: int = 20

var slots: Array[Dictionary] = []

func _ready() -> void:
	reset_slots()

func reset_slots() -> void:
	slots.clear()
	for i in range(slot_count):
		slots.append({"item_id": "", "qty": 0, "max_stack": 99})
	inventory_changed.emit()

func add_item(item_id: String, amount: int, max_stack: int = 99) -> int:
	if item_id.is_empty() or amount <= 0:
		return amount
	var remaining: int = amount
	for slot in slots:
		if slot["item_id"] == item_id and int(slot["qty"]) < max_stack:
			var take: int = mini(max_stack - int(slot["qty"]), remaining)
			slot["qty"] = int(slot["qty"]) + take
			remaining -= take
			if remaining == 0:
				break
	if remaining > 0:
		for slot in slots:
			if slot["item_id"] == "":
				var take: int = mini(max_stack, remaining)
				slot["item_id"] = item_id
				slot["qty"] = take
				slot["max_stack"] = max_stack
				remaining -= take
				if remaining == 0:
					break
	var added: int = amount - remaining
	if added > 0:
		item_added.emit(item_id, added)
		inventory_changed.emit()
	return remaining

func remove_item(item_id: String, amount: int) -> int:
	if item_id.is_empty() or amount <= 0:
		return 0
	var to_remove: int = amount
	for i in range(slots.size() - 1, -1, -1):
		var slot: Dictionary = slots[i]
		if slot["item_id"] == item_id:
			var take: int = mini(int(slot["qty"]), to_remove)
			slot["qty"] = int(slot["qty"]) - take
			to_remove -= take
			if int(slot["qty"]) <= 0:
				slot["item_id"] = ""
				slot["qty"] = 0
			if to_remove == 0:
				break
	var removed: int = amount - to_remove
	if removed > 0:
		item_removed.emit(item_id, removed)
		inventory_changed.emit()
	return removed

func count_item(item_id: String) -> int:
	var total: int = 0
	for slot in slots:
		if slot["item_id"] == item_id:
			total += int(slot["qty"])
	return total
