// Swarm Game Script Library | RTS Unit Selection and Commands (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include rts_selection.js in a script tag or require it in Node.
//   2. Call selectBox(x1, y1, x2, y2, units) and issueMove(tx, ty).

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmRtsSelection = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class SwarmRtsSelection {
    constructor() { this.selected = []; }

    selectBox(x1, y1, x2, y2, units) {
      const minX = Math.min(x1, x2), maxX = Math.max(x1, x2);
      const minY = Math.min(y1, y2), maxY = Math.max(y1, y2);
      this.selected = (units || []).filter(function (u) {
        return u.x >= minX && u.x <= maxX && u.y >= minY && u.y <= maxY;
      });
      return this.selected;
    }

    issueMove(targetX, targetY) {
      const count = this.selected.length;
      const cols = Math.max(1, Math.ceil(Math.sqrt(count)));
      const spacing = 28;
      for (let i = 0; i < count; i += 1) {
        this.selected[i].targetX = targetX + ((i % cols) - (cols - 1) * 0.5) * spacing;
        this.selected[i].targetY = targetY + Math.floor(i / cols) * spacing;
      }
      return count;
    }
  }

  return SwarmRtsSelection;
}));
