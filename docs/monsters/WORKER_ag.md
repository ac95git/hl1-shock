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
| Triangles | 2,602 (target 2,000–2,500; HL2 Barney lod2 2,917); body ~1,110, helmet 384, gloves 144 ×2, boots 140 ×2, head 144, belt 120, braces 104, bib 52 |
| Textures | six 8-bit BMPs: hoodie 256², overalls 512², helmet 256², gear 256² (with the bare forearms, `w_skin`), face 136×228, side 96×168 |
| Controllers | 0 `Bip01 Head` XR −60 60; mouth `Bone05` ZR 0 45 (as Barney) |
| Attachment | 0 = the cap lamp's lens, on `Bip01 Head` at 9.383 5.256 0 |
| Eye position | 0 0 63 (Barney's); the code sets `view_ofs` 50 regardless |
| Sequences | 36: his own `idle` (ACT_IDLE) and `walk` (ACT_WALK, LX, 47.4 u/s); 34 of Barney's: run, turns, five flinches, six deaths, the barnacle four, and generic poses (sit1, buttonpush, trackswitch, unlatch, retina, lying_*, relaxstand, standing_idle, cower_stand, locked_door, fall_loop, barn_wave, pepsipush, pepsiswing) |

## Where it lives

All under `D:\Projects\halflife\hl-materials\models\agent\worker\`:
- `live\steps\` — the passes, run in order against the live scene: `06v3_body` → `07b_head_slick` →
  `08_helmet` → `09_gear` → `09b_braces` → `09c_gloves_boots` → `09d_edges`, then `tex.py bake` (runs `10_textures`, converts to BMP, runs
  `11_show_tex`). `_lib.py` holds the shared helpers. `04_torso`, `05_limbs`, `07_head` are superseded.
- `live\export.py` — writes `build\worker.smd` (Barney's skeleton block verbatim, CCW winding, no `reverse`),
  copies the BMPs, the two animations and Barney's borrowed ones, writes `build\worker.qc` and runs studiomdl.
- `live\shoot.py`, `compare.py`, `heads.py` — numbered shots; `walkshot.py` — poses the rig frame by frame as
  the engine does; `clipcheck.py` — gloves inside the body per frame; `handroll.py` — which way the palms face.
- `live\smdread.py` — a pure-Python SMD reader (skeleton, frames, triangles).
- `live\worker_stage3_textured.blend` — the first body (06_body), as exported in 3ee5735.
  `live\worker_stage5_athletic_v3.blend` — the live scene with the athletic body, as installed now.
- The idle and the walk: `hl-tools/model/agent/worker.py` (`idle`, `walk`) writes `idle.smd` / `walk.smd`;
  the numbers are its `IDLE` and `WALK` dicts. `walk_NOTES.md` describes the first walk, not the current one.

## The athletic body (v3, installed, not yet seen in game)

`steps\06v3_body.py` replaces `06_body` in the chain: **06v3 → 07b → 08 → 09 → 09b**. It runs `06v2_body`
first (the torso reshaped by rings, kept as a step) and uses that body only as the bone source.

- **Three pieces**, so material borders stay clean: hoodie (torso, sleeves to mid-forearm with a roll, the
  hood bunched at the neck), overalls (seat, hips, legs), bare forearms. Each is lofted dense, merged by a
  voxel remesh (0.2), pushed along its normals by detail functions (pecs, sternum, shoulder blades, spine,
  lats, folds above the belt but not under the bib, elbow folds; quads, calves, knee and boot bunching),
  then decimated (collapse, X symmetry about x = 0.42) to its budget: 640 / 400 / 88.
- **Hidden caps are cut before the decimate:** the hoodie below z 43.9 and the overalls above 44.7, under
  the belt. Left closed they cost ~350 triangles nobody sees.
- **Bones:** each vertex takes the bone of the nearest point on 06v2's body, rigid, except the crotch: below
  `CROTCH_Z` 35.6 a pelvis vertex rides the leg on its side. On the pelvis, the seat's underside (6.6 below
  the hip joints) tore into a flap as the thighs swung. `live\bendcheck.py` (run through blsend) measures every face that
  spans two bones over the walk (stretch, flips): after the fix the worst is the L/R seam under the seat
  (reads as a crease), then shoulders and knees at ~3×, normal for rigid skinning.
- **Walk renders, lit:** `walkshot.py` draws flat colour, which hides creases; a copy with `LIGHT="STUDIO"`
  shows them (shots 72–74).
- **Size against HL2 Barney** (scaled to our height; `live\girth_hl2.py` measured median distance from the
  bone): upper arm 3.5 / 2.7, forearm 2.8 / 2.7, thigh 4.2 / 4.1, calf 3.3 / 3.1, chest depth 12.8 / 11.9.
  The first athletic try was 4.5 / 3.4 / 4.7 / 3.7 and 14.3: "still huge".
- **Profile** (v3f, his "the torso looks inflated, the head too pushed forward"; `live\profile_hl2.py` casts
  rays at the centre line against HL2 lod3): the chest came back ~0.8 (now within 0.5–0.9 of his at z 50–60),
  pecs 0.45 → 0.35, the hood smaller and centred on the moved neck. The head, helmet and face paint sit
  `HEAD_DY` = 3 behind Barney's face plane (`_lib.py`), within ~0.5 of HL2's head over the back. Cost: the
  jaw's pivot (Barney's Bone05, fixed) is now ~4.6 ahead of Slick's hinge, so a wide-open mouth slides more.
- **Arms** (v3g, his "the arms ... show as inflated"; `live\arm_hl2.py` measures cross-sections along the
  arm against HL2 lod2): oval, not round (`PROF` rows are d, vertical, front/back), upper arm ~5.7 deep
  (HL2 5.2), the roll a cuff of +0.3, the bare forearm swelling below the elbow and flat at the wrist
  (wider front/back: the hand is palm down). Barney's upper arm bone is 7.7 to HL2's 11.3, so the same
  girth reads stubbier: keep the arms lean. Shots `hl2\77_*`, `77_v3g_arms`. Re-bake before exporting:
  the rebuilt mesh has no UVs.
- **Hard edges** (v3h, his "the overall roundness and smoothing of everything"): `09d_edges` marks each
  m_* mesh's edges sharp above an angle (`ANGLE`: body 60, belt/bib/gloves/boots 35, head never);
  `export.py` now writes Blender's corner normals, so the game splits the same edges. Above ~55 on the body
  the decimated folds (trouser bunching over the boots, knees) turn to shards: the boot bunching came down
  0.32 → 0.2. Sleeves squared a little (superellipse 2.5).
- **Gloves and boots** (`09c_gloves_boots`, after 09b, replacing 06v2's): flat-planed leather gloves (flared
  cuff with a hem step, boxy hand, four fingers, a thumb), 144 tris each; boots with a sole slab proud of
  the upper, a thicker heel, a low flat toe cap, a square front, 140 each. `clipcheck` reports 2 left-glove
  vertices at walk frame 30: a false reading (the render shows the hand clear).
- **The belt** is one band at the widest the surface gets under it (sampled over its height and either side
  of each of its 20 angles); single rays let the folds through. The hoodie's folds start fading in above it.
- **The bib**: row 0 behind the belt, row 1 rising out of the belt's top face just inside its rim (a flat bib
  cut the 20-sided belt top in a zigzag), the rest at the most forward point within 1.6 of each corner.
- **The braces** (`09b`): the 10 guide points are refined 3 levels onto the surface (nearest point), then
  Douglas-Peucker at 0.1, a ribbon 0.12–0.42 off, top face only (the side walls tripled the cost).
  `09_gear` raycasts the cable and battery.
- Shape: `KA` (torso rings: z, half-width, front y, back y, squareness), `LEG`, the sleeve `PROF`. Thigh tops
  start at radius 3 inside the hips (wider, they made a ledge under the belt).
- **v3l, the belt tools** (his list, confirmed 2026-12-06). `09e_tools` (after 09c, before 09d), all on
  Bip01 Spine with the belt, each placed by a ray at its height (angles round the waist: 0 front, 90 his
  left, 180 back). On every worker, `m_tools` (180 tris): a self-rescuer canister at 148° (safety orange,
  label band, straps), a hammer at 250° (the head over the belt, the handle down outside the thigh, a
  leather loop), a pouch at 108° with the pliers' red grips out of it. **The "tool" bodygroup** (his "the
  optional ones go to submodels"): `blank`, `s_wrench` (215°, through the belt at the back), `s_tape`
  (35°, on the belt in front), `s_knife` (282°, sheath on the right side); export.py writes each s_* as
  its own SMD and the QC's `$bodygroup "tool"`; `dlls/crew.cpp` picks body 0–3 at random at Spawn for the
  miner and construction in the worker. Sheet `tools` (256): `w_steel`, `w_paint`, `w_wood`, `w_pouch`,
  `w_grip`. `toolcheck.py` (from clipcheck): per frame, how near the gloves come to the tools (≥ 2.1 in
  walk and idle) and tool vertices inside the body (the figures at belt height are the body's cut under
  the belt, not real; checked in `walkshot` renders, shot 100). 2,911 tris base (HL2 lod2 2,917), + 36–44
  for a variant. Shots 99–101. v3m, his "the knife is too small, its handle should be slightly bigger
  than the glove's width so it can be grabbed": the handle 4.6 long (the glove's palm is 4.2 across),
  ~1.1 thick, tilted 0.38 out off the flank; a steel guard; the sheath longer and wider (to z 38.6); 66
  tris. Shots 102–103. **v3n, the knife on the thigh** (his "you bent the knife at its half so that it
  doesn't pierce the torso; put the knife on his leg, like in the movies"): on `Bip01 R Leg`, straight,
  off the outside of the thigh (a little forward), the handle up to the hip, the sheath down to u 11.4, two
  leather straps at u 8.8 and 11.0 below the hip joint. v3o, "the straps clip through the leg": round
  the whole thigh on 8 points their straight edges cut the bulges, and the inner thigh near the crotch
  moves with the pelvis; now each is an open arc of 13 points from 45° in front of the sheath to 120°
  behind it, 0.2 off the surface, rising over the sheath, the ends tucked 0.7 in (a front end further
  round stood out at the hip fold in mid-stride). Judge straps by walk renders from front, side and back
  (shots 108–110): toolcheck tests vertices only, not the edges between them. Traps: measure the thigh with the nearer of a ray in from outside and one out
  from the axis (from outside the inner side meets the other leg; near the crotch the axis is outside the
  thigh); no strap above the crotch (z 35.6), where the legs are one mesh and it hugged both. 98 tris.
  Walk and idle clear (≤ 0.16 into the thigh). Shots 104–107.
- **v3k, the gloves and a darker shirt** (his "too light for the environment"; gloves "too big and square
  … no sign of worn … slightly clenched"). Shirt base 0.20 0.25 0.33. Gloves (09c): palm ~1.25x the wrist
  (2.1 across, 1.1 thick), deeper chamfers, cuff 2.3/1.75; **one half-clenched pose** (the hand is one
  bone; a second pose would be a second hand swapped by bodygroup, not built): each finger two segments
  (towards Dn 0.3, then 0.85), the thumb along the front edge, its tip turned in across the index. Clear
  of the body in walk and idle (clipcheck). `w_gloves`: leather grain, grease-black palms, darkened
  fingers, pale scuffs on the knuckles, creases, cuff hem stitch and seams. 184 tris a glove, 2,731 in
  all. `shoot.py` takes a 5th argument, center_x (the left hand: `9 53.4 TEXTURE 26.2`). Shots 95–98.
- **v3j, the work shirt** (his "a shirt instead of the blouse"; "the front of the overalls need to be more
  detailed"; braces "misaligned … signs of wear"; pants "impeccable"; overalls darker; helmet see-through
  from below). The hood is gone; `m_collar` (06v3, on Spine3) is a stand plus a fold-down collar, its edge
  dropped onto the shoulders, short at the back (a long reach ran through the back, shot 92). The material
  and sheet keep the names `w_hoodie` / `hoodie`; the recipe paints a faded blue shirt: placket, buttons,
  yoke, shoulder seams, armholes, the rolled sleeve, sweat. Body sharp angle 80 (60 split the shoulders).
  `w_overalls` base 0.22 0.27 0.22; the bib has double topstitching, worn edges, pocket stitch, rivets, a
  pencil, creases, grease wipes; the legs have seams, rubbed thighs and seat, oil blots, mud spatter, a
  frayed hem. The braces have their own material `w_braces` (overalls sheet), painted along a `strap`
  attribute (09b: across, length): weave, stitched edges, folds, sweat, an adjuster slide; they now
  lie on the bib and come down inside its corners (09b snaps to `m_body` + `m_bib`). The helmet's rim is
  closed by a cone inside it (08). 2,651 tris. Shots 89–94.
- **Baked from the detailed body** (v3i, his "bake"): 06v3 keeps each piece's detailed mesh (~100k tris,
  after the detail and the cut) as `hi_hoodie` / `hi_overalls` / `hi_forearms` in the hidden collection
  `worker_hi`, plus a fine-wrinkle layer the game mesh never gets (`FINE`: armpit drag folds, sleeve
  compression rings, hood creases, behind the knees, drape lines). `10_textures` bakes each sheet as before,
  then a second pass, selected-to-active from those pieces onto `m_body` (`HI_FOR`; cage 0.5, ray 1.2, no
  clear, margin 2), so the same recipes' light and AO follow the real folds. In that pass AO is
  `only_local` (the low body inside the detailed one shadowed it black) and the bevel radius drops to 0.1
  (at 0.8 it averaged the wrinkles away). The hoodie's shading floor is 0.42 (0.5 clipped the wrinkles).
  Shots 85–88.
- Textured by the same `10_textures` recipes (re-unwrapped); the bib pocket's paint now sits on the
  modelled pocket, and `w_skin` lost the old head's hair and stubble masks (forearms only). Shots 75–76.
- `live\hl2cmp.py` renders the line-up against HL1 Barney and HL2 Barney lod3/lod2 (HL2 decompile in
  `E:\CustomAssets\models\hl2\decompiled\barney`) and removes it afterwards.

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
