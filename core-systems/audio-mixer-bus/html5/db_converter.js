// Swarm Game Script Library | Audio Mixer Bus and Ducking Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for mixer_ducking.js.

(function (root) {
  "use strict";
  const linearToDb = (x) => 20 * Math.log10(Math.max(0.0001, x));
  const dbToLinear = (db) => Math.pow(10, db / 20);
  root.SwarmDbConverter = { linearToDb, dbToLinear };
  if (typeof module !== "undefined" && module.exports) module.exports = { linearToDb, dbToLinear };
})(typeof globalThis !== "undefined" ? globalThis : this);
