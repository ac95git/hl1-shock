# Craft log — agent detail

The human summary is [CRAFT_LOG.md](CRAFT_LOG.md). This file holds the detail agents and tools work from.

## The ladders

Each rung is one technique on one room or model, checked by a read-back and a compile. Struck rungs are
done.

**Mapping, on `shaft1`** — 1 texture fit and alignment on leg A; 2 trim and timber in the old workings
(clipping tool, bevels, the 16 grid); ~~3 a shape that is not a box: the chamber's pillars~~; 4 lighting
(texture lights through `light_surface` or `lights.rad`, lamp brushes, colour and falloff); 5 detail from
brushes (the cars, the cage, the ladders; when a brush is a `func_wall` or `func_detail`); 6 scripting in
the editor (the crew's `scripted_sequence` and sentence triggers wired in the entity dialog); 7 the
autonomy milestone: a map his in the editor from the first walk, the generator kept for the blockout
([MAP_WORKFLOW_ag.md](MAP_WORKFLOW_ag.md#the-division-of-the-work)). A unit that repeats is built once and
cloned, never sixteen times.

**Modelling** — ~~1 the pickaxe: second cut, third cut~~ (only taste left, then `w_pickaxe` and the Icon);
2 the alien grunt's melee weapon from nothing (mirror modifier, loop cuts, seams, a 256-colour texture);
3 the energy rifle (several parts, weights to the hand bone, world and player versions); 4 improving
existing models, textures first, then a mesh edit on a decompile — the freed slave without his collar
and bracelets is the first real customer.

**Animation, in Blender** — ~~1 keyframes on an object; 2 the Graph Editor and the three interpolations;
3 an armature: build bones in Edit Mode, bind with automatic weights, key in Pose Mode; 4 Actions, one
per sequence, swapped in the Action Editor~~; 5 an Action through Source Tools to `anims/*.smd`, the
converter, a QC `$sequence` and HLMV (the gap MODEL_WORKFLOW.md names as unexplored); ~~6 weights by
hand, one bone per vertex~~ (on `scientist_suit`); 7 a sequence on a real rig, a stock weapon's hands or
the miner's swing.

**How the agent takes part:** it writes the steps (tool, dialog, number), reads the saved file back
(`hl-tools/map/mapsemdiff.py` and `brushes_near.py` for a map; the Blender MCP for a scene), compiles,
and installs. It does not build the thing. Editor steps come from J.A.C.K.'s manual,
`D:\Apps\J.A.C.K\VDKManual.pdf` (89 pages, text extractable with `pypdf`, hotkeys on pages 81–83), not
from memory.

**What a session leaves here:** only what was learned, as bullets under a dated heading, and only when
something was. The entries before 2026-09-22 were longer; they are cut to their lessons below.

---

## 2026-10-03 — `mines1`'s tier-2 ceiling: rock from wedges (mapping, session 2)

- **A rock ceiling is a flat world lid with `func_detail` wedges hung under it.** The lid seals; the
  wedges (boxes cut on the diagonal, so every bottom face is a triangle and stays planar) do not, so a
  structural wall tied in by mistake leaks. In the world, 1088 wedges took the compile from 51 s to 409 s.
- **Drag ceiling vertices only in the Front or Side view.** A drag in Top moves x and y: 253 wedges
  went slanted and left triangular holes. J.A.C.K. hides them because the lid behind wears the same
  rock and the editor has no lighting; the game shows a sawtooth.
- **A small texture with one strong motif shows its grid on a big surface.** `TNNL_RCK1` read as
  wallpaper overhead; `-0OUT_RK5` has no motif to lock onto. Retexture a whole selection at once: select
  the brushes, Shift+A, Apply.

## 2026-09-30 — `mines1`'s rails: a crossover, then a loop and a turntable (mapping, an hour and after)

- **Never Carve where two rails cross: let them overlap.** Two world brushes passing through each
  other compile clean, the compiler drops the hidden faces; Carve left four slivers where two were due.
- **A 45° rail is rotated with Texture Lock, and its off-grid corners are accepted.** On floor detail
  inside the map they cannot leak. Shearing in vertex mode keeps every corner on the grid but drags
  the texture with it, and the realign costs more than the grid saves.
- **A turnout is two rails doing different things.** One diagonal rail runs into the rail it meets;
  the other crosses the near rail (the frog) and joins the far one.
- **Track cannot meet track at 90°.** A road at right angles needs a turntable or a 45° turnout first.

## 2026-09-25 — Ivan's suit on the scientist (`scientist_suit`, rung 6: weights by hand)

- **A mesh moves to another rig by joints, not by scale.** Copy Location per bone onto the target's
  bones, apply the Armature modifier, rename the groups. Bones with no counterpart stay free.
- **One bone per vertex means every weight is a choice about where the stretch goes.** The shell's
  torso belongs to the chest bone, the seat and crotch to the pelvis, only the sleeves to the arms. On
  the scientist the collarbones turn 70° in `walk` and the pelvis twists 11°, so each of Ivan's
  torso vertices left on them tore visibly in HLMV.
- **A vertex belongs to whatever its neighbours are.** Two back vertices surrounded by sleeve were
  moved to the chest and the sleeve went "like paper" when the arm crossed the body.
- **Thin a limb where it collides, not all round.** Scaling the legs evenly read as chicken legs;
  moving only the inner-thigh vertices out cleared the clipping and kept the shape.
- **Scale a torso about one pivot on the spine line** (the 3D cursor at the origin), or the bands
  drift apart.

## 2026-09-21 — the pickaxe's third cut: form where the screen can see it (modelling rung 1, closed)

**The result** (`v_pickaxe.blend`): 827 triangles, 11 bones, 12 sequences, the gloves untouched. Shaft:
three grooves on the open run at z 5.166, 1.749, −1.669 (the shaft's own 3.42 rhythm); the rib inside
the fist flattened back to the taper; a ferrule under the head, two loops at r 0.800, 0.37 tall with
46° shoulders, its 32 vertical edges sharp so it reads eight-sided. Head: both 22-gon cheeks
triangulated by hand to export the same fan; a parallelogram fuller on the body; the back of the head
(two insets and an extrusion, mirrored exactly); the blade's edge halved in thickness, two recessed
panels in the inner sweep; 153 of 211 interior edges creased at **13°**. Textures: `chrome_map.py`, a
matcap generator with a hot spot, a horizon, a rim light, `--step` and `--cast`; four chrome groups on
the head (edge, blade, body, haft) and a fifth on the ferrule carrying the Suit Variant accent as a
column in the QC's `$texturegroup`. Andrei: "now it is up to taste."

**What was learned:**

- **A recess's wall angle is `sink ÷ inset width`, not depth.** A chrome map is sampled by the
  normal, so it reads *angle* and is blind to how deep a cut is. The body's fuller works at 0.07 deep
  because its ring is 0.12 wide (30°); a blade recess 0.015 deep with a 0.35 ring gave **2.4°** —
  flatter than the 4.1° cheek it was cut into. On thin geometry, **narrow the ring; never deepen the
  cut.**
- **Measure what the screen sees, not what the mesh has.** The glove hides z −7.79…−4.05, but the
  frame's bottom edge at rest sits at **z ≈ 1.1**; three shaft features and the butt band were invisible
  before that was checked. Read the pose render against the mesh coordinates before siting anything.
- **A chrome map with no range throws geometry away.** `pickaxe_black.py`'s palette curve (floor 10,
  ceil 175, gamma 1.7) put the shaft's map at **mean 23/255, max 132**, so two opposite walls of a
  groove sampled tones a few levels apart. A *gradient* horizon is not enough either: `--step` puts a
  real discontinuity there, which is the only thing that lets the blade's 4.1–4.5° cheek flip tone
  through a swing.
- **`Select All by Trait` extends the selection, it does not replace it.** Press `A` first and Mark
  Sharp creases the whole mesh. The sequence is always `Alt+A` → trait select → Mark Sharp; the only `A`
  belongs to Reset Vectors at the end.
- **The smoothing threshold is a measured gap.** The head's edge angles clustered at ≤11.3° and
  ≥14.3° with nothing between, so 13° split form from sweep with **zero** edges misclassified. Different
  mesh, different number.
- **In Material Properties, `New` replaces the highlighted slot.** It does not add one — `+` does. In the
  wrong order it put the new material into the shaft's slot, orphaned the old material, and renamed the
  **object** to match, which breaks the compile because Source Tools names the exported SMD after the
  object. Recovery: rename the object back, re-link slot 0 through the material browse dropdown, then
  `+` and fill the new slot.
- **Never run `Alt+N` Reset Vectors with the gloves visible.** 45 glove edges carry sharp marks that
  are inert only because Valve's imported custom normals override them. A reset would switch all 45
  on at once. Check by comparing corner normals against a recompute: the pickaxe deviates a median 1.7°,
  the untouched gloves 13.1°.
- **Materials live on faces, sharpness lives on edges.** There is no unassigned state — "removing" a
  texture is always assigning another. Removing a *slot* that still has faces silently shifts every
  index above it and re-textures parts of the model.
- **Match faceting across parts.** The shaft was smoothed into a cylinder while the head is faceted
  and hard; the seam read wrong, and the fix was to facet the collar, not to soften the head.
- **A part joins the Suit Variant through the QC, not through code.** Give it its own material, one
  map per family with the accents from `game_shared/suit_defs.h`, and a column in the
  `$texturegroup` beside the four glove textures. Family 0 is **cyan**, not orange. A saturated tint
  is a multiply and costs luminance — red lost a third of it — so balance the maps by their printed
  means (within 5%). Check by parsing the compiled `.mdl` header: here 19 textures, 9 skin refs,
  3 families, all five pickaxe textures flagged `0x3` flatshade,chrome.
- **What the measurement killed.** Grinding the blade into a wedge: at 23 px per unit on screen, any
  feature the blade's 0.08–0.5 thickness can afford is 1 to 6 pixels wide. The answer was the map, not
  the mesh.

## 2026-09-21, small hours — the pickaxe's second cut (modelling rung 1)

**The result:** head 19.45 → 11.9 units long, 5.89 → 2.87 tall, a profile from 0.99 at the eye to 0.09
along the blade; an upturned back spike (Andrei's design) in place of the square poll; the shaft ovalled
to 1.0 × 0.81 in nine rings; 403 → 503 triangles; smooth-shaded and on chrome. The full record and the
recovery procedures are in `D:\Projects\halflife\hl-materials\models\blender\v_pickaxe\BRIEF.md`. The head's
geometry is symmetric to within 0.005 (centred on y = −0.005): an apparent asymmetry in game is the
surface — UV islands or 22-gons triangulating differently — not the shape.

**What was learned:**

- **Loop Cut destroys geometry, silently, when a modifier displays on the edit cage.** The Armature
  modifier's *On Cage* / *Display in Edit Mode* toggles make `Ctrl+R` solve its slide against the
  deformed mesh. Blender says only "Loop cut does not work well on deformed edit mesh display" and then
  puts every cut at the ends of the piece: six cuts left the shaft with 74 vertices and 99 faces where 16
  and 10 belonged, plus a zero-area triangle and three non-manifold edges. Turn both toggles off before
  any loop cut on a rigged mesh. The recovery, with only the piece selected: `M` → By Distance 0.01,
  Clean Up → Degenerate Dissolve, Clean Up → Delete Loose, Clean Up → Limited Dissolve at 1°.
- **An SMD import carries custom split normals, and they override face smooth flags.** `Shade Smooth`
  on imported-then-edited geometry does nothing until `Alt+N` → **Reset Vectors** rewrites them. Nor can
  the object-level *Shade Auto Smooth* be used: it adds a modifier instead of writing mesh data, and it
  reaches the stock gloves, 225 of whose 400 edges exceed 35°. The safe shape of it is Edit Mode with the
  gloves hidden — material-select, `Shift+H`, Face ▸ Shade Smooth, Select All by Trait ▸ Sharp Edges,
  Edge ▸ Mark Sharp, `A`, `Alt+N` ▸ Reset Vectors, `Alt+H`.
- **The smoothing angle is a measurement, not a habit.** The head's edges were either ≤45° or ≥75° with
  nothing between; the shaft's octagon facets 45°, up to 54° once ovalled. 60° smooths the blade and
  rounds the shaft while every rim stays sharp; the habitual 35° would have left the shaft faceted. Read
  the distribution first.
- **Smooth Vertices has per-axis checkboxes.** Unticking X and Y flattens a kink in a silhouette without
  bunching the vertices or undoing a thickness profile. Its *Repeat* resets to 1 unless the operator
  panel is opened.
- **A chrome texture is an environment map sampled by the surface normal, so it ignores the UVs.** The
  unwrap can be deferred while a model is on chrome, and smooth shading matters twice as much (a
  flat-shaded chrome facet is one flat tone). `render_smd.py` cannot show chrome: it applies the BMP
  through the UVs as diffuse, so a sphere map renders near-black. Silhouette and shading are trustworthy
  in those renders; the material is judged in HLMV.
- **Soft flares do not read on a shaft**, and one uniform chrome map does not carry a large head: crisp
  rings and per-part chrome groups do (what the third cut did).
- **studiomdl matches a material to a texture file by name, extension included, and its chrome test is
  case-insensitive.** The PNG in `textures/` must be named exactly as the Blender material or the
  compile dies with `./NAME.bmp not found`; `pickheadChrome` came out `0x03 flatshade,chrome`, the same
  flags as Valve's `rubbergloveCHROME.bmp`.

## 2026-09-20, evening — animation from nothing (animation rungs 1 to 4)

Practice on a throwaway block (nothing saved): keys, the Graph Editor, a two-bone armature bound with
automatic weights, and two Actions (`bend`, `twist`) swapped in the Action Editor.

**What was learned:**

- **Set the Timeline's `End` first.** Blender plays the range it is given; one second of motion in a
  250-frame range reads as no loop.
- **Ease is real and it ships.** Studiomdl reads no curves: the exporter writes every bone on every
  frame, so the interpolation chosen in the Graph Editor is baked into the SMD. Bezier for a body,
  Linear for a mechanism, Constant for a switch.
- **Three modes, three jobs.** Object Mode places things, Edit Mode on an armature builds bones
  (extrude from a tip with `E`), Pose Mode moves them and is the only place to key them. `Ctrl+Tab`
  toggles Pose Mode on an armature.
- **Before `Ctrl+P` with automatic weights:** `Ctrl+A` All Transforms on the mesh, or the exporter reads
  the wrong size; tick `In Front` on the armature's viewport display, or the bones are invisible inside
  the mesh; click the mesh first and the armature last, the active object becomes the parent.
- **Bones rotate as quaternions by default** (W X Y Z). Fine for SMD; a 45° lean about X reads W 0.92,
  X 0.38.
- **An Action with no user is deleted on save.** The shield (Fake User) keeps it. Unlink (`X`) before
  `New`, or `New` copies the assigned Action. Action names are for the author; the QC's `$sequence` order
  is what the code reads.
- **Automatic weights blend a vertex between bones.** GoldSrc gives a vertex one bone; `smd_goldsrc.py`
  collapses the blend on every export, so it works, and a real model wants its weights painted single.
- **For the agent's read-back in Blender 5:** an Action has no `fcurves`. Curves live under
  `action.layers[].strips[].channelbags[].fcurves`.

## 2026-09-20, later — the deposits as crystal masses, and the glow

**Brush, not model, for a crystal deposit.** A brush face can emit light and a model cannot (a model is
lit from one lightmap sample under its origin); `func_deposit` traces its real shape for the arc's
surface and the pick's chips, where a model collides as a box; and Valve's own crystals are brushes. A
model only where a brush cannot (organic, animated) or a script needs a body — Valve's whole campaign has
126 decorative model placements (82 `monster_generic`, 39 `cycler`, 3 `cycler_sprite`, 2
`monster_furniture`). A model form is kept for small wall outcrops later.

**The deposit unit:** seven crystals in a 64×64×64 box, each a six-sided prism with a six-sided point,
leaning outward, tips off-centre. 64 is just over the crouch-jump, so a ring of units still seals the
Heart. Pasted eight times round `shaft1`'s Heart, each its own `func_deposit`; two (north and south) are
Unstable. A `light_surface` at the chamber's ceiling names `CRYS_3A` at brightness 150, so every crystal
face in the map emits (RAD's direct lights 57 → 1748).

**What was learned:**

- **A unit's base stays in the world.** The base does not break with the crystals, so it is world
  brushwork and the crystals alone are the entity.
- **J.A.C.K. writes every FGD default into an entity** once its properties are opened (`health 120`,
  `yield 3`, `material 0`...). They match the code's defaults, so it is noise, but the read-back shows
  them as differences.
- **"Ambiguous leafnode content" warnings** (71) in the deposits' clipping hulls, where widened copies of
  interpenetrating crystals disagree: the compiler resolves each, nothing snags in play. Noise, kept.
- **Texture lights are one entity, no side file:** `light_surface` with `_tex` and `_light`, from the
  compiler's FGD; RAD reports the faces in its direct-light count.
- Still purple: the two deposits at the abandoned face and the one at the vein, old slabs in `CRYS_1A`,
  the next place to paste the unit.
- **The unit's source is `maps/prefabs.map`**, Andrei's own: a lit 576-unit test box with a player
  start and the unit standing in it as a `func_deposit`. Every hand-made unit lives in that file; the
  clipboard carries it between open maps (J.A.C.K. has no prefab library).

## 2026-09-20 — the chamber's four crystal pillars (mapping rung 3)

**The result:** the four 64×64×288 boxes at `shaft1`'s chamber corners replaced with crystals, each a
six-sided prism (z -192 to about 123) under a six-sided point (to 224), 64 across, in `CRYS_3A`, each
pair tied to its own `func_detail`; one built by hand, three cloned with Shift-drag on the 64 grid.

**What was learned:**

- **A cylinder or spike is built in the plane of the 2D view that is active when Enter is pressed.**
  Drag the footprint in the top view and press Enter there; set the height afterwards by resizing the
  finished brush in the front view.
- **Resizing scales, dragging an edge moves it.** Harmless where two brushes meet face to face (the
  compiler removes both faces), but a seam meant to sit on the grid wants the edge dragged.
- **A six-sided prism in a 64 box lands every vertex on the 16 grid**: points at ±32 on one axis,
  ±16/±32 on the other.
- **`func_detail` is already in the editor**: J.A.C.K. loads the compiler's own `zhlt.fgd` beside
  `top_mod.fgd` (`VDKGameCfg.ini`). A slanted world brush chops every face it touches; as detail it does
  not, and a detail brush inside a sealed room cannot leak.
- **The amber crystal is `CRYS_3A`/`CRYS_3B`** (sides, 80×128) with `CRYS_3TOP` (80×80); the `CRYS_1A`
  family in `xeno.wad` is violet. The chamber's deposits have since become amber units (entry above);
  the three still in `CRYS_1A` are the texture rung's first job.
- **J.A.C.K.'s manual is at `D:\Apps\J.A.C.K\VDKManual.pdf`** (89 pages, text extractable with `pypdf`,
  hotkeys on pages 81–83).
