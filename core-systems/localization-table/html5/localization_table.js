// Swarm Game Script Library | Localization String Table (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use localization_table.js alongside locale_formatter.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  class LocalizationTable {
    constructor(fallback = "en") { this.active = fallback; this.fallback = fallback; this.tables = new Map(); }
    register(locale, map) { this.tables.set(locale, Object.assign({}, map)); }
    t(key, vars = {}) {
      const a = this.tables.get(this.active), f = this.tables.get(this.fallback);
      const tpl = (a && Object.prototype.hasOwnProperty.call(a, key) ? a[key] : null) ||
                  (f && Object.prototype.hasOwnProperty.call(f, key) ? f[key] : null) ||
                  key;
      const map = vars || {};
      return String(tpl).replace(/\{([^{}]+)\}/g, (match, k) =>
        Object.prototype.hasOwnProperty.call(map, k) ? String(map[k]) : match
      );
    }
  }
  root.SwarmLocalizationTable = LocalizationTable;
  if (typeof module !== "undefined" && module.exports) module.exports = { LocalizationTable };
})(typeof globalThis !== "undefined" ? globalThis : this);
