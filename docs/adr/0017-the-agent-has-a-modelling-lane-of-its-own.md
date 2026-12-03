# 17. The agent has a modelling lane of its own

Date: 2026-12-02

## Status

Accepted. An exception to [ADR-0015](0015-andrei-builds-the-craft-and-the-agent-reads-back.md), which
stands for everything Andrei makes by hand. The working detail is in
[MODEL_WORKFLOW.md](../workflow/MODEL_WORKFLOW_ag.md#the-agents-lane-modelsagentname).

## Context

ADR-0015 made craft his: he builds in Blender, the agent writes steps, reads back and compiles. Some
models will not come from his hands soon — he called a monster from scratch "unrealistic" — and the
agent had already made models from numbers (`smdprims.py`: the syringe, the progression pickups) and
one animation by solving it (`crowbar_cleave.py`, later replaced by a hand-made swing). On 2026-12-02 he
asked for a setup in which the agent makes new models and animations, and in a grill chose to keep
both ways of working and to explore the agent's now.

## Decision

1. **Two lanes.** His hand-made tier (`hl-materials\models\blender\<name>\`) and his modelling ladder
   are unchanged. Next to them the agent makes models itself — only what he asks for in his own words
   (ADR-0015 rule 5 holds).
2. **The source is a headless `bpy` script.** `hl-tools/model/agent/<name>.py`, on a shared kit
   `hl-tools/model/agent/kit.py`, run as `blender --background --python`. Blender's modifiers (bevel,
   mirror, solidify, curves) are what `smdprims.py` lacks; a script keeps the model reproducible from
   nothing, like the rest of the pipeline. The Blender MCP is for looking, never the way a model ships.
3. **Its output is a generated tier.** `hl-materials\models\agent\<name>\`: the generated `.blend` (to
   open and look at), SMD, QC, textures, renders. Rewritten on every run, edited by no one, never mixed
   with his `blender\` folders.
4. **He judges in stages**, one thing at each: silhouette (concept sheets, he picks or mixes), mechanics
   and detail (sheet and HLMV), texture and glow (in game). The agent reads its own renders and fixes
   what it can see before showing anything.

## Considered

- **Generators from text or image** (Tripo, Meshy, Hunyuan3D, TRELLIS). Rejected for now: the local GPU
  (GTX 1060, 3 GB) cannot run the open ones, so it means a paid cloud service; the output is a dense mesh
  with PBR textures that must be decimated to ~1500 triangles and repainted in 256 colours; and a look
  drawn from a training distribution fights "unique". Worth a side experiment on a prop some day.
- **CAD from code** (CadQuery, build123d). Precise solids, but no low-poly mesh or UVs without another
  conversion step; built for printing, not games.
- **`smdprims.py` extended.** Proven but primitives only; a mechanical suit looks cheap without bevels
  and curved plates.
- **Modelling live over the MCP.** Fast to look at, but the source becomes a `.blend` edited step by
  step, not reproducible, and MODEL_WORKFLOW already rules it out for an agent.

## Consequences

- The first model is the suit pickup (below); animation on this lane waits for a model that needs one.
- The agent's renders are its eyes; a judgement it cannot make from a render goes to Andrei, not to a
  guess.
- The suit grill also settled lore that moves other docs: the company sells the suit as a programmable
  platform for three markets, and the Suit Variants are those markets — **Strength the mine, Agility the
  military, Intelligence research.** The player's own suit is a miner's, so it is Strength (ROADMAP's
  cold open, decision 1, changed from Agility).
