# Building and Setup

How to compile the two mod DLLs — `hl.dll` (server) and `client.dll` (client) — on Windows and Linux,
and where a build installs itself. A Windows build installs into the live mod folder automatically.
Everything else in the solution (map compilers, model tools) is upstream tooling the mod does not need.

## Action points

None open.

## Agreed

- Win32 only (`Debug|Win32`, `Release|Win32`); there is no x64 configuration and there must not be one.
- Visual Studio 2019 or 2022 with the v143 toolset and a Windows 10 SDK; the third-party libraries are vendored in-tree.
- A clean build is 0 warnings, 0 errors at `/W3`; a new warning is a regression.
- `/Zc:threadSafeInit-` stays on both projects.
- Every Windows build copies `hl.dll`, `client.dll` and `delta.lst` into `D:\Apps\steam\steamapps\common\Half-Life\topmod` through `filecopy.bat`, which must keep its trailing `exit /b 0`.
- The Linux flags `-flifetime-dse=1` and `-fno-gnu-unique` stay.
- After a change in `game_shared/` or `pm_shared/`, rebuild both DLLs.

Detail for agents and the workflow: [02-BUILDING-AND-SETUP_ag.md](02-BUILDING-AND-SETUP_ag.md).
