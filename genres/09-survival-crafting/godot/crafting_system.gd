# Swarm Game Script Library | Recipe Crafting System (Godot 4, gdscript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. Attach crafting_system.gd to a workbench or player Node.
#   2. Call register_recipe(recipe_id, ingredients, output_id, output_qty) and craft(recipe_id, resource_bag).

class_name SwarmCraftingSystem
extends Node

signal item_crafted(output_id: String, output_qty: int)

var recipes: Dictionary = {}

func register_recipe(recipe_id: String, ingredients: Dictionary, output_id: String, output_qty: int = 1) -> void:
	recipes[recipe_id] = {"ingredients": ingredients.duplicate(true), "output_id": output_id, "output_qty": maxi(1, output_qty)}

func can_craft(recipe_id: String, bag: Dictionary) -> bool:
	if not recipes.has(recipe_id):
		return false
	var req: Dictionary = recipes[recipe_id]["ingredients"]
	for item_id in req.keys():
		if int(bag.get(item_id, 0)) < int(req[item_id]):
			return false
	return true

func craft(recipe_id: String, bag: Dictionary) -> bool:
	if not can_craft(recipe_id, bag):
		return false
	var recipe: Dictionary = recipes[recipe_id]
	var req: Dictionary = recipe["ingredients"]
	for item_id in req.keys():
		bag[item_id] = int(bag.get(item_id, 0)) - int(req[item_id])
	var out_id: String = recipe["output_id"]
	var out_qty: int = int(recipe["output_qty"])
	bag[out_id] = int(bag.get(out_id, 0)) + out_qty
	item_crafted.emit(out_id, out_qty)
	return true
