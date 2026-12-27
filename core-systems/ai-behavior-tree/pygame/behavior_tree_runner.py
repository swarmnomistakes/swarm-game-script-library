# Swarm Game Script Library | Behavior Tree Runner (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use behavior_tree_runner.py alongside ai_blackboard.py in your pygame project.
# 2. Run headless check: python3 behavior_tree_runner.py --smoke-test

import sys

SUCCESS = 0
FAILURE = 1
RUNNING = 2


def run_sequence(steps, bb):
    for step in steps:
        res = step(bb)
        if res != SUCCESS:
            return res
    return SUCCESS


def run_selector(steps, bb):
    for step in steps:
        res = step(bb)
        if res != FAILURE:
            return res
    return FAILURE


def invert(status):
    if status == SUCCESS:
        return FAILURE
    if status == FAILURE:
        return SUCCESS
    return RUNNING


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    assert run_sequence([lambda b: SUCCESS, lambda b: SUCCESS], {}) == SUCCESS
    assert run_selector([lambda b: FAILURE, lambda b: SUCCESS], {}) == SUCCESS
    assert invert(SUCCESS) == FAILURE
    print("behavior_tree_runner smoke test ok")
