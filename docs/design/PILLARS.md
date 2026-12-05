# Gameplay Pillars — Progress

What each of the seven gameplay pillars actually does today: exploration, enhanced combat, custom items,
skill trees, inventory management, stealth and puzzles. Intended work that is not built lives in
[ROADMAP.md](ROADMAP.md). Today combat, items, the Skill Tree and the Inventory are playable; exploration
has its rewards, Records, the Prompt, mining and Stations, but no map with spaces to explore; stealth
covers everything up to the moment a monster notices the player, plus the cost of a kill. Much of the
2026-09-16 wave is still untested in game, and every number is a first guess.

## Action points

**Exploration (1)**
- Level design with something to explore: the hub plus wing one, the vertical slice ([ROADMAP](ROADMAP_ag.md#the-shape-of-the-game)).
- The world: the facility, interactable props, Xen ([ROADMAP](ROADMAP_ag.md#pillar-1-the-world)); downstream of maps.
- Style the Prompt; it still uses the engine's console font.
- Decide whether the Carbon Pickaxe is the starting tool (a campaign decision).

**Combat (2)**
- Test in game: the Defense Matrix, the Hive nodes, the Pulse as a found Module, the melee-monster hit-sound rule on a deflect.
- Tune every number: the Pulse, the Matrix (`skill_matrix_grant` 100 is "to be toned down"), the katana, the pickaxe, Cleave's swing time, the Panthereye.
- Design a Skill-gated parry window, or Pulse Window (12) stays inert.
- `PulseSustain` (each absorbed hit extends the window) is the candidate answer to hitscan; it needs a hard ceiling first.
- Swap Surge has no readout: judge the window in play before an icon is drawn.
- Hive Capacity: ammo boxes and `CanHaveAmmo` still cap a pickup at 8; the hivehand's fire animation is not sped up.
- The Cleave swing is imported from HL: Extended: credit it or replace it before it ships ([ART_DEBT](../debt/ART_DEBT.md)).
- Placeholder art and sounds across the Pulse, Matrix, katana, pickaxe, melee alien grunt and suit pickup ([ART_DEBT](../debt/ART_DEBT.md)).
- Decapitation, when built: remap the Panthereye's head (hitgroup 2) first.
- The Suit Variant has no mechanics yet; what happens to a suit taken off is unanswered until it does.
- The maddened miner's grill list: [MADDENED.md](../monsters/MADDENED.md).
- Weapons, monsters and bosses still planned: [ROADMAP](ROADMAP_ag.md#pillar-2-weapons).

**Custom items (3)**
- Test in game: the ground Dash, Phase, the Night Vision Module, the alien Module.
- Air Dash behind the double jump: settled, not built; it strands the Dash Recovery Stat node at (1,0), a placement question.
- Review the damage of an Air Dash dive into the floor.
- Alien Module, not built: the ghost following the player, the ultimate (right click), the slave's hand-over, the Alien Route's Major.
- Watch in play: a ghost's zap can hit the player in its line; a ghost behind the player can shove them.
- Place a Syringe in a map; tune the Infusion (4 HP/s for 10 s); add a countdown only if refusal feels opaque.
- Antidote and Keycard do nothing when used and have no icons; mark them unusable or give them a use.
- The Hook, the remaining Module ([ROADMAP](ROADMAP_ag.md#pillar-3-modules)).
- Decide whether the next custom item follows the Syringe's shape.

**Skill trees (4)**
- Tune every number against a full playthrough.
- Node icons: five Skills share `suit_full`, and distinctness is blocking; the circuit's art too ([ART_DEBT](../debt/ART_DEBT.md)).
- The hidden regions' nodes still without effects, each with its Module.
- Wanted, not settled: distant Skills drawn as `???` until approached ([detail](PILLARS_ag.md#wanted-distant-skills-are-anonymized)).

**Inventory (5)**
- Boxes: lootable caches and the loot window. Fix the three `CWeaponBox` hazards first ([detail](PILLARS_ag.md#deliberately-deferred)).
- The ammo readout overflows with many ammo types: a taller panel, a scroll or two columns, in a UI pass.
- Test dropping an exhaustible weapon (satchel, tripmine, snark, hand grenade).
- Re-judge `inv_rows_max` (9) once there are more weapons and items than vanilla.
- Splitting a Stack by hand: deferred, purely additive.

**Stealth (6)**
- 5b, the give-up into the Search: the one row left.
- Verify 5e (the captain's channel) and 5g (the level-change reset) in game ([HOUR_CHECKLIST](../archive/HOUR_CHECKLIST.md)).
- Test the Stealth region's nodes in game.
- Judge `CHudConceal`: three states, a corner icon read in time; its sprite is the flashlight's, a confusion risk.
- After that, content not code: ritual rooms, the military wing, soft gates a Stealth build can ghost.

**Puzzles (7)** — added 2026-12-05; nothing built
- Grill what a puzzle is in this mod. The material named so far: driverless wagons and carts on the rails, the turntable, gates on a line ([the Junction](../maps/mines1/MINES1_ag.md#the-junction--mines1_v2-grilled-2026-12-05)).
- The first puzzle is in `mines2`; `mines1` has none.

**Cross-cutting**
- Remove the debug `ALERT` calls in `dlls/items.cpp`, `dlls/healthkit.cpp` and `dlls/UserMessages.cpp`.
- A debug overlay for the custom systems ([TECH_DEBT](../debt/TECH_DEBT.md)).

## Agreed

**The game**
- Ranking: exploration first, by far; then RPG (pillars 3, 4, 5); then combat (2, with stealth inside it).
- Stealth is one of three ways to solve an encounter: fight it, sneak it, go around it.
- Update this doc in the same commit as a change that moves a pillar.

**Exploration and the economy**
- Exploration is rewarded by both items and Skill Points; Row Grants come from the world, not from Skills.
- Skill Points and Reset Tokens are found in the world only: both start cvars are 0, neither is capped.
- 100 findable points (40 critical path, 60 optional) against about 140 nodes; the tree is not completable. 5–10 Reset Tokens, the first about 20% in.
- The economy is a non-issue; `topmap` is the default test map and places all three rewards.
- Only a mining tool breaks a deposit, and a deposit never respawns.
- A Station takes nothing unless the whole output can be given; recipes are rows of a table.
- Reading a Record is a use press, not walk-over; a Record the player read can never be taken away.
- `prompt_suppress` hides the label, never the interaction.

**Combat**
- The Pulse is a found Module (ADR-0013). Its window is 1 s, runs its full duration, and no Skill extends it.
- The Recharge is short if the Shield negated anything, long if not. The Shield negates a curated damage list (ADR-0005).
- The Discharge is innate and answers only slave beams (ADR-0016).
- In the world the Shield is a dynamic light only; in first person it is a surface the player is inside.
- The Pulse and the deflect must never share a timbre.
- One key: a tap is the Shield, a hold raises the Defense Matrix; the key is held only to raise it.
- In the Matrix armour is the only pool, and the slow is the Route's whole cost.
- Every melee swing does full damage; Valve's rapid-swing halving is gone.
- The Backstab is positional, not stealth (ADR-0010); it stacks Force, then Backstab, then Follow-Up.
- Follow-Up knockback is headcrabs only.
- Cleave's wave is cosmetic; its cooldown is the player's, not the weapon's.
- The katana's blade is energy damage on monsters and `DMG_CLUB` on everything else; only its wave spends uranium.
- The melee alien grunt has no armour.
- A Skill's effect is read where the value is computed, on the server; a predicted value reads the same cvar on both sides.
- Weapon Mastery and the typed damage Skills apply at two chokepoints, not per weapon.
- A per-monster-type property is a virtual, never a field set in `Spawn`.
- Suit Variants: Strength is the mine, Agility the military, Intelligence research; the player starts in Strength.
- The first suit is walk-over, switching is use-only, nothing drops; the value is `pev->skin`.
- State colours (low health, Spotted, Noticed, no-ammo red) stay fixed whatever the suit colour.

**Items and Skills**
- Item and Skill ids are frozen once saved and never reused; a cut Skill keeps its id and refunds on load.
- HealthRegen, BatteryRegen, HighJump and SprintSpeed are cut for good; the movement rules stay, and reaching is a Module's job.
- Every node costs one point; the Suit is the one start; any owned orthogonal neighbour opens a node.
- No text labels on nodes: reading the tree is hovering.
- The Infusion is one at a time, refused not queued, usable at full health, with no countdown (ADR-0007).
- Night Vision replaces the flashlight outright once found; monsters are unaffected by it.

**Inventory**
- 12 Cells wide; 5 Rows to start, 4 to earn, 9 at most; it never shrinks, and lowering a cvar never takes anything.
- The server owns contents and placement; ammo is not in the Grid.
- Verbs are Move, Use, Drop. No auto-sort.
- Every pickup is walk-over (ADR-0011); a medkit or battery is consumed on the spot when none of it is wasted.
- A dropped weapon keeps its loaded clip; reserve ammo stays with the player.
- Grid Icons are full-colour, untinted renders of the world model.
- Things left behind stay in their map; death is a full reload.

**Stealth**
- Predator first: unseen, kill, unseen again.
- Suspicion gates only the three sight bits for the player; after acquisition everything is the base game.
- Shooting a monster acquires it at once.
- Aim-versus-facing is dropped.
- A witness jumps to 0.75 and keeps a 0.3 floor until a level change; a body draws one squad member or every loner (ADR-0014).
- Finish, then freeze: no new stealth features until real maps exist.
- No stealth state is decided client-side.

Detail for agents and the workflow: [PILLARS_ag.md](PILLARS_ag.md).
