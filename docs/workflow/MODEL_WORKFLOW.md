# 3D Model Workflow

How the mod's models are taken apart, changed, previewed and compiled. The loop is: Crowbar decompiles a
`.mdl` (or Valve's SDK source is copied), a script does the mesh work and exports SMD, studiomdl compiles,
renders from the in-game viewmodel camera are looked at, then HLMV or the game. Models come by three
roads: the agent's scripts on stock or borrowed models, Andrei's hand-made `.blend` files in the
`blender/<name>/` tier, and the agent's own lane, where a headless `bpy` script builds the model from
nothing. Companion to [SPRITE_WORKFLOW.md](SPRITE_WORKFLOW.md) for 2D.

## Action points

**Hand-made tier**
- Projects in order: the pickaxe head (`blender/v_pickaxe/BRIEF.md`), the alien grunt's melee weapon
  (two models: the grunt's, on its rig, and the player's viewmodel on the stock hands), the energy rifle.
- Export an animation from Blender through Source Tools — untried; the tier's `anims/` folder waits for it.

**Agent's lane**
- `v_pickaxe.py`'s miner's pick: set aside 2026-12-07. Andrei adapted his own third cut instead.
  The fourth cut's shape (2026-12-08) and its textures (2026-12-09: rubber grip, carbon, black
  steel, polished edge, cyan bolt) are done and seen in game; polish only if ideas come.
  `w_pickaxe` and the Icon followed the same day (`pickaxe_world.py`); the Icon waits for the icons pass.
- The HEV suit, built live in `models\agent\suit\live\` (2026-12-07): stage 1 blocked out on Barney's rig
  after the Blue Shift picture, compiled to `build\suit.mdl` with the worker's and Barney's sequences
  ("the animations mapped well"); untextured, not installed. Next: a polishing session (5,878 tris against
  ~3,500, then textures). Decisions and state: its `live\SUIT_NOTES.md`.

**Open in the pipeline** (detail in [Not yet covered](MODEL_WORKFLOW_ag.md#not-yet-covered))
- Retargeting onto a rig with different rest values, blending two stock sequences, anything organic:
  unexplored.
- The longsword probe (`katana_aoc.py`): judge it; if kept, its next step is decided then (ROADMAP.md).
- The suit model is still the stock one, colour-washed for the pickup only; the chargers and the player
  model are untouched.
- Glove accent lights do not glow in the dark: needs a separate accent texture flagged fullbright in the
  compiled `.mdl` — a mesh change plus a flag patch.
- Rigged world and player models built from scratch.

## Agreed

- **Decompiling is done by hand, with Crowbar, by the person running the loop.** A task missing a
  decompile stops and asks for it by name. No decompiler gets written. Textures alone may come from
  `mdlinfo.py --extract-bmp`.
- **Check the SDK before asking for a decompile** ([HL_SDK.md](HL_SDK.md)); compare its QC with the
  shipped `.mdl` first.
- A model is made by a script from sources: a change is a change to the script and a re-run, never a hand
  edit of an exported file.
- Shipped `.mdl` files live in the repo's `models/` and are copied to `topmod/models/` by hand. Sources stay
  in `D:\Projects\halflife\hl-materials`.
- `models\blender\<name>\` is Andrei's: no agent or script writes into it, except the project's
  `BRIEF.md`. Where a model has both a decompile and a `blender/` folder, `blender/` wins.
- Every hand-made project opens with a `BRIEF.md` written by the CLI agent; the outcome goes at its foot.
- Andrei exports with Source Tools as it comes; `blender_build.py <name>` does everything after.
- Tutoring runs in the live Blender over the MCP, from either surface: the agent gives each step as menu,
  hotkey and value and checks by screenshot or by reading the scene. Pipeline decisions go into a script;
  what he makes stays in the `.blend`.
- Hand-made textures: one PNG per material, named as the material; paint for 256 colours; 64 to 256 on a
  side; UVs inside the one tile; `CHROME` in a name for the environment map, `_glow` suffix for an
  additive part. The stock gloves are not his to paint.
- The agent's lane makes only models Andrei asks for. Source is `hl-tools/model/agent/<name>.py`; output
  is the generated tier `models\agent\<name>\`, never edited by hand.
- Agent-lane stages, each judged by Andrei on one thing: silhouette (three grey concepts on one sheet),
  then mechanics and detail, then texture and `_glow` in game.
- The Blender MCP is for looking. Nothing an agent exports from a live session ships; the agent does not
  save over, close or clear a file it did not open.
- Sequence order is a contract with the code: a reused weapon's QC keeps its sequence list, and a mod
  sequence goes after the stock ones.
- Review renders the stock model the same way first; if it does not look like the game, the camera is
  wrong, not the model.
- Which glove skin shows on a viewmodel is the player's Suit Variant.
- **Other games' models are reference only: measured and studied, never shipped**, mesh, texture or
  animation, reshaped or not, because the mod is to be released (2026-12-07). HL2 and Black Mesa are
  references; stock Half-Life content is the mod's base and exempt.

Detail for agents and the workflow: [MODEL_WORKFLOW_ag.md](MODEL_WORKFLOW_ag.md).
