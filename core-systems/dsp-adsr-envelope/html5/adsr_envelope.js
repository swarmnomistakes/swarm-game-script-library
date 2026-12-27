// Swarm Game Script Library | ADSR Envelope Generator (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Call trigger() on note-on, gateOff() on note-off, and step() once per audio sample to obtain gain in [0, 1].
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function DspAdsrEnvelope(sampleRate, attack, decay, sustain, release) {
    this.sampleRate = Math.max(1, sampleRate || 44100);
    this.attack = Math.max(0.0005, attack === undefined ? 0.01 : attack);
    this.decay = Math.max(0.0005, decay === undefined ? 0.1 : decay);
    this.sustain = Math.max(0, Math.min(1, sustain === undefined ? 0.7 : sustain));
    this.release = Math.max(0.0005, release === undefined ? 0.2 : release);
    this.stage = "idle";
    this.value = 0;
  }
  DspAdsrEnvelope.prototype.trigger = function () { this.stage = "attack"; };
  DspAdsrEnvelope.prototype.gateOff = function () { if (this.stage !== "idle") this.stage = "release"; };
  DspAdsrEnvelope.prototype.step = function () {
    if (this.stage === "idle") { this.value = 0; }
    else if (this.stage === "attack") {
      this.value += 1 / Math.max(1, this.attack * this.sampleRate);
      if (this.value >= 1) { this.value = 1; this.stage = "decay"; }
    } else if (this.stage === "decay") {
      this.value -= (1 - this.sustain) / Math.max(1, this.decay * this.sampleRate);
      if (this.value <= this.sustain) { this.value = this.sustain; this.stage = "sustain"; }
    } else if (this.stage === "sustain") {
      this.value = this.sustain;
    } else if (this.stage === "release") {
      this.value -= 1 / Math.max(1, this.release * this.sampleRate);
      if (this.value <= 0) { this.value = 0; this.stage = "idle"; }
    }
    return this.value;
  };
  root.DspAdsrEnvelope = DspAdsrEnvelope;
  if (typeof module !== "undefined" && module.exports) module.exports = DspAdsrEnvelope;
})(typeof globalThis !== "undefined" ? globalThis : this);
