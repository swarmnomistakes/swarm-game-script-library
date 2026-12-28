# Swarm Game Script Library | Localization Plural Rules Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for plural_selector.py.

RTL_LANGS = {"ar", "he", "fa", "ur", "iw", "ps", "sd", "ug", "yi"}


def normalize_locale(locale_code):
    return (locale_code or "").strip().lower().replace("_", "-")


def is_rtl(locale_code):
    norm = normalize_locale(locale_code)
    if not norm:
        return False
    primary = norm.split("-", 1)[0]
    return primary in RTL_LANGS
