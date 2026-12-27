# Swarm Game Script Library | Card Deck and Hand Manager (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach deck_manager.gd to a Node and initialize with setup_deck(cards).
#   2. Call draw_cards(5), play_from_hand(index), and discard_hand().

class_name SwarmDeckManager
extends Node

signal hand_changed(hand: Array)
signal deck_reshuffled()

var draw_pile: Array[Dictionary] = []
var hand: Array[Dictionary] = []
var discard_pile: Array[Dictionary] = []

func setup_deck(cards: Array[Dictionary]) -> void:
	draw_pile = cards.duplicate(true)
	hand.clear()
	discard_pile.clear()
	draw_pile.shuffle()
	hand_changed.emit(hand)

func draw_cards(count: int) -> Array[Dictionary]:
	var drawn: Array[Dictionary] = []
	for i in range(maxi(0, count)):
		if draw_pile.is_empty():
			if discard_pile.is_empty():
				break
			draw_pile = discard_pile.duplicate(true)
			discard_pile.clear()
			draw_pile.shuffle()
			deck_reshuffled.emit()
		var card: Dictionary = draw_pile.pop_back()
		hand.append(card)
		drawn.append(card)
	hand_changed.emit(hand)
	return drawn

func play_from_hand(index: int) -> Dictionary:
	if index < 0 or index >= hand.size():
		return {}
	var card: Dictionary = hand[index]
	hand.remove_at(index)
	discard_pile.append(card)
	hand_changed.emit(hand)
	return card

func discard_hand() -> void:
	while not hand.is_empty():
		discard_pile.append(hand.pop_back())
	hand_changed.emit(hand)
