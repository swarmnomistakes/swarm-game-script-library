// Swarm Game Script Library | Kinematic Waypoint Follower (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Load 2D waypoints and call step(x, y, heading, speed, dt) to obtain updated pose and active target.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function wrap(rad) {
    while (rad > Math.PI) rad -= 2 * Math.PI;
    while (rad < -Math.PI) rad += 2 * Math.PI;
    return rad;
  }
  function WaypointFollower(waypoints, arrivalRadius, maxTurnRate, mode) {
    this.waypoints = waypoints ? waypoints.slice() : [];
    this.arrivalRadius = Math.max(0.01, arrivalRadius || 0.5);
    this.maxTurnRate = Math.max(0.01, maxTurnRate || 3.0);
    this.mode = (mode === "loop" || mode === "ping_pong" || mode === "once") ? mode : "loop";
    this.index = 0;
    this._direction = 1;
    this.finished = false;
  }
  WaypointFollower.prototype._advance = function () {
    var n = this.waypoints.length;
    if (n <= 1) { this.finished = true; return; }
    if (this.mode === "loop") {
      this.index = (this.index + 1) % n;
    } else if (this.mode === "ping_pong") {
      var nxt = this.index + this._direction;
      if (nxt >= n || nxt < 0) { this._direction *= -1; nxt = this.index + this._direction; }
      this.index = nxt;
    } else if (this.index + 1 < n) {
      this.index += 1;
    } else {
      this.finished = true;
    }
  };
  WaypointFollower.prototype.step = function (x, y, heading, speed, dt) {
    if (!this.waypoints.length || this.finished || dt <= 0) {
      return { x: x, y: y, heading: heading, targetIndex: this.index, finished: this.finished };
    }
    var t = this.waypoints[this.index];
    if (Math.hypot(t[0] - x, t[1] - y) <= this.arrivalRadius) {
      this._advance();
      t = this.waypoints[this.index];
    }
    var desired = Math.atan2(t[1] - y, t[0] - x);
    var err = wrap(desired - heading);
    var maxStep = this.maxTurnRate * dt;
    var delta = Math.max(-maxStep, Math.min(maxStep, err));
    var newHeading = wrap(heading + delta);
    return {
      x: x + Math.cos(newHeading) * speed * dt,
      y: y + Math.sin(newHeading) * speed * dt,
      heading: newHeading,
      targetIndex: this.index,
      finished: this.finished
    };
  };
  root.WaypointFollower = WaypointFollower;
  if (typeof module !== "undefined" && module.exports) module.exports = WaypointFollower;
})(typeof globalThis !== "undefined" ? globalThis : this);
