// Swarm Game Script Library | Delta State Compressor (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use delta_encoder.js alongside delta_quantize.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  const REMOVED_KEY = "__removed";
  const own = (obj, key) => Object.prototype.hasOwnProperty.call(obj, key);
  function put(obj, key, value) {
    if (key === "__proto__") {
      Object.defineProperty(obj, key, { value, writable: true, enumerable: true, configurable: true });
    } else obj[key] = value;
  }
  function encodeDelta(prev, next, eps = 0.001) {
    const diff = {};
    for (const key of Object.keys(next)) {
      const nv = next[key];
      if (!own(prev, key)) put(diff, key, nv);
      else if (typeof nv === "number" && typeof prev[key] === "number") {
        if (Math.abs(nv - prev[key]) > eps) put(diff, key, nv);
      } else if (prev[key] !== nv) put(diff, key, nv);
    }
    const removed = Object.keys(prev).filter((k) => !own(next, k));
    if (own(prev, REMOVED_KEY) || own(next, REMOVED_KEY)) {
      if (own(diff, REMOVED_KEY) || removed.length > 0) {
        return { [REMOVED_KEY]: { swarmDeltaEncoding: "escaped-v1", changes: diff, removed } };
      }
      return diff;
    }
    if (removed.length > 0) diff[REMOVED_KEY] = removed;
    return diff;
  }
  function applyDelta(base, diff) {
    const out = {};
    for (const key of Object.keys(base)) put(out, key, base[key]);
    diff = diff || {};
    const meta = own(diff, REMOVED_KEY) ? diff[REMOVED_KEY] : undefined;
    if (meta && typeof meta === "object" && !Array.isArray(meta) &&
        Object.keys(meta).length === 3 && meta.swarmDeltaEncoding === "escaped-v1" &&
        own(meta, "changes") && own(meta, "removed")) {
      for (const key of Object.keys(meta.changes)) put(out, key, meta.changes[key]);
      for (const rk of meta.removed) delete out[rk];
      return out;
    }
    for (const key of Object.keys(diff)) {
      if (key === REMOVED_KEY && Array.isArray(meta)) continue;
      put(out, key, diff[key]);
    }
    if (Array.isArray(meta)) {
      for (const rk of meta) delete out[rk];
    }
    return out;
  }
  root.DeltaEncoder = { REMOVED_KEY, encodeDelta, applyDelta };
  if (typeof module !== "undefined" && module.exports) module.exports = { REMOVED_KEY, encodeDelta, applyDelta };
})(typeof globalThis !== "undefined" ? globalThis : window);
