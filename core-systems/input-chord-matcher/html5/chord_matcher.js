// Swarm Game Script Library | Chord Combo Matcher (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Register chord or sequence definitions, record button presses via press(token, time), and read matched combo ids.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function ChordMatcher(maxHistory) {
    this.maxHistory = Math.max(4, maxHistory || 16);
    this.history = [];
    this.combos = [];
  }
  ChordMatcher.prototype.registerSequence = function (comboId, sequence, windowSec) {
    this.combos.push({ id: String(comboId), kind: "seq", tokens: sequence.slice(), window: windowSec || 0.6 });
  };
  ChordMatcher.prototype.registerChord = function (comboId, tokens, windowSec) {
    this.combos.push({ id: String(comboId), kind: "chord", tokens: tokens.slice(), window: windowSec || 0.12 });
  };
  ChordMatcher.prototype.press = function (token, timestamp) {
    this.history.push({ name: String(token), timestamp: Number(timestamp) });
    if (this.history.length > this.maxHistory) this.history.shift();
    var matched = [];
    var ordered = this.combos.slice().sort(function (a, b) { return b.tokens.length - a.tokens.length; });
    for (var i = 0; i < ordered.length; i += 1) {
      var c = ordered[i];
      if (c.kind === "seq") {
        if (this.history.length >= c.tokens.length) {
          var s = this.history.length - c.tokens.length, ok = true;
          for (var j = 0; j < c.tokens.length; j += 1) {
            if (this.history[s + j].name !== c.tokens[j]) { ok = false; break; }
          }
          if (ok && (timestamp - this.history[s].timestamp) <= c.window) matched.push(c.id);
        }
      } else {
        var recent = {}, found = true;
        for (var r = 0; r < this.history.length; r += 1) {
          if (timestamp - this.history[r].timestamp <= c.window) recent[this.history[r].name] = true;
        }
        for (var k = 0; k < c.tokens.length; k += 1) {
          if (!recent[c.tokens[k]]) { found = false; break; }
        }
        if (found) matched.push(c.id);
      }
    }
    return matched;
  };
  root.ChordMatcher = ChordMatcher;
  if (typeof module !== "undefined" && module.exports) module.exports = ChordMatcher;
})(typeof globalThis !== "undefined" ? globalThis : this);
