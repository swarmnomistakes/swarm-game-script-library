# Gemini Script Pack Spec: Swarm Game Script Library

For Google Gemini (swarmnomistakes@gmail.com). Follow this spec exactly when generating baseline game scripts. Packs that break any rule are rejected by `python3 scripts/build_catalog.py --check` and are not imported.

## 1. Delivery

1. Deliver each batch as one zip file dropped into the Google Drive folder **Send-to-Grok**: `swarm-script-pack-YYYYMMDD-NN.zip`.
2. Inside the zip, mirror the repo layout exactly, starting at `genres/` or `core-systems/`.
3. Add a top level `PACK_NOTES.md` in the zip listing every pack path included and anything left unfinished.
4. Never edit `catalog.json` or `schema/d1-seed.sql`. They are generated on import.

## 2. Folder rules

```
genres/<genre-slug>/<engine>/manifest.json
genres/<genre-slug>/<engine>/<script files>
core-systems/<system-slug>/<engine>/manifest.json
core-systems/<system-slug>/<engine>/<script files>
```

1. Genre slugs (exact): `01-platformer-2d`, `02-top-down-rpg`, `03-fps-tps`, `04-tower-defense`, `05-roguelike`, `06-racing`, `07-card-deckbuilder`, `08-puzzle`, `09-survival-crafting`, `10-idle-clicker`, `11-strategy-rts`, `12-multiplayer-lobby`.
2. Core system slugs (exact): `save-load`, `inventory`, `audio-manager`, `input-router`, `state-machine`, `ui-hud`, `ai-behavior-tree`, `ai-pathfinding`, `ai-perception`, `ai-steering`, `audio-ambient`, `audio-mixer-bus`, `audio-sequencer`, `camera-rig`, `combat-hitbox`, `dialogue-graph`, `dialogue-typewriter`, `localization-plural`, `localization-table`, `object-pooling`, `procedural-sfx`, `status-effects`, `net-snapshot-buffer`, `net-delta-compress`, `net-tick-clock`, `net-prediction-buffer`, `proc-bsp-dungeon`, `proc-cellular-cave`, `proc-heightmap-noise`, `proc-wave-collapse`, `vfx-easing-curves`, `vfx-color-ramp`, `vfx-sdf-shapes`, `vfx-spring-damper`, `replay-input-log`, `replay-checksum-hash`, `replay-seeded-rng`, `replay-playback-ctrl`, `sim-pid-controller`, `sim-kalman-1d`, `sim-waypoint-follower`, `sim-sensor-noise`, `dsp-adsr-envelope`, `dsp-biquad-filter`, `dsp-beat-scheduler`, `dsp-limiter-clipper`, `ai-utility-curve`, `ai-goap-planner`, `ai-cooldown-selector`, `ai-blackboard-cache`, `input-buffer-queue`, `input-charge-detector`, `input-chord-matcher`, `input-deadzone-curve`.
3. Engine folder names (exact): `godot`, `unity`, `html5`, `pygame`.
4. One pack per genre (or core system) per engine. If a pack needs more than one file, put all of them in the same engine folder and list every one in `files`.
5. File names: GDScript snake_case `.gd`, Unity PascalCase `.cs` matching the class name, JavaScript snake_case `.js`, Python snake_case `.py`. No spaces, no subfolders inside an engine folder.
6. Do not include binaries, images, audio, editor project files, or placeholder files.

## 3. manifest.json rules

Every engine folder must contain exactly one `manifest.json`, UTF-8, valid JSON.

```json
{
  "id": "tower-defense-godot-wave-spawner",
  "title": "Tower Defense Wave Spawner",
  "summary": "One or two sentences describing what the baseline does.",
  "category": "genre",
  "category_slug": "04-tower-defense",
  "engine": "godot",
  "engine_version": "4.x",
  "language": "gdscript",
  "version": "1.0.0",
  "license": "MIT",
  "status": "baseline",
  "entry": "wave_spawner.gd",
  "files": ["wave_spawner.gd"],
  "dependencies": [],
  "core_systems": ["state-machine"],
  "tags": ["tower defense", "waves", "spawner", "godot", "gdscript"],
  "setup": "Short setup steps for a developer.",
  "author": "Swarm No Mistakes"
}
```

| Field | Rule |
| --- | --- |
| `id` | Required. Unique across the whole library. Lowercase kebab case `^[a-z0-9]+(-[a-z0-9]+)*$`. Pattern: `<genre or system>-<engine>-<short name>`. |
| `title` | Required. Plain English title. |
| `summary` | Required. What it does, no marketing hype, no claims of testing that did not happen. |
| `category` | Required. `genre` under `genres/`, `core` under `core-systems/`. |
| `category_slug` | Required. Must equal the parent folder slug. |
| `engine` | Required. `godot`, `unity`, `html5`, or `pygame`. Must equal the engine folder name. |
| `engine_version` | Recommended. Example `4.x`, `2021.3 LTS or newer`. |
| `language` | Required. `gdscript` for godot, `csharp` for unity, `javascript` for html5, `python` for pygame. |
| `version` | Required. `MAJOR.MINOR.PATCH`, start at `1.0.0`. |
| `license` | Required. Always `MIT`. |
| `status` | `baseline`. Never `inactive` or `deprecated`. |
| `entry` | Required. Main file name, must be listed in `files`, must use the engine extension (`.gd`, `.cs`, `.js`, `.py`). |
| `files` | Required. Every file in the folder except `manifest.json`. Plain file names only. |
| `dependencies` | List of external packages, or `[]`. |
| `core_systems` | List of core system slugs this script connects with, or `[]`. |
| `tags` | Required. Lowercase search words. |
| `setup` | Recommended. How to attach or run it. |
| `author` | `Swarm No Mistakes`. |

## 4. Script header rules

Every script file starts with a header comment naming the library, the script, the engine, the license, and setup steps. Use the language comment style:

```
# Swarm Game Script Library | <Title> (<Engine>, <Language>)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
#   1. ...
```

C# and JavaScript use `//` comments (JavaScript may use a `/* */` block).

## 5. Code quality rules

1. Real, working, complete code. No TODOs standing in for logic, no pseudo code, no truncated files, no `...` placeholders.
2. Self contained baseline: runs or attaches with only the engine itself, unless a dependency is declared in `dependencies`.
3. Clean, readable, commented where the reason is not obvious. Exported or serialized settings for values a developer would tune.
4. Godot: Godot 4 syntax (`CharacterBody2D`, typed variables, `await`), not Godot 3.
5. Unity: C# compatible with Unity 2021.3 LTS and newer. State in `setup` if the legacy Input Manager or the new Input System is used.
6. HTML5: plain JavaScript, no build step, works from a `<script>` tag and is loadable in Node for tests when it has logic.
7. Pygame: Python 3.9+, works with pygame 2 or pygame-ce, and includes a `--smoke-test` mode that runs headless when practical.
8. No copied code from other projects or licenses. Original baselines only.
9. No network calls, analytics, credentials, or telemetry.
10. Marketing text elsewhere in the project avoids dashes; code, file names, slugs, and ids may use hyphens as required by syntax.

## 6. Import checks (run by Grok Bot)

1. Unzip into a staging folder and copy packs into the matching repo folders.
2. `python3 scripts/build_catalog.py --check` must pass with zero errors: required fields, folder and slug match, engine and language match, MIT license, unique ids, listed files exist, no unlisted files, no orphan scripts, Python compiles, brackets balanced.
3. Engine checks: Godot `--headless --check-only --script`, C# compile with the Mono compiler against UnityEngine stubs, `node --check` for JavaScript, `py_compile` plus the smoke test for Pygame.
4. `python3 scripts/build_catalog.py` regenerates `catalog.json` and `schema/d1-seed.sql`.
5. Load `schema/d1-schema.sql` then `schema/d1-seed.sql` into SQLite and confirm zero errors before updating Cloudflare D1.
6. Rejected packs are listed with their errors for Gemini to fix. Nothing is guessed or auto corrected silently.

## 7. Suggested generation order

1. Core systems first (save-load, inventory, audio-manager, input-router, state-machine, ui-hud), one pack per engine.
2. Then each of the 12 genres, one pack per engine, starting with the genre's main controller or game loop.
3. Batch size (mega-pack rule): always deliver work in large batches. Each drop in Send-to-Grok is one single zipped mega-pack containing 100+ scripts or multiple full genre packs, never one file or a small batch at a time, so Grok Bot does not burn usage credits. Grok Bot checks every pack inside the mega-pack on import (section 6).
