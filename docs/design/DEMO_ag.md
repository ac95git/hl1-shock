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

## The Sample — grilled 2026-12-06

Phase 0, grill 1 (15 questions). It builds on WORLD_ag.md's frame: the Heart, the voice as influence,
pure crystals as entangled pairs, teleportation as a swap.

- **The ecology: crystal grows from water.**
  - The Heart dissolves its code into the groundwater, and the veins carry it.
  - Where the water collects in a hollow, a **seed** nucleates, **twinned**: its other half forms in Xen.
  - Crystal grows from every surface of the hollow toward its centre (floor up, roof down, walls
    sideways), copying the seed's lattice by epitaxy. Everything grown there is tuned to the same twin.
  - A large enough offshoot seeds in turn, and that is how the front advances.

  The real basis: geodes form from mineral water in hollows. Naica's crystals grew underwater for
  about 500,000 years and were exposed only when mine pumps lowered the water table.
- **Deposits show their water, by tier** (the greybox `deposit` tiers):
  - b (bare rock): a dry, crusted old seam, white and rust;
  - a (crystal rock): a wet, dripping seam;
  - s (the chamber): where water stood.

  The build: one or two seam textures (dry and wet), a drip sound, and a drip sprite at the wet ones.
- **The geode** is about 1024 units (about 20 m), as built in `mines2`, at Naica's scale. It is the
  heart of a much larger **crystal body**: every vein, seam and soaked rock tuned to it. All the lining's
  frequencies converge at the centre, **the resonance point**. Near it things weigh less.
- **The Sample is the tip of the great crystal.** It rises from the lining's floor at a slant, and its
  tip stands in the resonance point. Soaked in every frequency at once, it is the purest crystal there
  is: our GG-3883, and the focus a long-range teleport needs. (This settles the walk's scenario 1.)
- **How it was found:** a drill core (hence the name) and instruments, from another side, the
  facility's, where the geode could not be reached. The mine's pumps drained the hollows recently.
  Traces of the voice go in Records ("a hunch"). How far the voice goes is open.
- **The way in:**
  1. The satchel opens the drift's face (the gas, the second blast) into a **crystal gallery**,
     Naica-like (Andrei's reference picture): beams metres long lying at angles to climb over, under and
     onto, star-shaped clusters overhead, all leaning toward a crack. A style-target candidate.
  2. The gallery leads through the crack into the geode, far enough from the blast that the resonance is
     undisturbed.
  3. Inside, the player climbs the great crystal. Floating platforms take over near the tip.
- **The strikes.**
  - The first strike that matters is on the first beam the player must break in the gallery (a pickaxe
    gate).
  - Every strike on the crystal rings **deeper and louder, like heavy ice struck on a frozen lake** (the
    falling "pew" of dispersion).
  - **The final strike frees the tip:**
    - the echo almost resolves into a voice, with no words (Andrei: the Nihilanth speaks in vanilla Xen,
      and our speech is saved);
    - the glimpse: a vast ringed shape turns toward the player, and the screen darkens.
  - There is no escape run.
- **The swap.** The whole crystal body changes places with Xen. It leaves **the void with Xen islands**,
  the final road, and **map 0 lies on its far side**: the void is the only way through.
- **Waking.** In `dark1`, with the Sample beside the player; picking it up is the map's first act.
  Where and why is **`dark1`'s question** (grill 3). The working answer: the cut tip is no longer part of
  the body, so it snapped to stable ground at the swap's edge (the drift by the face) with its holder.
  The rock behind is cut clean, with dark and moving air beyond, the void felt and not seen. `lm_dark` at
  the chamber's centre will move.
- **The ending.** In map 0 the player places the Sample in the receiving cradle themselves. The
  demonstration starts behind glass, the ice-echo returns louder than ever, and Xen comes through.
- **The pickaxe**, from the extraction question: specimen miners never strike a crystal itself, so the
  head gets two ends:
  - the pick, for ore, the matrix and enemies (as now);
  - a chisel edge across the other side, which frees crystal at its stem.

  The suit-coloured accent goes on the chisel. It is a change to the viewmodel, and a candidate for the
  pickaxe upgrade.
- **Open:** the purple crystal, possibly Xen's own species, brought by the swap (it appears only from
  `dark2` on); how far the voice goes.

This supersedes, in MINES2.md and the spec, the floating seed on beams, the beams breaking, and
`dark1` opening in the ruined chamber.

## References — grilled 2026-12-06

Phase 0, grill 2 (4 questions).

- **Two roles.** The **bar** (how finished a GoldSrc space can look) comes from GoldSrc at its best.
  The **mood** (what our spaces feel like) comes from outside the engine. Every style-target call asks
  both: is it as finished as Echoes, and does it feel like the mood reference?

  | Role | Title | For |
  | --- | --- | --- |
  | Bar | *Half-Life: Echoes* (`echoes`, installed) | Lighting, detail density, set pieces, a Xen incursion in GoldSrc |
  | Bar | *Decay* (`decay`) | Crystal and lab spaces; its resonance-reversal ending sits close to ours |
  | Bar | *Opposing Force* (`gearbox`) | Industrial and underground spaces, Gearbox's texturing |
  | Mood | *Metro 2033* (Steam) | The underground as lived in: tunnels, lamps, people, the dark maps' fear |
  | Mood | *Quake 2* (Steam) | Industrial weight: heavy metal and rock |
  | Mood | Naica (Andrei's picture) | The gallery and the geode |
  | Mood | *Black Mesa*'s Xen (Steam) | The islands and the void. Mood only; it's Source, never the bar |

  Andrei takes about 10 screenshots, 1–2 per title. The agent collects them into a reference sheet,
  naming what is taken from each frame.
- **Gameplay references:** the *System Shock* remake, *System Shock 2*, *Prey* (2017). Andrei: interaction
  is what GoldSrc does best (sprites, entities, interactions of every kind), and we have what we need.
  The mod's world is an immersive sim: smashing crystal, Stations, machines, puzzles, blowing mine
  walls.
- **Two rules for every map**, checked in grill 3:
  - **Density:** every space has something to use, break, read or operate. This is where a map's 8
    minutes come from.
  - **More than one way:** every **main gate** (2–3 per map) has at least two solutions with different
    tools or Skills. Secrets and small gates need one.
- **The model bar:**
  - **One bar for every human** (the Crew, the guards): the worker's level (`models/worker.mdl`, the HL2
    Barney lod2/lod3 budget). Andrei: the worker, improved in a parallel session, is close to the
    quality gate he has in mind.
  - **Every NPC model has variants:** faces and visible equipment (bodygroups, skins).
  - **The vanilla monsters** use the HD pack's models (`valve_hd`, installed). Check that they work with
    our code.
  - **The demo's humans:** the worker (done); the suited miner; the guard, in three loadouts (pistol,
    baton, shield); the scientist; and, if the voice is delivered, the maddened as a worker variant.
  - **The pickaxe** must look impeccable, efficient, lethal and versatile, with two ends (pick and
    chisel).
  - Props and Stations are matched to the style target as it is built.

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
