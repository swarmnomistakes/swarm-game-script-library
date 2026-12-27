// Swarm Game Script Library | First Person Raycast Engine (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include fps_raycaster.js in a browser page or require it in Node.
//   2. Instantiate new SwarmFpsRaycaster({ map }) and call step(input, dt) and render(ctx, w, h).

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmFpsRaycaster = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  const DEFAULT_MAP = [
    [1,1,1,1,1,1,1,1],
    [1,0,0,0,0,0,0,1],
    [1,0,1,0,0,1,0,1],
    [1,0,0,0,0,0,0,1],
    [1,0,0,1,0,0,0,1],
    [1,1,1,1,1,1,1,1]
  ];

  class SwarmFpsRaycaster {
    constructor(options) {
      const cfg = options || {};
      this.map = cfg.map || DEFAULT_MAP;
      this.player = { x: 1.5, y: 1.5, angle: 0, moveSpeed: 3.2, turnSpeed: 2.4 };
      this.fov = Math.PI / 3;
    }

    isWall(gx, gy) {
      const x = Math.floor(gx);
      const y = Math.floor(gy);
      if (y < 0 || y >= this.map.length || x < 0 || x >= this.map[0].length) return true;
      return this.map[y][x] > 0;
    }

    step(input, dt) {
      const stepDt = Math.max(0, Number(dt || 0));
      const inp = input || {};
      this.player.angle += Number(inp.turn || 0) * this.player.turnSpeed * stepDt;
      const forward = Number(inp.forward || 0);
      const strafe = Number(inp.strafe || 0);
      const dx = (Math.cos(this.player.angle) * forward - Math.sin(this.player.angle) * strafe) * this.player.moveSpeed * stepDt;
      const dy = (Math.sin(this.player.angle) * forward + Math.cos(this.player.angle) * strafe) * this.player.moveSpeed * stepDt;
      if (!this.isWall(this.player.x + dx, this.player.y)) this.player.x += dx;
      if (!this.isWall(this.player.x, this.player.y + dy)) this.player.y += dy;
    }

    castRay(rayAngle) {
      const cos = Math.cos(rayAngle);
      const sin = Math.sin(rayAngle);
      for (let d = 0.05; d < 20; d += 0.04) {
        if (this.isWall(this.player.x + cos * d, this.player.y + sin * d)) return d;
      }
      return 20;
    }

    render(ctx, width, height) {
      if (!ctx) return;
      ctx.fillStyle = "#1e293b";
      ctx.fillRect(0, 0, width, height * 0.5);
      ctx.fillStyle = "#334155";
      ctx.fillRect(0, height * 0.5, width, height * 0.5);
      const cols = Math.max(32, Math.floor(width / 4));
      const colW = width / cols;
      for (let i = 0; i < cols; i += 1) {
        const rel = (i / cols - 0.5) * this.fov;
        const dist = Math.max(0.1, this.castRay(this.player.angle + rel) * Math.cos(rel));
        const wallH = Math.min(height, height / dist);
        const shade = Math.max(40, Math.min(220, Math.round(220 / (1 + dist * 0.35))));
        ctx.fillStyle = "rgb(" + shade + "," + Math.round(shade * 0.8) + "," + Math.round(shade * 0.5) + ")";
        ctx.fillRect(i * colW, (height - wallH) * 0.5, colW + 1, wallH);
      }
    }
  }

  return SwarmFpsRaycaster;
}));
