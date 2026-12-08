# Art Debt Register

The placeholder assets standing in for art the mod does not have yet, and the assets imported from other
games and mods. Every stand-in works; it is borrowed because it was there, not because it is right. Each
entry in the detail file says what is wrong with the stand-in and what its replacement must achieve. Code
that needs fixing is in [TECH_DEBT.md](TECH_DEBT.md).

## Action points

One line per open entry; the entry of the same name in the detail file has the brief and the "done when".

**Maps and textures**
- Airlock cycle: a pressure-equalising hiss of its own and a caged lamp housing, made in `mines1` so `mines2` copies them.
- Mine theme: Andrei's painted PNG for every `mn_` slot of TEXTURE_THEME.md, floor and rails first; then `mn_steel`, `mn_clamp`, `mn_fault`.
- Mine lamps: paint `mn_lamp` and `mn_lamp_dead`; point `LENS`/`DEADLENS` in `greybox.py` and the `light_surface` at them.
- Barrier: a texture of Andrei's that reads as the Shield's own material.
- mines2's node: a Sample model and Icon, a layered hum with a loop cue, a hard stop when the beams break.
- Water and seams: a drip sprite for the wet seams, and Andrei's own seam, crust and water textures in place of `themetex.py`'s placeholders.

**Sounds**
- Pulse: a set of its own — rising discharge, a deflect with at least three variants, a quiet recharge, a distinct denied.
- Backstab: a dry heavy thump that does not share a timbre with `cbar_hitbod`.
- Dash: a burst of air and servo, two or three variants.
- Health Syringe: a pickup sound that is not the medkit's.
- Progression pickups: three pickup sounds; the Reset Token must not sound like ammo.
- Panthereye: all ten sounds, the growl first; claws heavier than the zombie's.
- Alien slave boss: the Overcharge charge, the volley charge, a Binding breaking, the Ward failing.
- Records: a sound for registering a Record and for a lock, in the suit's voice.
- Search: noises for searching aliens; a silencer pickup sound of its own.
- Footsteps: Andrei walks every surface and judges the TF2 steps' level and length.

**Models**
- HEV suit pickup: the mod's own suit in three variants that differ in shape (the agent's mining suit is in progress); the same suit on chargers and the player.
- Carbon Pickaxe: its HUD selection icon and its Inventory Icon, in the icons pass. Its sounds are in ROADMAP's *Pickaxe — look and feel*; its `p_` model is with the worker.
- Gauss Katana: its own HUD icon, blade sounds, a `p_` model.
- Maddened miner: a real pick, a flinch, a swing with a step, a human mutter, more bodies.
- Crew: security, construction and technician on the Barney-rig bodies; marked maddened skins; Andrei's lines; recordings.
- Melee alien grunt: an unarmoured body on the stock rig; later the chainsaw and a charge.
- Panthereye Wall Pounce: a lean on controller 1 and a second controller for the turn (QC edit and recompile, Andrei's).
- Crystal Shard: a crystal model in the game's crystal hue, a ringing pickup sound, a Grid Icon rendered from it.
- Night Vision Module: an optical pickup model; check what `!HEV_A1` says and replace it.
- Pulse Module: a pickup model in the Module family; a voice line that names it.
- Alien Module: own looks for `item_alienmodule` and `weapon_summon`; a Core HUD icon that is not gauss ammo.
- Records: a document prop that reads as paper or a slate from across a room.
- Alien slave boss Bindings: collar and bracelets as bodygroups (needs Andrei's Crowbar decompile of `islave`); a lab slave without them.
- Crossbow viewmodel: the hand clips the stock; compile the untouched decompile first to find the cause.

**HUD and panels**
- Skill Tree node icons (blocking the label-free tree): one monochrome glyph per Skill, a motif per Route.
- Skill Tree circuit: substrate, copper traces, a frame per tier, the gauge strip and the Reset switch.
- Status page: an HEV silhouette behind the Slots and four Module glyphs (eye, wind, shield, hive).
- Concealment readout: an eye or sight-line icon that is not the flashlight.
- Pulse readout: an icon that says energy field, not armour.
- Antidote: a HUD sprite at all four buckets once it has a purpose, or the entry goes if it is cut.
- Shield in first person: judge whether the procedural cues sell a surface; if not, a tiling facet texture.
- Cleave and Follow-Up: one look for "the big swing", two sounds of their own, a ready cue that is not a button, a Follow-Up swing animation (needs Follow-Up-primed sent to the client first).

**Imports: credit or replace before anything ships**
- Cleave swing from Half-Life: Extended: check its licence and credit it in README.md, or animate our own.
- Longsword moveset from Age of Chivalry: a probe; credit, replace, or delete with the probe if rejected.
- Night vision overlay `of_nv_b.spr` from Opposing Force: credit it in README.md, or make our own.

## Agreed

- An imported asset ships only once README.md credits it under terms that allow reuse, or it is replaced.
- `player/recharged.wav` and the player footsteps are imported from Team Fortress 2; the footsteps live in `hl-materials`, not in this repo.
- HUD art is greyscale on black, tinted additively; a coloured source comes out wrong.
- A new HUD icon goes in all four resolution blocks of the mod's `hud.txt`, built by `make_hud_txt.py`.
- Sprites are made at least as large as the box they fill: the engine shrinks but never magnifies.
- Two sounds that land in the same instant must not share a timbre (the Pulse and its deflect, the Backstab and the body hit).
- The Concealment readout's Noticed (amber) and Spotted (red) are fixed colours: the one thing on the HUD the Suit Variant must not recolour.
- Skill Tree icons are monochrome glyphs, one motif per Route: blade, crosshair, cross, shield, bolt, hive, wind, eye.
- Each Route's region has a faint colour wash: Melee rust, Weapon Specialist steel blue-grey, Medical white-green, Juggernaut HEV amber, Energy cyan, Alien Xen green, Shinobi violet, Stealth indigo, the hub copper.
- The crystal hue is one across the game: deposits, the Shard, the vein's arcs, the beams and the Heart/Sample agree.
- A Core is a green battery (`w_core.mdl`), in the vortigaunt beam's green.
- The suit pickup ships as `w_suit.mdl` and `w_suitT.mdl` together while its skins are external.
- Andrei's painted texture in `textures\wad\` replaces the derived one in `generated\`, which is then deleted.
- The Panthereye's model is Valve's cut Panthereye and is not debt.

Detail for agents and the workflow: [ART_DEBT_ag.md](ART_DEBT_ag.md).
