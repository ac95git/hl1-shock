# Half-Life Updated - Project Overview

What the project is, what kind of change is in scope, and the technology it is built on. It is a
Half-Life GoldSrc mod on TWHL's Half-Life Updated SDK, with the mod's own gameplay systems on top (the
Skill Tree, the Inventory, extra HUD). This file is the agents' orientation; the map of all docs is
[CLAUDE.md](../../CLAUDE.md).

## Action points

- Write `10-COMMON-TASKS.md` (common development workflows) — linked from here, not yet written.

## Agreed

- In scope: bug fixes, refactoring, new gameplay features, quality-of-life work, fixes to game-breaking asset bugs.
- Out of scope: engine-level changes (graphics, physics, anything below the SDK) and gameplay overhauls that break compatibility.
- C++17, GoldSrc, VGUI1; Visual Studio 2019/2022 on Windows (primary), Makefiles on Linux.
- Licensed under the Half-Life 1 SDK License: free mods only, no commercial use without Valve's permission.

Detail for agents and the workflow: [00-PROJECT-OVERVIEW_ag.md](00-PROJECT-OVERVIEW_ag.md).
