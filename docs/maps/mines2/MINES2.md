# mines2 — the working mine

The map after `mines1`: it teaches mining, and its set piece is
the blast that opens the face and the chamber where the Sample is taken. The mine is closing on a node
of the crystal network, so the Xen grows toward the face. Generated from `maps/mines2.rooms.txt` over
five passes and walked whole on 2026-12-03: the seam, the lamps, both lessons, the −192 level and the
chamber worked, and the quake, the blackout and the change to `dark1` all fire. Andrei: "the tone feels
kind of Quake 2, which is not a bad thing." The walk redesigned the blast and reopened the supports. Reworked on 2026-12-07 (demo phase 1, the third layout): the chamber, the Sample and the collapse moved to a map of their own, and `mines2` now ends at the gallery's mouth.

## Action points

From the walk of 2026-12-03. **A** Andrei's decision, **S** the agent's suggestion not yet agreed, **G**
needs a grill first. Sizes as in [MINES1_LEFT.md](../mines1/MINES1_LEFT.md). Timestamps and detail in
[the walk](MINES2_ag.md#the-walk-of-2026-12-03).

**The blast**

1. Grill the face's layout and scene: the crew's marks, where they run, the safe spot, the gas's extent. The blast killed a crew member standing in `FACE` (seen on the walk of 2026-12-07); they now stand back up `LEG_4`. A, G
2. A wall-mounted satchel: placed like the tripmine, fired by the satchel's remote, firing a target on placement. A, code, M
3. The crew's lines: before (the radius, the risks), on placement (the run), after (too large, the gas). A, S
4. The crew's scripts: talk, then run to their marks when the charge is placed. A, M
5. The gas blast: a second, larger chain that kills at the face unless the player has backed off or taken cover. A, M
6. The face area rebuilt to the grill's layout. A, M

**Side road B**

7. Grill what makes the stretch past the fence uncomfortable. A, G
8. B lengthened, lit dimly or with a flicker, the old lamp kept. A, S
9. The blockage 400–800 units in: a fence, a locked fence door, signs. A, M
10. Lesson 1's miner says "take a sample"; the old-drift warning moves to someone at B's mouth. S, S

**The Sample and the chamber** (11-15) closed 2026-12-07: they moved to the gallery map with the third layout.

**The whole map**

16. Grill the supports again: steel that keeps its own shape, not the rock's. A, G
17. The tunnels' complexity: the plan grilled 2026-12-04 (bends, a `drift` line); the bend test map built and walked ("perfection"); how each was dug settled on the blast test map 2026-12-05; the changes in section grilled 2026-12-06 (niches, overbreak, the ditch); next build those three on a test map, then the spec reworked (lay-bys placed there). The third layout was generated on 2026-12-07 with WF as the one wandering drift: two more would go over the leaf budget. A, G
23. Grill the props met along the way, for the whole map: machines, tools, chairs, made or generated into `prefabs.map`. A, G
18. The walls fixed: what is wrong with them, in Andrei's words, first. A, ask
19-21 closed 2026-12-07: the lamps and the pump room done by the quick fixes (27); no Xen before the swap, so no transition to `XENO_14`.
22. The inventory showed one Shard stack apart after an empty cell: check for a grid bug. S, check, S
24. Walk the third layout (2026-12-07). Walked the same day; its work is below. A, done
25. The pump room's Record, the pumping log (`records.txt` id 12): drafted and placed by the pump on 2026-12-07; judge the text in the walk. S, walk
26. Bends on the haulage: the generator's drift needs side openings first, and the leaf budget room (8,058 of 8,192). S, code

**From the walk of 2026-12-07** — the quick fixes first (27), then one subject at a time, in this
order, the pillars last.

27. Quick fixes, regenerated and compiled 2026-12-07, unwalked: the crew moved back up `LEG_4` (the
    blast killed one inside `FACE`), `RAMP_2` off the crystal rock, a lamp over the pump room, a lamp
    at C's raise foot seen through the mesh, a work lamp at E's face, the Crew's assert silenced. A, walk
28. The water: the sump and the mouth's pool rendered as flat sheets. Fixed 2026-12-07: the ripple stretched in the three waters, the plain and glinting water translucent; walked, "looks better". S, done
29. The crystal props: the clusters read as planks. Fixed 2026-12-07: a `wallcluster` preset (a druse: one root, opening wide, lengths varied, leaning) on every wall and roof cluster; floors keep the cluster. Walked: "looks good". S, done
29a. The crystal topic (2026-12-07): the props faceted (`mn_crys`, "looks good"); the pool's crystals
    living under the water, dead above it; the shelf tried and dropped; living crystal gives light;
    `crystaltest` rebuilt with every configuration. Then grilled: water and crystal tied together
    ([the grill](MINES2_ag.md#water-and-crystal--grilled-2026-12-07)), built in these slices, each
    judged on `crystaltest` before the next. A, done
36. The stain: the mod's own `decals.wad`, derived stain variants, one or two under every crystal. Built on `crystaltest` 2026-12-07 (`decalpack.py`; the greybox `crystals` and `deposit` lines lay them, `stain=0` to leave one out): an amber bloom and a mottled sheen in the crystal's own colours; "good enough, pass". Into mines2 with 42. A, done
37. Collision by size: crystals 32 and longer solid, one `func_wall` per cluster; the small walk-through. Built on `crystaltest` 2026-12-07 (`solid=0` keeps a cluster a ghost; a deposit's prop that crosses another stays one); "good". Left: a tall cluster in a small pool has no collision ("no big deal"); clipnodes at 63% on the test map, measure mines2 at 42. A, done
38. The ore reworked: rooted, no boulders; the props' family, bigger and brighter; one entity per
    crystal, only the one hit breaks; 1-3 Shards by size; stumps occasional. Built on `crystaltest` 2026-12-07: presets `ore_b`/`ore_a`/`ore_s` (40-52, 44-62, 52-72 long), `mn_crys_ore` faceted and brightest, zones rooted by default; yield 1 under 48, 2 under 60, else 3, health 50 a Shard less 10; a stump on one in three of 52 or longer (a small one's was nearly the crystal). "The crystals look good". A, done
39. The pickaxe hits what is at the crosshair, before a nearer target at the swing's edge. Built 2026-12-07 (`crowbar.cpp`: a mining tool's line is lengthened by the hull's half width before the hull is tried); "seems to prioritize what's on the crosshair". A, done
40. `beam` and `blade` presets, and a climbable test row on `crystaltest`. Built 2026-12-07 after many rounds: the beam gypsum's octagon (upright side faces), near straight, a ridge end, a tone per face with the root glowing (`mn_crysbeam`, two sheets), emitting light, each its own section; blades a bed of aligned plates; the crossing out of the side walls made by `beampath.py`, which checks every jump against Half-Life's and prints the winning route. "I like it", all passed. A, done
41. The water scenes: the ditch dry, trickling, glowing down the levels; A's puddle irregular; D's sump
    lined with living crystal. Built on `crystaltest` 2026-12-07 (greybox `ditch ... stage=dry|plain|glint|glow`,
    cut in the rock round it, no stain along it; `puddle x y z radius= seed= stage=`): "truly looks
    amazing", puddles "great", the crystal-lined pit "looks great" but maybe not the pump room's. A, done
42. Into mines2: the mouth as the gallery's opening shot (no pool, the first jump onto a beam, the
    ditch running out over the lip), every cluster stained and solid, B overgrown behind its gate, E
    bare. This replaces 30. Built 2026-12-08, regrilled on the way: water only where it is (no ditch
    above -128), the gallery a lake held at -192 by the lower stage's pump in a niche at RAMP_3's foot,
    up a borehole to D, the main station; A drains through a drowned crack into FLOODED (a secret way,
    "a good proof of concept, refine later"); the mouth a shore, three beams over the lake, a fall a
    swim back. "Not final, but I like it": OK for now. A, done
31. The net looks good but doesn't tell its story: that it holds the rock up. Closed 2026-12-08:
    "the net is OK". A, done
32. The vein cracks have potential, but the brush they were painted with shows its pixels. Closed
    2026-12-09: veins as decals were tried (veintest, then mines2) and "looked better before"; the
    painted veins (`-0mn_vein1/2`) stay, final. A, done
33. WF's wander can't be seen in the dark. S, S
34. B's gate reads as a store door. S, S
35. Grill the steel pillars alone: they are pass-through. A, G

**Also open**

- Code: a *float* spawnflag on the item, with a slow turn or pulse, for the Sample.
- Code: a *blast-only* flag on the face's `func_breakable` (100 HP until then).
- Props set into the lining may float or sink where it steps.
- The junction vaults, to be revised (Andrei).
- Andrei's hand work in `prefabs.map` (four pillars, eight deposit units), to paste once the layout is frozen.
- The airlock stops cycling after the quake (MINES1_LEFT row 11).
- Set aside: the missing man; whose the quake was.
- Shooting a lamp out, for stealth.
- The dark map's name (`dark1` is a stub until its grill).
- Track in the side roads, if ever.
- The loco and the wagons rescaled to gauge 36 (Andrei's).

## Agreed

- Purpose: teach mining first; the blast and the Sample the set piece; side roads that end blocked or abruptly so the mine reads bigger than the road.
- The player arrives suited from `mines1` and leaves with mining learned, the Sample taken, and the way home shut.
- The Sample is a pure crystal cut free on a secret mission from above; the crew think the face is an ordinary one. The Heart is the source, under the mines.
- Gates, all hard: the face is rock until the blast; taking the Sample shuts the way back.
- At least five minutes of play; no enemies; Shards come from the deposits.
- Five side roads (2026-12-07): WF lesson 1, a b-tier deposit on a dry seam with a miner; A lesson 2, an a-tier deposit on a wet seam with a glinting puddle, the drip and the crew; B locked behind a gate, kept for `dark1`; C the raise behind mesh, climbing to a miner's stash; D the pumps over a drift drained to below the old water line; E a drilled heading. The jumbo went to `mines1`.
- The face is the only way on. The gallery, the geode and the collapse are a map of their own, split at the gallery's entrance; `mines2` ends at the mouth past the breach.
- Crystal grows in the water, never on top of it or out of it (the crystal grill, 2026-12-07, after Naica and the geodes): submerged crystal is living, bright and giving light (`mn_crys_live`, a texlight); crystal the fallen water left above it is dead, duller (`mn_crys`). No shelf at the waterline: built as boxes it read as trim (tried and dropped 2026-12-07). Tips stand above water only where the water has fallen.
- Water and crystal (grilled 2026-12-07): the crystal grows fast, in years, on the Heart's water, the mine's own included; the mine is about 100 years old. Every crystal sits on a stain, a decal of crust round its root, so crystal goes wherever the design wants it; real water only in a few chosen scenes (the ditch, A's puddle, D's sump), and only there is crystal living (bright, giving light). The ditch carries the gradient: dry at the top, trickling at -128, glowing at -192, running out at the mouth. Depth sets how much crystal; age shows only at B (overgrown) and E (bare). Water the mine made has straight edges, water the rock made an irregular outline. No pipe.
- The ore: rooted, no boulders; the props' family, bigger (40-72) and brightest; one entity per crystal, 1-3 Shards by size; stumps occasional. The pickaxe hits what is at the crosshair.
- Crystals 32 and longer are solid (entities, never world brushes); shards, tufts and crust are walk-through.
- The gallery climbs on beams: long, thick, flattened crystals, near horizontal (10-35 degrees), a stand-on face 48 or wider, blunt ends, out of a bed of blades (flat, jagged plates). The mouth is its opening shot, the first jump made in mines2.
- The water rules from `seamtest`: crystal grows only where the water reached, the old water line is the crust ending on the wall, and the water goes by the tier (dry b, glinting a, glowing s).
- The haulage way is flat-topped, 224 × 176; side roads arched, 128–160 wide; ramps are real slopes.
- Built supports, not rock pillars, and steel only where the rock needs it: mouths, junctions and faults.
- Track down the haulage's centre at gauge 36; no working train, the wagons are props.
- Modern era throughout, with one old line, a severed stub into B.
- Everything points to the face; in the chamber, everything points to the Sample.
- Amber is the crystal; green is kept for teleportation.
- No Xen before the swap (2026-12-07): the walls are rock and crystal veins only, no Xen texture or flora; the swap brings them in `dark1`. (Was: every xenified zone takes `XENO_14`.)
- Only meaningful crystal glows: the mineable ore and the spires, not the props.
- No `xen_tree`: it attacks, and the map has no enemies.
- A spent deposit keeps its boulder; deposit zones come in tiers by how far the crystal has reached.
- Every working light comes from a fixture the player can see; dead ends stay dark.
- The blast: the player brings satchels from `mines1`'s explosives room, mounts one on the face and fires it himself; the crew stay outside, unsuited.
- The blast lights the mine's gas into a second, bigger blast; the player must back off quickly or be in a safe spot; the crew talk first, run once the charge is placed, and comment after.
- Marked rock that can be blown hides secrets across the game (later).
- B gets longer, dimly lit or flickering, a fenced and locked blockage 10–20 m in, and past it a place uncomfortable to look at or be in.
- The Sample (grilled 2026-12-06, [DEMO_ag.md](../../design/DEMO_ag.md#the-sample--grilled-2026-12-06)) is the tip of a great crystal that rises from the geode's floor at a slant to the resonance point at its centre. The player climbs it, with floating platforms near the tip.
- The satchel opens the face into a crystal gallery (Naica-like beams), which leads through a crack into the geode.
- Every strike on the crystal rings deeper. The last one frees the tip: the glimpse, the dark, and the swap. The geode and the whole crystal body around it change places with Xen. `dark1` opens at the swap's edge, not in the chamber.
- Deposits show their water by tier: dry seams for bare rock, wet and dripping seams for richer finds.
- The tone: Quake 2 is not a bad thing.
- The tunnels get more complex in plan, along their length and in section, and each one shows how it was dug: drill-and-blast or a machine.
- Bends are built by the generator as mitred segments, from a `drift` line; hand clips only after the layout freezes.
- Every tunnel is drill and blast, no roadheader. It shows in the lookout sawtooth, round by round, and in a drilled face at each heading (gauss-shot decals). No half-barrels.
- Refuge niches only in tunnels with rails, and rare: placed by hand on the blind side of bends and along long straights.
- Overbreak by the generator, on by default: ragged pockets in the roof or an upper shoulder, never over steel, mouths, junctions, niches or bends.
- Haulage roads get a ditch along the wall away from the walkway, plated over wherever it would get in the way of passing. Its water is set per road: plain, with an amber glint, or glowing.
- The lay-bys go to the spec rework, the squeeze to the supports grill.

Detail for agents and the workflow: [MINES2_ag.md](MINES2_ag.md).
