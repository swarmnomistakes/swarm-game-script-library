// Swarm Game Script Library | Chord Combo Matcher (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Register chords with registerChord(comboId, tokens, windowSec, cooldownSec) or sequences with registerSequence(comboId, sequence, windowSec, cooldownSec), then record button presses via press(token, timestamp) and read matched combo ids. Returns an array containing the longest matched combo id, or an empty array when nothing matches.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function ChordMatcher(maxHistory) {
    this.maxHistory = Math.max(4, maxHistory || 16);
    this.history = [];
    this.combos = [];
    this._lastFired = Object.create(null);
  }
  ChordMatcher.prototype.registerSequence = function (comboId, sequence, windowSec, cooldownSec) {
    this.combos.push({
      id: String(comboId), kind: "seq", tokens: sequence.slice(),
      window: windowSec === undefined ? 0.6 : windowSec,
      cooldown: Math.max(0, cooldownSec || 0)
    });
  };
  ChordMatcher.prototype.registerChord = function (comboId, tokens, windowSec, cooldownSec) {
    var unique = Array.from(new Set(tokens.map(String)));
    this.combos.push({
      id: String(comboId), kind: "chord", tokens: unique,
      window: windowSec === undefined ? 0.12 : windowSec,
      cooldown: Math.max(0, cooldownSec || 0)
    });
  };
  ChordMatcher.prototype._onCooldown = function (combo, ts) {
    if (!combo.cooldown || combo.cooldown <= 0) return false;
    var last = this._lastFired[combo.id];
    return last !== undefined && (ts - last) < combo.cooldown;
  };
  ChordMatcher.prototype.press = function (token, timestamp) {
    var ts = Number(timestamp);
    var name = String(token);
    this.history.push({ name: name, timestamp: ts });
    if (this.history.length > this.maxHistory) this.history = this.history.slice(-this.maxHistory);
    var ordered = this.combos.slice().sort(function (a, b) { return b.tokens.length - a.tokens.length; });
    for (var i = 0; i < ordered.length; i += 1) {
      var c = ordered[i];
      if (this._onCooldown(c, ts)) continue;
      if (c.kind === "seq") {
        var len = c.tokens.length;
        if (len > 0 && this.history.length >= len) {
          var start = this.history.length - len;
          var ok = true;
          for (var j = 0; j < len; j += 1) {
            if (this.history[start + j].name !== c.tokens[j]) { ok = false; break; }
          }
          if (ok && (this.history[this.history.length - 1].timestamp - this.history[start].timestamp) <= c.window) {
            this.history.splice(start, len);
            this._lastFired[c.id] = ts;
            return [c.id];
          }
        }
      } else {
        if (c.tokens.indexOf(name) === -1) continue;
        var matched = Object.create(null);
        var count = 0;
        for (var idx = this.history.length - 1; idx >= 0; idx -= 1) {
          var item = this.history[idx];
          if (ts - item.timestamp > c.window) break;
          if (c.tokens.indexOf(item.name) !== -1 && matched[item.name] === undefined) {
            matched[item.name] = idx;
            count += 1;
            if (count === c.tokens.length) break;
          }
        }
        if (count === c.tokens.length) {
          for (var r = this.history.length - 1; r >= 0; r -= 1) {
            if (c.tokens.indexOf(this.history[r].name) !== -1 && ts - this.history[r].timestamp <= c.window) {
              this.history.splice(r, 1);
            }
          }
          this._lastFired[c.id] = ts;
          return [c.id];
        }
      }
    }
    return [];
  };
  root.ChordMatcher = ChordMatcher;
  if (typeof module !== "undefined" && module.exports) module.exports = ChordMatcher;
})(typeof globalThis !== "undefined" ? globalThis : this);
