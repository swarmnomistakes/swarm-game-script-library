// Swarm Game Script Library | Replay Input Logger (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use input_recorder.js alongside input_rle.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  class InputRecorder {
    constructor() { this.frames = []; }
    record(mask) { this.frames.push(mask | 0); }
    clear() { this.frames.length = 0; }
    exportRle() { return root.InputRle.encode(this.frames); }
  }
  root.InputRecorder = InputRecorder;
})(typeof globalThis !== "undefined" ? globalThis : window);
