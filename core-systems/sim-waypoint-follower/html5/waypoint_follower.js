// Swarm Game Script Library | Kinematic Waypoint Follower (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Load 2D waypoints, optionally configure a lookahead distance, and call step(x, y, heading, speed, dt) to obtain the updated pose and active target.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function wrap(rad) {
    while (rad > Math.PI) rad -= 2 * Math.PI;
    while (rad < -Math.PI) rad += 2 * Math.PI;
    return rad;
  }
  function WaypointFollower(waypoints, arrivalRadius, maxTurnRate, mode, lookaheadDistance) {
    this.waypoints = waypoints ? waypoints.slice() : [];
    this.arrivalRadius = Math.max(0.01, arrivalRadius || 0.5);
    this.maxTurnRate = Math.max(0.01, maxTurnRate || 3.0);
    this.mode = (mode === "loop" || mode === "ping_pong" || mode === "once") ? mode : "loop";
    this.lookaheadDistance = Math.max(0, lookaheadDistance || 0);
    this.index = 0;
    this._direction = 1;
    this.finished = false;
  }
  WaypointFollower.prototype._advance = function () {
    var n = this.waypoints.length;
    if (n <= 1) { if (this.mode === "once") this.finished = true; return; }
    if (this.mode === "loop") this.index = (this.index + 1) % n;
    else if (this.mode === "once") {
      if (this.index + 1 >= n) this.finished = true;
      else this.index += 1;
    } else {
      var nxt = this.index + this._direction;
      if (nxt >= n || nxt < 0) { this._direction *= -1; nxt = this.index + this._direction; }
      this.index = nxt;
    }
  };
  WaypointFollower.prototype.computeLookaheadTarget = function (x, y) {
    var tx = this.waypoints[this.index][0], ty = this.waypoints[this.index][1];
    if (this.lookaheadDistance <= 0) return [tx, ty];
    var dist = Math.hypot(tx - x, ty - y);
    if (dist >= this.lookaheadDistance) return [tx, ty];
    var rem = this.lookaheadDistance - dist;
    var curIdx = this.index, curDir = this._direction, n = this.waypoints.length;
    var ax = tx, ay = ty;
    for (var s = 0; s < n; s += 1) {
      var nxtIdx;
      if (this.mode === "loop") nxtIdx = (curIdx + 1) % n;
      else if (this.mode === "once") { if (curIdx + 1 >= n) return [ax, ay]; nxtIdx = curIdx + 1; }
      else {
        nxtIdx = curIdx + curDir;
        if (nxtIdx >= n || nxtIdx < 0) { curDir *= -1; nxtIdx = curIdx + curDir; }
      }
      var bx = this.waypoints[nxtIdx][0], by = this.waypoints[nxtIdx][1];
      var seg = Math.hypot(bx - ax, by - ay);
      if (seg >= rem && seg > 1e-9) {
        var t = rem / seg;
        return [ax + (bx - ax) * t, ay + (by - ay) * t];
      }
      rem -= seg;
      ax = bx; ay = by; curIdx = nxtIdx;
    }
    return [ax, ay];
  };
  WaypointFollower.prototype.step = function (x, y, heading, speed, dt) {
    var d = Math.max(0, dt || 0);
    function result(px, py, ph, target) {
      return { x: px, y: py, heading: ph, index: this.index, targetIndex: this.index, finished: this.finished || !this.waypoints.length, target: target };
    }
    if (!this.waypoints.length || this.finished) return result.call(this, x, y, heading, [x, y]);
    var wp = this.waypoints[this.index];
    if (dt <= 0) return result.call(this, x, y, heading, [wp[0], wp[1]]);
    if (Math.hypot(wp[0] - x, wp[1] - y) <= this.arrivalRadius) {
      this._advance();
      if (this.finished) return result.call(this, x, y, heading, [wp[0], wp[1]]);
    }
    var target = this.computeLookaheadTarget(x, y);
    var desired = Math.atan2(target[1] - y, target[0] - x);
    var err = wrap(desired - heading);
    var maxDelta = this.maxTurnRate * d;
    var delta = Math.max(-maxDelta, Math.min(maxDelta, err));
    var newHeading = wrap(heading + delta);
    var nx = x + Math.cos(newHeading) * speed * d;
    var ny = y + Math.sin(newHeading) * speed * d;
    if (this.mode === "once" && this.index === this.waypoints.length - 1) {
      var f = this.waypoints[this.index];
      if (Math.hypot(f[0] - nx, f[1] - ny) <= this.arrivalRadius) {
        this.finished = true;
      } else {
        var mx = nx - x, my = ny - y, length2 = mx * mx + my * my;
        if (length2 > 0) {
          var t = Math.max(0, Math.min(1, ((f[0] - x) * mx + (f[1] - y) * my) / length2));
          var cx = x + mx * t, cy = y + my * t;
          if (Math.hypot(f[0] - cx, f[1] - cy) <= this.arrivalRadius) {
            nx = cx; ny = cy; this.finished = true;
          }
        }
      }
      if (this.finished) target = [f[0], f[1]];
    }
    return result.call(this, nx, ny, newHeading, target);
  };
  root.WaypointFollower = WaypointFollower;
  if (typeof module !== "undefined" && module.exports) module.exports = WaypointFollower;
})(typeof globalThis !== "undefined" ? globalThis : this);
