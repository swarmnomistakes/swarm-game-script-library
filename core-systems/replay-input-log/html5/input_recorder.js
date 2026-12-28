// Swarm Game Script Library | Replay Input Logger (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Browser: load input_rle.js BEFORE input_recorder.js.
// 2. Node/CommonJS: const { InputRecorder } = require('./input_recorder.js'); (resolves ./input_rle.js automatically).

(function (root) {
  "use strict";
  const InputRle = root.InputRle || (typeof require === "function" ? require("./input_rle.js") : null);
  class InputRecorder {
    constructor() { this.frames = []; }
    record(mask) { this.frames.push(mask | 0); }
    clear() { this.frames.length = 0; }
    exportRle() { return InputRle.encode(this.frames); }
    importRle(runs) { this.frames = InputRle.decode(runs); return this.frames; }
  }
  root.InputRecorder = InputRecorder;
  if (typeof module !== "undefined" && module.exports) module.exports = { InputRecorder };
})(typeof globalThis !== "undefined" ? globalThis : window);
