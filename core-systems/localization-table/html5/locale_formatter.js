// Swarm Game Script Library | Localization String Table Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for localization_table.js.

(function (root) {
  "use strict";
  function formatTokens(tpl, vars = {}) {
    const str = String(tpl || "");
    const map = vars || {};
    return str.replace(/\{([^{}]+)\}/g, (match, key) =>
      Object.prototype.hasOwnProperty.call(map, key) ? String(map[key]) : match
    );
  }
  root.SwarmLocaleFormatter = { formatTokens };
  if (typeof module !== "undefined" && module.exports) module.exports = { formatTokens };
})(typeof globalThis !== "undefined" ? globalThis : this);
