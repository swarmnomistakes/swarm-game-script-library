// Swarm Game Script Library | Replay Input Logger Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for input_recorder.js.

(function (root) {
  "use strict";
  function encode(frames) {
    if (!frames.length) return [];
    const out = [];
    let cur = frames[0], run = 1;
    for (let i = 1; i < frames.length; i++) {
      if (frames[i] === cur) run += 1;
      else { out.push({ m: cur, n: run }); cur = frames[i]; run = 1; }
    }
    out.push({ m: cur, n: run });
    return out;
  }
  function decode(runs) {
    const out = [];
    for (const r of (runs || [])) {
      for (let i = 0; i < (r.n | 0); i++) out.push(r.m | 0);
    }
    return out;
  }
  root.InputRle = { encode, decode };
  if (typeof module !== "undefined" && module.exports) module.exports = { encode, decode };
})(typeof globalThis !== "undefined" ? globalThis : window);
