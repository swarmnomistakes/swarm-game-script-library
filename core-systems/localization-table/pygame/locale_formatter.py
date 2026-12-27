# Swarm Game Script Library | Localization String Table Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for localization_table.py.

def format_tokens(template, values):
    out = str(template)
    for k, v in (values or {}).items():
        out = out.replace("{" + k + "}", str(v))
    return out
