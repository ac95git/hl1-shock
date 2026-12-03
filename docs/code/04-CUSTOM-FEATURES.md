# Custom Features

How to extend the mod's own systems safely in code: Item Types and the Inventory, status icons, the
Infusion, the progression pickups, Skill effects and their tuning cvars, and adding or reserving a Skill.
All of it is built; this is the procedure and the rules, with every cvar and console command listed in
the agent file.

## Action points

- Replace the progression pickups' shared pickup sound, still borrowed — see [ART_DEBT.md](../debt/ART_DEBT.md).

## Agreed

- Item Types live once in `game_shared/inventory_defs.h`, Skills once in `game_shared/skill_defs.h`; both DLLs compile them, nothing is networked about them.
- Item Type ids and Skill ids are frozen once saved; a cut Skill is reserved, never reused.
- Weapons are not Item Types; they keep Half-Life's `WeaponId`.
- Every pickup is walk-over.
- Use behaviour, damage, health and armour are decided on the server; the client only predicts.
- Every Skill node costs one point and has no prerequisites; its cell on the board is what gates it.
- Skill Points are never decremented: store what was earned, derive what was spent.
- Nothing passive: no Skill accrues while the player does nothing.
- No Skill changes movement speed or jump height; movement changes come from Modules.
- Player damage is scaled at the chokepoints, never per weapon.
- Armour caps go through `PlayerMaxArmor`, never `MAX_NORMAL_BATTERY`.
- Progression cvars are uncapped; a map's pickups are the ceiling.

Detail for agents and the workflow: [04-CUSTOM-FEATURES_ag.md](04-CUSTOM-FEATURES_ag.md).
