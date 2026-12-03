# mines2 — the working mine

The map after `mines1`, grilled on 2026-11-22 as a redo of `shaft1` through the reset loop in
[MAP_WORKFLOW.md](../../workflow/MAP_WORKFLOW.md#the-loop-for-a-new-map), and given its own name the same day so
`shaft1` stays as it was. The idea is the cold open's (ROADMAP.md, *The cold open*), cut down: the station
moved to `mines1` on 2026-09-22, and the old workings and the maddened miner move to the next map.
`maps/mines2.rooms.txt` is the spec and `maps/mines2.plan.png` its plan; the first sketch was generated
to be walked before further adjustment. Andrei's hand work in `shaft1` — the four crystal pillars and
the eight deposit units — is kept in `prefabs.map`, to be pasted in once the layout is frozen.

**mines1 still points at `shaft1`:** its `cl_in` (and `cl_old`) must be retargeted to `mines2` (and the
dark map) for the walk in from mines1; until then, `map mines2` from the console.

## The brief — grilled 2026-11-22

**Purpose.** Primary: **teach a mechanic — mining.** Secondary: **set piece — the blast and the Heart.**
The texture of the whole map is *presenting the mine*: side roads that are blocked or end abruptly, so
the mine reads bigger than the road through it.

**The player leaves with** mining learned, the Heart in the Grid, and the way home shut behind them.

**Beats.**

1. Through mines1's air doors into the transit; the haulage way opens out ahead.
2. The side roads start: a drift caved in to the roof, the pump room over its sump with the drift beyond
   it under water.
3. **Lesson 1.** A working face off the road: a miner at one stable deposit tells the player to take a
   sample; the Prompt and the telegraph tutor do the rest.
4. The ventilation raise behind mesh, the fan heard above. Down to the next level.
5. **Lesson 2.** A side drift ending at a face with a second deposit, a normal vein: mining on one's own.
6. A new development heading ending in raw rock, a jumbo parked, nobody there. Down again.
7. **The face.** The crew; a worried line about the missing man; the foreman's word; the blast opens the
   rock.
8. **The chamber.** Arranged, symmetrical, wrong for a mine. The Heart inside a ring of deposits, stable
   and unstable mixed: the test of both lessons.
9. **The quake.** Taking the Heart brings the rubble down in the breach behind and opens the chamber's far
   wall: the way on is the next map, darker.

**Gates.** All hard.

- `rockface` — the face is rock until the crew's blast; story, not a puzzle.
- `collapse` — taking the Heart refills the breach; the only way on is the hole the quake opens.

**Budget.** At least five minutes of play: about 9,500 units of main road and 12,000 of side roads both
ways (about 70 s at a run), the rest in the two lessons, the crew and blast, and the chamber's ring.
Crew: `monster_miner` stand-ins. No enemies. Pickups: the Heart; Shards come from the deposits.

**Neighbours.**

- **Before: `mines1`.** In through its air doors, the player suited, at `lm_in`. mines2's transit
  mirrors mines1's `TRANSIT` (256 × 176, floor z 0) about the landmark, with the outer air door shut
  behind; walking back west returns to mines1 until the quake. **Grilled again 2026-12-03:** the seam
  is now the airlock itself, both doors shut, a cycle button and a ventilation cycle split across the
  change; `lm_in` at −3744 0 16, the box copied from `mines1.map` by the spec. `docs/maps/mines1/MINES1.md`, *Fix
  level transition*, has it whole. **The whole map moved 256 east** the same night: copied where it
  was, the airlock's west end reached x −4224, past the engine's ±4096. Every coordinate in the spec
  moved with it (geometry checked identical after the move); `dark1` stayed put, its `lm_dark` 256
  west of mines2's, which the engine does not mind.
- **After: the dark map** (name open): the old workings and the maddened miner, the mood shift. In at the
  chamber's quake hole, `lm_dark`. It ends at mines1's no-entry gate, `lm_old`, so **mines1's `cl_old`
  must be pointed at that map** when it exists.

## Side roads

| | Road | How it ends | Why it is there |
| --- | --- | --- | --- |
| A | Second working drift | Open, a dead end at a face with the second deposit | Lesson 2 |
| B | Old drift | Caved in: timber sets snapped, rubble to the roof | The mine is old and dangerous |
| C | Ventilation raise | A shaft up out of reach, mesh across its foot, the fan above | The mine is bigger than you can walk |
| D | Pump room | A flooded sump, the drift beyond it under water | Water is the mine's enemy; ties to mines1's sump |
| E | New development heading | Raw rock, drill holes, a jumbo parked, nobody there | The mine is still growing |

## Scale and section

The first sketch (2026-11-22) was walked: proportions right, the tunnels too big. Settled the same day
on three test strips (`maps/striptest*.rooms.txt`), at about 40 units to the metre:

- **The haulage way:** `profile=flat` (rounded shoulders, straight back), **224 × 176**. The first stretch
  narrows from mines1's transit (256 × 176) behind the air door.
- **Side roads and working drifts:** `profile=arch`, **128–160 wide**.
- **Junctions and bends:** `profile=vault`, rising above the drifts' crowns. To be revised (Andrei).
- **Ramps:** real slopes (`ramp`), not steps.

## Supports — settled 2026-11-22, reopened 2026-12-03

*Reopened by the walk of 2026-12-03 (below): the steel curves exactly as the rock does, which looks
unnatural. To be grilled again.*

Built supports, not rock pillars (those are a room-and-pillar working; not here). Steel only where the
rock needs it, which gives it its value: **two rounds at each mouth and junction, and faults** (the
rock steps in, the roof drops, `faultrock`, a drip), about one fault per long leg. Elsewhere bare rock;
rock bolts and mesh next. The haulage way's sets are flat-topped, every 48 with lagging on the back
(Andrei's second photo); the side roads' are yielding arches with four bolted clamps and base plates
(the first photo). The steel does not block the player.

## Second sketch — 2026-11-23

The first sketch's layout in the sections settled on strips 3–6: the haulage way `profile=flat` 224 × 176
with steel at its mouths and one fault a leg (HAUL_1, LEG_2, LEG_3, LEG_4); every side road a skinned arch
(`skin=24`, triangle pieces for the vertex tool, no steel); spill (`toe=both`) along the wall feet; the
bends vaults; the ramps real slopes; the track down the haulage's centre, transit to the face, at gauge 36
(about 900 mm; 2026-12-02, was mines1's 96, "a bit too large and unrealistic"; mines1 follows, tried in
the copy `maps/mines1_track.map`), with `path_track`s `MAIN_00`..`MAIN_09` (no working train: wagons are props from prefabs).
Changes from the first sketch: B ends in a rubble slope instead of timber sets and fill (timber sets in a
tight drift are in the backlog with the steel); the working face and A's face are the drifts' own dead
ends; C's mesh hangs at the raise's foot. Compiled clean on the first try: no leak, clipnodes 42 %,
world faces 38 % — the chamber's dressing and the hand work still have to fit in what is left.

## Textures

From the mine's theme, [TEXTURE_THEME.md](../TEXTURE_THEME.md) (2026-12-02): one rock, `-0TNNL_RCK1`, for
walls and roofs; the floor `-0mn_floor`; modern track and steel throughout, and **one old line, `OLD`**, a
severed stub from B's mouth to the fall (no spill in B, the track bed has the floor). Placeholders, in
[ART_DEBT.md](../../debt/ART_DEBT.md). Open: the chamber.

## Since the world grill — 2026-12-02

The world was grilled whole on 2026-12-02 (`docs/design/WORLD.md`, kept local). For this map:

- **The Heart is now the source, under the mines.** What the player cuts free here is **the Sample**, a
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
Sample. Not built; a first run, then judged in game.

**The materials.** Veins as **painted textures**, the cheap ground of the gradient; **clusters of
prisms as brushes** at chosen points only (faults, junctions, the chamber's mouth), `func_illusionary`
where they need not be touched. Both emit. **Organic Xen** in Half-Life's own textures and hues; **the
crystal is the skeleton and the flesh grows on it**, with junction textures between. Slots in
[TEXTURE_THEME.md](../TEXTURE_THEME.md), "The node and the front".

**The gradient.**

| Level | Crystal | Organic Xen | Sound |
| --- | --- | --- | --- |
| 0 | One thin vein at the fault; **the pump room's sump water glints amber** | — | The mine |
| −64 | First veins at the fault; lesson 1's deposit, veins round it | — | The mine |
| −128 | Veins common and running toward the face; lesson 2; veins in E's drilled face | **One patch** round a cluster in E, a `xen_hair` on it, **burnt by the militia** beside it (scorch, a can, a hand-written sign) | **The hum starts** |
| −192 | Walls shot through; clusters at the fault and thickening over the last ~200 units; **the face glows through its cracks** before the blast | Patches round the clusters, **some burnt and some not**; a `xen_plantlight` in the fault | The hum fills the road |
| Chamber | The geode | Fully converted; spores | Loudest; **stops dead when the beams break** |

The hum is `ambient_generic`, one per level, overlapping; the sound itself is debt (ART_DEBT.md).
No `xen_tree`: it attacks, and the map has no enemies.

**The chamber: a geode.** A low-sided dome (8 to 12 sides, for the budget: clipnodes 42 %, faces 38 % at
the second sketch), lined with crystals all pointing at the centre. Andrei's four pillars become its
largest rays; the ring of deposits stays round the centre, the test of both lessons. **The Sample
floats at the centre**, held by **amber beams** (`env_beam`, `env_sprite`) from the pillars, as the
crystals that heal the Nihilanth. **Amber is the crystal; green is kept for teleportation** — the first
green the player sees is the swap. Needs code: a *float* spawnflag on the item (every `CItem` drops to
the floor at spawn, `dlls/items.cpp:91`), and a slow turn or pulse.

**The blast** (*redesigned on the walk of 2026-12-03, below*). The player brings **satchels from `mines1`'s explosives room**, places them on the face,
draws back with the crew and **fires them himself** at the foreman's word: the game's first catastrophe
by his hand. The crew stay outside: no suits, and past the face the radiation is high. The face is a
`func_breakable` at **100 HP** (a satchel does 150, `sk_plr_satchel`) until a *blast-only* flag
exists. Later: the satchel becomes **a charge that sticks to a surface** (the tripmine's) and is fired
remotely (the satchel's), and **marked rock that can be blown** hides secrets across the game.

**The collapse: scripted.** Taking the Sample: the beams break one by one, the Sample's glow and the
geode's crystals die, dust streams, the shake, the breach comes down. **The player blacks out**, and
**`dark1` opens in the same chamber, ruined** — as Half-Life's test chamber after the cascade. The
sequence is tuned by trying it. The exit hole and `EXITWAY` move out of `mines2` into `dark1`.

**Third sketch, 2026-12-02 — built, not walked.** The spec carries the node: `rock=-0mn_vein1` from
lesson 1's drift and the −128 level, `-0mn_vein2` from the last ramp to the face; a sump light; E's
patch, burnt patch, cluster and `xen_hair`; −192's clusters and patches as `func_illusionary` slabs
and a `xen_plantlight`; the hum as `alien_hollow.wav` at three volumes (`targetname=hum`); the face a
`func_breakable` (100) with two `weapon_satchel` stand-ins before it; the chamber `profile=geode
sides=12` in `XENO_16B`, pillars moved to the diagonals, four `env_beam`s and a glow on the Sample;
`quake_mm` breaks the beams, kills the glow, the hum and the lights, shakes, and fades to black for
good. `light_surface` on `CRYS_3A` and both veins. The exit hole and `EXITWAY` are gone. Compiled
clean: no leak, 882 direct lights, faces 24 %, clipnodes 42 %. The vein placeholders are drawn by
`themetex.py` (`VEINS`) and packed into `topmod.wad`.

**Fourth pass, 2026-12-02 — judged in game: "doesn't look bad at all … the chamber looks very good
after so short an iteration".** Settled on the way:

- **Every xenified zone takes one texture, `XENO_14`** (a gradient of 14A, 14B, 14 was tried and
  dropped): the −128 level, the last ramp, the last leg, the face. Losing the Xen back to rock wants
  transition textures between `XENO_14` and the rock; none yet.
- **The crystal rock is `-0mn_crysrock`**, the rock warmed to amber with no streaks: the crystal on it is
  props. On −64.
- **Flora grows on `XENO_MUC1A`** (wet, fertile): the patches under the `xen_hair` and the plant-light.
- **Crystals are presets** from `maps/crystals.txt`, placed with the generator's `crystals` line
  (MAP_WORKFLOW.md): props `func_illusionary` without hulls, **the mineable crystal a vein** (`vein`,
  `mn_crys_ore`, brighter than the props) as a `func_deposit` with a hitbox a crystal, on the lessons'
  end walls and round the dais. The chamber's four rays are solid spires aimed 25° at the centre, the
  beams starting inside their points; the geode is lined with `crust` and `cluster` facing the centre.
- Budget after it: faces 33 %, clipnodes 55 % (from 42 %), most likely the veins' hitboxes; the first
  thing to thin if the dressing needs room. 6,900 direct lights, RAD about two minutes.
- Open: the crystals' shapes want more work (the great ones especially); props set into irregular
  lining by eye may float or sink.

**Fifth pass, the same day — the shapes, at Andrei's word.** The `cluster` is now his unit in
`maps/prefabs.map`, measured: six to eight long thin crystals of near one length, no sharp hero, opening
like a hand (keys `fan` and `falloff`). **The mineable vein is the same bunch, chunkier**, in
`mn_crys_ore`: no longer a line. **The spires are thicker, with a short point, rising out of a mass** of
lesser crystals of every height round their foot: the spire is solid (`heroclass=func_detail`), its mass
is not. Clipnodes down to 51 %, faces 33 %, 10,100 direct lights. 53 "ambiguous leafnode" warnings,
all in the deposits' hulls (crystals packed close), harmless so far.

**Only meaningful crystal glows** (Andrei, the same day): the props' `CRYS_3A` no longer emits, as a
light the player can't use is a red herring. The mineable `mn_crys_ore` emits (140), and the spires
do, retextured `CRYS_3B` (the props' twin) for a texlight of their own. **Each spire's edges carry
wavering amber beams**, foot to shoulder to tip, as the Nihilanth chamber's crystal shows them (32
`env_beam`, `ribbeams=beams`, so the Sample's pickup switches them off with the rest). Direct lights
down to 3,900. Then the spires to 80 % of their height (360) and 60 % of their thickness
(`herothick=0.15,0.195`), their mass with them; the Sample's beams leave from just under their tips
(`tipname=`, placed by the generator), and a leaning crystal's foot is sunk by its lean.

**Deposits, grilled the same day.** The mineable crystal is **chunky ore out of a boulder of rock**: the
boulder stays when the ore is mined (a spent deposit reads as spent), and each boulder's ore is its own
`func_deposit`. Boulders come in four shapes (lump, slab, wedge, knuckle) for play. **Deposit zones come
in tiers**, each boulders plus the props round them, written as `deposit TIER x y z` (`zone` lines in
`maps/crystals.txt`): **b** on bare rock the crystal has only reached, 1–3 boulders; **a** on crystal
rock, 3–5, with a crystal-rock patch; **s** the Sample's chamber, in `XENO_16B`, 7 and more. Lesson 1 is
an a-zone, lesson 2 a b-zone, the chamber an s-zone in a ring round the dais (the four veins are gone,
and with them the unstable one: none of the chamber's is unstable now). **The chamber is lined far
denser**: crust twice up every wall face, a cluster on each, both bands of the dome, clusters hanging
from the roof. **The transitions**: the blackout's `multi_manager` fires a use-only
`trigger_changelevel` to `dark1` at 8 s, about `lm_dark` at the chamber's centre; `dark1` (a stub)
has the chamber at the same place, so the player wakes where he fell, the black lifting over 5 s.
Budget: **planes 80 %** (the limit now, as props carry no hulls), faces 45 %,
clipnodes 54 %.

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
old lamp, its cable ending loose at the mouth, and `fill_b` so the fall reads. The cable (`cable` line)
runs transit to face 100 over the floor, 2 × 2 on brackets every 128, sagging 3 between them; a **junction
box** (10 × 10 × 12) at every turn, drop and split, with an arm to the rock; branches cross the roof to
the south roads; every lit lamp has a tee box and a lead. The lens is a placeholder (ART_DEBT.md, "The
mine's lamps"). The gauge-36 sketch before the lamps is backed up in
`E:\Projects\hl-materials\maps\backup\mines2-2026-12-02\`.

**The hum** was a one-shot: `alien_hollow.wav` has no loop cue, so it played once at load. It is
`alien_powernode.wav` now, at the same three points and volumes.

## The walk of 2026-12-03

Andrei played `mines1` into `mines2` through the airlock and on to `dark1`
(`2026-12-03 21-23.mkv`, 4:57; mines2 from about 2:05, at the airlock's door). The seam, the lamps,
lessons 1 and 2, the −192 level and the chamber's look all worked; the Sample is taken at 4:47, and
the quake, the blackout and the change to `dark1` all fire. **Overall: "the tone feels kind of
Quake 2, which is not a bad thing."** What he decided:

**The blast is redesigned** (replaces *The blast* above where they differ). In the walk the crew stood
at the face, nobody spoke, and the player blew himself up (67 → 51) with blood on the floor after.

- **The satchel is mounted on a wall like the tripmine** (the sticky charge *The blast* had as "later"
  is now the plan).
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

## Open

- **To grill:** the Sample scenarios (scenario 1 above), the supports, the tunnels' complexity, the
  blast's layout and its lines.
- Shooting a lamp out, for stealth (ROADMAP.md, Pillar 6).
- The dark map's name.
- Track in the side roads, if ever: at 36 the bed is 76 wide and fits a side road's floor.
- The loco and the wagons rescaled to gauge 36 (Andrei's), rail tops 11 above the floor.
