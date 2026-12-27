# Swarm Game Script Library | Versioned Save Slot Manager (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Add save_slot_manager.gd as an Autoload singleton or attach to a persistent Node.
#   2. Call save_slot(1, data_dict) and load_slot(1) from game systems.

class_name SwarmSaveSlotManager
extends Node

signal slot_saved(slot_id: int, path: String)
signal slot_loaded(slot_id: int, data: Dictionary)
signal slot_error(slot_id: int, reason: String)

@export var save_dir: String = "user://saves"
@export var max_slots: int = 3
@export var schema_version: int = 1
@export var keep_backup: bool = true

func _ready() -> void:
	DirAccess.make_dir_recursive_absolute(save_dir)

func get_slot_path(slot_id: int) -> String:
	return "%s/slot_%d.json" % [save_dir, slot_id]

func is_valid_slot(slot_id: int) -> bool:
	return slot_id >= 1 and slot_id <= max_slots

func slot_exists(slot_id: int) -> bool:
	return is_valid_slot(slot_id) and FileAccess.file_exists(get_slot_path(slot_id))

func save_slot(slot_id: int, payload: Dictionary) -> bool:
	if not is_valid_slot(slot_id):
		slot_error.emit(slot_id, "Slot out of range")
		return false
	DirAccess.make_dir_recursive_absolute(save_dir)
	var path: String = get_slot_path(slot_id)
	if keep_backup and FileAccess.file_exists(path):
		var old_text: String = FileAccess.get_file_as_string(path)
		var bak := FileAccess.open(path + ".bak", FileAccess.WRITE)
		if bak != null:
			bak.store_string(old_text)
			bak.close()
	var envelope: Dictionary = {
		"schema_version": schema_version,
		"saved_unix": int(Time.get_unix_time_from_system()),
		"payload": payload.duplicate(true)
	}
	var file := FileAccess.open(path, FileAccess.WRITE)
	if file == null:
		slot_error.emit(slot_id, "Cannot open save file for writing")
		return false
	file.store_string(JSON.stringify(envelope, "\t"))
	file.close()
	slot_saved.emit(slot_id, path)
	return true

func load_slot(slot_id: int, fallback: Dictionary = {}) -> Dictionary:
	if not slot_exists(slot_id):
		return fallback.duplicate(true)
	var raw: String = FileAccess.get_file_as_string(get_slot_path(slot_id))
	var parsed: Variant = JSON.parse_string(raw)
	if typeof(parsed) != TYPE_DICTIONARY:
		slot_error.emit(slot_id, "Corrupt JSON save data")
		return fallback.duplicate(true)
	var env: Dictionary = parsed
	if int(env.get("schema_version", -1)) != schema_version:
		slot_error.emit(slot_id, "Schema version mismatch")
		return fallback.duplicate(true)
	var payload: Dictionary = env.get("payload", {})
	slot_loaded.emit(slot_id, payload)
	return payload.duplicate(true)

func delete_slot(slot_id: int) -> bool:
	if not slot_exists(slot_id):
		return false
	var err: Error = DirAccess.remove_absolute(get_slot_path(slot_id))
	return err == OK

func list_slots() -> Array[Dictionary]:
	var result: Array[Dictionary] = []
	for i in range(1, max_slots + 1):
		var exists: bool = slot_exists(i)
		var saved_unix: int = 0
		if exists:
			var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(get_slot_path(i)))
			if typeof(parsed) == TYPE_DICTIONARY:
				saved_unix = int((parsed as Dictionary).get("saved_unix", 0))
		result.append({"slot_id": i, "exists": exists, "saved_unix": saved_unix})
	return result
