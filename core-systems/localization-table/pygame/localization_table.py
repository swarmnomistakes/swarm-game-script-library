# Swarm Game Script Library | Localization String Table (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use localization_table.py alongside locale_formatter.py in your pygame project.
# 2. Run headless check: python3 localization_table.py --smoke-test

import sys


class LocalizationTable:
    def __init__(self, fallback="en"):
        self.active = fallback
        self.fallback = fallback
        self.tables = {}

    def register(self, locale, mapping):
        self.tables[locale] = dict(mapping)

    def translate(self, key, **vars_map):
        tpl = self.tables.get(self.active, {}).get(key) or self.tables.get(self.fallback, {}).get(key) or key
        for k, v in vars_map.items():
            tpl = tpl.replace("{" + k + "}", str(v))
        return tpl


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    lt = LocalizationTable()
    lt.register("en", {"hi": "Hello {name}"})
    assert lt.translate("hi", name="Hero") == "Hello Hero"
    print("localization_table smoke test ok")
