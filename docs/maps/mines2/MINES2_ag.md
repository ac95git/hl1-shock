# mines2 — the working mine — agent detail

The human summary is [MINES2.md](MINES2.md). This file holds the detail agents and tools work from.

The map after `mines1`, grilled on 2026-11-22 as a redo of `shaft1` through the reset loop in
[MAP_WORKFLOW.md](../../workflow/MAP_WORKFLOW_ag.md#the-loop-for-a-new-map), and given its own name so
`shaft1` stays as it was. The idea is the cold open's (ROADMAP.md, *The cold open*), cut down: the station
moved to `mines1`, and the old workings and the maddened miner move to the next map.
`maps/mines2.rooms.txt` is the spec and `maps/mines2.plan.png` its plan; the map is regenerated from the
spec. Andrei's hand work in `shaft1` — the four crystal pillars and the eight deposit units — is kept in
`prefabs.map`, to be pasted in once the layout is frozen. `mines1`'s `cl_in` changes to `mines2`;
`map mines2` from the console also works.

## The brief — grilled 2026-11-22

**Purpose.** Primary: **teach a mechanic — mining.** Secondary: **set piece — the blast and the Heart**
(the Sample, since the world grill). The texture of the whole map is *presenting the mine*: side roads
that are blocked or end abruptly, so the mine reads bigger than the road through it.

**The player leaves with** mining learned, the Sample in the Grid, and the way home shut behind them.

**Beats.**

1. Through mines1's air doors into the transit; the haulage way opens out ahead.
2. The side roads start: a drift caved in to the roof, the pump room over its sump with the drift beyond
   it under water.
3. **Lesson 1.** A working face off the road: a miner at one stable deposit tells the player to take a
   sample; the Prompt and the telegraph tutor do the rest.
4. The ventilation raise behind mesh, the fan heard above. Down to the next level.
5. **Lesson 2.** A side drift ending at a face with a second deposit, a normal vein: mining on one's own.
6. A new development heading ending in raw rock, a jumbo parked, nobody there. Down again.
7. **The face.** The crew; a worried line about the missing man (set aside, below); the foreman's word;
   the blast opens the rock.
8. **The chamber.** Arranged, symmetrical, wrong for a mine. The Sample inside a ring of deposits: the
   test of both lessons.
9. **The quake.** Taking the Sample brings the rubble down in the breach behind; the blackout, and
   `dark1` (see *The node*).

**Gates.** All hard.

- `rockface` — the face is rock until the blast; story, not a puzzle.
- `collapse` — taking the Sample refills the breach; the way on is `dark1`.

**Budget.** At least five minutes of play: about 9,500 units of main road and 12,000 of side roads both
ways (about 70 s at a run), the rest in the two lessons, the crew and blast, and the chamber's ring.
Crew: `monster_miner` stand-ins. No enemies. Pickups: the Sample; Shards come from the deposits.

**Neighbours.**

- **Before: `mines1`.** The seam is the airlock itself, both doors shut, a cycle button and a ventilation
  cycle split across the change; `lm_in` at −3744 0 16, the box copied from `mines1.map` by the spec's
  `copy` line. [MINES1_ag.md](../mines1/MINES1_ag.md#fix-level-transition), *Fix level transition*,
  has it whole. Walking back west returns to mines1 until the quake. **The whole map moved 256 east**
  (2026-12-03): copied where it was, the airlock's west end reached x −4224, past the engine's ±4096.
  Every coordinate in the spec moved with it (geometry checked identical after the move); `dark1` stayed
  put, its `lm_dark` 256 west of mines2's, which the engine does not mind.
- **After: `dark1`** (a stub; the dark map's name is open): the old workings and the maddened miner, the
  mood shift. It ends at mines1's no-entry gate, `lm_old`; mines1's `cl_old` points at it.

## Side roads

| | Road | How it ends | Why it is there |
| --- | --- | --- | --- |
| A | Second working drift | Open, a dead end at a face with the second deposit | Lesson 2 |
| B | Old drift | Caved in: rubble slope to the roof; to be redesigned (the walk, below) | The mine is old and dangerous |
| C | Ventilation raise | A shaft up out of reach, mesh across its foot, the fan above | The mine is bigger than you can walk |
| D | Pump room | A flooded sump, the drift beyond it under water | Water is the mine's enemy; ties to mines1's sump |
| E | New development heading | Raw rock, drill holes, a jumbo parked, nobody there | The mine is still growing |

## Scale and section

Settled on three test strips (`maps/striptest*.rooms.txt`), at about 40 units to the metre, after the
first sketch's proportions were right and its tunnels too big:

- **The haulage way:** `profile=flat` (rounded shoulders, straight back), **224 × 176**. The first stretch
  narrows from mines1's transit (256 × 176) behind the air door.
- **Side roads and working drifts:** `profile=arch`, **128–160 wide**.
- **Junctions and bends:** `profile=vault`, rising above the drifts' crowns. To be revised (Andrei).
- **Ramps:** real slopes (`ramp`), not steps.

## Supports — settled 2026-11-22, reopened 2026-12-03

*Reopened by the walk of 2026-12-03 (below): the steel curves exactly as the rock does, which looks
unnatural. To be grilled again (action 16).*

Built supports, not rock pillars (those are a room-and-pillar working; not here). Steel only where the
rock needs it, which gives it its value: **two rounds at each mouth and junction, and faults** (the
rock steps in, the roof drops, `mn_fault`, a drip), about one fault per long leg. Elsewhere bare rock;
rock bolts and mesh next. The haulage way's sets are flat-topped, every 48 with lagging on the back
(Andrei's second photo); the side roads' are yielding arches with four bolted clamps and base plates
(the first photo). The steel does not block the player. Timber sets in a tight drift are in the backlog
with the steel.

## Second sketch — 2026-11-23

The layout in the settled sections: the haulage way `profile=flat` 224 × 176 with steel at its mouths
and one fault a leg (HAUL_1, LEG_2, LEG_3, LEG_4); every side road a skinned arch (`skin=24`, triangle
pieces for the vertex tool, no steel); spill (`toe=both`) along the wall feet; the bends vaults; the
ramps real slopes; the track down the haulage's centre, transit to the face, at gauge 36 (about 900 mm;
mines1's 96 was "a bit too large and unrealistic"; mines1 followed on 2026-12-04), with `path_track`s `MAIN_00`..`MAIN_09` (no working train: wagons are props
from prefabs). B ends in a rubble slope; the working face and A's face are the drifts' own dead ends;
C's mesh hangs at the raise's foot.

## Textures

From the mine's theme, [TEXTURE_THEME.md](../TEXTURE_THEME.md): one rock, `-0TNNL_RCK1`, for walls and
roofs; the floor `-0mn_floor`; modern track and steel throughout, and **one old line, `OLD`**, a severed
stub from B's mouth to the fall (no spill in B, the track bed has the floor). Placeholders, in
[ART_DEBT.md](../../debt/ART_DEBT.md). Open: the chamber; the transitions between `XENO_14` and the rock.

## Since the world grill — 2026-12-02

The world was grilled whole on 2026-12-02 (`docs/design/WORLD.md`, kept local). For this map:

- **The Heart is the source, under the mines.** What the player cuts free here is **the Sample**, a
  pure crystal chosen for the experiment, on a **secret mission** from above; the crew think the face is
  an ordinary one. The player arrives **suited from `mines1`**.
- **The quake** behind the chamber: whose it was is open.
- **Its signs of people:** the working crew — tools, the quota board, the crew's break corner,
  hand-written signs, traces of the militia (a guard post toward the front), no live militia. The front
  proper is deeper, but the node pulls its first traces here: see "The node" below.
- The Crew here: miners and construction workers, the foreman.

## The node — grilled 2026-12-02

The map is **a mine closing on a node of the crystal network**: a place where veins converge and the
Heart's signal gathers. There the crystal grows pure and *ordered* — the Sample, the chamber's
symmetry — and the node pulls Xen ahead of the front, so its traces show here though the front is
deeper. **The visual rule: everything points to the face**; in the chamber, everything points to the
Sample.

**The materials.** Crystal as props (`crystals` presets, below) on `-0mn_crysrock`, the rock warmed to
amber with no streaks; **clusters of prisms as brushes** at chosen points (faults, junctions, the
chamber's mouth), `func_illusionary` where they need not be touched. **Organic Xen** in Half-Life's own
textures and hues; **the crystal is the skeleton and the flesh grows on it**, with junction textures
between. Slots in [TEXTURE_THEME_ag.md](../TEXTURE_THEME_ag.md), "The node and the front".

**The gradient.**

| Level | Crystal | Organic Xen | Sound |
| --- | --- | --- | --- |
| 0 | One thin vein at the fault; **the pump room's sump water glints amber** | — | The mine |
| −64 | First veins at the fault; lesson 1's deposit; the crystal rock | — | The mine |
| −128 | Veins common and running toward the face; lesson 2; veins in E's drilled face | **One patch** round a cluster in E, a `xen_hair` on it, **burnt by the militia** beside it (scorch, a can, a hand-written sign) | **The hum starts** |
| −192 | Walls shot through; clusters at the fault and thickening over the last ~200 units; **the face glows through its cracks** before the blast | Patches round the clusters, **some burnt and some not**; a `xen_plantlight` in the fault | The hum fills the road |
| Chamber | The geode | Fully converted; spores | Loudest; **stops dead when the beams break** |

The hum is `ambient_generic` (`targetname=hum`), one per level, overlapping, `alien_powernode.wav` at
three points and volumes (`alien_hollow.wav` has no loop cue and played once). The sound itself is debt
(ART_DEBT.md). No `xen_tree`: it attacks, and the map has no enemies.

**The chamber: a geode.** `profile=geode sides=12` in `XENO_16B` (8 to 12 sides, for the budget), lined
with crystals all pointing at the centre. Andrei's four pillars become its largest rays, on the
diagonals; the ring of deposits stays round the centre. **The Sample floats at the centre**, held by
**amber beams** (`env_beam`, `env_sprite`) from the spires, as the crystals that heal the Nihilanth, with
a glow on it. **Amber is the crystal; green is kept for teleportation** — the first green the player sees
is the swap. Needs code: a *float* spawnflag on the item (every `CItem` drops to the floor at spawn,
`dlls/items.cpp:91`), and a slow turn or pulse.

**The blast** (*redesigned on the walk of 2026-12-03, below; that wins where they differ*). The player
brings **satchels from `mines1`'s explosives room**, places them on the face, draws back with the crew
and **fires them himself** at the foreman's word: the game's first catastrophe by his hand. The crew
stay outside: no suits, and past the face the radiation is high. The face is a `func_breakable` at
**100 HP** (a satchel does 150, `sk_plr_satchel`) until a *blast-only* flag exists; two
`weapon_satchel` stand-ins lie before it today. The charge **sticks to a surface** (the tripmine's) and
is fired remotely (the satchel's). Later, **marked rock that can be blown** hides secrets across the
game.

**The collapse: scripted.** Taking the Sample: the beams break one by one, the Sample's glow and the
geode's crystals die, dust streams, the shake, the breach comes down. **The player blacks out**, and
**`dark1` opens in the same chamber, ruined** — as Half-Life's test chamber after the cascade. Built as
`quake_mm`: breaks the beams, kills the glow, the hum and the lights, shakes, and fades to black; at 8 s
it fires a use-only `trigger_changelevel` to `dark1` about `lm_dark` at the chamber's centre; `dark1` (a
stub) has the chamber at the same place, so the player wakes where he fell, the black lifting over 5 s.
The sequence is tuned by trying it. Sample scenario 1 (the walk) would replace the blackout where he
stands with a fall from the crystal's top.

**As built (passes three to five, 2026-12-02).**

- `light_surface` on `CRYS_3B` (the spires) and `mn_crys_ore`; the props' `CRYS_3A` no longer emits:
  **only meaningful crystal glows**, a light the player can't use is a red herring. `mn_crys_ore` emits
  at 140. A sump light.
- **Every xenified zone takes one texture, `XENO_14`**: the −128 level, the last ramp, the last leg, the
  face. Losing the Xen back to rock wants transition textures; none yet.
- **The crystal rock is `-0mn_crysrock`**, on −64. **Flora grows on `XENO_MUC1A`**: the patches under the
  `xen_hair` and the plant-light. E's patch, burnt patch, cluster and `xen_hair`; −192's clusters and
  patches as `func_illusionary` slabs and a `xen_plantlight`.
- **Crystals are presets** from `maps/crystals.txt`, placed with the generator's `crystals` line
  (MAP_WORKFLOW.md): props `func_illusionary` without hulls. The `cluster` is Andrei's unit in
  `maps/prefabs.map`, measured: six to eight long thin crystals of near one length, no sharp hero,
  opening like a hand (keys `fan` and `falloff`).
- **The spires**: solid (`heroclass=func_detail`), thick with a short point, rising out of a mass of
  lesser crystals of every height round their foot (the mass is not solid), aimed 25° at the centre,
  height 360, `herothick=0.15,0.195`, retextured `CRYS_3B`. **Each spire's edges carry wavering amber
  beams**, foot to shoulder to tip (32 `env_beam`, `ribbeams=beams`, so the Sample's pickup switches
  them off with the rest). The Sample's beams leave from just under the tips (`tipname=`, placed by the
  generator). A leaning crystal's foot is sunk by its lean.
- **Deposits.** The mineable crystal is **chunky ore out of a boulder of rock**, the same bunch as a
  cluster, chunkier, in `mn_crys_ore`: the boulder stays when the ore is mined (a spent deposit reads as
  spent), and each boulder's ore is its own `func_deposit` with a crystal as hitbox. Boulders come in four
  shapes (lump, slab, wedge, knuckle). **Deposit zones come in tiers**, written as
  `deposit TIER x y z` (`zone` lines in `maps/crystals.txt`): **b** on bare rock the crystal has only
  reached, 1–3 boulders; **a** on crystal rock, 3–5, with a crystal-rock patch; **s** the Sample's
  chamber, in `XENO_16B`, 7 and more. Lesson 1 is an a-zone, lesson 2 a b-zone, the chamber an s-zone in
  a ring round the dais; none of the chamber's is unstable.
- **The chamber is lined dense**: crust twice up every wall face, a cluster on each, both bands of the
  dome, clusters hanging from the roof.
- **Budget** (2026-12-04, bolts without collision): planes 80 % (the limit now, as props carry no
  hulls), clipnodes 40 %. The veins' hitboxes are the first thing to thin if the dressing needs room.
  15 "ambiguous leafnode" warnings, all in the deposits' hulls (crystals packed close), harmless so far.
- **Open:** the crystals' shapes want more work (the great ones especially); props set into irregular
  lining by eye may float or sink.

**Set aside:** the missing man (the worried line comes out of the face scene until he returns); whose
the quake was.

## Lamps — grilled and built 2026-12-02

**Every working light comes from a fixture the player can see.** The exceptions: the crystals' own amber
(the chamber, the face's cracks, the sump) and dim fills, 40 or under, named `fill_…`, only where a spot
would not read. The fixture is a caged bulkhead lamp in brushes (`greybox.py`'s `lamp` line: body, lens,
cage, about 12 × 8; steel, or timber in the old era), with a `light` 16 in front of the lens doing the
lighting (warm 255 220 170; 170 in the haulage, 100–130 in the side roads) and the lens glowing on its
own at 50. Placement: in the haulage on the **left-hand wall walking in**, ~384 apart, 88 over the floor;
in a side road at the crown, hung from the cable's tee; dead ends dark. **B is abandoned:** one dead
old lamp, its cable ending loose at the mouth, and `fill_b` so the fall reads (to be relit, action 8).
The cable (`cable` line) runs transit to face 100 over the floor, 2 × 2 on brackets every 128, sagging 3
between them; a **junction box** (10 × 10 × 12) at every turn, drop and split, with an arm to the rock;
branches cross the roof to the south roads; every lit lamp has a tee box and a lead. The lens is a
placeholder (ART_DEBT.md, "The mine's lamps"). The gauge-36 sketch before the lamps is backed up in
`D:\Projects\halflife\hl-materials\maps\backup\mines2-2026-12-02\`.

**The hum** is `alien_powernode.wav` (see *The node*).

## The walk of 2026-12-03

Andrei played `mines1` into `mines2` through the airlock and on to `dark1`
(`2026-12-03 21-23.mkv`, 4:57; mines2 from about 2:05, at the airlock's door). The seam, the lamps,
lessons 1 and 2, the −192 level and the chamber's look all worked; the Sample is taken at 4:47, and
the quake, the blackout and the change to `dark1` all fire. **Overall: "the tone feels kind of
Quake 2, which is not a bad thing."** What he decided:

**The blast is redesigned** (replaces *The blast* above where they differ). In the walk the crew stood
at the face, nobody spoke, and the player blew himself up (67 → 51) with blood on the floor after.

- **The satchel is mounted on a wall like the tripmine.**
- **The area is redesigned**: the allies are far too close to the blast.
- **Each NPC gets a script**: they talk, then **run once the satchel is placed**. Their lines say what
  the blast radius is and what the risks are.
- **The blast lights the mine's gas** and sets off a second, bigger blast, like the vanilla one where
  the HECU soldier places a satchel to blow up Gordon. **The player must back off quickly or be in a
  safe spot.** Afterwards the crew comment on it: unexpectedly large, the gas in the area.

**Side road B, the old drift, doesn't sell the story.** It was too dark to read the fall.

- Make it a bit longer, light it slightly or with a flicker.
- **A blockage 10–20 m in** (400–800 units): a fence with a fence door, a lock and signs.
- **Past the blockage, make it uncomfortable to look at or to be in.**

**The large crystals and the Sample scene need work.**

- **The Sample needs the right look**: both a crystal and a rare artifact.
- **Several scenarios are to be grilled.** Scenario 1: the Sample is mined as **the tip of a bigger
  crystal**, whose base looks too sturdy to break. The player reaches it by climbing **small floating
  platforms**. When the quake comes, **the ground he stands on at the top crumbles**, he falls and
  loses consciousness (in place of the blackout where he stands).

**The whole map.**

- **The walls are to be fixed.**
- **The supports are to be grilled again.** The steel sets (his "resistance structures") curve exactly
  as the rock does, which looks unnatural. This reopens *Supports* above.
- **The tunnels are to be made more complex.** Today each one is a straight line with a point of
  interest at the end.

What the walk showed and Andrei did not comment on is in the action points below, marked S.

### Action points

Marked **A** are Andrei's decisions above; **S** the agent's suggestions for what the walk showed, not
yet agreed. **G** needs a grill before it can be built. Sizes as in [MINES1_LEFT.md](../mines1/MINES1_LEFT.md).

| # | Action | Kind | Size |
| --- | --- | --- | --- |
| **The blast** | | | |
| 1 | Grill the face's layout and the scene: where the crew stand, where they run, the player's safe spot, the gas's extent | A, G | — |
| 2 | **A wall-mounted satchel**: the tripmine's placement (stuck to the surface it is aimed at), fired by the satchel's remote; the placed charge fires a target so the scene can follow | A, code | M |
| 3 | The crew's lines in `crew_lines.txt`: before (the radius, the risks), on placement (the run), after (the blast too large, the gas) | A | S |
| 4 | The crew's scripts: talk, then run to their marks when the charge is placed (`scripted_sequence` or a run-to-point on the placement's target) | A | M |
| 5 | **The gas blast**: the face's charge sets off a second, larger chain (`env_explosion`s, shake, fire, dust) that reaches the player unless he has backed off or taken cover; its damage tuned to kill at the face | A | M |
| 6 | The face area rebuilt to the grill's layout: the safe spot, the crew's marks, room to back off | A | M |
| **Side road B** | | | |
| 7 | Grill what makes the stretch past the fence uncomfortable (dark, sound, the bad air, Xen, the geometry going wrong) | A, G | — |
| 8 | B lengthened, lit dimly or with a flickering lamp (a light style), the old lamp kept | A | S |
| 9 | The blockage 400–800 units in: a fence, a fence door with a lock (`func_door`, locked sound), signs | A | M |
| 10 | Lesson 1's miner gets the "take a sample" line; the old-drift warning moves to someone at B's mouth, where the fence now backs it up | S | S |
| **The Sample and the chamber** | | | |
| 11 | Grill the Sample scenarios, scenario 1 first (the tip of a great crystal, floating platforms, the top crumbling, the fall, the blackout) | A, G | — |
| 12 | The Sample's look: a crystal and a rare artifact at once. A model, in the agent's lane or Andrei's | A | M |
| 13 | The great crystals reworked to the scenario chosen | A | M |
| 14 | The chamber's floor dressed: a flat field today (4:24) | S | S |
| 15 | The three `xen_spore`s: placed where they read as growth, not as a creature at a doorway (4:21) | S | S |
| **The whole map** | | | |
| 16 | Grill the supports again: steel that keeps its own shape, not the rock's | A, G | — |
| 17 | Grill the tunnels' complexity: bends, branches, things met on the way and not only at the end; then the spec reworked | A, G | — |
| 18 | The walls fixed: what is wrong with them, in Andrei's words, before any work | A, ask | — |
| 19 | Lamps where the walk went dark: the junction at 3:06–3:09, the ramp down at 3:24–3:27, the drift back from lesson 2 | S | S |
| 20 | The pump room: a lamp, and the sump's amber glint the node wants (green and dark today) | S | S |
| 21 | Transition textures between the rock and `XENO_14` (the edge shows at 3:15–3:21; TEXTURE_THEME.md) | S | M |
| 22 | The inventory at 4:48: one Shard stack apart, an empty cell before it; check whether that is a grid bug | S, check | S |

## The tunnels — grilled 2026-12-04

Action 17, first part: the plan. Today each tunnel is a straight box with a point of interest at its end.

- **All three kinds of complexity:** the plan (bends, kinks, a road that wanders), things met along the
  way, and the section (swells, pinches, a dropped roof). **And each tunnel shows how it was dug:**
  drill-and-blast leaves a rough, irregular section with the half-barrels of the drill holes in the
  walls; a machine (roadheader, borer) a smooth, even one with the cutter's grooves. That goes with the
  section's grill.
- **Things met along the way are a grill of their own** (action 23), for the whole map, not only the
  tunnels: props made or generated into `prefabs.map`.
- **The plan first, settled on a bend test map**, `maps/bendtest.rooms.txt`, archived when done like the
  test strips.
- **A bend is mitred segments, built by the generator**: each a box clipped by two planes at its ends,
  the section true all round. Floor and roof flat, no steps (a slope is still `ramp`'s). Rough rounds,
  the arch's triangle skin and the toe are built in each segment's own frame and turned into place; at a
  mitre the inner side is cut short. Andrei's clip and vertex tools are for polish after the layout
  freezes: a regeneration wipes hand clips.
- **The spec line is `drift`**, a centre-line polyline like `track`:
  `drift NAME x y z  x y z … profile=flat|arch w= h= radius= seg= wander=amplitude,length`. Each corner is
  rounded by `radius` (long: the sweep; short: the kink); `wander` drifts the line left and right, seeded
  by name. `room` stays for boxes. The Map Planner learns to draw a drift after the test.
- **Track round a sweep**: `track` takes only straight or 45° legs; it learns to follow a drift's
  segments, mitred at each.

**The test strip**, west to east, each piece with straight runs either side, no steel, fill light only,
`rough=8` and `toe=both` on:

| # | Piece | Numbers | Tests |
| --- | --- | --- | --- |
| 1 | Haulage sweep | `profile=flat` 224 × 176, 45° at radius 512, segments 64, track at gauge 36 | the sweep |
| 2 | Haulage sweep | the same, segments 128 | smooth or faceted, against 1 |
| 3 | Haulage sweep | 45° at radius 1024, segments 64 | long or short, against 1 |
| 4 | Side-road kink | `profile=arch` 144 wide, skinned, 35° at radius 64 | the jog |
| 5 | Side-road wander | the same arch, `wander=32,512` over about 1500 | following a vein |

On a 224-wide road the sight line along the inner wall reaches about 950 at radius 512 and 1350 at
1024; the legs are 1300–1500, so 512 hides a leg's end and 1024 barely does.

**Built 2026-12-04, not yet walked.** `maps/bendtest.rooms.txt` → `maps/bendtest.map`, compiled clean
(no leaks, errors or warnings), `map bendtest`. Each sweep is a jog: 45° out and 45° back, so both
ends meet a station room square. Stations between the pieces (START, ST1, ST2, TURN, ST3, END), fill
light every ~320, all equal. What the build found:

- **The kink is a sharp mitre, not a curve.** Radius 64 is under half the arch's width plus its rock
  (128), so a curve's inner wall would cross itself; the generator keeps any such corner as one mitre.
  A curved kink needs radius 160 or more on that arch.
- **Bends are dear in clipnodes, but only through the bolts.** The rock-bolt plates are a
  `func_illusionary`, which still gets collision hulls of its own; turned, one bent haulage drift's
  plates took 40% of the map's clipnodes, the drift itself 2.7%. Drift bolts are `zhlt_noclip` now.
  The whole test map: clipnodes 66%, planes 58%, faces 29%. Rooms' bolts took `zhlt_noclip` too
  (2026-12-04): mines2's clipnodes 55% → 40%, planes 83% → 80%.
- **Walked by Andrei the same day: "almost perfect"**: walls, floors and roofs very good; the spill
  at the wall feet looked like broken geometry. Measured: 30–50% of the spill strip was bare (pieces cut
  by a mitre and dropped as slivers) and it stepped up to 4 units at the arches' joints. Rebuilt: the
  spill is now laid along the bent line, corners on the joints, never cut (0% bare on the haulage,
  steps under 1.3); a flat drift's rounds end clear of its joints; the spill's inner edge stands 2 over
  the floor (a zero-high wedge off the grid is an illegal brush). Compiled clean; clipnodes 52%.
  Walked again: "perfection". The bend is settled.

### How a tunnel was dug — grilled 2026-12-04/05

- **Drill and blast throughout** (a jumbo, as at E's heading); no roadheader.
- The signs that read as blasted, shown on `maps/blasttest` (three headings off one hall):
  - **The lookout sawtooth**: room key `lookout=N` (flat, or an unskinned arch), `dug=lo|hi` the end
    it was driven from. Each round gets a wedge per wall, N thick at its collar and nothing at its far
    end, chamfered 2:1 under the shoulder; the spill leans with it. **At 6 it reads well** (Andrei,
    2026-12-05).
  - **The drilled face**: room key `face=lo|hi` puts infodecals of valve's `{GAUSSSHOT1` on that end in
    a round's pattern (burn cut round a relief hole, two squares of helpers, stoping rows centred on the
    cut, contour holes inside the outline, lifters), about 46 on a 224 x 176 face. Decals, on Andrei's
    call: they lie on the real rock, jagged or not. A decal lands within 5 units of its origin, so each
    stands 2 off the face. First tried as a texture on a plate (`mn_drillface`, dropped), then with
    `{BIGSHOT1-5`, which barely showed on the rock. **`{GAUSSSHOT1` reads good** (Andrei, 2026-12-05).
    A hole of our own would mean shipping a `decals.wad` of our own with valve's in it.
  - **Half-barrels: tried and dropped** (2026-12-05). A groove texture, then placed round by round;
    at this resolution it read as stripes, not drill marks, and the other two signs tell the story.
    Don't bring it back.

### Changes in section — grilled 2026-12-06

Five changes were put up (Q10). Three are taken here, one goes to the spec rework, one to the supports.

- **Refuge niches.** Only in tunnels with rails, and much rarer than in a real mine. Each is placed by
  hand in the spec (one line each), on the blind side of a bend or partway down a long straight with no
  side road: about 2–3 on mines2's haulage. 48 wide, 32 deep, 112 high, flat top, with a short lookout
  of their own. A dull, chipped white band runs round the mouth. They sit on the walkway side.
- **Overbreak.** Generator key `overbreak=N`: average spacing in units, default about 10 rounds (1280),
  0 = off, seeded so a regenerate doesn't move them. On by default for blasted tunnels. Mostly in the
  roof, sometimes an upper shoulder. 1 round long (sometimes 2), 16–48 into the rock, ragged and
  narrower than the tunnel. Built as a pocket cut into the rock above the lining. Never over steel,
  mouths, junctions, niches or bend joints. The lamp cable spans across the gap.
- **The ditch.**
  - **Where:** haulage roads only, along the wall away from the walkway and niches, with the track
    between. Short side roads get none.
  - **Key:** a generator key per road, `ditch=plain|glint|glow`; without it the road has no ditch.
  - **Size:** about 16 wide and 12 deep, cut ragged in the rock, no concrete.
  - **Plates:** a steel plate covers it wherever it would get in the way of passing: mouths,
    junctions, crossroads (Andrei's addition).
  - **The water:** a water texture laid in the cut. Each road has one stage, Andrei's call ("artificial
    but cheap"), rather than a gradient by distance:
    - `plain`: dark, with rust-orange and white staining;
    - `glint`: amber specks, for the roads near the node;
    - `glow`: a lit amber texture plus a dim light every so often, only where the crystal is meaningful
      (D's sump).
  - **Not built:** the fall toward the sump (real roads fall 1:200–1:500, which can't be seen) and the
    trickle sound. Both wait for the props or sound pass.
- **Lay-bys** (a wider stretch where wagons pass): to the spec rework, placed by hand where the track
  is.
- **The squeeze** (a stretch narrowed by bad ground): to the supports grill (action 16).

**Next:** a roadmap grill toward a demo or trailer (Andrei, 2026-12-06), which may reorder what
follows. After that: build the niches, overbreak and the ditch on a test map; the supports
(action 16); the props (action 23); the spec reworked.

## The walk of 2026-12-07

The third layout, recorded as `2026-12-07 12-44.mkv` (2:46, repo root, untracked). Read by the
agent at 2 s a frame; Andrei's notes and verdicts in quotes.

| When | Where | Seen | Call |
| --- | --- | --- | --- |
| 0:00 | HAUL_1 | Track, steel, cable, lamps read well | keep |
| 0:04 | B_MOUTH | The gate is a plain steel double door with spill against it: a store door | action 34 |
| 0:09–0:20 | PUMP | Near black: one lamp at the pump for a 450 × 510 room; the pump an unlit box; the sump's `!mn_water` a flat tan sheet; the clipboard just visible | lamp added (`-2080 -600 200`); water is action 28 |
| 0:22 | haulage, by the steel | The mesh under the roof. "Looks good but doesn't deliver the story that it keeps rocks from falling." The bolt plates float off the jittered rock (1:07) | action 31 |
| 0:30–0:44 | WF | Reads as a straight dark tube, the wander unseen; the miner, the b deposit and his line work | action 33 |
| 0:57 | VENTWAY | "ventway??": a chain-link onto black; nothing says it breaks or what is behind | lamp at the raise foot (`-448 -600 40 wall=-y`) |
| 1:08 | RAMP_2 | "Glowing walls, a bit misplaced": `rock=-0mn_crysrock` on a ramp with no deposit | rock removed |
| 1:13 | LEG_3 | `-0mn_vein1`: "potential, but the brush they've been painted with is obvious as pixels can be seen" | action 32 |
| 1:21–1:36 | E_WAY / E_FACE | Black past the mouth lamp; the drilled face only by flashlight. Andrei: a work lamp | lamp `1360 -1000 -40 wall=+y`. A cable to the face cost the leaf budget (8224 > 8192) and was reverted |
| 1:42–2:02 | A_WAY / A_FACE | The best beat: lit face, the crew, mining, Shards. The miner says "Don't go up the old drift": action 10 still wants it at B's mouth. The puddle's glint not seen | keep |
| 2:18 | LEG_4 | `crystals cluster` props read as flat parallel slabs, planks | action 29 |
| 2:24–2:28 | FACE | The face a flat grey square; after the satchel a crew member lies dead in the rubble, blood on the wall | crew moved to `1680 -2250` / `1640 -2100`, ~600 from the charge (satchel radius 375) |
| 2:30–2:44 | MOUTH | A plain box; the `!mn_watglow` pool a flat orange sheet you can swim into; crystals stand on it like a fence | actions 28–30 |
| all | Crew | `ASSERT FAILED: pszSentence != nullptr (subs.cpp@445)` on screen whenever one speaks: the base plays the Crew's null groups | `CCrew::PlaySentence` returns on null |

Action 28, the water (2026-12-07): a turbulent surface is drawn fullbright, so the ripple is all that reads, and the first placeholder squeezed !WATER1's 7-27 luminance to 21-29. `themetex.py derive_water` now stretches the ripple over the full range; the plain and glinting `func_water` take `rendermode=2 renderamt=150` / `170`; the glowing pool stays opaque.

Andrei: "the steel pillars are pass through" — a grill on the pillars alone, last in the queue (action 35).

## Water and crystal — grilled 2026-12-07

Andrei, after `crystaltest` was rebuilt: the water texture and most crystals look good, but the way
they are tied together in the maps does not sell; the pools are rectangles, crystals grow on dry rock
as well as in water, and drawing water everywhere crystal goes limits placement. 15 questions.

**Before the grill, the same day:** the shelf (boxes of crystal along the waterline) was tried and
dropped: it clipped, and boxes read as trim. Living crystal (`mn_crys_live`, under water) became a
texlight (`light_surface _tex=mn_crys_live`, 60). The `water=Z` option on greybox's `crystals` line
cuts each brush at the surface: living below, dead (the preset's texture) above.

| # | Question | Decision |
| --- | --- | --- |
| 1 | How fast does the crystal grow? | Fast, years to decades: the Heart's code, not chemistry (DEMO_ag "The Sample"). The mine is about 100 years old ("somewhat", confirmed by the questions after) |
| 2 | Which way does the water move? | Downhill to the face. The mouth's pool does not stay: the mouth is the gallery's start, big crystals climbed to the geode (Naica's beams). Pools as such disliked: water everywhere limits crystal placement |
| 3 | What says "water made this" with no water in sight? | A stain under every crystal and deposit; real water only in a few chosen scenes; crystal is living (glowing) only there |
| 4 | The thread down the map | The haulage ditch: dry (`mn_ditchbed`) at 0 to -64, a trickle with a glint at -128, running and glowing at -192 with living crystal in it. No rising main; the pump log says it in words |
| 5 | What the stain is | A decal: the mod's own `decals.wad` (valve's plus ours; the engine reads the mod's copy), three or four derived stain variants 64-128 across, one or two under each cluster's root, sized to it, turned at random. A patch brush would float and sink like the shelf |
| 6 | What sets how much crystal | Depth, toward the face. Age only at B (overgrown as far as its lamp shows, seen through the gate: a teaser for dark1) and E (bare, drilled last month) |
| 7 | The water's shapes | Man-made water straight-edged: the ditch, D's sump (crystal lining a concrete pit). Natural water irregular: one convex brush of 6-8 uneven sides from a centre, size and seed, shallow, the stain at its edge: A's puddle |
| 8 | The ore's shape | The props' family: long, six-sided, pointed, faceted; 40-72 long, `thick` 0.15-0.2; brightest (`mn_crys_ore`) and giving light. b 1-2 short, a 3-4 mid, s 5+ long |
| 9 | What the ore grows from | Rooted (greybox `rooted=1`), no boulders. Stumps (the lowest few units, thinner than the crystal, hidden in it until it breaks, dull) left occasionally. Andrei: digging must feel good: only the crystal hit breaks (one entity per crystal: check the edict budget); the pickaxe picks what is at the crosshair before a nearer target off it (code review of its hit selection) |
| 10 | Yield | Per crystal, by size: 1-3 Shards |
| 11 | mines2's mouth | The gallery's opening shot: two or three beams near horizontal across the space, clusters at their feet, the first jump from the breach's lip made in mines2, the change level beyond; the ditch's glowing water runs out over the lip |
| 12 | Which crystals block | Andrei: none do today, the player walks through. Crystals 32 and longer solid, as entities (one `func_wall` per cluster's solid crystals, the deposit entity for ore), never world brushes (the leaf budget); shards, tufts and crust walk-through |
| 13 | The beam (Andrei's Naica photo: the long beam rising from the bed) | A new preset: 384-768 long, 48-80 wide, flattened (narrow 0.5-0.7 of wide) with the broad face up, a blunt angled end, 10-35 degrees off horizontal, out of a bed; faceted, the gradient along its length; solid. Jumps at Half-Life's distances: about 128 across running, 48 up |
| 14 | The bed | A new preset, `blade`: flat four-sided plates (narrow 0.15-0.3 of wide), 24-96 long, a short angled tip, 10-16 in a patch about 96 across, spread about 60 degrees; at beams' roots, the gallery's floor and roof, the mouth's walls. Collision by the rule: a bed is rough, mostly jumped over |
| 15 | Order | The stain; collision; the ore (with the pickaxe's targeting); `beam` and `blade` with a climbable row; the water scenes; then mines2. Each slice judged on `crystaltest` first |

**Slice 36, the stain, built 2026-12-07.** `hl-tools/map/decalpack.py` writes `wads/decals.wad`: valve's 222 decals byte for byte, then `{MN_RUST1-3` (a soft bloom, `mn_crys`'s mid face 177 94 18) and `{MN_CRUST1-3` (a mottled sheen with soft flecks, the light face 214 116 24), 128, 128 and 64 across. A decal is a gradient: a grey ramp, index = opacity, palette 255 the colour. greybox's `crystals` line lays one bloom and one sheen at the root (the 128s under presets 40 or longer, the 64s under the small), the `deposit` line one at the centre and a ring at 0.6 of the radius; `stain=0` leaves them out. Traps found: the names are upper case, as all valve's (lower case showed nothing); the point sits 1 off the nominal surface (8 off showed nothing); **the engine reads decals.wad only at startup**, so restart Half-Life after an install. Colours tried: brown and grey-white ("not flattering"), pale honey blotches (read badly), specks ("too much as dots"). Install by hand like `topmod.wad` (`--install`).

**Slices 37-40, built 2026-12-07.** Collision: crystals 32 and longer are one `func_wall` per cluster (`SOLID_CRYSTAL` in greybox; `solid=0` keeps a ghost). The ore: presets `ore_b`/`ore_a`/`ore_s` (40-52, 44-62, 52-72 long), `mn_crys_ore` faceted, zones rooted by default, one `func_deposit` per crystal, yield 1/2/3 under 48/under 60/longer, health 50 a Shard less 10, a stump on one in three of 52 or longer. The pickaxe: a mining tool's line is lengthened by the hull's half width (16) before the hull is tried (`crowbar.cpp`). The beam (`shape=1`): `section=2` gypsum's octagon, upright side faces `sideface` of the half height, every beam its own (top and underside 0.4-0.6 of the width, flank faces, corners, end); `taper` 0.9-1; `ridge=1` the end a short ridge (cap 0.3-0.5 by 0.1-0.2), off-centre inside the outline; `facets=1` gives each face a tone column of `mn_crysbeam`/`mn_crysbeam2` (192x256, three 64 columns, root glowing, mottled higher), lit from above; a `light_surface` on both textures. Flat 0.65-0.75 keeps the upper faces near 31 degrees: the whole top is a landing. Tried and set aside: a trapezoid section, a flat hexagon (knife edge at the flank), the stretched `mn_crys` stripes, a point, a chisel, an even flat cap. The blade: four-sided plates `align`ed within 25 degrees, upright, fanned. `give=1` on a crystals line drops crystals crossing ones already placed. **`hl-tools/map/beampath.py`** makes a crossing: beams out of a gallery's side walls, each heading 15+ degrees off the last, every jump checked (speed 320, jump 45, gravity 800; gap 48-180 and within 72 per cent of reach; up 40, down 32), climbing evenly to the goal; it prints the route and the lines. Andrei's `crystaltest_challenge` (five beams, gaps 50-200) set the distances. Traps: `MaxRange` (`maxrange` header, default 4096) blanks a long map's far end; the world ends at +/-4096, so crystaltest moved 1280 west.

**Slices 41-42, built 2026-12-07/08.** greybox `ditch x0 y0 x1 y1 z= stage=dry|plain|glint|glow` (cut in the room's rock, no bed texture, no stain; glow 6 deep with `mn_crys_live` crust every 72 and a dim light every 192) and `puddle x y z radius= seed= stage=` (a convex brush of 6-8 sides, 2 deep, the stain at its edge). mines2's water, regrilled while building:
- **Only where the water is.** No ditch above -128 (the dry ones also ran under the supports and the ballast). LEG_3 at -128: a glint ditch on its west side, split at A's mouth.
- **The lower stage.** The gallery seeps through the rock at -192: a glow ditch along LEG_4 48 off the south wall (clear of the supports), from the face west to `NICHE` at RAMP_3's foot (x 528-656, south wall): a sump, a working pump (`pumper.wav`), its suction pipe, a riser into the roof, a borehole up to D's sump. D is the main station; Record 12 says it (Day 12).
- **A to D.** A's puddle seeps into a crack in A_FACE's south-west corner: `DIVE_1-3`, down a ramp into the water, about 300 fully under rock (roof -176), up in FLOODED's south end. FLOODED's water dropped to -144, 16 under A's floor; the dead crust stays at 48. A secret way through.
- **The mouth.** `MOUTH` 2368..3200 x -2496..-1856, -384..256. A shore (solid, top -192) past the breach, the lake (`!mn_watglow`) to -196, living crust on its bed and walls under it, three beams (`beampath.py ... --water -196`, seed 3) to a ledge at -96 with the changelevel. A fall is a swim back; no ladder.
- **Clusters.** B: seven wallclusters/tufts and two shards, dead (keep 30+ inside the arch skin). E: bare. A's deposit one crystal a zone, radius 48 (count 3,4 overlapped itself). A cluster on a wall with supports fits between their legs (about 52 apart).
- **Budget** after: world leaves 8118/8192, clipnodes 52%. Anything more in world brushes must be paid for elsewhere.
- **Veins as decals, tried 2026-12-08/09 and set aside** (action 32: "looked better before"; the painted `-0mn_vein1/2` stay). Kept as tools, unused in mines2: `info_decal_list` (`dlls/world.cpp`: one entity sprays a list file `maps/<map>_decals.txt`, "x y z NAME" a line, so hundreds of decals cost no edicts); greybox `veins=N` on a room (N every 100 of length on each long wall, found on the rock's real face by a walk from the room's middle; writes the list, mapcheck installs it); `{MN_VEIN1-6` in `decals.wad` (four level, two slanted 20 degrees); `-0mn_veinrock` / `-0mn_veinlit` (vein2's warmth without its lines; the lit one meant for a weak `light_surface`); `maps/veintest`. **The engine's static decal cap, measured:** `r_decals` is 4096, but a map's static decals reach the client only to about 1350-1430; the last sprayed are dropped without a word (veintest, both orders). greybox now refuses a map over 1200 static decals (stains, drill holes, veins). A decal is one texel a unit and cannot be scaled: up close it shows its texels whatever is drawn.
- **Traps.** `beampath.py --water Z` lands only on what is 8 clear of the water. The toe's inner edge sits 1 under the floor: on it, pieces with one top corner at zero height were illegal brushes; lifting it 1 over cost 124 world leaves, splitting the pieces into tetrahedra 436.
## Open

- **The Sample was grilled 2026-12-06** in [DEMO_ag.md](../../design/DEMO_ag.md#the-sample--grilled-2026-12-06):
  the gallery, the great crystal's climb, the strikes, the swap of the whole crystal body. It supersedes
  "The node" here wherever the two disagree (the floating seed, the beams breaking, `dark1` in the ruined
  chamber).
- **To grill:** the supports, the props along the way, the blast's layout and its lines.
- Shooting a lamp out, for stealth (ROADMAP.md, Pillar 6).
- The dark map's name.
- Track in the side roads, if ever: at 36 the bed is 76 wide and fits a side road's floor.
- The loco and the wagons rescaled to gauge 36 (Andrei's), rail tops 11 above the floor.
