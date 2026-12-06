# The maddened miner

`monster_maddened`: a miner who heard the voice and broke — the fair melee enemy of the first hour and the
stealth tutorial before the soldiers arrive. Built 2026-09-19 and verified in game: Ivan in a work-blue
suit with a pick, runs in the chase, five random hair colours. The decisions behind him are in [ROADMAP.md](../design/ROADMAP_ag.md#the-cult-and-the-maddened); the
art stand-ins in [ART_DEBT.md](../debt/ART_DEBT_ag.md#the-maddened-miner--ivan-in-blue-a-black-crowbar-no-flinch).

## Action points

- **Models good enough to judge the mine society by** (Andrei, 2026-12-03): the maddened, the miner and the cultist have no model or don't look nearly good enough, and the cult's direction waits on them (WORLD.md).
**To build**
- The marked skins: five hair colours × marked (cult glyph on the suit, dirt, blood); paint and build.
- Skin tone and eyes variants; beard shapes as a head bodygroup with a mask each (modelling).
- The pick: the hand-made head goes in as the weapon bodygroup when it exists.

**Open for the grill** (detail in [_ag](MADDENED_ag.md#open-for-the-grill))
- The run: what the cult then has that he does not; whether the first fight wants a beat of warning.
- The flinch: a short flinch on the rig, or only a Backstab-arc hit staggers him.
- The profile: a slower one of his own (fill 0.75, drain 1.5) was deferred; faster ones for the cult and the leader.
- The voice: what he mutters, in what language, whether a maddened ever speaks a word the player understands.
- The bodies: whether suited crew ever turn maddened in the suit, and that body; whether a maddened drops anything.
- Security: a lone grunt, or a variant of him with a pistol.
- The ritual state: passive-until-noticed spawn state (keyvalue, looping schedule, woken by `Use`), shared with the feeding Panthereye.
- The leader: a boss who fights pick against pick — what he has that a maddened does not.
- Which pick: the Carbon Pickaxe or an older, plainer tool.

## Agreed

- One body, Ivan, washed to work blue; no body variants. Hair colours are random at spawn.
- He stands and walks unaware, runs in the chase.
- Health 60, swing 15 `DMG_CLUB`, reach 64, about a second a swing (medium skill).
- `CLASS_MADDENED`: everyone's enemy, allied with his own kind.
- The default Perception Profile; backstabbable; does not hear Disturbances.
- No flinch, no ranged attack, no squad, no schedule of his own — for now.
- The cult is the same class, with a keyvalue setting skin and bodygroup.
- The ritual state has to be his own spawn state, not a script: a scripted monster's Suspicion is frozen.
- The friendly `monster_miner` no longer wears this body (2026-12-06): he is the worker ([WORKER.md](WORKER.md)). The two need not share one.
- The thin brown line the hair masks leave on light colours is accepted.

Detail for agents and the workflow: [MADDENED_ag.md](MADDENED_ag.md).
