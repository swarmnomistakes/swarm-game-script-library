/*!
 * Swarm Game Script Library | Sliding Tile Puzzle (HTML5, JavaScript)
 * License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
 *
 * Usage (browser):
 *   <canvas id="puzzle"></canvas>
 *   <script src="sliding_puzzle.js"></script>
 *   <script>SwarmSlidingPuzzle.create(document.getElementById("puzzle"), { size: 4 });</script>
 * Usage (Node, for tests or bots):
 *   const { SlidingPuzzle } = require("./sliding_puzzle.js");
 *
 * Controls: click or tap a tile next to the empty space, arrow keys slide a tile into the space,
 * press R or call shuffle() to start a new solvable board.
 */
(function (root, factory) {
  if (typeof module === "object" && module.exports) {
    module.exports = factory();
  } else {
    root.SwarmSlidingPuzzle = factory();
  }
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  function SlidingPuzzle(size, rng) {
    this.size = Math.max(2, size || 4);
    this.rng = rng || Math.random;
    this.moves = 0;
    this.solved = false;
    this.reset();
  }

  SlidingPuzzle.prototype.reset = function () {
    var n = this.size * this.size;
    this.tiles = [];
    for (var i = 1; i < n; i++) this.tiles.push(i);
    this.tiles.push(0);
    this.moves = 0;
    this.solved = false;
    return this;
  };

  SlidingPuzzle.prototype.emptyIndex = function () {
    return this.tiles.indexOf(0);
  };

  SlidingPuzzle.prototype.neighbors = function (index) {
    var s = this.size;
    var r = Math.floor(index / s);
    var c = index % s;
    var out = [];
    if (r > 0) out.push(index - s);
    if (r < s - 1) out.push(index + s);
    if (c > 0) out.push(index - 1);
    if (c < s - 1) out.push(index + 1);
    return out;
  };

  // Slides the tile at index into the empty space if they are adjacent.
  SlidingPuzzle.prototype.moveTile = function (index) {
    if (this.solved) return false;
    var empty = this.emptyIndex();
    if (this.neighbors(empty).indexOf(index) === -1) return false;
    this.tiles[empty] = this.tiles[index];
    this.tiles[index] = 0;
    this.moves++;
    this.solved = this.isSolved();
    return true;
  };

  // direction is where the empty space moves: "up", "down", "left", "right".
  SlidingPuzzle.prototype.moveEmpty = function (direction) {
    var s = this.size;
    var empty = this.emptyIndex();
    var r = Math.floor(empty / s);
    var c = empty % s;
    var target = -1;
    if (direction === "up" && r > 0) target = empty - s;
    if (direction === "down" && r < s - 1) target = empty + s;
    if (direction === "left" && c > 0) target = empty - 1;
    if (direction === "right" && c < s - 1) target = empty + 1;
    if (target === -1) return false;
    return this.moveTile(target);
  };

  SlidingPuzzle.prototype.isSolved = function () {
    var n = this.tiles.length;
    for (var i = 0; i < n - 1; i++) {
      if (this.tiles[i] !== i + 1) return false;
    }
    return this.tiles[n - 1] === 0;
  };

  // Shuffles by making random legal moves from the solved board, so it is always solvable.
  SlidingPuzzle.prototype.shuffle = function (steps) {
    this.reset();
    var total = steps || this.size * this.size * 20;
    var previous = -1;
    for (var i = 0; i < total; i++) {
      var empty = this.emptyIndex();
      var options = this.neighbors(empty).filter(function (n) { return n !== previous; });
      var pick = options[Math.floor(this.rng() * options.length)];
      previous = empty;
      this.tiles[empty] = this.tiles[pick];
      this.tiles[pick] = 0;
    }
    if (this.isSolved()) return this.shuffle(total);
    this.moves = 0;
    this.solved = false;
    return this;
  };

  function draw(ctx, game, px) {
    var s = game.size;
    var cell = px / s;
    ctx.fillStyle = "#0b1020";
    ctx.fillRect(0, 0, px, px);
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.font = "bold " + Math.floor(cell * 0.4) + "px sans-serif";
    for (var i = 0; i < game.tiles.length; i++) {
      var v = game.tiles[i];
      if (v === 0) continue;
      var x = (i % s) * cell;
      var y = Math.floor(i / s) * cell;
      ctx.fillStyle = "#1f6feb";
      ctx.fillRect(x + 3, y + 3, cell - 6, cell - 6);
      ctx.fillStyle = "#ffffff";
      ctx.fillText(String(v), x + cell / 2, y + cell / 2);
    }
    if (game.solved) {
      ctx.fillStyle = "rgba(0, 0, 0, 0.65)";
      ctx.fillRect(0, px / 2 - cell / 2, px, cell);
      ctx.fillStyle = "#7ee787";
      ctx.fillText("Solved in " + game.moves + " moves", px / 2, px / 2);
    }
  }

  function create(canvas, options) {
    options = options || {};
    var game = new SlidingPuzzle(options.size || 4, options.rng);
    game.shuffle(options.shuffleSteps);
    var px = options.pixels || 400;
    canvas.width = px;
    canvas.height = px;
    canvas.tabIndex = 0;
    var ctx = canvas.getContext("2d");
    var keys = { ArrowUp: "up", ArrowDown: "down", ArrowLeft: "left", ArrowRight: "right" };

    function render() {
      draw(ctx, game, px);
      if (typeof options.onChange === "function") options.onChange(game);
    }

    canvas.addEventListener("pointerdown", function (event) {
      var rect = canvas.getBoundingClientRect();
      var cell = rect.width / game.size;
      var c = Math.floor((event.clientX - rect.left) / cell);
      var r = Math.floor((event.clientY - rect.top) / cell);
      game.moveTile(r * game.size + c);
      canvas.focus();
      render();
    });

    canvas.addEventListener("keydown", function (event) {
      if (keys[event.key]) {
        event.preventDefault();
        game.moveEmpty(keys[event.key]);
        render();
      } else if (event.key === "r" || event.key === "R") {
        game.shuffle(options.shuffleSteps);
        render();
      }
    });

    render();
    return {
      game: game,
      render: render,
      shuffle: function () { game.shuffle(options.shuffleSteps); render(); }
    };
  }

  return { SlidingPuzzle: SlidingPuzzle, create: create };
});
