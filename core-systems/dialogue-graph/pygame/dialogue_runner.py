# Swarm Game Script Library | Branching Dialogue Graph (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use dialogue_runner.py alongside dialogue_conditions.py in your pygame project.
# 2. Run headless check: python3 dialogue_runner.py --smoke-test

import sys


class DialogueRunner:
    def __init__(self, nodes, start_id):
        self.nodes = dict(nodes)
        self.current_id = start_id

    def available_choices(self, flags=None):
        flags = flags or {}
        node = self.nodes.get(self.current_id, {})
        return [c for c in node.get("choices", []) if all(flags.get(k) == v for k, v in c.get("require", {}).items())]

    def go_to(self, next_id):
        if next_id not in self.nodes:
            return False
        self.current_id = next_id
        return True


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    dr = DialogueRunner({"a": {"text": "Hi", "choices": [{"to": "b"}]}, "b": {"text": "Bye"}}, "a")
    assert dr.go_to("b")
    print("dialogue_runner smoke test ok")
