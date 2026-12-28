// Swarm Game Script Library | Localization Plural Rules Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for plural_selector.js.

(function (root) {
  "use strict";
  const RTL_LANGS = new Set(["ar", "he", "fa", "ur", "iw", "ps", "sd", "ug", "yi"]);
  function normalizeLocale(code = "") {
    return String(code || "").trim().toLowerCase().replaceAll("_", "-");
  }
  function isRtl(code = "") {
    const norm = normalizeLocale(code);
    if (!norm) return false;
    const primary = norm.split("-")[0];
    return RTL_LANGS.has(primary);
  }
  root.SwarmLocaleMeta = { normalizeLocale, isRtl };
  if (typeof module !== "undefined" && module.exports) module.exports = { normalizeLocale, isRtl };
})(typeof globalThis !== "undefined" ? globalThis : this);
