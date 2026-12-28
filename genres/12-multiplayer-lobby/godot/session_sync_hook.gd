# Swarm Game Script Library | Multiplayer Session Sync Hook (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach session_sync_hook.gd alongside lobby_state_manager.gd.
#   2. Call encode_snapshot(snapshot) and decode_packet(raw_json) for any transport layer.

class_name SwarmSessionSyncHook
extends Node

signal outbound_packet_ready(json_packet: String)
signal inbound_snapshot_applied(snapshot: Dictionary)

@export var sender_id: String = ""
var outbound_sequence: int = 0

var inbound_sequences: Dictionary = {}
var last_sequence: int = 0

func _init() -> void:
	sender_id = Crypto.new().generate_random_bytes(16).hex_encode()

func encode_snapshot(snapshot: Dictionary, override_sender_id: String = "") -> String:
	outbound_sequence += 1
	last_sequence = outbound_sequence
	if sender_id.is_empty() or sender_id == "local":
		sender_id = Crypto.new().generate_random_bytes(16).hex_encode()
	var sid: String = override_sender_id if not override_sender_id.is_empty() else sender_id
	var encoded: String = JSON.stringify({"seq": outbound_sequence, "sender": sid, "type": "lobby_snapshot", "data": snapshot})
	outbound_packet_ready.emit(encoded)
	return encoded

func decode_packet(raw_json: String, override_sender_id: String = "") -> Dictionary:
	var parsed: Variant = JSON.parse_string(raw_json)
	if typeof(parsed) != TYPE_DICTIONARY:
		return {}
	var pkt: Dictionary = parsed
	var raw_seq: Variant = pkt.get("seq", null)
	if typeof(raw_seq) != TYPE_INT and typeof(raw_seq) != TYPE_FLOAT:
		return {}
	var seq: int = int(raw_seq)
	if seq <= 0:
		return {}
	var sid: String = override_sender_id if not override_sender_id.is_empty() else str(pkt.get("sender", "default"))
	var prev_in: int = int(inbound_sequences.get(sid, 0))
	if seq <= prev_in:
		return {}
	var data_val: Variant = pkt.get("data", null)
	if typeof(data_val) != TYPE_DICTIONARY:
		return {}
	inbound_sequences[sid] = seq
	var data: Dictionary = data_val
	inbound_snapshot_applied.emit(data)
	return data
