# Map Workflow

How the mod's maps are made, compiled, checked and shipped, and how an agent takes part without seeing
the game. The loop: `maps/<name>.map` in the repo is the source → copied to `topmod/maps/` → compiled
there by the four VHLT tools → played → edited in J.A.C.K., written back with F4 → committed. A new map
starts earlier, as a grill, a spec and 2D plans in the Map Planner. What a map must contain is in
[MAP_BRIEF.md](MAP_BRIEF.md).

## Action points

- Open `maps/jmf/prefabs.jmf`, `topmap.jmf` and `minemap.jmf` once each, F4 them to their `.map`, then delete `maps/jmf/`.
- Delete `maps/proving.max` (J.A.C.K.'s rolling backup, in the repo by accident).
- Grill whether to use the decompiled Valve maps: reference only, or lift brushwork (a licensing question first). See [Decompiled Half-Life maps](MAP_WORKFLOW_ag.md#decompiled-half-life-maps).
- Check in play: a plain jump reaches 44 and a crouch-jump 60; `func_door` `angles "0 -1 0"` opens upward.
- Test monster behaviour in a generated space: `info_node` density, `path_corner` loops.
- Drifts: bolts and mesh are next; arch steel sets for small drifts are in the backlog (too thick for a tight drift).
- Replace the placeholder textures `steelset`, `steelclamp`, `faultrock` ([ART_DEBT.md](../debt/ART_DEBT.md)).
- `era=old` timber sets work on `profile=flat` only so far.
- The `ditch` line is kept for another try; it was left out of mines2.
- Map Planner: try the sketch boxes, the draggable pins and Ctrl+Z (built 2026-12-04, not tried yet).

## Agreed

**The working split**
- The `.map` is the source of truth and the only file. Andrei writes it back with F4 (Export Map Again), never saves a `.jmf`, and answers No when J.A.C.K. offers to.
- For a new map: Andrei sets its purpose in a grill and judges its plans; the agent writes the spec; the generator builds the sketch; polish is by hand.
- After J.A.C.K. has opened a map, brushwork is Andrei's. The agent edits entities only, only when asked, only with J.A.C.K. closed.
- Never edit a `.map` under `topmod/maps/` while J.A.C.K. is open; check `Get-Process jack` first.
- Andrei compiles with J.A.C.K.'s Run Map. `mapcheck.py` (the `/map-check` skill) is the read-back before a commit, on his "done".
- A hand-made unit is built once in `maps/prefabs.map` and cloned; the generator's `sets` line places placeholder timber in a new map.
- The agent does not drive J.A.C.K. It writes the steps; Andrei's hands do it. Judging how a map plays, looks or is lit is Andrei's.
- A session leaves learned-only bullets in [CRAFT_LOG.md](CRAFT_LOG.md), and only when it taught something.

**Maps and the repo**
- `topmap` is the working test map and stays out of the repo; do not re-add it.
- A practice map lives in `topmod/maps/` only, until Andrei wants a diff against last time.
- Commit the exported `.map`, never the `.bsp`. A new map's `.rooms.txt` and `.notes.json` are committed beside it as the intent.
- `maps/archive/` keeps finished-with work worth a look back.
- A decompile is never a source of truth.

**The loop for a new map**
- Two rules: solid brushes never share volume (the generator refuses to write a map where they do), and every map is grilled before anything is drawn.
- The grill is a fixed set: one purpose (at most one secondary), what the player leaves with, four to eight beats, gates, budget, neighbours.
- No `.map` is generated until Andrei agrees the plans. Layout faults found on the first fullbright walk go back to the spec, and the map is regenerated.
- J.A.C.K. opens once, for texture, light, detail and non-box shapes; the generator never runs on that map again.
- The Map Planner never edits the spec. Andrei pins notes and sketches boxes (a label and a height each) in `maps/<name>.notes.json`; the agent builds a sketch into the spec and deletes it, and replies in a note's thread, which Andrei resolves. "Note 3" and "sketch 3" never change meaning. No versions: the loop is generate → review → repeat, and Ctrl+Z covers a slip.
- A level change needs its pair: the arriving map has a `trigger_changelevel` back with the same landmark, even for a one-way change.
- A seam between two maps sits in a sealed box made once in one map and taken into the other by `copy`.

**Drifts and supports**
- Side roads `profile=arch` 128–160 wide; the haulage way `profile=flat` 224 × 176; junctions and bends `profile=vault`.
- Steel only where the rock cannot hold itself: two rounds at each mouth and junction, and faults. Elsewhere bare rock.
- Small drifts use the triangle-skin arch (`skin=`) for the vertex tool. Rails on the haulage only.
- One rock texture for walls and roofs: `-0TNNL_RCK1`.

**The mod's WAD**
- Source PNGs at final size in `E:\Projects\hl-materials\textures\wad\`. No script writes there, except the agent's recolours in `generated\`.
- `topmod.wad` ships as a copy in `wads/` and in `topmod/`, by hand, in the same sitting.
- In J.A.C.K., add the installed WAD on `D:`, never the repo's copy.

Detail for agents and the workflow: [MAP_WORKFLOW_ag.md](MAP_WORKFLOW_ag.md).
