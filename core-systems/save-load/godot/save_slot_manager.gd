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

func _read_valid_envelope(path: String) -> Dictionary:
	if not FileAccess.file_exists(path):
		return {}
	var raw: String = FileAccess.get_file_as_string(path)
	var parsed: Variant = JSON.parse_string(raw)
	if typeof(parsed) != TYPE_DICTIONARY:
		return {}
	var env: Dictionary = parsed
	if not env.has("schema_version") or typeof(env.get("payload", null)) != TYPE_DICTIONARY:
		return {}
	return env

func _has_cycle(value: Variant, ancestors: Array) -> bool:
	if typeof(value) != TYPE_DICTIONARY and typeof(value) != TYPE_ARRAY:
		return false
	for ancestor in ancestors:
		if is_same(ancestor, value):
			return true
	ancestors.append(value)
	var children: Array = value.values() if typeof(value) == TYPE_DICTIONARY else value
	for child in children:
		if _has_cycle(child, ancestors):
			ancestors.pop_back()
			return true
	ancestors.pop_back()
	return false

func save_slot(slot_id: int, payload: Dictionary) -> bool:
	if not is_valid_slot(slot_id) or typeof(payload) != TYPE_DICTIONARY:
		slot_error.emit(slot_id, "Slot out of range or invalid payload")
		return false
	if _has_cycle(payload, []):
		slot_error.emit(slot_id, "Payload contains a cyclic reference")
		return false
	var envelope: Dictionary = {
		"schema_version": schema_version,
		"saved_unix": int(Time.get_unix_time_from_system()),
		"payload": payload.duplicate(true)
	}
	# Serialize and validate BEFORE touching existing save or backup
	var serialized: String = JSON.stringify(envelope, "	")
	if typeof(JSON.parse_string(serialized)) != TYPE_DICTIONARY:
		slot_error.emit(slot_id, "Payload serialization failed")
		return false

	DirAccess.make_dir_recursive_absolute(save_dir)
	var path: String = get_slot_path(slot_id)
	var tmp_path: String = path + ".tmp"
	var tmp_file := FileAccess.open(tmp_path, FileAccess.WRITE)
	if tmp_file == null:
		slot_error.emit(slot_id, "Cannot open temporary save file")
		return false
	tmp_file.store_string(serialized)
	tmp_file.close()

	# Only back up existing primary if it is valid JSON
	if keep_backup and not _read_valid_envelope(path).is_empty():
		var bak_tmp: String = path + ".bak.tmp"
		var old_text: String = FileAccess.get_file_as_string(path)
		var bak := FileAccess.open(bak_tmp, FileAccess.WRITE)
		if bak != null:
			bak.store_string(old_text)
			bak.close()
			DirAccess.rename_absolute(bak_tmp, path + ".bak")

	var rename_err: Error = DirAccess.rename_absolute(tmp_path, path)
	if rename_err != OK:
		slot_error.emit(slot_id, "Atomic rename failed")
		return false
	slot_saved.emit(slot_id, path)
	return true

func load_slot(slot_id: int, fallback: Dictionary = {}) -> Dictionary:
	if not is_valid_slot(slot_id):
		return fallback.duplicate(true)
	var path: String = get_slot_path(slot_id)
	var candidates: Array[String] = [path, path + ".bak"]
	for cand in candidates:
		var env: Dictionary = _read_valid_envelope(cand)
		if not env.is_empty() and int(env.get("schema_version", -1)) == schema_version:
			var payload: Dictionary = env.get("payload", {})
			slot_loaded.emit(slot_id, payload)
			return payload.duplicate(true)
	slot_error.emit(slot_id, "Save and backup missing or corrupt")
	return fallback.duplicate(true)

func delete_slot(slot_id: int) -> bool:
	if not is_valid_slot(slot_id):
		return false
	var path: String = get_slot_path(slot_id)
	var found: bool = false
	for suffix in [".bak", ".bak.tmp", ".tmp", ""]:
		var candidate: String = path + suffix
		if FileAccess.file_exists(candidate):
			found = true
			var err: Error = DirAccess.remove_absolute(candidate)
			if err != OK:
				slot_error.emit(slot_id, "Could not delete save file")
				return false
	return found

func list_slots() -> Array[Dictionary]:
	var result: Array[Dictionary] = []
	for i in range(1, max_slots + 1):
		var exists: bool = slot_exists(i)
		var saved_unix: int = 0
		if exists:
			var env: Dictionary = _read_valid_envelope(get_slot_path(i))
			if not env.is_empty():
				saved_unix = int(env.get("saved_unix", 0))
		result.append({"slot_id": i, "exists": exists, "saved_unix": saved_unix})
	return result
