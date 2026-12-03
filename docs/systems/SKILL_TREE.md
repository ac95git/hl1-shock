# The Skill Tree — the agreed design

The Skill Tree as one reference: the Routes and every node in them, the cross-Route links, the reveal
gates and the cut ids. The tree is a 15×15 board with one start, the suit, and 154 nodes against 100
findable Skill Points; the cell-by-cell board is [SKILL_MAP.md](SKILL_MAP.md), the look
[SKILL_PANEL.md](SKILL_PANEL.md). Nearly every node is built. The Alien Major and the Air Dash's
double-jump gate are not, and the Alien and Stealth work is still untested in game.

## Action points

**Build**
- Alien Major, Energy Volley (145): no effect yet. It waits on the summon weapon's ultimate (its right click, which idles today).
- The summoned ghost does not follow the player yet.
- Pack: the design has three ranks (1→2→3); one is built.
- Air Dash: gate it behind the double jump Module (a new `EGate` on its row), and decide whether the Dash Recovery node at (1,0) behind it moves — [SKILL_MAP.md](SKILL_MAP.md).
- Fuel processor Stations: each makes one Skill Point, once, from crystal Shards. They count among the 100 points.
- Pulse Discharge (id 16) is retired; its cell (7,14) needs a new Skill. Id 16 is never reused.
- Ambush: a distinct hit sound for each tier. Phantom's start and end cues are a placeholder blip ([ART_DEBT.md](../debt/ART_DEBT.md)).
- Hive Capacity: ammo boxes and `CanHaveAmmo` still cap a hornet pickup at 8 (a known gap).

**Test in game**
- The Alien Route: the Module, Cores, the Hive nodes, the summon, Pack, Tether, Recall.
- The Stealth region: every node, the Night Vision Module, Shroud and Silent Kill.
- Headhunter ignoring the grunt's helmet.

**Tune or decide**
- Decaying Armor's +100: to be toned down.
- Overdraw's bonus shape was never grilled: judge its cvar.
- Last Stand's numbers are first guesses.
- Ricochet: does it want a stat of its own? Low priority, after the Route has been played.
- Provisional names: Swap Surge, Shroud. The Alien Major's effect is expected to change.
- More keystones only after Glass Cannon has been played.
- The hub's three empty corner cells: fill one when a Skill worth it exists.
- The gauss is probably removed; Snarks may leave the mod.

## Agreed

- Every node costs one Skill Point. A Skill's price is the road of nodes to it, counted from what the player owns. Nothing is printed on a node.
- The suit at (7,7) is the one start. It is held from spawn and kept through a Reset, which clears everything else.
- A node opens from any owned orthogonal neighbour. There are no prerequisites, diagonals do not count, and empty cells are the walls.
- A hidden node is a blank pad and cannot be bought. Seam nodes sit on the ungated side.
- Reveal gates: the Pulse Module (Pulse nodes and the Matrix), the alien Module (all of Alien), the Dash Module (Shinobi but Sure Footing), the Night Vision Module (all of Stealth).
- Stat nodes are flat bonuses for roads, never destinations. Each node of a stat adds the same amount, additive within the stat, and each Route's region has its own stat.
- Nothing rewards standing still. The normal movement rules stay. No new binds where a weapon or an existing key will do.
- Stacking is the goal. The test case is a Gargantua killed by one katana Backstab (Melee × Energy). Stealth alone does not one-shot it.
- Nine 5×5 regions: the hub at the centre, four ungated edge Routes, four corner Routes gated on a Module or a late weapon.
- 100 findable Skill Points (40 on the critical path, 60 optional). The tree is deliberately not completable.
- Energy is `DMG_ENERGYBEAM` and nothing else. The katana always deals energy damage and scales off Melee and Energy.
- Glass Cannon is the one keystone: max health 50 after every bonus, Last Stand always armed, no damage multiplier.
- Last Stand: a killing hit leaves 1 HP and 3 s of invincibility, spends a Syringe on an Infusion doubled below 50 HP, then a 60 s cooldown. It fires only when no Infusion is running.
- The Night Vision Module replaces the flashlight on the same key. It does not affect monsters.
- Silent Kill is about the ears only: a squadmate in sight still witnesses.
- Medical has no passive healing.
- Numbers are Skills; a weapon's identity (a silencer, a second barrel) is an Evolution.
- Cut ids stay reserved forever and are never reused.

Detail for agents and the workflow: [SKILL_TREE_ag.md](SKILL_TREE_ag.md).
