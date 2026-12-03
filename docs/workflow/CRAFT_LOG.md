# Craft log

Andrei's hand-made work: three skill ladders (mapping, modelling, animation), each rung one technique on
one thing, checked by a read-back and a compile, and one entry per session with what it taught. Mapping
ranks first, modelling second. Done so far: mapping rung 3 (shapes that are not boxes), modelling rung 1
(the pickaxe, bar taste), animation rungs 1–4, and weights by hand on the suited scientist.

## Action points

**Mapping, on `shaft1`**
- 1 — Texture fit and alignment on leg A; first job, the deposits still in purple `CRYS_1A` (re-texture to amber or paste the deposit unit at the abandoned face and the vein).
- 2 — Trim and timber in the old workings (clipping tool, bevels, the 16 grid).
- 4 — Lighting: texture lights, lamp brushes, colour and falloff.
- 5 — Detail from brushes: the cars, the cage, the ladders; when a brush is `func_wall` or `func_detail`.
- 6 — Scripting in the editor: the crew's `scripted_sequence` and sentence triggers.
- 7 — Autonomy milestone: a map his in the editor from the first walk.

**Modelling**
- 1 — The pickaxe: Andrei's own taste pass, then `w_pickaxe` (still a blackened crowbar) and the Icon, which close its ART_DEBT entry.
- 2 — The alien grunt's melee weapon from nothing (mirror modifier, loop cuts, seams, a 256-colour texture).
- 3 — The energy rifle (several parts, weights to the hand bone, world and player versions).
- 4 — Improving existing models: textures first, then a mesh edit on a decompile; first customer, the freed slave without collar and bracelets.

**Animation, in Blender**
- 5 — An Action through Source Tools to `anims/*.smd`, the converter, a QC `$sequence` and HLMV; try it on the block's `bend`.
- 7 — A sequence on a real rig: a stock weapon's hands or the miner's swing.

## Agreed

- A session opens with Andrei's sentence, not a menu from the roadmap.
- The agent writes the steps (tool, dialog, number), reads the saved file back, compiles and installs. It does not build the thing.
- Andrei tunes in the console, and writes a code feature now and then with the agent as reviewer.
- Modelling scope: the three weapons, then improving existing models; no monster from scratch.
- A unit that repeats is built once and cloned, never built sixteen times.
- A session leaves only what was learned, as bullets, and only when something was. What was built is the commit message's job.

Detail for agents and the workflow: [CRAFT_LOG_ag.md](CRAFT_LOG_ag.md).
