// Swarm Game Script Library | Localization Plural Rules Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for plural_selector.js.

(function (root) {
  "use strict";
  function isRtl(code = "") {
    const n = String(code).toLowerCase().replaceAll("_", "-");
    return n.startsWith("ar") || n.startsWith("he") || n.startsWith("fa") || n.startsWith("ur");
  }
  root.SwarmLocaleMeta = { isRtl };
  if (typeof module !== "undefined" && module.exports) module.exports = { isRtl };
})(typeof globalThis !== "undefined" ? globalThis : this);
