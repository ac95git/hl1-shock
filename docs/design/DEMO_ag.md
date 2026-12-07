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

Seven maps, set map by map in grill 3 (below). Names other than the mines are open.

| # | Map | Job | State on 2026-12-07 |
| --- | --- | --- | --- |
| 1 | The ride | The man-riding train on level −1, from the dormitories to station X; no gameplay | not built |
| 2 | Station X | The hub: Records, the suit, the lift down. At the end: the workshop, then cornered | not built |
| 3 | `mines1` (−12) | The tools (pickaxe, satchels), a few miners, the machines | regenerated, unwalked |
| 4 | `mines2` | The side roads, the face, the blast, the gallery's mouth | third layout built and walked 2026-12-07; its queue in MINES2.md |
| 4b | The gallery (name open) | The Naica gallery, the crack, the geode, the climb, the strikes, the dark | not built |
| 5 | `dark1` | Wakes in Xen; the ruins of `mines2`; the friend; through B | stub |
| 6 | `dark2` | Old mine and Xen patches; the guards' station retaken; the silenced pistol, the Dash | not built |
| 7 | The final road | The climb through the void, island to island, gathering purple crystal | not built |
| 2 | Station X again | The workshop (the pickaxe upgrade), then cornered by security; the demo ends | — |

The Hazard Course stays out of the run (from the menu), with no tie to the opening: the chapter opens on
a workday. Chapter 2 is the upper facility: hostile, under surveillance, guarded.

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

Freeing the Sample swaps the whole tuned crystal body with **the piece of Xen around its twin: an
island and the sky around it** (grill 3).

- **The island** takes the geode's place: the Xen gallery where the player wakes in `dark1`. Its border
  with the blasted rock is imperfect: jagged, mixed, with passages where the two worlds didn't meet.
- **The sky with its other islands** takes the rest of the body's place: the void the final road
  **climbs** through to station X's lower levels.
- `dark2` is patches of old mine and Xen beyond where the geode was.

**New with the swap:** Xen fauna, Xen ground, and the purple crystal, which grows on the islands.

## Systems in the demo

- **The purple crystal** (grill 3):
  - **What it is:** a Xen resource that can be shaped into almost any material, so it is the source
    of weapon upgrades, starting with the pickaxe. Amber is energy and frequency; purple is matter.
    Leadership has known it and kept it secret.
  - **Where:** it grows on the islands and is gathered on the final road.
  - **The one upgrade:** **the pickaxe**, at the workshop in station X, a place out of reach in the
    morning. It comes in the last minutes of the demo, as a hook for the full release. The Pulse and
    the other weapons wait for the full game.
  - **The build:** a Station-pattern machine, one press per trade.
- **The Dash** is the permanent ability, as a **Module found** in `dark2` in the guards' modern case. It
  is already built as a Skill; how the found Module and the tree node reconcile is a code question for
  the build. It comes before the final road, so the climb uses it.
- **The enemies.** The vanilla roster and the mod's built monsters (the Panthereye, the melee grunt,
  the slave boss), refined in code: AI, mechanics, encounters. No new creature models, except:
  - **two new headcrabs**, built on the HL1 headcrab's body, with no HL2 assets;
  - **barnacles in the HL2 manner:** a slow pull, shoot free, they grab props and corpses.
- **The guards** (the facility's security). Pistols, stun batons, sometimes shields; well
  coordinated. **Their orders:** recover the Sample, and let nothing about Xen or the Sample out of
  the mine (quarantine, no witnesses). It is a cover-up of a planned outcome, overheard and read in
  Records. In `dark2` they have razed a station in a neighbouring mine and hold it. They need a model with
  three loadouts plus baton and shield AI. Stealth is built around them, with the silenced pistol (the
  first Evolution, ROADMAP_ag).
- **The maddened**, redefined: non-hostile by default, mostly ordinary miners in a situation (trapped,
  hurt, lost). Truly maddened miners only if the crystal's "voice" can be delivered (a stretch goal).
  This supersedes MADDENED.md's hostile monster for chapter 1.
- **The Crew**, which must look strong:
  - the mining faction: the worker (built, `models/worker.mdl`) and a suited miner, one of whom is
    **the friend** (a unique face);
  - the science team: a guard and/or a scientist.
- **The Skill Tree:** one or more hand-picked chunks of built nodes, the rest dark. The chunks and the
  points are for their own grill.
- **Puzzles** gate progress, secrets and alternate paths. The ones known so far: the Junction (wagons,
  turntable), the blast, the void's platforming.

| Pillar | Where |
| --- | --- |
| Exploration | Every map: Records carry the worldbuilding; deposits and secrets off the path |
| Combat | `dark1` on |
| Custom items | The suit (station X), the pickaxe and satchels (`mines1`), the Sample, the silenced pistol and the Dash (`dark2`), the purple crystal (the final road) |
| Skill Tree | The chunks, with points found across the chapter |
| Inventory | Throughout |
| Stealth | `dark1`, `dark2`, against the guards |
| Puzzles | `mines1`, `mines2`, the final road, and gating secrets everywhere |
| The Crew | The calm maps (station X, `mines1`, `mines2`); the friend into `dark1` |

## The story

Three beats are told in chapter 1:

1. the secret order to cut the Sample;
2. the swap;
3. the guards' orders (quarantine, no witnesses).

**What leadership knew** (grill 3, 2026-12-07): the facility's leadership has known of Xen and
teleportation all along, and **knew that removing the Sample triggers the swap; it has done it at least
once before**. A geode this size is unprecedented. Short excursions into Xen have been made with earlier
samples, but no portal stayed open long. The Sample brings two things:

1. **a patch of Xen in the mine**, harvestable (the purple crystal);
2. **a new teleport into Xen**, one that holds.

**The swap is the harvest, not an accident.** The rest of the company doesn't know. **The player knew
nothing of it**: they were told it was a secret crystal extraction, paid with a way out of quarantine.
The friend didn't know either. The player learns the truth piece by piece in `dark1` and `dark2`.

This revises WORLD_ag.md's "our Black Mesa has never been to Xen" (now: its leadership has, in secret),
and brings the world back toward the canon. Weak pure crystals still burn out after some jumps, which
is why a crystal this size matters (working answer; capacity, range and durability are its three
gains).

The cities, the settlements, the resistance and the Heart are only hinted, in Records, posters and
overheard lines. Nihil'thus gets **a clear hint when the pickaxe first strikes the crystal**.

**The Sample sequence must be impeccable** in design and story: why it exists, why it is needed, what
its removal does. Andrei: "we are a bit shaky on this terrain but it is the essential part of the
story." It is grill 1.

WORLD.md and SCRIPT.md are both local. They were brought into line with grill 3 on 2026-12-07; where
any still disagrees, this file wins.

## The Sample — grilled 2026-12-06

Phase 0, grill 1 (15 questions). It builds on WORLD_ag.md's frame: the Heart, the voice as influence,
pure crystals as entangled pairs, teleportation as a swap.

- **The ecology: crystal grows from water.**
  - The Heart dissolves its code into the groundwater, and the veins carry it.
  - Where the water collects in a hollow, a **seed** nucleates, **twinned**: its other half forms in Xen.
  - Crystal grows from every surface of the hollow toward its centre (floor up, roof down, walls
    sideways), copying the seed's lattice by epitaxy. Everything grown there is tuned to the same twin.
  - A large enough offshoot seeds in turn, and that is how the front advances.
  - **It grows fast** (the water-and-crystal grill, 2026-12-07, [MINES2_ag.md](../maps/mines2/MINES2_ag.md#water-and-crystal--grilled-2026-12-07)): in years, not ages, so the mine's own water (about 100 years of it) grows crystal too. In the maps every crystal sits on a stain, real water is kept to a few scenes, and only crystal still under water is living and gives light.
  - **The gallery is climbed on beams,** Naica's: long, thick, near horizontal, out of a bed of blades. mines2's mouth is its opening shot.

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
- **The swap.** The whole crystal body changes places with Xen: an island and its sky (see "The swap"
  above). The void it leaves is the final road, which climbs to station X.
- **Waking** (settled in grill 3): there is no teleport. The swap happens where the player stands, and
  they wake **in Xen**, on the island, with the Sample beside them.
- **The ending** (grill 4): the demo ends with the player **cornered by security** in station X,
  Sample in hand. The Sample's fate (and with it Xen coming through) belongs to the full game. The ideas
  kept for it: the analysis chamber, the scan, the ice-echo returning.
- **The pickaxe**, from the extraction question: specimen miners never strike a crystal itself, so the
  head gets two ends:
  - the pick, for ore, the matrix and enemies (as now);
  - a chisel edge across the other side, which frees crystal at its stem.

  The suit-coloured accent goes on the chisel. It is a change to the viewmodel, and a candidate for the
  pickaxe upgrade.
- **Open:** how far the voice goes. (The purple crystal was settled in grill 3.)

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

## The chapter, map by map — grilled 2026-12-06/07

Phase 0, grill 3 (24 questions). The order was the two ends first (station X), then the rest in
playing order. SCRIPT.md (local) holds the same run with its beats.

1. **The ride** (its own short map, Valve's tram-ride solution: a load as the train pulls in).
   - The man-riding train on **level −1**, from **the dormitories** to **station X**, at shift change.
   - Control is never taken, and the title card shows on the way.
   - Mine and lab pass by: the lower facility is built **throughout** the mines.
2. **Station X** (−1), the corporate hub, an **atrium**: you look *up* at levels you can't reach.
   - **The platform:** guards check passes, miners head to their shifts.
   - **The hub:** reception, offices, a canteen, lockers, notice boards. Everyone can be used. Records:
     the rosters, a crystal stock running low, a memo about "the operation".
   - **The teleport test,** through glass: a crate jumps, the crystal cracks and goes dark.
   - **The main gate, the high-clearance area, with two ways:** **the friend** badges the player in, or
     the player finds a maintenance route. The friend's lines differ for each. The player already knows
     the job, so there is no briefing.
   - **Inside high clearance:** the suit is fitted and one function tried; the empty analysis chamber
     and the drill core under a lamp are glimpsed.
   - **The lift** from the platform to `mines1`, with fragments of other mines passing by.
3. **`mines1`** (−12), an industrial **pit**: you look *down* at the work. People above, ore below:
   the man-riding train carries people, the driverless wagons carry ore.
   - The player picks up **the pickaxe and the satchels** and talks with a few miners.
   - **The jumbo and all the machines** stand here, where mining starts (moved from `mines2`'s E).
   - The friend goes down with the player.
4. **`mines2`.** Reworked on 2026-12-07 ([MINES2.md](../maps/mines2/MINES2.md)): it ends at the gallery's mouth
   past the breach. **The gallery and the geode are a map of their own**, split at the gallery's entrance,
   so the whole crystal body that swaps is one map (the plane and leaf budgets). No Xen in `mines2` before the swap.
   - **The side roads:**
     - **WF:** lesson 1, a b-tier deposit on a dry seam, with a miner (WF and A swapped tiers);
     - **A:** lesson 2, wet seams, the a-tier deposit, mining with the crew;
     - **B:** fenced and locked, not visitable in the morning, kept for `dark1`;
     - **C:** the ventilation raise, which leads to a secret of its own: a miner's stash. The surveyor's
       niche goes to `mines1`;
     - **D:** the pumps that drained the hollows, explained in Records;
     - **E:** a drilled heading, no jumbo (the face= decals), a deposit, a Record.
   - **The face is the only way** (the story gate, an exception to the two-ways rule).
   - Then the Sample sequence above.
5. **`dark1`.**
   - The player wakes in Xen. The gallery collapses behind them, and they cut their way through the
     imperfect border into **the ruins of `mines2`**. The gate to `mines1` is blocked.
   - **The friend**, hurt and trapped near the crew's spot, **gives the key to B at once**. Then comes
     **a choice with a price**: saving them costs a trip through danger, a scarce resource, or time.
     They can be left. A friend saved reappears later, most likely at the ending (grill 4).
   - **Through B** into the old workings.
6. **`dark2`.**
   - **Patches of old mine and Xen,** beyond where the geode was. First the Xen critters, headcrabs and
     barnacles.
   - **A neighbouring mine** whose station the guards razed and hold.
   - **Retaking the station:** a **backstab** on an unaware guard gives **the silenced pistol**. Exploring
     the freed station turns up **the Dash**, a Module in the guards' modern case.
   - The Dash opens the climb.
7. **The final road.** The **climb** up through the void, island to island, with the Dash, gathering
   purple crystal, to station X's lower levels.
8. **Station X again.**
   - **The workshop**, out of reach in the morning: the purple crystal becomes a better pickaxe.
   - **Cornered by security.** Cut to black. A saved friend is brought in by the regular security
     and held by the arm, as leverage (grill 4).

## The guards — grilled 2026-12-07

Phase 0, grill 4 (5 questions). This closes phase 0.

- **Who they are, two groups:**
  - **The special unit**, leadership's detail. It knows of Xen, carries modern equipment (the Dash's
    case is theirs), razed the station in `dark2`, and is in command.
  - **The company's regular security**, the people at station X's barrier that morning, sent down under
    the special unit's command. They carry out orders they don't understand. **The truth reaches the
    player through their fear and doubt**, overheard from hiding.
- **One guard model:** the uniforms (regular, special) are skins; helmet, visor, baton and shield are
  bodygroups.
- **Orders:** recover the Sample; nothing about Xen or the Sample leaves the mine.
- **On being seen:** the guard fires, and if part of a squad, **the whole squad mobilises**. **No alarm
  panels.** The detail belongs to the stealth mechanics ([PERCEPTION.md](../monsters/PERCEPTION.md),
  part 2).
- **Roles in a squad:**
  - **the shield** advances in front and covers; **special unit only**, so a shield means the people
    who know;
  - **the pistol** fires from behind it;
  - **the baton** flanks and closes in, and a hit **dazes** the player (shaken view, slowed).

  The player answers by going round the shield, taking out the baton first, or splitting the squad
  before being seen.
- **Code:** a squad-wide mobilisation; the daze on the player; the shield blocking from the front and
  open to the flank (the largest job).
- **The ending:** after the workshop, the player is **cornered by security**, and it cuts to black. The
  Sample's fate is for the full game. **A saved friend** is brought in by the regular security, held by
  the arm, as leverage; an unsaved one is absent, and the scene is otherwise the same.

## Phases

- **Phase 0, the grills, in order:** the Sample; references; the chapter map by map; the guards.
- **Phase 1, M1, playable end to end at greybox-plus:** the texture theme on, placeholder models,
  sounds and lighting accepted. Riskiest first:
  - **code:** the guards first (the squad mobilisation, the baton's daze, the shield; the dark maps are
    laid out around stealth), then the Dash as a found
    Module, the pickaxe upgrade at the workshop, the headcrabs, the barnacles, the AI pass, the
    miners in trouble and the friend's choice;
  - **maps:** `dark1`, `dark2`, the final road, `mines2` reworked, station X, the ride, `mines1`
    denser;
  - **alongside:** the style target, `mines2` from the haulage into the node, at the final look
    (textures, lighting, props, a Crew member, sound). Every later map is matched to it. A Xen style
    target comes once `dark2` is designed.
- **Phase 2, M2, art and polish:** map by map, weakest first as M1's playthrough shows.
