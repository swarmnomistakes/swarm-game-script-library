# Swarm Game Script Library | Multiplayer Session Sync Hook (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach session_sync_hook.gd alongside lobby_state_manager.gd.
#   2. Serialize lobby snapshots into JSON packets for any transport layer.

class_name SwarmSessionSyncHook
extends Node

signal outbound_packet_ready(json_packet: String)
signal inbound_snapshot_applied(snapshot: Dictionary)

var last_sequence: int = 0

func encode_snapshot(snapshot: Dictionary) -> String:
	last_sequence += 1
	var encoded: String = JSON.stringify({"seq": last_sequence, "type": "lobby_snapshot", "data": snapshot})
	outbound_packet_ready.emit(encoded)
	return encoded

func decode_packet(raw_json: String) -> Dictionary:
	var parsed: Variant = JSON.parse_string(raw_json)
	if typeof(parsed) != TYPE_DICTIONARY:
		return {}
	var pkt: Dictionary = parsed
	if int(pkt.get("seq", 0)) <= last_sequence:
		return {}
	last_sequence = int(pkt.get("seq", 0))
	var data: Dictionary = pkt.get("data", {})
	inbound_snapshot_applied.emit(data)
	return data
