// Swarm Game Script Library | Chord Combo Matcher Helper (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Register chords with registerChord(comboId, tokens, windowSec, cooldownSec) or sequences with registerSequence(comboId, sequence, windowSec, cooldownSec), then record button presses via press(token, timestamp) and read matched combo ids. Returns an array containing the longest matched combo id, or an empty array when nothing matches.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function ComboToken(name, timestamp) {
    this.name = String(name);
    this.timestamp = Number(timestamp);
  }
  ComboToken.matchesSequence = function (history, sequence, maxWindow) {
    if (!sequence.length || history.length < sequence.length) return false;
    var start = history.length - sequence.length;
    for (var i = 0; i < sequence.length; i += 1) {
      if (history[start + i].name !== sequence[i]) return false;
    }
    return (history[history.length - 1].timestamp - history[start].timestamp) <= maxWindow;
  };
  root.ComboToken = ComboToken;
  if (typeof module !== "undefined" && module.exports) module.exports = ComboToken;
})(typeof globalThis !== "undefined" ? globalThis : this);
