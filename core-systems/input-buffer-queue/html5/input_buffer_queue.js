// Swarm Game Script Library | Coyote and Input Buffer Queue (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Call push(action) on press, update(dt, grounded) each tick, and consume(action) when your state allows execution.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function InputBufferQueue(bufferWindow, coyoteWindow) {
    this.bufferWindow = Math.max(0, bufferWindow === undefined ? 0.15 : bufferWindow);
    this.coyoteDuration = Math.max(0, coyoteWindow === undefined ? 0.12 : coyoteWindow);
    this.coyoteRemaining = 0;
    this._buffered = {};
  }
  InputBufferQueue.prototype.push = function (action) {
    this._buffered[String(action)] = this.bufferWindow;
  };
  InputBufferQueue.prototype.update = function (dt, grounded) {
    var d = Math.max(0, dt || 0);
    this.coyoteRemaining = grounded ? this.coyoteDuration : Math.max(0, this.coyoteRemaining - d);
    var keys = Object.keys(this._buffered);
    for (var i = 0; i < keys.length; i += 1) {
      var k = keys[i];
      this._buffered[k] -= d;
      if (this._buffered[k] <= 0) delete this._buffered[k];
    }
  };
  InputBufferQueue.prototype.consume = function (action) {
    var k = String(action);
    if (this._buffered[k] !== undefined) { delete this._buffered[k]; return true; }
    return false;
  };
  InputBufferQueue.prototype.tryCoyoteJump = function (action) {
    if (this.coyoteRemaining > 0 && this.consume(action || "jump")) {
      this.coyoteRemaining = 0;
      return true;
    }
    return false;
  };
  root.InputBufferQueue = InputBufferQueue;
  if (typeof module !== "undefined" && module.exports) module.exports = InputBufferQueue;
})(typeof globalThis !== "undefined" ? globalThis : this);
