# Swarm Game Script Library | Behavior Tree Runner (Godot 4, GDScript)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use behavior_tree_runner.gd alongside ai_blackboard.gd in your godot project.
# 2. Headless-friendly logic with zero external network calls or dependencies.

extends RefCounted
class_name BehaviorTreeRunner

enum Status { SUCCESS, FAILURE, RUNNING }

static func run_sequence(steps: Array[Callable], bb: AiBlackboard) -> int:
	for step in steps:
		var res: int = int(step.call(bb))
		if res != Status.SUCCESS:
			return res
	return Status.SUCCESS

static func run_selector(steps: Array[Callable], bb: AiBlackboard) -> int:
	for step in steps:
		var res: int = int(step.call(bb))
		if res != Status.FAILURE:
			return res
	return Status.FAILURE

static func invert(result: int) -> int:
	if result == Status.SUCCESS:
		return Status.FAILURE
	if result == Status.FAILURE:
		return Status.SUCCESS
	return Status.RUNNING
