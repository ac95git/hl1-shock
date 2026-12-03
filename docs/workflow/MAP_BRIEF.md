# Map Brief — the proving map

What a map had to contain for the mod's finished systems to be judged rather than merely built, and the
toolchain under every map. **Closed:** the Skill Point economy is a non-issue, the proving map was built
and tested as a showcase of coworking in mapping ([PROVING_MAP.md](../maps/PROVING_MAP.md)), and
`topmap` is the default test map. The toolchain, the FGD rule and Tier 1 still hold; Tier 2 is kept as
the record.

## Action points

- Tier 1: place `item_skillpoint` and `item_resettoken` in `topmap` and test them. Done when a Skill Point picked up in play increments the Skill Tree's counter, a Reset Token banks and spends, both survive a save/load, and a full Grid refuses neither (one Skill Point placed where the player walks over it with a full Grid).

## Agreed

- `topmap` is the mod's start map and its default test map; it is a sandbox, not a level.
- The toolchain: J.A.C.K. 1.1.3773, VHLT v3.4 (VL34, 64-bit), Valve 220 maps, valve's four WADs.
- `fgd/halflife.fgd` in the repo is the source of truth; `topmod/top_mod.fgd` is copied from it on every change, in the same sitting.
- `D:\Apps\steam` and `D:\GameLibrary\steam` are one install, reached by two paths.
- The Row Grant entity is `item_rowgrant`, not `item_inventory_upgrade` (the glossary wins).
- A campaign has room for exactly four Row Grants; a fifth is refused and left standing in the world.

Detail for agents and the workflow: [MAP_BRIEF_ag.md](MAP_BRIEF_ag.md).
