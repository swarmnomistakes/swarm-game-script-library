# Swarm Game Script Library | Stackable Inventory Manager (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach inventory_manager.gd to a player or container Node.
#   2. Call add_item(item_id_or_data, amount, max_stack), split_stack(slot_index, split_amount), and remove_item(item_id, amount).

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
		slots.append({"item_id": "", "qty": 0, "max_stack": 99, "item_data": null})
	inventory_changed.emit()

func add_item(item_or_id: Variant, amount: int, max_stack: int = 99) -> int:
	var item_id: String = ""
	var item_data: SwarmItemData = null
	var cap: int = max_stack
	if item_or_id is SwarmItemData:
		item_data = item_or_id
		item_id = item_data.item_id
		cap = maxi(1, item_data.max_stack)
	else:
		item_id = str(item_or_id)
		cap = maxi(1, max_stack)

	if item_id.is_empty() or amount <= 0:
		return amount
	var remaining: int = amount
	for slot in slots:
		if slot["item_id"] == item_id and int(slot["qty"]) < cap:
			var take: int = mini(cap - int(slot["qty"]), remaining)
			slot["qty"] = int(slot["qty"]) + take
			if item_data != null and slot.get("item_data", null) == null:
				slot["item_data"] = item_data
			remaining -= take
			if remaining == 0:
				break
	if remaining > 0:
		for slot in slots:
			if slot["item_id"] == "":
				var take: int = mini(cap, remaining)
				slot["item_id"] = item_id
				slot["qty"] = take
				slot["max_stack"] = cap
				slot["item_data"] = item_data
				remaining -= take
				if remaining == 0:
					break
	var added: int = amount - remaining
	if added > 0:
		item_added.emit(item_id, added)
		inventory_changed.emit()
	return remaining

func split_stack(slot_index: int, split_amount: int) -> bool:
	if slot_index < 0 or slot_index >= slots.size():
		return false
	var src: Dictionary = slots[slot_index]
	var cur_qty: int = int(src.get("qty", 0))
	if src.get("item_id", "") == "" or split_amount <= 0 or split_amount >= cur_qty:
		return false
	for dst in slots:
		if dst.get("item_id", "") == "":
			src["qty"] = cur_qty - split_amount
			dst["item_id"] = src["item_id"]
			dst["qty"] = split_amount
			dst["max_stack"] = src["max_stack"]
			dst["item_data"] = src.get("item_data", null)
			inventory_changed.emit()
			return true
	return false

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
				slot["item_data"] = null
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
