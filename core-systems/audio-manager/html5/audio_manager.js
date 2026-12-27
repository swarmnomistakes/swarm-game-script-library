// Swarm Game Script Library | Web Audio Synth and Bus Manager (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include audio_manager.js in a browser page or require it in Node.
//   2. Call audio.unlock() on first user gesture, then audio.playTone({ freq: 440, duration: 0.12 }).

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmAudioManager = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class SwarmAudioManager {
    constructor(options) {
      const cfg = options || {};
      this.masterVolume = cfg.masterVolume !== undefined ? Number(cfg.masterVolume) : 0.8;
      this.sfxVolume = cfg.sfxVolume !== undefined ? Number(cfg.sfxVolume) : 0.9;
      this.muted = Boolean(cfg.muted);
      this.ctx = null;
      this.masterGain = null;
    }

    unlock() {
      if (typeof window === "undefined") return false;
      const AudioCtx = window.AudioContext || window.webkitAudioContext;
      if (!AudioCtx) return false;
      if (!this.ctx) {
        this.ctx = new AudioCtx();
        this.masterGain = this.ctx.createGain();
        this.masterGain.connect(this.ctx.destination);
        this._syncGain();
      }
      if (this.ctx.state === "suspended") this.ctx.resume();
      return true;
    }

    _syncGain() {
      if (!this.masterGain || !this.ctx) return;
      this.masterGain.gain.setValueAtTime(this.muted ? 0 : Math.max(0, Math.min(1, this.masterVolume)), this.ctx.currentTime);
    }

    setMasterVolume(value) { this.masterVolume = Math.max(0, Math.min(1, Number(value))); this._syncGain(); }
    setMuted(muted) { this.muted = Boolean(muted); this._syncGain(); }

    playTone(params) {
      const p = params || {};
      if (this.muted) return false;
      if (!this.ctx && !this.unlock()) return false;
      const now = this.ctx.currentTime;
      const duration = Math.max(0.02, Number(p.duration || 0.12));
      const osc = this.ctx.createOscillator();
      const gain = this.ctx.createGain();
      osc.type = p.type || "triangle";
      osc.frequency.setValueAtTime(Number(p.freq || 440), now);
      if (p.endFreq) osc.frequency.exponentialRampToValueAtTime(Math.max(20, Number(p.endFreq)), now + duration);
      const peak = Math.max(0.001, Math.min(1, Number(p.volume || 0.3) * this.sfxVolume));
      gain.gain.setValueAtTime(peak, now);
      gain.gain.exponentialRampToValueAtTime(0.0001, now + duration);
      osc.connect(gain);
      gain.connect(this.masterGain);
      osc.start(now);
      osc.stop(now + duration);
      return true;
    }
  }

  return SwarmAudioManager;
}));
