// Swarm Game Script Library | Versioned Save Slot Manager (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include save_slot_manager.js in a script tag or require it in Node.
//   2. Create a manager with new SwarmSaveSlotManager({ namespace: 'my_game', schemaVersion: 1 }).

(function (root, factory) {
  if (typeof module === "object" && module.exports) {
    module.exports = factory();
  } else {
    root.SwarmSaveSlotManager = factory();
  }
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class MemoryStorage {
    constructor() { this._map = new Map(); }
    getItem(k) { return this._map.has(k) ? this._map.get(k) : null; }
    setItem(k, v) { this._map.set(k, String(v)); }
    removeItem(k) { this._map.delete(k); }
  }

  function resolveStorage(customStorage) {
    if (customStorage) return customStorage;
    try {
      if (typeof window !== "undefined" && window.localStorage) {
        const probe = "__swarm_save_probe__";
        window.localStorage.setItem(probe, "1");
        window.localStorage.removeItem(probe);
        return window.localStorage;
      }
    } catch (_err) {
      return new MemoryStorage();
    }
    return new MemoryStorage();
  }

  class SwarmSaveSlotManager {
    constructor(options) {
      const cfg = options || {};
      this.namespace = cfg.namespace || "swarm_game";
      this.maxSlots = Math.max(1, Number(cfg.maxSlots || 3));
      this.schemaVersion = Number(cfg.schemaVersion || 1);
      this.storage = resolveStorage(cfg.storage);
      this.migrators = cfg.migrators || {};
    }

    getKey(slotId) { return this.namespace + ":slot:" + slotId; }
    isValidSlot(slotId) { return Number.isInteger(slotId) && slotId >= 1 && slotId <= this.maxSlots; }

    saveSlot(slotId, payload) {
      if (!this.isValidSlot(slotId)) return false;
      const envelope = {
        schemaVersion: this.schemaVersion,
        savedAt: Date.now(),
        payload: JSON.parse(JSON.stringify(payload || {}))
      };
      try {
        this.storage.setItem(this.getKey(slotId), JSON.stringify(envelope));
        return true;
      } catch (_err) {
        return false;
      }
    }

    loadSlot(slotId, fallback) {
      const fb = fallback ? JSON.parse(JSON.stringify(fallback)) : null;
      if (!this.isValidSlot(slotId)) return fb;
      const raw = this.storage.getItem(this.getKey(slotId));
      if (!raw) return fb;
      try {
        const env = JSON.parse(raw);
        let ver = Number(env.schemaVersion || 0);
        let data = env.payload;
        while (ver < this.schemaVersion && typeof this.migrators[ver] === "function") {
          data = this.migrators[ver](data);
          ver += 1;
        }
        return ver === this.schemaVersion ? data : fb;
      } catch (_err) {
        return fb;
      }
    }

    deleteSlot(slotId) {
      if (!this.isValidSlot(slotId)) return false;
      this.storage.removeItem(this.getKey(slotId));
      return true;
    }

    listSlots() {
      const out = [];
      for (let i = 1; i <= this.maxSlots; i += 1) {
        const raw = this.storage.getItem(this.getKey(i));
        let savedAt = null;
        if (raw) {
          try { savedAt = JSON.parse(raw).savedAt || null; } catch (_e) { savedAt = null; }
        }
        out.push({ slotId: i, exists: Boolean(raw), savedAt: savedAt });
      }
      return out;
    }
  }

  return SwarmSaveSlotManager;
}));
