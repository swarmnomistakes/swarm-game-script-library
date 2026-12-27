// Swarm Game Script Library | Canvas HUD Overlay (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include hud_overlay.js in a browser page or require it in Node.
//   2. Call hud.tick(dt) and hud.draw(ctx, width, height) at the end of your render loop.

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmHudOverlay = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class SwarmHudOverlay {
    constructor(options) {
      const cfg = options || {};
      this.maxHealth = Math.max(1, Number(cfg.maxHealth || 100));
      this.health = this.maxHealth;
      this.score = 0;
      this.paused = false;
      this.toastText = "";
      this.toastTimer = 0;
    }

    setHealth(current, maxVal) {
      if (maxVal && maxVal > 0) this.maxHealth = Number(maxVal);
      this.health = Math.max(0, Math.min(this.maxHealth, Number(current)));
    }
    addScore(delta) { this.score = Math.max(0, this.score + Math.floor(Number(delta || 0))); }
    showToast(text, duration) { this.toastText = String(text || ""); this.toastTimer = Math.max(0.1, Number(duration || 2.0)); }
    togglePause() { this.paused = !this.paused; return this.paused; }

    tick(dt) {
      if (this.toastTimer > 0) {
        this.toastTimer = Math.max(0, this.toastTimer - Number(dt || 0));
        if (this.toastTimer === 0) this.toastText = "";
      }
    }

    draw(ctx, width, height) {
      if (!ctx) return;
      const ratio = this.health / this.maxHealth;
      ctx.save();
      ctx.fillStyle = "rgba(15, 23, 42, 0.78)";
      ctx.fillRect(16, 16, 204, 24);
      ctx.fillStyle = ratio > 0.35 ? "#22c55e" : "#ef4444";
      ctx.fillRect(18, 18, Math.round(200 * ratio), 20);
      ctx.fillStyle = "#f8fafc";
      ctx.font = "bold 16px sans-serif";
      ctx.fillText("Score: " + this.score, 16, 62);
      if (this.toastText) {
        ctx.textAlign = "center";
        ctx.fillStyle = "#fbbf24";
        ctx.fillText(this.toastText, width * 0.5, 40);
      }
      if (this.paused) {
        ctx.fillStyle = "rgba(0, 0, 0, 0.55)";
        ctx.fillRect(0, 0, width, height);
        ctx.textAlign = "center";
        ctx.fillStyle = "#ffffff";
        ctx.font = "bold 32px sans-serif";
        ctx.fillText("PAUSED", width * 0.5, height * 0.5);
      }
      ctx.restore();
    }
  }

  return SwarmHudOverlay;
}));
