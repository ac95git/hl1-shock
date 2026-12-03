# Map Brief — the proving map — agent detail

The human summary is [MAP_BRIEF.md](MAP_BRIEF.md). This file holds the detail agents and tools work from.

The brief was written because six finished systems had no level exercising them, and
[PILLARS.md](../design/PILLARS.md) says *tune* under four of its six pillars and cannot without one
([ROADMAP.md](../design/ROADMAP_ag.md#maps) files this as the mod's most-shared blocker). It is closed; the
toolchain, the FGD rule and Tier 1 still hold, and Tier 2 is the record of what the proving map was built
to.

## Correcting the record first

**`topmap` is the mod's start map.** `liblist.gam` sets `startmap "topmap"` and `trainmap "topmap"`. It
lives compiled, with its source beside it, in the install directory (`topmap.bsp`, `topmap.map`,
`topmap.log`; the log is where the toolchain below is recorded).

**It places three `item_syringe`**, so the Health Syringe is reachable in normal play. It places no
`item_skillpoint` and no `item_resettoken` — those two are reachable only through `skill_addpoints` /
`skill_addtokens`.

**No level design has gone into it, and none was meant to.** It is a sandbox: a `player_weaponstrip`, one
of most monsters in the game, a `trigger_print` tour, and everything handed to the player at once. That
makes it a good harness and a useless test of the economy (see [Tier 2](#tier-2--the-proving-map)).

**The toolchain is proven end to end.**

| Part | What was used |
| --- | --- |
| Editor | J.A.C.K. 1.1.3773 Freeware, `_generator` in the map's worldspawn |
| Compilers | VHLT (Vluzacn's ZHLT) v3.4 VL34 64-bit, `D:/Apps/J.A.C.K./halflife/hlcsg.exe` and friends |
| Compile args | `-low -wadautodetect` |
| WADs | `halflife.wad`, `liquids.wad`, `xeno.wad`, `decals.wad`, all from `valve/` |
| Map format | Valve 220 |

## The FGD has to be synchronized on every change

`fgd/halflife.fgd` in the repo and `topmod/top_mod.fgd` in the install are the same file, and the repo's
is the source of truth. **Any change to one is copied to the other in the same sitting**, because the
editor reads only the install's copy and `git` sees only the repo's, so drift is invisible from both
sides until a mapper cannot find an entity that demonstrably exists.

They once drifted in **both** directions — the repo lacked `trigger_print` and `light_spot`'s `Angle`
flag; the install lacked `item_syringe`, `item_skillpoint`, `item_resettoken` and the upstream
`allow_item_dropping` keyvalue — so a one-way copy in either direction would have silently deleted a
working definition. They were merged both ways into the repo's copy and are byte-identical; a plain copy
is correct from here on. Diff before copying if in doubt.

`trigger_print.cpp` lives in `projects/vs2019/` rather than `dlls/`, which is why it is easy to miss when
looking for the mod's custom entities. It compiles into `hldll` regardless.

## One thing that looks like a problem and is not

The compile log's command line reads `D:\GameLibrary\steam\...\topmod\maps\topmap` while the DLLs are
described as deploying to `D:\Apps\steam\...\topmod`. These are **the same directory**: `D:\Apps\steam`
is a symbolic link to `D:\GameLibrary\steam`. There is one install, reached by two paths.

## Tier 1 — exercise the two untested pickups

Cheap, immediate, and not a design test. Drop `item_skillpoint` and `item_resettoken` into `topmap`
wherever they fit and recompile. `topmap` cannot say whether the economy is *tuned*, but it can say
whether the pickups work at all, which has never been observed.

Place one Skill Point where the player will walk over it **with a full Inventory Grid**. PILLARS claims
Skill Points and Reset Tokens occupy no Cells and a full Grid cannot refuse them (a progression reward
left on the floor reads as a bug); that claim has never been tested against a full Grid.

**Done when** a Skill Point picked up in play increments the counter in the Skill Tree panel, a Reset
Token banks and spends, both survive a save/load, and a full Grid refuses neither.

## Tier 2 — the proving map

The record of what the proving map was built to. `topmap` cannot answer the economy question because a
sandbox has no critical path, so "off the critical path" has no meaning in it: every number in PILLARS'
economy is a claim about the *ratio* between what a thorough player finds and what a direct one does,
and that ratio needs a level with a shape.

### What it must contain

- **A critical path that can be walked without exploring.** The control condition.
- **Three optional spaces at escalating discovery cost** — one visible but awkward to reach, one hinted
  (a vent, an airflow sound, a light left on), one concealed behind a `func_breakable`.
- **Backtracking.** PILLARS commits to it — things left behind stay in the map they were left in.
- **An alien slave encounter.** The best single Pulse test subject: a telegraphed melee and a hitscan
  attack, both on the Shield's damage list.
- **One dark area**, so Concealment has somewhere to be tested.
- **Inventory pressure.** Enough weapons and items on the critical path that the Grid genuinely fills.

### The placement spec

Carried the campaign economy's **ratio**, over-sampled so a single play gives a readable result (the
economy as PILLARS stated it then: a 35-point tree, a critical-path player affording 60–70%, roughly one
Skill Point per optional space, 5–10 Reset Tokens with the first around 20% in):

| What | Count | Where | Question it asks |
| --- | --- | --- | --- |
| Skill Point | 2 | On the critical path | Is the floor — what a player who explores nothing gets — enough to feel like progress? |
| Skill Point | 3 | One per optional space | Is ~60% of a map's points being missable the right split? |
| Reset Token | 1 | In the second optional space | Does the first Token arriving after some commitment feel like a reprieve or an anticlimax? |
| Health Syringe | 1 | Critical path | Baseline. |
| Health Syringe | 1 | Optional space | Is a Syringe worth a detour, or does it read as a medkit and get skipped? |
| Row Grant | 1 | Deepest optional space | Is a permanent +1 Row worth the deepest detour on the map? |

### What it must deliberately *not* contain

**No traversal that assumes a Module**, and **no encounter that requires stealth**: both would pre-commit
open ROADMAP questions (are Modules limited; is stealth required). One *avoidable* encounter is a useful
probe; one unwinnable head-on decides the question by accident.

### Done when

A player who explores is measurably better off at the Skill Tree than one who does not — pillar 1's own
acceptance criterion.

## The one code dependency — resolved 2026-08-31

**The Row Grant entity exists.** `item_rowgrant` is a `CItem` subclass calling the existing grant path,
the same shape as `CItemSkillPoint`, with an FGD line beside the other two progression pickups. It is
not named `item_inventory_upgrade`: CONTEXT.md settles the term as *Row Grant* and lists "upgrade" among
the words to avoid for it.

It is the only progression pickup with a real ceiling — `inv_rows_max` defaults to 9 against an
`inv_rows_start` of 5 — so a campaign has room for exactly **four** Grants. A fifth is refused and **left
standing in the world** rather than consumed for nothing: a Grant that disappeared for no effect would be
indistinguishable from a bug, and an over-placed map should be obvious to its author.

## What this brief does not decide

- **ROADMAP's open questions.** The proving map was designed to keep the two that touch level design
  (Modules, stealth) open.
- **Art.** ART_DEBT's entries are unaffected by this — with one exception worth expecting: a map that
  places Skill Points beside a `models/w_longjump.mdl` placeholder is exactly the situation that
  register calls actively misleading.
