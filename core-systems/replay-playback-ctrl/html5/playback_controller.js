// Swarm Game Script Library | Replay Playback Controller (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Browser: load timeline_bounds.js BEFORE playback_controller.js.
// 2. Node/CommonJS: const { PlaybackController } = require('./playback_controller.js'); (resolves ./timeline_bounds.js automatically).

(function (root) {
  "use strict";
  const TimelineBounds = root.TimelineBounds || (typeof require === "function" ? require("./timeline_bounds.js") : null);
  class PlaybackController {
    constructor(totalFrames) {
      this.totalFrames = Math.max(0, totalFrames);
      this.currentFrame = 0;
      this.speed = 1;
      this.paused = false;
      this.cursor = 0;
    }
    seek(frame) {
      this.currentFrame = TimelineBounds.clampFrame(frame, this.totalFrames);
      this.cursor = this.currentFrame;
      return this.currentFrame;
    }
    step(dt, fps = 60) {
      if (this.paused || this.totalFrames === 0) return this.currentFrame;
      const maxFrame = Math.max(0, this.totalFrames - 1);
      this.cursor = Math.max(0, Math.min(maxFrame, this.cursor + dt * fps * this.speed));
      this.currentFrame = TimelineBounds.clampFrame(Math.floor(this.cursor), this.totalFrames);
      return this.currentFrame;
    }
  }
  root.PlaybackController = PlaybackController;
  if (typeof module !== "undefined" && module.exports) module.exports = { PlaybackController };
})(typeof globalThis !== "undefined" ? globalThis : window);
