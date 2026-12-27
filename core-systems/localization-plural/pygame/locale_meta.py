# Swarm Game Script Library | Localization Plural Rules Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for plural_selector.py.

def is_rtl(locale_code):
    norm = (locale_code or "").lower().replace("_", "-")
    return norm.startswith(("ar", "he", "fa", "ur"))
