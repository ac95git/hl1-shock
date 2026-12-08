# CLAUDE.md

Index of project documentation. Read the linked file when a task touches its area — this file is only a map.

## What this is

A Half-Life GoldSrc mod based on [TWHL's Half-Life Updated](https://github.com/twhl-community/halflife-updated), with custom gameplay systems added on top (player skill tree, VGUI inventory). C++17, VGUI1, Visual Studio 2019/2022 on Windows, Makefiles on Linux.

The mod is built around seven gameplay pillars — exploration, enhanced combat, custom items, skill trees, inventory management, stealth, puzzles. [docs/design/PILLARS.md](docs/design/PILLARS.md) tracks what each one actually does today; read it before proposing feature work, and [docs/design/ROADMAP.md](docs/design/ROADMAP.md) for what is intended and unbuilt.

## Two agents, one repo

Work happens from two surfaces, and either may pick up where the other left off — the docs here are the handoff, so both read and write them the same way.

- **The CLI agent** (Claude Code in a terminal on this machine) — the default for code, builds, commits and the scripted pipelines.
- **The desktop agent** (the Claude desktop app, Cowork) — used when a session needs **connectors**. Sessions there are also attached to the claude.ai project *hl-shock*.

**Both talk to the Blender MCP** since 2026-09-18 (the CLI too, once `/mcp` shows `blender` connected): the live Blender 5.2 on this machine, for inspecting a scene, running `bpy` against it and taking screenshots of it. See [docs/workflow/MODEL_WORKFLOW.md](docs/workflow/MODEL_WORKFLOW_ag.md#the-blender-mcp-desktop-agent) for what the MCP is for and what it is not. Blender tutoring sessions run from either surface.

The desktop agent reaches this folder through a bridge: a shell on this machine when it starts, otherwise by copying files up to its cloud workspace and writing them back. When that shell is unavailable it cannot build, run scripts or commit — it says so and leaves those to the CLI agent.

## Hand-made art: the rule

Settled 2026-09-18, in a grill on the art workflow. **What Andrei makes by hand is a source file under `D:\Projects\halflife\hl-materials`, in a tier of its own that no agent or script ever writes into.** A script turns it into what ships; the repo holds the shipped file and the spec. [docs/debt/ART_DEBT.md](docs/debt/ART_DEBT.md) is the request queue for all of it.

| He makes | Where it lives | The script | Ships as |
| --- | --- | --- | --- |
| A model: `.blend`, his own SMD exports, `textures/*.png` | `D:\Projects\halflife\hl-materials\models\blender\<name>\`, opened by its `BRIEF.md` | `hl-tools/model/blender/blender_build.py` | `models/*.mdl` |
| A map's layout, iterated as a plan before any `.map` | `maps/<name>.rooms.txt` (in the repo: it is the intent) | `hl-tools/map/greybox.py` | `maps/*.map`, then J.A.C.K. once |
| An icon, greyscale on black | `D:\Projects\halflife\hl-materials\sprites\src\<name>.png` | `hl-tools/sprite/from_png.py` | `sprites/top/*.spr` and its `hud_additions.txt` lines; a weapon's selection pair goes to `sprites/weapon_<name>.txt` |
| A sound, anything FL Studio exports | `D:\Projects\halflife\hl-materials\sounds\src\<engine path>.wav` | `hl-tools/sound/convert.py` | `sound/<path>.wav` |
| A map texture, at final size | `D:\Projects\halflife\hl-materials\textures\wad\<name>.png` | `hl-tools/map/wadpack.py` | `wads/topmod.wad` |

Each workflow doc below has the rules for its tier.

**The agent's own models** (since 2026-12-02, [ADR-0017](docs/adr/0017-the-agent-has-a-modelling-lane-of-its-own.md)):
a headless `bpy` script in `hl-tools/model/agent/<name>.py` is the source, its output is the generated
tier `D:\Projects\halflife\hl-materials\models\agent\<name>\`, and only what Andrei asks for gets made. His tier
is untouched. See [docs/workflow/MODEL_WORKFLOW.md](docs/workflow/MODEL_WORKFLOW_ag.md#the-agents-lane-modelsagentname).

## Tools and materials: two repos beside this one

Split out on 2026-12-02, in a grill (both local git, never pushed):

- **`D:\Projects\halflife\hl-tools`** — every tool and script: `map\`, `model\` (with `blender\`), `sprite\`,
  `sound\`, `archive\` for spent one-shots, and `app\`, the Windows app (Python + pywebview) that hosts
  them as pages — the Map Planner, the WAD Explorer, the Tools catalogue. **Its `README.md` is the
  catalogue**: what each tool does and its usage line. Every machine path is in its `config.toml`;
  no tool hard-codes one. A new tool goes there, under its area, with a row in the README. The history of
  the old `utils/maptool`, `mdltool`, `sprtool` and `sndtool` came with it. Run a tool from this repo's
  root as `python ../hl-tools/<area>/<tool>.py`.
- **`D:\Projects\halflife\hl-materials`** — the art, moved from `E:\CustomAssets`: `models\{blender, smd,
  compiled, decompiled}`, `textures\{wad, skins}`, `sprites\src`, `sounds\{src, library\tf2}`,
  `maps\decompiled`, `renders\` (ignored). LFS for the binaries. Its `README.md` marks the hand-made tier.

The docs here name tools as `hl-tools/<area>/<tool>.py`; the workflow docs still say how the mod is made.

## Agent instructions

| File | Read it when |
| --- | --- |
| [docs/code/00-PROJECT-OVERVIEW.md](docs/code/00-PROJECT-OVERVIEW.md) | Deciding whether a change is in scope, or orienting for the first time |
| [docs/code/01-ARCHITECTURE.md](docs/code/01-ARCHITECTURE.md) | Working out where code belongs — client/server split, directory layout, entity hierarchy |
| [docs/code/02-BUILDING-AND-SETUP.md](docs/code/02-BUILDING-AND-SETUP.md) | Compiling the two DLLs, build flags that must not change, or where a build gets installed |
| [docs/code/04-CUSTOM-FEATURES.md](docs/code/04-CUSTOM-FEATURES.md) | Adding or editing a skill, or linking a skill to a HUD sprite |

Referenced by `00-PROJECT-OVERVIEW.md` but **not yet written**: `10-COMMON-TASKS.md`. Ignore that link until the file exists.

## Docs

**Every doc is two files** (settled 2026-12-03). `<DOC>.md` is Andrei's: the title, a short
description, **Action points** (open work, one line each) and **Agreed** (settled calls not already in
an action point). `<DOC>_ag.md` beside it holds everything agents and tools work from: specs, numbers,
names, paths, procedures, traps. Read the `_ag` before working in its area. When something changes, an
action point or a decision goes in the human file, kept short; the detail goes in the `_ag`. History
is not kept in either: git has it. A link to a section points at whichever file holds the heading.
The exceptions are `docs/adr/`, `docs/tutorials/` (upstream) and `docs/archive/`, one file each.
**`docs/design/GAME_VISION.md` has the lowest priority**: where it conflicts with any other doc, the
other wins.

| File | Read it when |
| --- | --- |
| [CONTEXT.md](CONTEXT.md) | Naming anything in the custom gameplay layer. It is the glossary — match its vocabulary in code, comments, and commits, and add to it when a new term is settled |
| [docs/design/DEMO.md](docs/design/DEMO.md) | Picking what to work on next. The roadmap to the playable demo, chapter 1, grilled 2026-12-06: six maps, 45–60 minutes, the phase 0 grills (the Sample first), M1 playable at greybox-plus before any polish, M2 art. It outranks detail work in any map's doc |
| [docs/design/PILLARS.md](docs/design/PILLARS.md) | Orienting on what the mod is for, or checking what a gameplay system actually does today. Update it in the same commit as a change that moves a pillar |
| [docs/design/ROADMAP.md](docs/design/ROADMAP.md) | Picking what to build next, or proposing a feature — it records everything intended and unbuilt, the two blockers most of it shares, and the open questions. When an entry is built, its content moves to PILLARS.md and the entry is deleted |
| [docs/systems/SKILL_TREE.md](docs/systems/SKILL_TREE.md) | Adding, pricing or placing a Skill — the agreed tree as one reference: seven Routes, every node, the prerequisite structure, the cross-Route links and the reveal gates. The reasoning behind it is in ROADMAP.md's Routes section |
| [docs/systems/SKILL_MAP.md](docs/systems/SKILL_MAP.md) | Placing any node — the 15×15 board cell by cell, every door between regions, the prices from the suit, and the placement rules. `docs/systems/skill_map.csv` is the same grid as data. Settled 2026-09-15, not built |
| [docs/systems/SKILL_PANEL.md](docs/systems/SKILL_PANEL.md) | Drawing or changing the Skill Tree's page — the circuit theme, the header, the gauge strip, the Reset switch, the 1:1 pan, the palette, the frames, the tooltip. Settled 2026-09-15, not built |
| [docs/systems/STATUS_PANEL.md](docs/systems/STATUS_PANEL.md) | Drawing or changing the Inventory Panel's Status tab — the Modules as fixed Slots on a doll of the suit, which stats get a line and how each number is written, and the server message the numbers come from. Settled and built 2026-09-16 |
| [docs/maps/mines1/MINES1.md](docs/maps/mines1/MINES1.md) | Touching `mines1`, the Pit Bottom — what it is, the sequence and gates, every room by tier, and the work list from Andrei's walks. One such file per map from 2026-09-22 |
| [docs/maps/mines1/MINES1_LEFT.md](docs/maps/mines1/MINES1_LEFT.md) | Picking what to do next in `mines1` — the queue of work left, started 2026-12-03: the chapter's missing beats first, the small fixes from the airlock walk, the Crew, the look, the rooms still unshaped. Andrei's own items go under his heading |
| [docs/maps/mines2/MINES2.md](docs/maps/mines2/MINES2.md) | Touching `mines2`, the working mine after `mines1` — the brief grilled 2026-11-22 (teach mining, the blast and the Heart, five side roads), its sketch, and what is open. `shaft1` stays as it was, superseded by it |
| [docs/maps/stealthbench/STEALTHBENCH.md](docs/maps/stealthbench/STEALTHBENCH.md) | Tuning or testing stealth — the bench grilled 2026-12-08: four bays (light lanes, corner search, captain's room, the 5g seam with `stealthbench2`), grunts, quicksave resets, the `setpos` lines and the rows to report against |
| [docs/maps/TEXTURE_THEME.md](docs/maps/TEXTURE_THEME.md) | Making, naming or placing any map texture of the mine — the palette anchored on `-0TNNL_RCK1`, the base band and its exceptions, the `mn_`/`lb_` prefixes every mod texture carries, the old and modern eras, every slot with its placeholder's source. Grilled 2026-12-02; `hl-tools/map/themetex.py` derives the placeholders and checks the rule |
| [docs/workflow/MAP_BRIEF.md](docs/workflow/MAP_BRIEF.md) | Building or editing a map — the toolchain that is already in use and the FGD sync rule. Closed 2026-09-15: the Skill Point economy is a non-issue, and `topmap` is the default test map |
| [docs/workflow/CRAFT_LOG.md](docs/workflow/CRAFT_LOG.md) | Starting any session with Andrei making something by hand — the two skill ladders (mapping on `shaft1`, modelling the weapons), how the agent takes part (steps, read-back, compile; never the building), and one entry per session with what was learned. Started 2026-09-20 |
| [docs/workflow/MAP_WORKFLOW.md](docs/workflow/MAP_WORKFLOW.md) | Making or changing a map — the `.map`-to-install-to-compile loop, the facts that bind it, the tools under `hl-tools/map/`, and what the agent can and cannot do in map work |
| [docs/workflow/JACK.md](docs/workflow/JACK.md) | Telling Andrei which keys to press in J.A.C.K. — the editor's own techniques, one per question asked: face selection, vertex manipulation, cutting an opening into a wall that already exists |
| [docs/maps/PROVING_MAP.md](docs/maps/PROVING_MAP.md) | Looking up GoldSrc unit sizes and editor rules for a first-time mapper. The proving map itself is tested and closed (2026-09-15), a showcase of coworking in mapping; `topmap` is the default test map |
| [docs/monsters/MADDENED.md](docs/monsters/MADDENED.md) | Touching `monster_maddened`, the maddened miner — what he is today (code, model, numbers, placement) and the open questions for his grill. Built and verified 2026-09-19 |
| [docs/monsters/WORKER.md](docs/monsters/WORKER.md) | Touching `models/worker.mdl`, the Crew miner's body since 2026-12-06 — how it is built live in Blender, the export, its sequences, and the traps of rigid skinning and the SMD importer |
| [docs/monsters/PERCEPTION.md](docs/monsters/PERCEPTION.md) | Touching `Look`, `Listen`, the sound list, the monster state machine, squads, or anything deciding whether the player has been noticed. Part 1 documents the base SDK's perception exactly as it is; part 2 is the model this mod adds |
| [docs/archive/STEALTH_CHECKLIST.md](docs/archive/STEALTH_CHECKLIST.md) | Retesting 5f — the cost of a kill, the Search, the silencer. Closed 2026-09-18 with its results at the end; the block on stealth work is lifted |
| [docs/archive/MORNING_CHECKLIST.md](docs/archive/MORNING_CHECKLIST.md) | **Before building on anything from the overnight session of 2026-09-18** — mining, Stations, the Pulse's tail, the Dash in the air, the melee alien grunt. The test rows Andrei reports against, every decision made unattended, and what was left undone. [docs/archive/OVERNIGHT_BRIEF.md](docs/archive/OVERNIGHT_BRIEF.md) is the grill that set it up |
| [docs/archive/HOUR_CHECKLIST.md](docs/archive/HOUR_CHECKLIST.md) | **Before building on anything from the one-hour session of 2026-09-20** — 5g, Phase's effect, the deflected-melee root cause, 5e, the VGUI collector. The rows Andrei reports against. [docs/archive/HOUR_BRIEF.md](docs/archive/HOUR_BRIEF.md) is the brief: the decisions made in advance and on the fly, each with its rejected alternative |
| [docs/archive/SLAVE_BOSS_CHECKLIST.md](docs/archive/SLAVE_BOSS_CHECKLIST.md) | **Before building on anything from the slave boss build of 2026-09-23** — the Pulse at 1 s, the innate Discharge, the Barrier, the boss. One commit per slice, all four verified in game the same evening; two rows left unreported |
| [docs/archive/CREW_CHECKLIST.md](docs/archive/CREW_CHECKLIST.md) | **Before building on the Crew** — step 1 of 2026-09-24: the four classes, `crew_lines.txt`, the Prompt. Built and not verified in game; the rows Andrei reports against |
| [docs/adr/](docs/adr) | Before changing something that looks arbitrary — the decisions recorded there were deliberate and the reasoning is not visible in the code. ADR-0015 is the working split itself: Andrei builds the craft, the agent writes steps and reads back, and a session opens with his sentence, not a menu |
| [docs/debt/TECH_DEBT.md](docs/debt/TECH_DEBT.md) | Touching the skill tree tooltip or the inventory grid — both have known-issue entries with acceptance criteria |
| [docs/debt/ART_DEBT.md](docs/debt/ART_DEBT.md) | Replacing a placeholder sprite or sound. Records what each stand-in is, why it's wrong, and what the replacement has to achieve |
| [docs/workflow/SPRITE_WORKFLOW.md](docs/workflow/SPRITE_WORKFLOW.md) | Making or changing a HUD sprite — the script-to-`.spr`-to-`hud.txt` loop, the hand-drawn path, the engine constraints that shape the art, and the tools under `hl-tools/sprite/` |
| [docs/workflow/MODEL_WORKFLOW.md](docs/workflow/MODEL_WORKFLOW.md) | Making or changing a model — the decompile-Blender-studiomdl loop, the hand-made `blender/<name>/` tier and its brief, the Blender MCP, where sources live outside the repo, the compile-time rotation and other traps, and the tools under `hl-tools/model/` |
| [docs/workflow/SOUND_WORKFLOW.md](docs/workflow/SOUND_WORKFLOW.md) | Making or changing a sound — FL Studio to `sounds/src/` to the converter to `sound/`, the engine's format, loop cues, and the rule that a sound is judged in the sequence it plays in |
| [docs/workflow/HL_SDK.md](docs/workflow/HL_SDK.md) | Looking for a tool, a stock model's source or cut content: the official Half-Life SDK folder on `D:` holds Valve's QC/SMD sources for the cut monsters, the grunts, the player, and every stock weapon and pickup. Check it before asking for a decompile. Half-Life: Decay's folder is the second source, compiled models only |
| [BUILDING.md](BUILDING.md) | Setting up a build or packaging the mod |
| [INSTALL.md](INSTALL.md) | Installing the built mod into a Half-Life instance |
| [README.md](README.md) | Upstream context, contributors, licensing |
| [CHANGELOG.md](CHANGELOG.md) / [FULL_UPDATED_CHANGELOG.md](FULL_UPDATED_CHANGELOG.md) | Tracing when an upstream fix landed |
| [docs/tutorials/](docs/tutorials) | Setting up the .NET SDK / `dotnet script` used by the packaging script (upstream tooling) |

## Scope

Allowed: bug fixes, refactoring, new gameplay features, quality-of-life work, asset fixes.
Out of scope: engine-level changes — graphics upgrades, physics, and anything else below the SDK. Also avoid gameplay overhauls that break compatibility. See [docs/code/00-PROJECT-OVERVIEW.md](docs/code/00-PROJECT-OVERVIEW.md).

## Layout

- `dlls/` — server: game logic, entities, AI, weapons, save/restore. Authoritative.
- `cl_dll/` — client: HUD, view, input, prediction, `vgui_*` interfaces. Presentation only.
- `common/`, `engine/`, `public/` — SDK and engine headers. Treat as read-only.
- `game_shared/`, `pm_shared/` — code compiled into both DLLs; a change here hits client and server.
- `utils/` — Valve's map/model compilers (upstream C++). The mod's own tools are in `D:\Projects\halflife\hl-tools`, see above. `projects/vs2019/projects.sln` — main solution.
- `maps/` — the mod's map sources (`.map`, Valve 220), source of truth for `topmod/maps/`; the `.bsp` is built from them with the VHLT tools in J.A.C.K.'s folder, see [docs/maps/PROVING_MAP.md](docs/maps/PROVING_MAP.md). A new map starts as `maps/<name>.rooms.txt`, the spec `hl-tools/map/greybox.py` builds from and the plan is drawn from; the spec stays beside the `.map` as the intent. `hl-tools/archive/` holds the two one-shot generators that started `proving.map` and `minemap.map`; no generator is re-run once a map is hand-edited.
- `wads/` — the mod's own WAD, `topmod.wad`, packed by `hl-tools/map/wadpack.py` from painted PNGs in `D:\Projects\halflife\hl-materials\textures\wad\`; source of truth for `topmod/topmod.wad`, copied by hand like `models/`. See [docs/workflow/MAP_WORKFLOW.md](docs/workflow/MAP_WORKFLOW.md).
- `models/` — the mod's compiled `.mdl` files, source of truth for `topmod/models/`; copied by hand like `sprites/`. Their sources are in `D:\Projects\halflife\hl-materials`, see [docs/workflow/MODEL_WORKFLOW.md](docs/workflow/MODEL_WORKFLOW.md).
- `sound/` — the mod's sounds, source of truth for `topmod/sound/`; copied by hand like `sprites/`. Loose `.wav`, mono 16-bit PCM, 22050 Hz, made by `hl-tools/sound/convert.py` from `D:\Projects\halflife\hl-materials\sounds\src\`, see [docs/workflow/SOUND_WORKFLOW.md](docs/workflow/SOUND_WORKFLOW.md). Imported sounds say where they came from in [docs/debt/ART_DEBT.md](docs/debt/ART_DEBT.md) — `player/recharged.wav` is from Team Fortress 2.
- `events/` — the mod's own event scripts (empty by design; the engine only needs the file to exist), source of truth for `topmod/events/`.
- `sprites/` — the mod's HUD sprites and its `hud.txt`, source of truth for `topmod/sprites/`. `hud.txt` is generated from `hud_additions.txt` by `hl-tools/sprite/make_hud_txt.py`; copy both to the install after every change, like the FGD.

## Custom systems

- Skill tree — definitions `game_shared/skill_defs.h` (both DLLs), server state `dlls/player_skills.cpp` / `.h`, client `cl_dll/vgui_skilltree.cpp` / `.h`
- Inventory — `cl_dll/vgui_inventory.cpp`, `cl_dll/vgui_inventory_grid.cpp` and headers
- Status page — Module table `game_shared/module_defs.h` (both DLLs), server `SendSkillStatsToClient` in
  `dlls/player_skills.cpp`, client `cl_dll/vgui_status.cpp` / `.h`
- Suit Variant — definitions `game_shared/suit_defs.h` (both DLLs), server `CItemSuit` in `dlls/items.cpp`,
  client `CHud::UpdateSuitVariant` / `SuitColour*` in `cl_dll/hud.cpp`. The value is the player's
  `pev->skin`; there is no save field and no user message for it
- The Crew — `dlls/crew.cpp` (the four friendly classnames on one `CTalkMonster` base; the miner and
  construction wear `models/worker.mdl`); their lines in
  `crew_lines.txt` at the repo root, read by the server and copied to the mod directory by hand like
  `records.txt`

Skill ids are saved and are bit positions in the sync message: keep them stable once added, and never reuse a removed one. All static Skill data is one shared table — see [docs/code/04-CUSTOM-FEATURES.md](docs/code/04-CUSTOM-FEATURES.md).
