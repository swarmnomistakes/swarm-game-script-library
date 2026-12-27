// Swarm Game Script Library | Multiplayer Session Sync Hook (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include session_sync_hook.js alongside lobby_state_manager.js or require it in Node.
//   2. Call encodeSnapshot(snapshot) and decodePacket(jsonString).

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmSessionSyncHook = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class SwarmSessionSyncHook {
    constructor() { this.lastSequence = 0; }
    encodeSnapshot(snapshot) { this.lastSequence += 1; return JSON.stringify({ seq: this.lastSequence, type: "lobby_snapshot", data: snapshot }); }
    decodePacket(rawJson) {
      try {
        const pkt = JSON.parse(rawJson);
        if (!pkt || typeof pkt.seq !== "number" || pkt.seq <= this.lastSequence) return null;
        this.lastSequence = pkt.seq;
        return pkt.data || null;
      } catch (_err) { return null; }
    }
  }

  return SwarmSessionSyncHook;
}));
