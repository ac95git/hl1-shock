# Architecture Overview

How the code is split: the server DLL (`hl.dll`, `dlls/`) and the client DLL (`client.dll`, `cl_dll/`),
the shared directories compiled into both, the entity hierarchy, networking, save/restore and the SDK's
design patterns. It describes the SDK as it stands; nothing here is planned work.

## Action points

None open.

## Agreed

- The server is authoritative: game logic, entities, AI, damage, save/restore. The client presents and predicts, and never decides.
- `game_shared/` and `pm_shared/` compile into both DLLs; a change there hits client and server.
- `common/`, `engine/` and `public/` are SDK and engine headers, read-only.

Detail for agents and the workflow: [01-ARCHITECTURE_ag.md](01-ARCHITECTURE_ag.md).
