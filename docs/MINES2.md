# mines2 — the working mine

The map after `mines1`, grilled on 2026-11-22 as a redo of `shaft1` through the reset loop in
[MAP_WORKFLOW.md](MAP_WORKFLOW.md#the-loop-for-a-new-map), and given its own name the same day so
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
  behind; walking back west returns to mines1 until the quake.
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

## Supports — settled 2026-11-22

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
bends vaults; the ramps real slopes; the track down the haulage's centre, transit to the face, at mines1's
96 gauge, with `path_track`s `MAIN_00`..`MAIN_09` (no working train: wagons are props from prefabs).
Changes from the first sketch: B ends in a rubble slope instead of timber sets and fill (timber sets in a
tight drift are in the backlog with the steel); the working face and A's face are the drifts' own dead
ends; C's mesh hangs at the raise's foot. Compiled clean on the first try: no leak, clipnodes 42 %,
world faces 38 % — the chamber's dressing and the hand work still have to fit in what is left.

## Textures

From the mine's theme, [TEXTURE_THEME.md](TEXTURE_THEME.md) (2026-12-02): one rock, `-0TNNL_RCK1`, for
walls and roofs; the floor `-0mn_floor`; modern track and steel throughout, and **one old line, `OLD`**, a
severed stub from B's mouth to the fall (no spill in B, the track bed has the floor). Placeholders, in
[ART_DEBT.md](ART_DEBT.md). Open: the chamber.

## Open

- The dark map's name.
- A narrow gauge for side-road track, if ever (96 fills a side road's floor).
