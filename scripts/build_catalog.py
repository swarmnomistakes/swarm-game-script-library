#!/usr/bin/env python3
"""Build catalog.json and schema/d1-seed.sql for the Swarm Game Script Library.

Walks genres/ and core-systems/, validates every manifest.json and its script
files, then writes:
  catalog.json         machine readable catalog for the site and AI coding bots
  llms.txt             bot readable index of the library and every script pack
  schema/d1-seed.sql   seed data for the Cloudflare D1 database (no BEGIN/COMMIT
                       and no comments, so it loads in D1 and the D1 Console)

Usage:
  python3 scripts/build_catalog.py            # validate and write outputs
  python3 scripts/build_catalog.py --check    # validate only, write nothing

Exit code 0 on success, 1 when any validation error is found.
Standard library only.
"""
import argparse
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "swarmnomistakes/swarm-game-script-library"
BRANCH = "main"
RAW_BASE = "https://raw.githubusercontent.com/%s/%s/" % (REPO, BRANCH)
SITE = "https://www.swarmnomistakes.com/"

GENRES = [
    ("01-platformer-2d", "2D Platformer", "Side scrolling movement, jumping, hazards, collectibles, and level flow."),
    ("02-top-down-rpg", "Top Down RPG", "Top down movement, stats, dialogue, quests, and tile or free movement worlds."),
    ("03-fps-tps", "FPS and TPS", "First and third person controllers, camera rigs, shooting, and hit detection."),
    ("04-tower-defense", "Tower Defense", "Paths, waves, tower targeting, projectiles, and economy."),
    ("05-roguelike", "Roguelike", "Grid turns, procedural maps, permadeath runs, and item systems."),
    ("06-racing", "Racing", "Vehicle handling, laps, checkpoints, timers, and AI racers."),
    ("07-card-deckbuilder", "Card and Deckbuilder", "Decks, hands, card effects, turns, and reward drafting."),
    ("08-puzzle", "Puzzle", "Boards, matching, sliding, gravity, and solve detection."),
    ("09-survival-crafting", "Survival and Crafting", "Resources, gathering, recipes, hunger, and day cycles."),
    ("10-idle-clicker", "Idle and Clicker", "Click income, generators, upgrades, offline progress, and prestige."),
    ("11-strategy-rts", "Strategy and RTS", "Unit selection, commands, pathfinding, resources, and build orders."),
    ("12-multiplayer-lobby", "Multiplayer Lobby", "Lobby creation, joining, ready states, and session sync hooks."),
]
CORE_SYSTEMS = [
    ("save-load", "Save and Load", "Save slots, serialization, and versioned save data."),
    ("inventory", "Inventory", "Item stacks, slots, equipment, and item databases."),
    ("audio-manager", "Audio Manager", "Music, sound effects, volume buses, and pooling."),
    ("input-router", "Input Router", "Unified keyboard, gamepad, and touch actions."),
    ("state-machine", "State Machine", "Finite state machines for game flow and characters."),
    ("ui-hud", "UI and HUD", "Health bars, menus, counters, and pause screens."),
    ("ai-behavior-tree", "Behavior Tree Runner", "Composite behavior tree node runner (Sequence, Selector, Inverter) paired with a typed key-value Blackboard."),
    ("ai-pathfinding", "Grid A* Pathfinding", "4-direction A* grid pathfinder with Manhattan heuristic and obstacle lookup helper."),
    ("ai-perception", "AI Vision Cone and Threat Memory", "FOV angle/distance perception check paired with a decaying threat memory table."),
    ("ai-steering", "AI Steering Forces", "2D seek, flee, arrive, and separation steering vector helpers for autonomous agents."),
    ("audio-ambient", "Ambient Audio Crossfade Params", "Smooth ambient layer crossfader paired with a noise-free LFO modulation helper."),
    ("audio-mixer-bus", "Audio Mixer Bus and Ducking", "Linear-to-dB gain converter paired with a smooth sidechain/voiceover ducking envelope."),
    ("audio-sequencer", "Audio Step Sequencer", "BPM-locked step sequencer ticker paired with a reusable boolean/velocity pattern track."),
    ("camera-rig", "Camera Follow and Shake Rig", "Smooth damped camera follow math paired with a trauma-based screen shake offset generator."),
    ("combat-hitbox", "Combat Damage and I-Frames", "Typed damage packet calculator with armor mitigation paired with an invulnerability frame timer."),
    ("dialogue-graph", "Branching Dialogue Graph", "Node-based dialogue graph runner with conditional choice filtering and flag evaluation."),
    ("dialogue-typewriter", "Dialogue Typewriter Reveal", "Character-by-character text reveal timer paired with a bounded dialogue transcript log."),
    ("localization-plural", "Localization Plural Rules", "Count-based singular/plural selector paired with a locale code normalizer and RTL hint checker."),
    ("localization-table", "Localization String Table", "Key-based localization lookup with fallback locale resolution and placeholder token formatting."),
    ("object-pooling", "Generic Object Pool", "Reusable object pool with acquire/release helpers and TTL auto-recycle tracking."),
    ("procedural-sfx", "Procedural SFX Envelope and Osc", "ADSR amplitude envelope evaluator paired with pure sine/square/triangle/saw waveform sample builders."),
    ("status-effects", "Status Effect Stacker", "Timed buff/debuff manager supporting stack caps and periodic DOT/HOT tick callbacks."),
    ("net-snapshot-buffer", "Network Snapshot Buffer", "Timestamped circular snapshot buffer with linear state interpolation for smooth remote entity playback."),
    ("net-delta-compress", "Delta State Compressor", "Sparse dictionary delta encoder and decoder that transmits only changed numeric fields above epsilon."),
    ("net-tick-clock", "Fixed Tick Network Clock", "Deterministic fixed-timestep accumulator and drift smoother for lockstep or server-authoritative loops."),
    ("net-prediction-buffer", "Client Prediction Ring Buffer", "Fixed-size input/state ring buffer for client-side prediction and server reconciliation rollbacks."),
    ("proc-bsp-dungeon", "BSP Dungeon Splitter", "Seeded binary space partition generator producing non-overlapping dungeon rooms and L-shaped corridors."),
    ("proc-cellular-cave", "Cellular Automata Cave", "Deterministic cellular automata cave generator with configurable fill ratio and smoothing passes."),
    ("proc-heightmap-noise", "Seeded Heightmap Noise", "Portable value-noise 2D generator with fractal octave blending for terrain heightmaps."),
    ("proc-wave-collapse", "Adjacency Tile Solver", "Lightweight wave-function-collapse inspired tile entropy solver using adjacency constraint sets."),
    ("vfx-easing-curves", "Easing Curve Library", "Standard cubic, quintic, elastic, and bounce easing functions for UI animations and VFX timing."),
    ("vfx-color-ramp", "Multi-Stop Color Ramp", "Linear multi-stop gradient ramp evaluator and color luminance helper for particles and shaders."),
    ("vfx-sdf-shapes", "2D SDF Shape Math", "Signed distance field primitives (circle, box, rounded box) plus polynomial smooth union."),
    ("vfx-spring-damper", "Critical Spring Damper", "Analytical critically damped spring interpolator for smooth UI motion, camera follow, and hit recoil."),
    ("replay-input-log", "Replay Input Logger", "Frame-indexed input recorder with run-length encoding for compact deterministic replays."),
    ("replay-checksum-hash", "Deterministic State Checksum", "FNV-1a 32-bit simulation state checksum hasher for replay desync detection across runs."),
    ("replay-seeded-rng", "Deterministic Seeded PRNG", "Portable 32-bit LCG deterministic random generator with exact state snapshot save and restore."),
    ("replay-playback-ctrl", "Replay Playback Controller", "Fixed-step replay scrubber supporting pause, variable speed scaling, and bounded frame seeking."),
    ("sim-pid-controller", "PID Controller", "Closed-loop proportional-integral-derivative controller with anti-windup clamping, derivative-on-measurement filtering, and setpoint ramping for simulation and robotics control."),
    ("sim-kalman-1d", "Kalman 1D Filter", "Scalar Kalman filter estimating smooth state values from noisy measurements with process/measurement variance tuning and innovation residual tracking."),
    ("sim-waypoint-follower", "Kinematic Waypoint Follower", "Pure-pursuit style 2D waypoint follower with lookahead distance, arrival tolerance, loop or ping-pong routing, and turn-rate clamping."),
    ("sim-sensor-noise", "Sensor Noise Emulator", "Deterministic seeded sensor noise emulator applying Gaussian jitter, bias drift, dropouts, quantization steps, and hard range clamps."),
    ("dsp-adsr-envelope", "ADSR Envelope Generator", "Sample-accurate attack-decay-sustain-release envelope generator with linear or exponential curves, smooth retriggering, and gate-off release from the current level."),
    ("dsp-biquad-filter", "Biquad Filter Math", "Transposed Direct Form II RBJ biquad filter supporting lowpass, highpass, bandpass, and notch coefficient calculation and sample filtering."),
    ("dsp-beat-scheduler", "Beat Grid Scheduler", "Musical beat grid scheduler converting BPM, swing ratio, and PPQ resolution into lookahead quantized trigger events."),
    ("dsp-limiter-clipper", "Limiter and Soft Clipper", "Peak limiter with attack/release envelope, soft-knee hyperbolic tangent and cubic saturation clippers, and dBFS peak/RMS metering."),
    ("ai-utility-curve", "Utility Curve Evaluator", "Normalized response curve evaluator supporting linear, quadratic, exponential, logistic, inverse, and step curves with compensated multiplicative action scoring."),
    ("ai-goap-planner", "GOAP Mini Planner", "Deterministic Goal-Oriented Action Planning uniform-cost (Dijkstra) solver finding lowest-cost action sequences from current world flags to desired goal states."),
    ("ai-cooldown-selector", "Cooldown Weighted Selector", "Seeded deterministic selector combining dynamic weights, per-option cooldown timers, repeat-decay penalties, and eligibility predicates."),
    ("ai-blackboard-cache", "Blackboard State Cache", "Scoped key-value AI blackboard with per-key TTL expiration, dirty-key change tracking, numeric counters, and plain dictionary snapshot export."),
    ("input-buffer-queue", "Coyote and Input Buffer Queue", "Fixed-window action input buffer paired with coyote-time grace tracking for responsive jump, dash, and attack frame consumption."),
    ("input-charge-detector", "Directional Charge Detector", "Directional hold-and-release charge detector with 8-way sector quantization, neutral cancel grace window, and ready release buffer."),
    ("input-chord-matcher", "Chord Combo Matcher", "Multi-button simultaneous chord and ordered sequence combo matcher with tolerance windows, longest-match priority, and per-combo cooldowns."),
    ("input-deadzone-curve", "Analog Deadzone Curve", "Radial and axial analog stick deadzone processor with outer saturation clamping, sensitivity exponent curves, slew-rate smoothing, and digital threshold flags."),
]
ENGINES = {
    "godot": {"name": "Godot", "language": "gdscript", "ext": ".gd"},
    "unity": {"name": "Unity", "language": "csharp", "ext": ".cs"},
    "html5": {"name": "HTML5", "language": "javascript", "ext": ".js"},
    "pygame": {"name": "Python Pygame", "language": "python", "ext": ".py"},
}
REQUIRED = ["id", "title", "summary", "category", "category_slug", "engine", "language",
            "version", "license", "entry", "files", "tags"]
ID_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
TAG_RE = re.compile(r"^[a-z0-9][a-z0-9 +#.]*$")
VERSION_RE = re.compile(r"^\d+\.\d+\.\d+$")
INACTIVE_MARKERS = ("inactive", "deprecated", "do not use")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def sql_str(value):
    if value is None:
        return "NULL"
    if isinstance(value, bool):
        return "1" if value else "0"
    if isinstance(value, int):
        return str(value)
    return "'" + str(value).replace("'", "''") + "'"


def check_syntax(path, errors, rel):
    suffix = path.suffix.lower()
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        errors.append("%s: not valid UTF-8" % rel)
        return
    if not text.strip():
        errors.append("%s: file is empty" % rel)
        return
    if "Swarm" not in text[:1500]:
        errors.append("%s: missing Swarm header comment in the first lines" % rel)
    if suffix == ".py":
        try:
            compile(text, str(path), "exec")
        except SyntaxError as e:
            errors.append("%s: Python syntax error line %s: %s" % (rel, e.lineno, e.msg))
    elif suffix == ".json":
        try:
            json.loads(text)
        except ValueError as e:
            errors.append("%s: invalid JSON: %s" % (rel, e))
    elif suffix in (".js", ".cs", ".gd", ".ts"):
        pairs = {")": "(", "]": "[", "}": "{"}
        stack = []
        for ch in text:
            if ch in "([{":
                stack.append(ch)
            elif ch in pairs:
                if not stack or stack.pop() != pairs[ch]:
                    errors.append("%s: unbalanced brackets" % rel)
                    break
        else:
            if stack:
                errors.append("%s: unbalanced brackets" % rel)


def validate_manifest(mpath, errors):
    rel_manifest = mpath.relative_to(ROOT).as_posix()
    pack_dir = mpath.parent
    parts = pack_dir.relative_to(ROOT).parts  # e.g. ('genres', '01-platformer-2d', 'godot')
    try:
        m = json.loads(mpath.read_text(encoding="utf-8"))
    except ValueError as e:
        errors.append("%s: invalid JSON: %s" % (rel_manifest, e))
        return None
    if not isinstance(m, dict):
        errors.append("%s: manifest must be a JSON object" % rel_manifest)
        return None
    before = len(errors)
    for key in REQUIRED:
        if key not in m or m[key] in ("", None, []):
            errors.append("%s: missing required field '%s'" % (rel_manifest, key))
    if len(errors) > before:
        return None

    if not ID_RE.match(str(m["id"])):
        errors.append("%s: id must be lowercase kebab case" % rel_manifest)
    if len(parts) != 3:
        errors.append("%s: pack must live at <genres|core-systems>/<slug>/<engine>/manifest.json" % rel_manifest)
        return None
    top, slug, engine_dir = parts
    expected_category = "genre" if top == "genres" else "core"
    if m["category"] != expected_category:
        errors.append("%s: category must be '%s'" % (rel_manifest, expected_category))
    if m["category_slug"] != slug:
        errors.append("%s: category_slug '%s' does not match folder '%s'" % (rel_manifest, m["category_slug"], slug))
    valid_slugs = [g[0] for g in GENRES] if top == "genres" else [c[0] for c in CORE_SYSTEMS]
    if slug not in valid_slugs:
        errors.append("%s: unknown folder '%s'" % (rel_manifest, slug))
    if m["engine"] not in ENGINES:
        errors.append("%s: engine must be one of %s" % (rel_manifest, ", ".join(sorted(ENGINES))))
        return None
    if engine_dir != m["engine"]:
        errors.append("%s: engine folder '%s' does not match engine '%s'" % (rel_manifest, engine_dir, m["engine"]))
    if m["language"] != ENGINES[m["engine"]]["language"]:
        errors.append("%s: language '%s' does not match engine '%s'" % (rel_manifest, m["language"], m["engine"]))
    if m["license"] != "MIT":
        errors.append("%s: license must be MIT" % rel_manifest)
    if not VERSION_RE.match(str(m["version"])):
        errors.append("%s: version must look like 1.0.0" % rel_manifest)
    if any(marker in (str(m["title"]) + " " + str(m.get("status", ""))).lower() for marker in INACTIVE_MARKERS):
        errors.append("%s: inactive or deprecated pack must not be cataloged" % rel_manifest)

    files = m["files"]
    if not isinstance(files, list) or not all(isinstance(f, str) for f in files):
        errors.append("%s: files must be a list of file names" % rel_manifest)
        return None
    if m["entry"] not in files:
        errors.append("%s: entry '%s' is not listed in files" % (rel_manifest, m["entry"]))
    tags = m["tags"]
    if not isinstance(tags, list) or not all(isinstance(t, str) and TAG_RE.match(t) for t in tags):
        errors.append("%s: tags must be a list of lowercase strings" % rel_manifest)
    for key in ("dependencies", "core_systems"):
        if key in m and not isinstance(m[key], list):
            errors.append("%s: %s must be a list" % (rel_manifest, key))
    core_ids = [c[0] for c in CORE_SYSTEMS]
    for cs in m.get("core_systems", []) or []:
        if cs not in core_ids:
            errors.append("%s: unknown core system '%s'" % (rel_manifest, cs))

    size = 0
    hasher = hashlib.sha256()
    for fname in files:
        if "/" in fname or "\\" in fname or fname.startswith("."):
            errors.append("%s: file '%s' must be a plain file name in the pack folder" % (rel_manifest, fname))
            continue
        fpath = pack_dir / fname
        frel = fpath.relative_to(ROOT).as_posix()
        if not fpath.is_file():
            errors.append("%s: listed file '%s' does not exist" % (rel_manifest, fname))
            continue
        check_syntax(fpath, errors, frel)
        size += fpath.stat().st_size
        hasher.update(fname.encode("utf-8"))
        hasher.update(fpath.read_bytes())
    entry_ext = ENGINES[m["engine"]]["ext"]
    if not str(m["entry"]).endswith(entry_ext):
        errors.append("%s: entry should end with %s for engine %s" % (rel_manifest, entry_ext, m["engine"]))

    listed = set(files) | {"manifest.json"}
    for extra in sorted(pack_dir.iterdir()):
        if extra.is_file() and extra.name not in listed and not extra.name.startswith("."):
            errors.append("%s: file '%s' exists but is not listed in files" % (rel_manifest, extra.name))

    if len(errors) > before:
        return None

    folder = pack_dir.relative_to(ROOT).as_posix()
    return {
        "id": m["id"],
        "title": m["title"],
        "summary": m["summary"],
        "category": m["category"],
        "category_slug": slug,
        "engine": m["engine"],
        "engine_version": m.get("engine_version", ""),
        "language": m["language"],
        "version": m["version"],
        "license": m["license"],
        "status": m.get("status", "baseline"),
        "path": folder,
        "manifest_path": rel_manifest,
        "entry_path": folder + "/" + m["entry"],
        "raw_url": RAW_BASE + folder + "/" + m["entry"],
        "files": [{"path": folder + "/" + f, "raw_url": RAW_BASE + folder + "/" + f} for f in files],
        "dependencies": m.get("dependencies", []) or [],
        "core_systems": m.get("core_systems", []) or [],
        "tags": sorted(set(tags)),
        "setup": m.get("setup", ""),
        "sha256": hasher.hexdigest(),
        "size_bytes": size,
    }


def find_orphan_scripts(manifest_dirs, errors):
    exts = {e["ext"] for e in ENGINES.values()} | {".ts", ".html"}
    for top in ("genres", "core-systems"):
        base = ROOT / top
        if not base.is_dir():
            errors.append("missing folder: %s/" % top)
            continue
        for f in sorted(base.rglob("*")):
            if f.is_file() and f.suffix.lower() in exts and f.parent not in manifest_dirs:
                errors.append("%s: script file has no manifest.json in its folder" % f.relative_to(ROOT).as_posix())


def build_seed(scripts, generated):
    # Cloudflare D1 rejects BEGIN TRANSACTION / COMMIT, and the D1 Console can
    # choke on "--" comments when pasting, so the seed is plain statements only.
    # Load schema/d1-schema.sql before this file.
    out = ["PRAGMA foreign_keys = ON;",
           "DELETE FROM script_tags;",
           "DELETE FROM scripts;",
           "DELETE FROM engines;",
           "DELETE FROM genres;",
           "DELETE FROM core_systems;",
           "DELETE FROM library_meta;"]
    for i, (slug, name, desc) in enumerate(GENRES, start=1):
        out.append("INSERT INTO genres (id, name, description, sort_order) VALUES (%s, %s, %s, %d);"
                   % (sql_str(slug), sql_str(name), sql_str(desc), i))
    for slug, name, desc in CORE_SYSTEMS:
        out.append("INSERT INTO core_systems (id, name, description) VALUES (%s, %s, %s);"
                   % (sql_str(slug), sql_str(name), sql_str(desc)))
    for eid, e in ENGINES.items():
        out.append("INSERT INTO engines (id, name, language, file_extension) VALUES (%s, %s, %s, %s);"
                   % (sql_str(eid), sql_str(e["name"]), sql_str(e["language"]), sql_str(e["ext"])))
    for s in scripts:
        genre_id = s["category_slug"] if s["category"] == "genre" else None
        core_id = s["category_slug"] if s["category"] == "core" else None
        cols = ["id", "title", "summary", "category", "category_slug", "genre_id", "core_system_id",
                "engine_id", "engine_version", "language", "version", "license", "status", "path",
                "entry_path", "files_json", "dependencies", "core_systems", "tags_text", "setup",
                "sha256", "size_bytes"]
        vals = [s["id"], s["title"], s["summary"], s["category"], s["category_slug"], genre_id, core_id,
                s["engine"], s["engine_version"], s["language"], s["version"], s["license"], s["status"],
                s["path"], s["entry_path"], json.dumps([f["path"] for f in s["files"]]),
                json.dumps(s["dependencies"]), json.dumps(s["core_systems"]), " ".join(s["tags"]),
                s["setup"], s["sha256"], s["size_bytes"]]
        out.append("INSERT INTO scripts (%s) VALUES (%s);" % (", ".join(cols), ", ".join(sql_str(v) for v in vals)))
        for t in s["tags"]:
            out.append("INSERT INTO script_tags (script_id, tag) VALUES (%s, %s);" % (sql_str(s["id"]), sql_str(t)))
    meta = {
        "name": "Swarm Game Script Library",
        "site": SITE,
        "license": "MIT",
        "raw_base": RAW_BASE,
        "generated_at": generated,
        "script_count": str(len(scripts)),
    }
    for k, v in meta.items():
        out.append("INSERT INTO library_meta (key, value) VALUES (%s, %s);" % (sql_str(k), sql_str(v)))
    return "\n".join(out) + "\n"


ENGINE_LABELS = {
    "godot": "Godot 4",
    "unity": "Unity C#",
    "html5": "HTML5 JavaScript",
    "pygame": "Python Pygame",
}


def build_llms(scripts):
    lines = [
        "# Swarm Game Script Library",
        "",
        "> Free modular game scripts and genre baselines for indie developers and AI coding bots. MIT License. By Swarm No Mistakes: " + SITE,
        "",
        "## How to use this repo as a bot",
        "",
        "1. Fetch the catalog: " + RAW_BASE + "catalog.json",
        "2. In catalog.json, filter \"scripts\" by \"category_slug\" (genre or core system) and \"engine\" (godot, unity, html5, pygame).",
        "3. Fetch the script from its \"raw_url\" (or each entry in \"files\"). Use it as the project baseline, then extend it.",
        "4. Read \"setup\", \"dependencies\", and \"core_systems\" on the script entry before integrating.",
        "5. If a genre has \"script_count\": 0, no baseline exists yet. Do not invent a library path; build from the closest core system or say the baseline is not available.",
        "",
        "## Raw base URL",
        "",
        RAW_BASE,
        "",
        "## Layout",
        "",
        "- genres/<NN-genre>/<engine>/manifest.json plus script files",
        "- core-systems/<system>/<engine>/manifest.json plus script files",
        "- catalog.json: generated index of every genre, core system, engine, and script pack",
        "- schema/d1-schema.sql and schema/d1-seed.sql: Cloudflare D1 (SQLite) index with FTS5 search",
        "- GEMINI_SCRIPT_PACK_SPEC.md: rules for adding new script packs",
        "",
        "## Genres",
        "",
    ]
    lines += ["- genres/%s: %s" % (slug, name) for slug, name, _ in GENRES]
    lines += ["", "## Core systems", ""]
    lines += ["- core-systems/%s" % slug for slug, _, _ in CORE_SYSTEMS]
    lines += ["", "## Engines", ""]
    lines += ["- %s: %s, %s" % (eid, {"godot": "GDScript", "unity": "C#", "html5": "JavaScript", "pygame": "Python"}[eid], e["ext"])
              for eid, e in ENGINES.items()]
    lines += ["", "## Starter baselines", ""]
    if scripts:
        for sc in scripts:
            label = ENGINE_LABELS.get(sc["engine"], sc["engine"])
            lines.append("- [%s (%s)](%s)" % (sc["title"], label, RAW_BASE + sc["entry_path"]))
    else:
        lines.append("- No script packs yet.")
    lines += ["", "## Optional", "",
              "- [README](" + RAW_BASE + "README.md)",
              "- [LICENSE](" + RAW_BASE + "LICENSE)",
              ""]
    return "\n".join(lines)


def previous_generated_at():
    """Reuse the stored generated_at when nothing else changed, so rebuilds are
    deterministic and CI does not commit timestamp-only changes."""
    try:
        old = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
        return old.get("generated_at")
    except (OSError, ValueError):
        return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="validate only, do not write outputs")
    args = ap.parse_args()

    errors = []
    for slug, _, _ in GENRES:
        if not (ROOT / "genres" / slug).is_dir():
            errors.append("missing genre folder: genres/%s" % slug)
    for slug, _, _ in CORE_SYSTEMS:
        if not (ROOT / "core-systems" / slug).is_dir():
            errors.append("missing core system folder: core-systems/%s" % slug)

    manifests = []
    for top in ("genres", "core-systems"):
        base = ROOT / top
        if base.is_dir():
            manifests.extend(sorted(base.rglob("manifest.json")))
    find_orphan_scripts({m.parent for m in manifests}, errors)

    scripts = []
    seen = {}
    for mp in manifests:
        s = validate_manifest(mp, errors)
        if s is None:
            continue
        if s["id"] in seen:
            errors.append("%s: duplicate id '%s' (also in %s)" % (s["manifest_path"], s["id"], seen[s["id"]]))
            continue
        seen[s["id"]] = s["manifest_path"]
        scripts.append(s)
    scripts.sort(key=lambda s: (s["category"] != "genre", s["category_slug"], s["engine"], s["id"]))

    if errors:
        print("build_catalog: %d error(s)" % len(errors))
        for e in errors:
            print("  - " + e)
        return 1

    by_genre = {g[0]: 0 for g in GENRES}
    by_core = {c[0]: 0 for c in CORE_SYSTEMS}
    by_engine = {e: 0 for e in ENGINES}
    for s in scripts:
        (by_genre if s["category"] == "genre" else by_core)[s["category_slug"]] += 1
        by_engine[s["engine"]] += 1

    generated = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat()
    catalog = {
        "name": "Swarm Game Script Library",
        "description": "Free modular game scripts and genre baselines for indie developers and AI coding bots.",
        "site": SITE,
        "repository": "https://github.com/" + REPO,
        "raw_base": RAW_BASE,
        "license": "MIT",
        "generated_at": generated,
        "counts": {"scripts": len(scripts), "genres": len(GENRES), "core_systems": len(CORE_SYSTEMS),
                   "by_engine": by_engine},
        "engines": [dict(id=k, **v) for k, v in ENGINES.items()],
        "genres": [{"id": g[0], "name": g[1], "description": g[2], "path": "genres/" + g[0],
                    "script_count": by_genre[g[0]]} for g in GENRES],
        "core_systems": [{"id": c[0], "name": c[1], "description": c[2], "path": "core-systems/" + c[0],
                          "script_count": by_core[c[0]]} for c in CORE_SYSTEMS],
        "scripts": scripts,
    }

    if args.check:
        print("build_catalog: check ok, %d manifest(s), %d script pack(s)" % (len(manifests), len(scripts)))
        return 0

    prev = previous_generated_at()
    if prev:
        catalog_prev = dict(catalog, generated_at=prev)
        try:
            old_catalog = (ROOT / "catalog.json").read_text(encoding="utf-8")
        except OSError:
            old_catalog = ""
        if json.dumps(catalog_prev, indent=2) + "\n" == old_catalog:
            generated = prev
            catalog["generated_at"] = prev

    (ROOT / "catalog.json").write_text(json.dumps(catalog, indent=2) + "\n", encoding="utf-8")
    (ROOT / "llms.txt").write_text(build_llms(scripts), encoding="utf-8")
    (ROOT / "schema").mkdir(exist_ok=True)
    (ROOT / "schema" / "d1-seed.sql").write_text(build_seed(scripts, generated), encoding="utf-8")
    print("build_catalog: ok, %d script pack(s) across %d genre(s) and %d core system(s)"
          % (len(scripts), sum(1 for v in by_genre.values() if v), sum(1 for v in by_core.values() if v)))
    print("  wrote catalog.json")
    print("  wrote llms.txt")
    print("  wrote schema/d1-seed.sql")
    return 0


if __name__ == "__main__":
    sys.exit(main())
