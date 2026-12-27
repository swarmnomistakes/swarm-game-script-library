// Swarm Game Script Library | Localization Plural Rules (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use plural_selector.js alongside locale_meta.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  function pickPlural(count, singular, plural) { return count === 1 ? singular : plural; }
  root.SwarmPluralSelector = { pickPlural };
  if (typeof module !== "undefined" && module.exports) module.exports = { pickPlural };
})(typeof globalThis !== "undefined" ? globalThis : this);
