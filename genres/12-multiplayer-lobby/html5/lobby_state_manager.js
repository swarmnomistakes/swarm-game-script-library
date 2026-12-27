// Swarm Game Script Library | Multiplayer Lobby State Manager (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include lobby_state_manager.js in a script tag or require it in Node.
//   2. Call createLobby(), joinPlayer(), setReady(), and canStartMatch().

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmLobbyStateManager = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class SwarmLobbyStateManager {
    constructor(options) {
      const cfg = options || {};
      this.maxPlayers = Math.max(2, Number(cfg.maxPlayers || 4));
      this.roomCode = ""; this.hostId = null; this.players = new Map();
    }

    createLobby(hostId, hostName, code) {
      this.roomCode = String(code || "SWARM1").toUpperCase();
      this.hostId = hostId; this.players.clear(); this.joinPlayer(hostId, hostName);
      return this.getSnapshot();
    }

    joinPlayer(peerId, name) {
      if (this.players.size >= this.maxPlayers && !this.players.has(peerId)) return false;
      this.players.set(peerId, { peerId: peerId, name: String(name || "Player"), ready: false });
      return true;
    }

    leavePlayer(peerId) {
      this.players.delete(peerId);
      if (peerId === this.hostId) {
        const next = this.players.keys().next();
        this.hostId = next.done ? null : next.value;
      }
    }

    setReady(peerId, ready) {
      const p = this.players.get(peerId);
      if (!p) return false;
      p.ready = Boolean(ready);
      return true;
    }

    canStartMatch() {
      if (this.players.size < 2) return false;
      for (const p of this.players.values()) if (!p.ready) return false;
      return true;
    }

    getSnapshot() {
      return { roomCode: this.roomCode, hostId: this.hostId, players: Array.from(this.players.values()).map(function (p) { return Object.assign({}, p); }) };
    }
  }

  return SwarmLobbyStateManager;
}));
