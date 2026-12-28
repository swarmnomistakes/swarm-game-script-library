// Swarm Game Script Library | Combat Damage and I-Frames (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use damage_calculator.js alongside iframe_timer.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  const DamageType = { PHYSICAL: "physical", FIRE: "fire", ICE: "ice", TRUE: "true" };
  function createDamagePacket(amount, type = DamageType.PHYSICAL, critMult = 1, sourceId = "") {
    return { amount, type, critMult, sourceId };
  }
  function computeDamage(raw, armor = 0, critMult = 1) {
    if (raw <= 0) return 0;
    const scaled = raw * Math.max(1, critMult);
    return Math.max(1, scaled * (100 / (100 + Math.max(0, armor))));
  }
  function computePacket(packet, armor = 0, resistances = {}) {
    if (!packet || packet.amount <= 0) return 0;
    const type = packet.type || DamageType.PHYSICAL;
    const crit = packet.critMult ?? 1;
    if (type === DamageType.TRUE) return Math.max(1, packet.amount * Math.max(1, crit));
    const base = computeDamage(packet.amount, type === DamageType.PHYSICAL ? armor : 0, crit);
    const resist = Math.max(-1, Math.min(0.9, Number(resistances[type] || 0)));
    return Math.max(1, base * (1 - resist));
  }
  root.SwarmDamageCalculator = { DamageType, createDamagePacket, computeDamage, computePacket };
  if (typeof module !== "undefined" && module.exports) {
    module.exports = { DamageType, createDamagePacket, computeDamage, computePacket };
  }
})(typeof globalThis !== "undefined" ? globalThis : this);
