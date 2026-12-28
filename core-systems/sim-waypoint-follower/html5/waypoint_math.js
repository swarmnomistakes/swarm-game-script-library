// Swarm Game Script Library | Kinematic Waypoint Follower Helper (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Load 2D waypoints, optionally configure a lookahead distance, and call step(x, y, heading, speed, dt) to obtain the updated pose and active target.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  var WaypointMath = {
    distance: function (ax, ay, bx, by) {
      return Math.hypot(bx - ax, by - ay);
    },
    wrapAngle: function (rad) {
      while (rad > Math.PI) rad -= 2 * Math.PI;
      while (rad < -Math.PI) rad += 2 * Math.PI;
      return rad;
    },
    signedAngleError: function (currentHeading, targetHeading) {
      return WaypointMath.wrapAngle(targetHeading - currentHeading);
    },
    pathLength: function (points) {
      var total = 0;
      for (var i = 1; i < points.length; i += 1) {
        total += WaypointMath.distance(points[i - 1][0], points[i - 1][1], points[i][0], points[i][1]);
      }
      return total;
    }
  };
  root.WaypointMath = WaypointMath;
  if (typeof module !== "undefined" && module.exports) module.exports = WaypointMath;
})(typeof globalThis !== "undefined" ? globalThis : this);
