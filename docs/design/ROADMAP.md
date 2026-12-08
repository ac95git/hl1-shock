# Roadmap — intended work

Everything the mod means to build and has not built yet. [PILLARS.md](PILLARS.md) records what exists; this
records what is wanted. When an entry is built, it moves to PILLARS.md and is deleted here. Today `mines1`
comes first, and the Crew is the code it needs. Stealth is almost finished. Records, mining, Stations and
the Skill board are built. Most monsters, bosses and places are still Shaped or Ideas, and the endings
are designed last.

## Action points

**Maps and the world**
- `mines1` to a decent polish before any other map work ([MINES1.md](../maps/mines1/MINES1.md)).
- Step valve for the `mines1` turntable (Idea): `func_turntable` with **Player can use** and the X/Y axis flags. Open: should the valve ask the table before it turns? ([detail](ROADMAP_ag.md#the-step-valve--idea-2026-10-01))
- The hub and wing one, the vertical slice. Give the wings an identity and decide how many Pieces (three proposed).
- Name the player, the facility, the company and the Heart, and decide whether *miner* is the final word.
- Grill the decompiled stock maps: a reference to learn from, or brushwork to lift (licensing comes first).
- Places still at Idea: the Xen excursion, the Xen wings, Xen hell, the third Xen wing (gauntlet, sabotage or exploration), the hazard course (late, grown from `topmap`).
- Interactable props as models: new entity work that reuses `CBreakable`'s material and gib handling.
- Shooting a lamp out (noted, not designed): the lamp as an entity that breaks, and how dark the spot gets.
- Endings: designed last. Until then, any moment that might matter sets a named `env_global`.

**Stealth**
- 5b, the give-up: build it ([detail](ROADMAP_ag.md#the-post-aggro-step)).
- 5e (the captain's channel) and 5g (the level-change reset): built, verify in game.
- Judge the Search around corners on a map with `info_node`s (`topmap` has none).
- Tune the light term (`conceal_light_dark` 0.5) once maps with dark places exist.
- Decide which encounters stealth must not skip. The mapper spawnflag exists.
- Deferred: a second Backstab tier for victims that never saw the player, only if play shows it is needed.

**Weapons**
- Carbon Pickaxe: making it the starting tool (campaign work). Its models are done (2026-12-09).

**Pickaxe — look and feel**
- Sounds of its own: a heavier, duller strike than the crowbar's, a ring on crystal; swing, hit and body hit.
- Animations of its own: the draw, the idle and the swings are still the crowbar's.
- The mechanic: how a swing and a strike should feel against its 25 damage and 1.5× swing time ([detail](ROADMAP_ag.md#pickaxe--look-and-feel)).
- Gauss Katana: tune the wave's cost, the wave's damage and the blade's share against the slash. Judge the AoC longsword probe, then decide the hands and the timing ([detail](ROADMAP_ag.md#the-gauss-katana)).
- Energy rifle (Idea, not grilled): a gift from the vortigaunt or crafted; the scope is new code.
- Evolutions, before the next one after the silencer: where they live (a dropped weapon must keep them), and found or bought.
- Weapon handling: per-tier reload and draw animations, which are model work per weapon.
- Custom HEV suit model (goal 4): design it first, then model it. Wall chargers and the player model are still stock.
- Glowing gloves (goal 5), later: additive seams, and an open question about their transparency.

**Monsters and bosses**
- The Crew, first in line: verify step 1 ([CREW_CHECKLIST.md](../archive/CREW_CHECKLIST.md)). Then Andrei's suit swap in Blender, `monster_security` on it, construction and technician, and recordings.
- Panthereye: rework Circling (its path and its bone; it is gated off by `panther_circling 0` on branch `panthereye-menace`). Wall Pounce questions: should it move to a wall on purpose, should walls behind it count, should it use hull traces? ([detail](ROADMAP_ag.md#the-menace-rework--grilled-2026-09-23-not-built))
- Panthereye, later slices: cover to cover, feeding with the carcass scent, the red alpha, an eye-glow light, the v2 list, and a head hitgroup remap. The Gargantua kinship is an Idea.
- Melee alien grunt: the charge animation, the chainsaw design, an unarmoured body, and a shielded variant (it needs a name; *Shield* is taken).
- Shelled headcrab: build it. Decide where the punish window ends, placement before the Pulse is found, and whether anything else opens the window.
- Friendly alien slave: build him. Decide what he hands over and when, and what happens if the player arrives mid-hand-over.
- Alien slave boss (built): how the lab slave's items arrive; whether a Barrier's returned beam hurts; the arena and its ammunition; every number. Later: allies or ghost summons, and Binding bodygroups.
- The maddened: verify Ivan's body in game. The maddened security member (a loner grunt) is not built.
- The cult, **on hold until model work shows the mine society is within grasp** (WORLD.md): the ritual as the cultist's own state (shared with Panthereye feeding), a cultist keyvalue for skin and bodygroup, the glyph decal (check whether it forces a `decals.wad`), worn crystal, and the leader's pose. Later grill: beards, helmets, the crystal-trinket disguise, how the axes combine.
- Bosses at Idea: the assassin (Predator profile when built; the Dash name clashes), the alien grunt boss, the cult leader, Kingpin.
- Nihilanth: build the pattern fight. A new model must keep the old sequence names. The finisher as an ending choice is an Idea.
- Soldiers (Idea): fire on the move, with longer bursts when stationary.
- Xen hell's cut monsters (Idea): read each model's sequences, then write its AI.
- The alien flyer (Idea): grill first what it is (hazard, hunter, transport or moving surface) ([detail](ROADMAP_ag.md#the-alien-flyer)).

**Decapitation and headshots**
- Build both together: one opt-in on `CBaseMonster`, one shared blood helper, zombies first ([detail](ROADMAP_ag.md#pillar-2-decapitation)).
- Decide: killing blow only, or headless-but-alive; death sounds after decapitation; Headhunter against the damage floor.

**Modules and the Pulse**
- Double jump: build it through a `pm_shared` physics key. Decide where it and the Dash are found.
- Hook (low priority): read the Opposing Force grapple code before designing it; decide weapon or verb.
- A shorter parry window behind a Skill, in Pulse Window's slot (the node is inert today).
- Shield backlog: energised gear on the Defense Matrix, a `pev->viewmodel` swap test, hex facets, ripples, and rebuilding the world effect to match ([detail](ROADMAP_ag.md#backlog-this-created)).

**Routes**
- Alien: the ultimate (right click), ghosts that follow the player, other Core weapons, the summon weapon's name and art, the real hand-over, and whether Snarks stay.
- A new occupant for the retired Pulse Discharge node.
- Air Dash dive damage: review it (about 60 damage straight down at full speed).
- Every Route number is a first-guess cvar. Swap Surge has no readout. The Matrix needs its own sounds, raise light and icon. Ricochet's tracer look, and a Ricochet stat node (low priority).
- The three open hub corners, and the hub's two stat sizes.
- The knife (a higher Backstab base); a pipe wrench and others are maybes.

**Records, mining and Stations**
- Records: audio, styling for the reader and the Prompt (both use the console font), and the stand-in document model.
- Stations: recycling, recipes found as Records, crafting (Idea) and vending machines (Idea, currency). Decide whether these two share one panel.
- Whether any second-half deposit is remembered for the endings.

**Vocabulary**
- Move *Module* and the other built terms in [Proposed vocabulary](ROADMAP_ag.md#proposed-vocabulary) into CONTEXT.md.

## Agreed

**The game**
- Work with the engine, never against it. Exploration first by far, then RPG, then combat; stealth sits inside combat.
- Modules gate the critical path; Skills never do. The tree cannot be completed.
- Every gate is declared: `hard` (rare, sealed, looks impassable) or `soft: intended X, alternative Y`.
- One telegraph language: a flash, then the discharge.
- Start weak. Enemy health and damage stay near vanilla, soldiers are the arsenal, and energy and alien weapons are late, authored finds.
- Premise: the facility mines Xen crystal; Skill nodes are the suit's fuel; the Nihilanth can only plant ideas; the player is a miner.
- Hub and spokes in both halves. Wings open by Modules and restored infrastructure, each an `env_global`.
- The reactor uses stock entities only and needs the Dash. Soldiers are stranded in Xen too.
- Secrets hold the ammunition, deposits, Records and Skill Points, not the critical path.
- Movement verbs reach `pm_shared` through physics keys, the long jump's route.

**Stealth**
- Predator first: unseen, kill, unseen again. Finish 5b, 5e and 5g, then freeze stealth until real maps exist.
- 5a is dropped and aim stays vanilla. Stealth is optional everywhere, with declared exceptions.
- Witness jump 0.75, floor 0.3, fill 2.0. A squad sends one searcher; loners all go. Silent Kill hides the kill from the ears only.
- Perception is not generalised to monster against monster.

**Weapons**
- The pickaxe joins the crowbar: the starting tool and the only mining tool. The crowbar becomes a find.
- The katana always deals energy damage and scales off Melee and Energy. Left click slashes; right click throws the wave for uranium; no charge.
- Numbers are Skills; identity is an Evolution, kept as state on the weapon. The silencer is found and permanent.
- The energy rifle fires Cores. Cores are green batteries.

**Monsters and bosses**
- A boss is a fight: an existing monster with custom attacks. Each ends a wing and tests one system. Fallback build order: slave boss, cult leader, Nihilanth.
- Half-Life never knocks monsters back. Whether the Pulse counters a boss attack depends on the Shield's damage list, by choice.
- Panthereye: alone, never pounces unRevealed, Revealed is one-way, attacks are `DMG_SLASH`, Predator profile.
- Melee alien grunt: its own classname, mixed squads, no armour, the charge shoves even when deflected.
- The shelled headcrab exists to teach the Pulse.
- The friendly slave is one character: never fights, stays in his lab, one line on +use, hands items over through a machine, and the first hit on him ends the game.
- The Crew stand at a Post, look at the player and say one line on use. Unprompted speech is audio only. The maddened carries marked skins; the three gate characters end the game on death.
- Slave boss: the Ward, the Overcharge and three Bindings. Freeing him is the natural end; killing him is a pursued route, and the alien Module drops either way.
- The Discharge is innate and fires only off slave beams; the `PulseDischarge` Skill (id 16) is retired.
- The Nihilanth is a pattern fight and a siege of the hub. The freeze is staging, not a mechanic.
- Nobody is a puppet. The ritual is the cultist's own state, not a `scripted_sequence`. No hoods, no neutral faction. The director is not a fight.

**Decapitation**
- A killing-blow flourish, one opt-in on `CBaseMonster`, gated per monster on art.
- A lethal head hit on a monster with a headless submodel is a decapitation; any other head hit gets the headshot cue. The cue is player-only, never in `CSoundEnt`, and respects the gore cvars.

**Modules, the Pulse and Routes**
- Modules are found and kept, never swapped. Each has a fixed Slot. Six: Pulse, Dash, Hook, the alien Module, Night Vision, Double jump.
- The Pulse is found at the hub or just after it. The Dash works in the air from the start. The double jump fills the legs Slot and unlocks Air Dash.
- The Pulse window is 1.0 s for everyone; the tail is gone. The Shield's first-person look is settled.
- Builds stack; flat numbers are roads, never destinations. One start (the suit), nodes open by adjacency, 15×15, about 140 nodes against 100 points. Glass Cannon is the only keystone.
- Fuel processors turn Shards into one Skill Point, once each. The directional Air Dash is gated behind the double jump.
- Defense Matrix: hold for 1 s; armour is the pool; 20% slow; drops at 6 s or zero armour; never called a Shield.
- Energy means `DMG_ENERGYBEAM` and nothing else. Valve's rapid-swing halving is dropped, and *Follow-Up* means Skill 18 only.
- Skill ids are stable and never reused; the id ceiling is 256.

**Records, mining, Stations**
- Records are text first, with audio later. The Nihilanth's contact is never a Record.
- Reading is a +use press, in real time; this is a deliberate exception to ADR-0011. Records take no Cells. Only Guidance can be revoked. Locks need no typing.
- Everything usable gets a Prompt. Mappers can override or suppress it.
- Deposits are hand-placed brushwork, never respawn, and break only to a mining tool. If mining starts to feel like farming, the fix is fewer deposits.
- Stations trade item for item, and refuse unless the whole output fits.
- Art and audio are tracked in ART_DEBT.md. Andrei makes the sounds, and a sound is judged in the sequence it plays in.
- No noun for scrap or currency until those designs are grilled.

Detail for agents and the workflow: [ROADMAP_ag.md](ROADMAP_ag.md).
