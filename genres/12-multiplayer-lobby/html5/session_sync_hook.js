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
    constructor(senderId) {
      this.senderId = String(senderId || ("peer-" + Date.now().toString(36) + "-" + Math.random().toString(36).slice(2) + "-" + Math.random().toString(36).slice(2) + "-" + (++SwarmSessionSyncHook._nextId).toString(36)));
      this.outboundSequence = 0;
      this.inboundSequences = new Map();
      this.lastSequence = 0;
    }

    encodeSnapshot(snapshot, senderId) {
      this.outboundSequence += 1;
      this.lastSequence = this.outboundSequence;
      const sid = String(senderId !== undefined ? senderId : this.senderId);
      return JSON.stringify({ seq: this.outboundSequence, sender: sid, type: "lobby_snapshot", data: snapshot });
    }

    decodePacket(rawJson, senderId) {
      try {
        const pkt = JSON.parse(rawJson);
        if (!pkt || typeof pkt !== "object" || typeof pkt.seq !== "number" || !Number.isFinite(pkt.seq)) return null;
        const seq = Math.floor(pkt.seq);
        if (seq <= 0 || seq !== pkt.seq) return null;
        const sid = String(senderId !== undefined ? senderId : (pkt.sender || "default"));
        const prev = this.inboundSequences.get(sid) || 0;
        if (seq <= prev) return null;
        if (!pkt.data || typeof pkt.data !== "object") return null;
        this.inboundSequences.set(sid, seq);
        return pkt.data;
      } catch (_err) {
        return null;
      }
    }
  }
  SwarmSessionSyncHook._nextId = 0;

  return SwarmSessionSyncHook;
}));
