# Swarm Game Script Library | Localization String Table Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for localization_table.py.

import re

_TOKEN_RE = re.compile(r"\{([^{}]+)\}")


def format_tokens(template, values):
    vals = values or {}
    return _TOKEN_RE.sub(lambda m: str(vals[m.group(1)]) if m.group(1) in vals else m.group(0), str(template))
