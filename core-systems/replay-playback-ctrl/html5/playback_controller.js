// Swarm Game Script Library | Replay Playback Controller (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use playback_controller.js alongside timeline_bounds.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  class PlaybackController {
    constructor(totalFrames) {
      this.totalFrames = Math.max(0, totalFrames);
      this.currentFrame = 0;
      this.speed = 1;
      this.paused = false;
      this.cursor = 0;
    }
    seek(frame) {
      this.currentFrame = root.TimelineBounds.clampFrame(frame, this.totalFrames);
      this.cursor = this.currentFrame;
      return this.currentFrame;
    }
    step(dt, fps = 60) {
      if (this.paused || this.totalFrames === 0) return this.currentFrame;
      this.cursor += dt * fps * this.speed;
      this.currentFrame = root.TimelineBounds.clampFrame(Math.floor(this.cursor), this.totalFrames);
      return this.currentFrame;
    }
  }
  root.PlaybackController = PlaybackController;
})(typeof globalThis !== "undefined" ? globalThis : window);
