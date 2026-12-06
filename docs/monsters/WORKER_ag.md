# The worker — agent detail

The human file is [WORKER.md](WORKER.md). Built 2026-12-06, live in Andrei's Blender through its socket
(127.0.0.1:9876), one part per pass, each pass a numbered shot he judged.

## In the game

- `dlls/crew.cpp`: `CREW_WORKER_MODEL "models/worker.mdl"` is the default model of `monster_miner` and
  `monster_construction`. `CREW_MINER_MODEL` (Ivan's `maddened.mdl`) only applies when a mapper sets
  `model` to it; `hair` and `pick` act only on that body. The head controller is on for the worker
  (`HasHeadController` is `!UsesModel(CREW_MINER_MODEL)`).
- `models/worker.mdl` in the repo is the source of truth for `topmod/models/`; copy it by hand like the rest.
- Placed: mines2's three miners (`wf_miner` at -992 1172 -60, the foreman at 2112 -2320 -188, one at
  2080 -2032 -188) and mines1's five. No map was changed to place him.

## The model

| | |
| --- | --- |
| Skeleton | Barney's 24 bones verbatim (the rig matches his reference SMD to 0.0000); 23 compiled, the holster bone has no vertices |
| Skinning | rigid, one bone per vertex |
| Triangles | 2,516 (target 2,000–2,500); body 944, helmet 384, head 144 |
| Textures | six 8-bit BMPs: hoodie 256², overalls 512², helmet 256², gear 256², face 136×228, side 96×168 |
| Controllers | 0 `Bip01 Head` XR −60 60; mouth `Bone05` ZR 0 45 (as Barney) |
| Attachment | 0 = the cap lamp's lens, on `Bip01 Head` at 9.852 8.219 0 |
| Eye position | 0 0 63 (Barney's); the code sets `view_ofs` 50 regardless |
| Sequences | 36: his own `idle` (ACT_IDLE) and `walk` (ACT_WALK, LX, 47.4 u/s); 34 of Barney's: run, turns, five flinches, six deaths, the barnacle four, and generic poses (sit1, buttonpush, trackswitch, unlatch, retina, lying_*, relaxstand, standing_idle, cower_stand, locked_door, fall_loop, barn_wave, pepsipush, pepsiswing) |

## Where it lives

All under `E:\Projects\hl-materials\models\agent\worker\`:
- `live\steps\` — the passes, run in order against the live scene: `06_body` → `07b_head_slick` →
  `08_helmet` → `09_gear` → `09b_braces`, then `tex.py bake` (runs `10_textures`, converts to BMP, runs
  `11_show_tex`). `_lib.py` holds the shared helpers. `04_torso`, `05_limbs`, `07_head` are superseded.
- `live\export.py` — writes `build\worker.smd` (Barney's skeleton block verbatim, CCW winding, no `reverse`),
  copies the BMPs, the two animations and Barney's borrowed ones, writes `build\worker.qc` and runs studiomdl.
- `live\shoot.py`, `compare.py`, `heads.py` — numbered shots; `walkshot.py` — poses the rig frame by frame as
  the engine does; `clipcheck.py` — gloves inside the body per frame; `handroll.py` — which way the palms face.
- `live\smdread.py` — a pure-Python SMD reader (skeleton, frames, triangles).
- `live\worker_stage3_textured.blend` — a copy of the live scene at the end of the session.
- The idle and the walk: `hl-tools/model/agent/worker.py` (`idle`, `walk`) writes `idle.smd` / `walk.smd`;
  the numbers are its `IDLE` and `WALK` dicts. `walk_NOTES.md` describes the first walk, not the current one.

## The passes, and why

- **Body** (`06_body`): one surface, 7% thinner than the first try, Barney-like lower-back arch and waist,
  arm sockets bridged to the sleeves (top half on the clavicles), legs grown from the seat round a crotch
  seam, trousers over the boots.
- **Head** (`07b_head_slick`): Slick's whole head from the scientist's SMD, read directly (not through the
  importer), scale 1.20 about the jaw (0.2, −4, 64.5), his Head → `Bip01 Head`, Bone01 → `Bone05`,
  Spine2 → `Bip01 Spine3`. Placed on Barney's face plane: aligned by the jaw pivot it jutted 1.5 forward.
- **Helmet** (`08_helmet`): cap style (thin lip at the sides and back, a peak in front), the lamp above the
  peak, the chip on the back, the cable along his right side to the battery; scaled with the head.
- **Textures** (`10_textures`): Cycles EMIT bakes of 3D recipes per material (folds, AO squared, top light,
  coal, wear). The face and side keep Slick's UVs and paint over his own textures at twice the size: warmer
  skin, stubble, coal grime, a cleaner oval where a respirator sat.

## Traps

- **Source Tools' SMD import merges the imported skeleton into the active armature.** It added the
  scientist's 22 bones to `worker_rig` once. Deselect everything and clear the active object first, or read
  the SMD yourself (`smdread.py`).
- **Blender's imported bone orientations are not the engine's.** Posing the rig with Blender rotations
  (or testing the jaw in Blender) lies. `walkshot.py` sets each bone to the frame's world matrix times the
  inverse of its rest matrix, both read from the SMDs, which is what studiomdl does.
- **Rigid skinning wants joint rings at the pivot.** The seat ring sat 5 u under the hip joint on the
  pelvis and folded into a shelf when the thigh swung; its sides now ride the thigh bones.
- **A glove is modelled in the hand bone's frame:** at rest Barney's hand lies flat, palm down, width front
  to back. Laid on a diagonal, the hands read "tilted 90°" in the walk though the bones were right.
- **AO bakes paint T-pose contacts black:** the armpit socket faces came out near black. The hoodie's
  shading has a floor of 0.5.
- **`git stash` in hl-tools takes Andrei's uncommitted work with it.** Don't.

## The walk's numbers

The current walk (`WALK` in `worker.py`), against the scientist's and the first try:

| | scientist | first try | now |
| --- | --- | --- | --- |
| Hands ahead of the pelvis | ~0 | 11 | 4.8 |
| Hand swing | 22.7 | 10 | 15.7 |
| Elbows | 158–170° | 142–162° | 159–174° |
| Knee at heel strike | 171–176° | 158° | 170–173° |
| Lean | 3.6° | 14° | 10° |

Settings: `lean 10`, `pelvis_drop 0.1`, `arm_hang −3`, `arm_swing 19`, `arm_out 13`, `elbow 14 ± 8`.
