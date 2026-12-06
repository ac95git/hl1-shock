# The demo — chapter 1 — agent detail

What agents work from for the demo. Andrei's file: [DEMO.md](DEMO.md). Grilled 2026-12-06 (17
questions), straight after the tunnel-section grill in
[MINES2_ag.md](../maps/mines2/MINES2_ag.md#changes-in-section--grilled-2026-12-06).

## Why this exists

Andrei, 2026-12-06: he kept suggesting details for the mines and leaving higher priorities out. The
roadmap puts a playable whole first. **Nothing is polished until the chapter plays end to end (M1).**
Detail grills (the ditch build, the supports, the props, any new `greybox` sign) wait for M2 unless a
map can't reach its 8 minutes without one.

## The run

| # | Map | Job | State on 2026-12-06 |
| --- | --- | --- | --- |
| 0 | Intro map (name open) | The suit, essential worldbuilding; the link to the upper facility; the delivery point at the end | not built; replaces SCRIPT.md's ride and mine gate |
| 1 | `mines1` | Calm; the Junction, the explosives room (satchels) | regenerated, unwalked; to be made denser |
| 2 | `mines2` | Calm; mining, the blast, the Sample, the collapse | built; rework pending (drifts, section, side roads) |
| 3 | `dark1` | First threats; the ruined chamber, Xen at the edges, miners in trouble | stub |
| 4 | `dark2` | Truly hostile, escaped; half-swapped ground, the guard squads, the purple crystal | not built |
| 5 | The final road | Platforming down through the void of Xen islands, back to map 0 | not built |
| 0 | Map 0 again | The Sample delivered; Xen invades the facility; the demo ends | — |

The Hazard Course stays out of the run (from the menu). The old ending, the hand-over in `mines1`, is
replaced by the delivery in map 0. Chapter 2 is the upper facility: hostile, under surveillance,
guarded.

## Length: measured against Valve

A footprint is the world model's bounding box from the compiled BSP, plus the count of `monster_*`
(script: `maplen.py`, a one-off, not kept).

| Map | Footprint x × y × z | Monsters |
| --- | --- | --- |
| `mines2` | 7424 × 4096 × 1280 | 3 |
| `mines1` | 4448 × 3808 × 1808 | 13 |
| `c1a2` (Office Complex) | 4312 × 2100 × 784 | 70 |
| `c2a4e` (Questionable Ethics) | 5344 × 4000 × 1088 | 37 |
| Vanilla, typical | 2–8k a side, often 2–5k tall | 10–40 |

Ours are as big as Valve's; theirs are longer because they are dense (verticality, loops, encounters,
backtracking), and a vanilla chapter runs 4–10 maps. **Target: 45–60 minutes, 8–10 a map** (an
estimate to be timed at each milestone). Every map design answers "where are the 8 minutes?" So
`mines1` and `mines2` keep their rooms and side roads and gain play per area. The earlier cut list
(C and E side roads, `mines1` reduced to its core) was withdrawn.

## The swap

Removing the Sample and the node's detonation swap that area with Xen. It grows map by map:

- **`dark1`:** the ruined chamber, with Xen ground and the first fauna at the edges.
- **`dark2`:** mine tunnels broken into by Xen terrain.
- **The final road:** the void itself, a great hollow underground with fragments of Xen as islands.
  The player descends through it to map 0. The collapse is a swap, not a crater.

**New with the swap:** Xen enemies and fauna, Xen ground, and the purple crystal. The why is phase 0
grill 1, the Sample.

## Systems in the demo

- **The purple crystal**, a thin slice on the existing Station pattern (one press per trade, no
  panel). Purple material from deposits in `dark2` and the final road. It buys three upgrades:
  - the pickaxe;
  - the Pulse Module;
  - one permanent ability, a double jump or the like, which must not overlap the Dash or Air Dash.

  The ability should land before the final road, so the void's platforming uses it.
- **The enemies.** The vanilla roster and the mod's built monsters (the Panthereye, the melee grunt,
  the slave boss), refined in code: AI, mechanics, encounters. No new creature models, except:
  - **two new headcrabs**, built on the HL1 headcrab's body, with no HL2 assets;
  - **barnacles in the HL2 manner:** a slow pull, shoot free, they grab props and corpses.
- **The guards** (the science team's, sent to investigate and recover the crystal). Pistols, stun
  batons, sometimes shields; well coordinated. Their orders: quarantine (anyone from the swap zone is
  contaminated) and no witnesses. The second is overheard and read in Records. They need a model with
  three loadouts plus baton and shield AI. Stealth is built around them, with the silenced pistol (the
  first Evolution, ROADMAP_ag).
- **The maddened**, redefined: non-hostile by default, mostly ordinary miners in a situation (trapped,
  hurt, lost). Truly maddened miners only if the crystal's "voice" can be delivered (a stretch goal).
  This supersedes MADDENED.md's hostile monster for chapter 1.
- **The Crew**, which must look strong:
  - the mining faction: the worker (built, `models/worker.mdl`) and a suited miner;
  - the science team: a guard and/or a scientist.
- **The Skill Tree:** one or more hand-picked chunks of built nodes, the rest dark. The chunks and the
  points are for their own grill.
- **Puzzles** gate progress, secrets and alternate paths. The ones known so far: the Junction (wagons,
  turntable), the blast, the void's platforming.

| Pillar | Where |
| --- | --- |
| Exploration | Every map: Records carry the worldbuilding; deposits and secrets off the path |
| Combat | `dark1` on |
| Custom items | The suit (map 0), the pickaxe, satchels, the Sample, the purple materials |
| Skill Tree | The chunks, with points found across the chapter |
| Inventory | Throughout |
| Stealth | `dark1`, `dark2`, against the guards |
| Puzzles | `mines1`, `mines2`, the final road, and gating secrets everywhere |
| The Crew | The calm maps, 0–2 |

## The story

Three beats are told in chapter 1:

1. the secret order to cut the Sample;
2. the swap;
3. the guards' orders (quarantine, no witnesses).

The cities, the settlements, the resistance and the Heart are only hinted, in Records, posters and
overheard lines. Nihil'thus gets **a clear hint when the pickaxe first strikes the crystal**.

**The Sample sequence must be impeccable** in design and story: why it exists, why it is needed, what
its removal does. Andrei: "we are a bit shaky on this terrain but it is the essential part of the
story." It is grill 1.

WORLD.md and SCRIPT.md (both local) predate this. Where they disagree, this file wins until grill 3
rewrites SCRIPT.md:

- the ride and the gate become map 0;
- the hand-over in `mines1` becomes the delivery in map 0;
- `dark2` and the final road are new;
- the maddened are not enemies;
- the guards are hostile.

## Phases

- **Phase 0, the grills, in order:** the Sample; references; the chapter map by map; the guards.
- **Phase 1, M1, playable end to end at greybox-plus:** the texture theme on, placeholder models,
  sounds and lighting accepted. Riskiest first:
  - **code:** the guards before the purple crystal (the dark maps are laid out around stealth), then
    the upgrades, the headcrabs, the barnacles, the AI pass, the miners in trouble;
  - **maps:** `dark1`, `dark2`, the final road, `mines2` reworked, map 0, `mines1` denser;
  - **alongside:** the style target, `mines2` from the haulage into the node, at the final look
    (textures, lighting, props, a Crew member, sound). Every later map is matched to it. A Xen style
    target comes once `dark2` is designed.
- **Phase 2, M2, art and polish:** map by map, weakest first as M1's playthrough shows.
