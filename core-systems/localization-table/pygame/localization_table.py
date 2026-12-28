# Swarm Game Script Library | Localization String Table (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Use localization_table.py alongside locale_formatter.py in your pygame project.
# 2. Run headless check: python3 localization_table.py --smoke-test

import re
import sys

_TOKEN_RE = re.compile(r"\{([^{}]+)\}")


class LocalizationTable:
    def __init__(self, fallback="en"):
        self.active = fallback
        self.fallback = fallback
        self.tables = {}

    def register(self, locale, mapping):
        self.tables[locale] = dict(mapping)

    def translate(self, key, **vars_map):
        active_tbl = self.tables.get(self.active, {})
        fallback_tbl = self.tables.get(self.fallback, {})
        tpl = active_tbl.get(key) or fallback_tbl.get(key) or key
        return _TOKEN_RE.sub(lambda m: str(vars_map[m.group(1)]) if m.group(1) in vars_map else m.group(0), str(tpl))


if __name__ == "__main__" and "--smoke-test" in sys.argv:
    lt = LocalizationTable()
    lt.register("en", {"hi": "{a} {b}"})
    assert lt.translate("hi", a="{b}", b="B") == "{b} B"
    print("localization_table smoke test ok")
