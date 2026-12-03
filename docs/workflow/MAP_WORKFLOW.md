# Map Workflow

How the mod's maps are made, compiled, checked and shipped, and how an agent takes part in that without
being able to see the game. Set up 2026-09-13 with the proving map ([PROVING_MAP.md](../maps/PROVING_MAP.md)) as
the first map through it. What a map must *contain* is in [MAP_BRIEF.md](MAP_BRIEF.md); this is the
mechanics.

The loop is: **`maps/<name>.map` in the repo is the source → copied to `topmod/maps/` → compiled there by
the four VHLT tools → played → edited in J.A.C.K., exported back to `.map` → committed.** The `.bsp` is a
build product, like the DLLs. The `.map` is what `git` sees, and it is plain text, which is what makes
everything below possible. **A new map starts before that loop**, as a plan drawn from a room spec — see
[The loop for a new map](#the-loop-for-a-new-map), settled 2026-09-18.

**The division of the work, grilled 2026-09-22** (ten calls, Andrei's; the reasoning is in the sections
they touch):

1. ~~Andrei designs a map as its spec and plan; the generator builds the greybox, as it is, slivers and
   all.~~ Superseded 2026-11-21 by [The loop for a new map](#the-loop-for-a-new-map): Andrei sets a map's
   purpose in a grill and judges its plans; the agent writes the spec; the generator, rewritten so no
   two solid brushes share volume, builds the sketch. Polish stays by hand.
2. The `.map` is the source of truth, **and the only file** (2026-12-02: the `.jmf` copies were dropped,
   they only got in the way). Andrei opens `maps/<name>.map` and writes it back with **F4, Export Map
   Again**; he never saves a `.jmf`, and answers No when J.A.C.K. offers to on closing.
3. An agent text edit is safe whenever J.A.C.K. is closed: there is no second copy to fall behind.
   `maps/jmf/` holds only what is waiting to be exported once (`prefabs.jmf`, `topmap.jmf`,
   `minemap.jmf`, each newer than its `.map`) and goes when they have been.
4. After the generator has written a map, the agent writes **entities only** into it, and only when
   asked. Brushwork is Andrei's, in the editor.
5. Andrei compiles from J.A.C.K.'s Run Map, which exports to both places and runs the four tools;
   `mapcheck.py` is the read-back before a commit, on his "done".
6. A hand-made unit is built once, in `prefabs.map`, and cloned; the generator's `sets` line places
   placeholder timber on a new map.
7. A session leaves learned-only bullets in CRAFT_LOG.md, and only when it taught something.
8. A practice map stays out of the repo until a diff-based read-back is wanted, then gets a first commit.

**`topmap` is deliberately outside that loop** (Andrei, 2026-09-18). It is the working test map, under
constant edit, and J.A.C.K. exports straight into `topmod/maps/` — so versioning it would add a
copy-back step to every single save for a map nobody ships. It lives in the mod directory only.
`maps/topmap.map` was brought into the repo that day and taken straight back out; **do not re-add it.**
A map that is finished, or that the agent is expected to write or read, goes in the repo as
`proving.map` does. (`proving.max` is J.A.C.K.'s rolling backup of the previous save, not a source
format — it is in the repo by accident and can go.)

**Never edit a `.map` under `topmod/maps/` while J.A.C.K. is open.** It saves over the file from its own
in-memory copy and the edit vanishes without a word — which is exactly how four entities were lost on
2026-09-18. Check `Get-Process jack` first.

## Facts that bind the work

- **The source is Valve 220 text.** A `.map` is a list of entities; the first is `worldspawn` and holds
  the world brushes; every brush is a list of planes, each given by three points, a texture name and two
  texture axes. Anything that can write text can write a map. J.A.C.K.'s own format is `.jmf` (binary):
  Ctrl+S saves only that, and J.A.C.K. cannot Save As `.map` (checked 2026-09-22). **But File → Export
  Map writes the `.map`, and F4, Export Map Again, rewrites it at the same place without a dialog**
  (manual, page 41 and the hotkeys on page 84), so the `.jmf` is not needed at all. **Since 2026-12-02
  there is one file, the `.map`**: opened, edited, written back with F4, never saved as a project. From
  2026-09-22 to 2026-12-02 a `.jmf` beside each map was the editor's copy, and every agent edit cost a
  reopen to keep the two in step; the two-file trap (an export from a stale `.jmf` silently reverting an
  edit) is gone with it. The one way to lose work now is to close J.A.C.K. without pressing F4.
- **The compile is four programs run in order** from J.A.C.K.'s folder, `D:\Apps\J.A.C.K.\halflife\`:
  `hlcsg`, `hlbsp`, `hlvis`, `hlrad`, each taking the map path without extension, all with `-low`, CSG
  also with `-wadautodetect`. They write `<name>.log` beside the map, and that log is the record of what
  happened. **J.A.C.K.'s Run Map is Andrei's compile** (settled 2026-09-22): one press exports the `.map`
  to the repo and to `topmod/maps/` in the same second and runs the four tools there, with no flags at
  all, in about sixteen seconds for `shaft1`. A shell can run them by hand — but **only with the current
  drive set to `D:`**, because `worldspawn`'s `wad` paths are drive-relative (`/apps/steam/...`) and CSG
  resolves them against the shell's drive, not the map's. From PowerShell, `Push-Location D:\` first. A
  clean `topmap` compile is a few seconds, RAD included.
- **CSG and BSP alone give a playable, fullbright map in seconds.** Skip VIS and RAD while the layout is
  still moving. RAD with no `light` entities gives a black map, not a fullbright one.
- **A leak fails the compile.** BSP reports `LEAK` and writes `<name>.lin`; J.A.C.K.'s *Map → Load
  Pointfile* draws it. The greybox generator avoids leaks by construction (below); hand edits are where
  they come from.
- **WADs are referenced by path in `worldspawn`'s `wad` key** and resolved from `valve/`. Texture names
  must exist in one of them or CSG stops. `wadpack.py --list` reads any WAD's directory, valve's included,
  and `--dump` writes its textures out as PNGs to look at. To browse them, open
  `hl-tools/map/wadexplorer.html` in Chrome or Edge: it opens any WAD, searches by texture name (`*` and
  `?` as wildcards), shows a texture at the largest whole-number scale that fits, and keeps every WAD
  it opened in the browser's storage until it is closed there. The mod's own WAD is under
  [The mod's WAD](#the-mods-wad).
- **Sounds are loose files** under `valve/sound/`, not in a `.pak`, so a sound's existence is a directory
  listing. `ambience/wind2.wav` and `ambience/steamjet1.wav` are confirmed.
- **The editor reads `topmod/top_mod.fgd`; the repo keeps `fgd/halflife.fgd`.** Same file, copied on every
  change, both ways once already — see the brief.
- **Monsters need `info_node`s.** The engine builds `maps/graphs/<name>.nod` on first load and does not
  rebuild it when the nodes change; delete it after editing nodes.
- **`D:\Apps\steam` and `D:\GameLibrary\steam` are the same install.** One is a symlink to the other.

## Tools

Under `hl-tools/map/`, in the tools repo `E:\Projects\hl-tools` since 2026-12-02 (its README is the
catalogue; machine paths in its `config.toml`). Run from this repo's root as
`python ../hl-tools/map/<tool>.py`. Python 3, Pillow for the plan. The one-shot generators are in
`hl-tools/archive/`. **The Map Planner** in the tools app (`..\hl-tools\hl-tools.bat`) shows a
spec's plan, its rooms and the notes on it — see [Planning in the app](#planning-in-the-app).

| Tool | Does |
| --- | --- |
| `greybox.py SPEC.rooms.txt [OUT.map] [--plan OUT.png] [--cuts Z,...] [--band LO,HI]` | **The generator for every map from 2026-09-18 on**, its room list read from a text spec (the grammar is in [The grammar](#the-grammar) and at the top of the script). With `--plan` and no `OUT.map` it draws the plan from the map it built in memory, so the layout is judged before any `.map` exists. **Rewritten 2026-11-21: no two solid brushes share volume.** The rock is each room's shell less all the air and less the rock already laid, merged back into long runs (`shaft1`'s spec: 580 world brushes where the slab construction made 736; a seven-room test, about six a room). Any overlap among rock, `solid`, `stairs`, `sets` and solid brush entities is an `ERROR` and the `.map` is not written; unreachable rooms, openings too small for the player and boxes off the 16 grid are `WARNING`s. Not re-run on a map J.A.C.K. has saved. |
| `wadpack.py OUT.wad PNG_DIR [--install]` / `--list X.wad [--dump DIR] [--limit N]` | Packs a folder of PNGs into a WAD3, one miptex per file: each texture quantised to its own 256-colour palette, the three smaller mips box-filtered and mapped back onto it, a `{` name treated as masked with alpha 0 at index 255 in the engine's blue. `--install` copies to `topmod/`. `--list` reads a WAD back; run on `halflife.wad` it reports the layout the engine expects (mips, a `256`, the 768-byte palette, two bytes of padding), and ours matches it. Needs Pillow. |
| `greybox_proving.py OUT.map` | Wrote the proving map's greybox from a room list. Every interior volume gets six wall slabs; every interior volume is subtracted from every slab; volumes that touch are therefore open to each other and nothing else seals the map. **One-shot**: once the `.map` has been edited in J.A.C.K., re-running it overwrites the edits. A new map gets a copy of the script with its own room list, not this one re-parameterised. |
| `greybox_minemap.py OUT.map` | Wrote `minemap` (2026-09-18), the test bed for mining and Stations, with the same construction and its own room list: a hall with the kit and the three Stations, a closet of forty keycards that fills the Grid, a tunnel of five stable deposits, a chamber with two unstable veins, a wall of cover and two monsters to lure, and an arena behind a door with a mixed squad of melee and hornet alien grunts. Deposits and Stations are brush entities written straight into the text. One-shot in the same way — and **spent**: J.A.C.K. has since saved `minemap.map`, and the Panthereye's den west of the hall was added to the `.map` text by a one-off script that cut the doorway out of the wall brush in its way, so the `.map` is the source now. |
| `mapcheck.py maps/<name>.map [--ref HEAD] [--region x0 y0 z0 x1 y1 z1] [--layout-only] [--no-compile]` | **The whole read-back in one run**, and what the `/map-check` skill invokes: the semantic diff against a git ref, the region listing, the copy to `topmod/maps/`, the four compilers from `D:` with their flags, and a log summary (leaks, errors, warnings by kind, the direct-light count, whether the `.bsp` was rewritten). Run it whole; a pipeline that stops early (`Select-Object -First`) kills it mid-compile and leaves half-written surface files for the next BSP to choke on. |
| `mapsemdiff.py OLD.map NEW.map` | **The reader-back for a J.A.C.K. save.** Compares two maps by meaning, not by text: every brush as its computed vertices and textures, every entity as its classname and keyvalues, and prints only what was removed, added or moved between entities. J.A.C.K. rewrites the whole file on save, so `git diff` shows thousands of lines for one pillar; this shows the pillar. Run against `git show HEAD:maps/<name>.map` after every hand edit, before compiling. |
| `brushes_near.py MAP x0 y0 z0 x1 y1 z1` | Lists every brush with a vertex inside the box: its owner entity and brush number (the number `Ctrl+Shift+G` jumps to in J.A.C.K.), faces, computed vertices, extents, which axis a prism or point runs along, and how many vertices are off the 16 grid. This is how a wrong-way cylinder was diagnosed from the terminal. |
| `mapplan.py IN.map OUT.png [--cuts Z,Z] [--band LO,HI]` | Prints a classname count and draws a floor plan: a horizontal section at each cut height (one per storey; `40,-216` for the proving map), so walls, pillars, crates and stairs show and floors and ceilings do not. Brush entities outlined and labelled, pickups and monsters as dots. `--band` keeps only the entities between two heights, so a tall map gets one picture per storey (`mines1`: `--cuts 552 --band 512,1023` is the first terrace alone). This is how the agent checks a map. `greybox.py` calls its `parse_text` and `draw` on a map it has not written yet. |

Outside the repo, the compilers above, `Wally`-class WAD editors if one is ever wanted (none is installed
and none is needed), and `ripent.exe` beside the compilers: `ripent -export <name>` writes the
`.bsp`'s entities to `<name>.ent`, `ripent -import <name>` puts an edited `.ent` back **without a
recompile**. That is the fast path for changing keyvalues, moving a pickup, or adding a point entity to a
compiled map — but the `.map` has to get the same edit or the next compile reverts it. Not yet exercised
here; the flags are from its own usage text.

## The loop for a new map

Settled 2026-09-18 and **reset 2026-11-21: the sketching of the game's levels is automated; polish is
by hand.** The reason is one fact from the section below: the generator is one-shot. Once J.A.C.K. has
saved a map the agent can only edit its text, never regenerate it, so a layout change across many rooms
is cheap before the editor opens and dear after. The loop puts the layout work where it is cheap and
the craft where the eyes are.

**The two rules (Andrei, 2026-11-21):**

- **Solid brushes do not overlap.** They may share a face, never volume. The generator builds its rock
  so and refuses to write a `.map` in which any solid brush (rock, `solid`, `stairs`, `sets`, brush
  entities other than triggers, ladders, illusionaries and water) shares volume with another.
- **Every map is grilled before anything is drawn**, and the grill fixes its purpose.

The loop:

0. **The grill.** Its answers go into the map's own file, `docs/<NAME>.md` as `MINES1.md` is, and are a
   fixed set, not a conversation:
   - **Purpose**: one, at most with one secondary, from *exploration, introduce enemy, combat, puzzle,
     set piece, hub, transit*. Two primary purposes is how a map takes a month.
   - **What the player leaves with**: an ability learned, an item, a Record, a story fact.
   - **Beats**, in order, four to eight lines: *arrive → see the threat at a distance → first fight in a
     safe space → …* — this is the level's design; the rooms serve it.
   - **Gates**, one line each, `hard` or `soft: intended X, alternative Y` (ROADMAP.md, *The shape of
     the game*).
   - **Budget**: rooms, minutes of play, the enemy and pickup classes it uses.
   - **Neighbours**: the map before and after, and what each hands over.
1. **The agent writes the spec.** `maps/<name>.rooms.txt`, in the grammar below, from the grill: beats
   become spaces, links become touching volumes and doorways, the header repeats the brief and the
   gates, and the pickups and encounters are counted back against the budget. The generator's
   checks run on every draft; a draft with an `ERROR` is not shown.
2. **2D plans before the map.** `greybox.py SPEC --plan OUT.png` draws the plan with no `.map` written,
   one picture per storey (`--cuts`, `--band`). Andrei reads the plans and says what moves; the spec
   changes; the plans are redrawn. As many rounds as it takes. Nothing here costs more than editing a
   text line, and **no `.map` is generated until Andrei agrees the plans.** Since 2026-12-02 the rounds
   happen in the Map Planner ([Planning in the app](#planning-in-the-app)): he reads the plan there and
   pins notes on it; the agent answers in the notes and changes the spec; the page redraws.
3. **The map once the plans are agreed.** `greybox.py SPEC maps/<name>.map`, copy to `topmod/maps/`,
   CSG and BSP, walk it fullbright. Layout faults found on foot go back to the spec, and the map is
   regenerated: the editor has not opened yet.
4. **J.A.C.K. opens once**, for what the generator cannot do and the agent cannot judge: texture, light,
   detail, and the shapes that are not boxes. From here the `.map` is edited in J.A.C.K., the generator
   is not run on it again, and the agent's text edits are **entities only**, on request.
5. **Both are committed.** The exported `.map` as the source, and the `.rooms.txt` beside it as the
   record of what the layout was meant to be — the intent the hand edits departed from, and the thing to
   read before asking why a room is where it is.

Confirmed 2026-09-22 against the alternative of a hand greybox, and taken further on 2026-11-21: Andrei
no longer writes the spec's coordinates — he sets the purpose and judges the plans. A 57-room map is
days by hand and minutes generated, and the layout work that matters — arguing the rooms as text and a
picture — happens before the generator runs either way. **Until 2026-11-21** the generator's construction
carried a cost: `shaft1`'s 57 rooms became 736 world brushes, about thirteen
a room where a hand-built box is six, because every wall slab is subtracted by every room it touches and
comes out as a ring of fragments. Moving a wall or cutting a doorway in a generated map means finding
those fragments first; [JACK.md](JACK.md) has the clip-and-delete recipe for it. A rewrite to one brush
per wall was declined on 2026-09-22 and **made on 2026-11-21** with the no-overlap rule: the rock is now
laid without overlaps and merged into long runs, about six brushes a room. `shaft1` and `mines1` were
generated before it and are not regenerated; run on their specs, the new checks find one doubled brush
entity in `shaft1` and 32 hand-placed solids crossing one another in `mines1`. The generator's `sets`
line places placeholder timber in a new drift; the hand-built set replaces it where it should be seen.

`topmap` stays outside this loop as it is outside the other one. `minemap` and `proving` predate it;
their specs were never written and their `.map` files are the source. **`shaft1` is the first map through
it** (2026-09-19): `maps/shaft1.rooms.txt` and its plan `maps/shaft1.plan.png`, the plan accepted the same
day and the `.map` generated, installed and compiled; three cuts walked and confirmed the same day, and
**at step 4 since the evening of 2026-09-19: the layout is frozen, the `.map` is edited in J.A.C.K. or in
the text, and the generator is not run on it again.** The spec stays beside it as the intent. Two facts
from it: a `trigger_once`'s `message` is a titles.txt key, so
raw text on screen is a `game_text` it targets; and `func_door` with a negative `lip` travels further than
its own thickness, which is how a 16-unit cage floor rises 448. **`mines1` is the second** (2026-09-22):
designed in five rounds of the plan, one picture per tier (`--band`), generated and sealed the same day;
its two leaks were a point entity in the rock above a low room's ceiling and a landmark on the floor plane
at z 0, so logic entities go inside a room's air and a landmark 16 up.

**A level change needs its pair** (2026-12-02, `mines2` → `dark1`): the engine places an arriving player
only about a landmark that the *new* map's own `trigger_changelevel`s name. A one-way change (a
scripted fall, a blackout) still needs a changelevel back in the map it arrives in, with the same
landmark; make it use-only (`spawnflags 2`) with a targetname nothing fires. Without it the player is
placed about (0, 0, 0) and lands outside the map: the world draws as smear, yet weapons still switch.

**A seam in a sealed box** (2026-12-03, the `mines1`/`mines2` airlock): the change fires while the
player stands in a room both maps share with every way out shut, so neither map shows what lies past
it. The room is made once, in one map, and `copy` takes it into the other on every regeneration. Three
traps found doing it: **a `trigger_transition` named after the landmark**, or everything in the
landmark's PVS that may cross does (a monster through a shut door); **the world ends at ±4096**, and a
copy moved by the maps' offset can land past it (the compile warns `origin outside +/-4096`; move the
generated map, not the copy); **a named `func_door` ignores touch**, so a door the logic drives needs
a button on each side the player comes from.

### Planning in the app

Grilled and built 2026-12-02. **The Map Planner** is a page of the tools app
(`E:\Projects\hl-tools\hl-tools.bat`; what it shows is in that repo's README). It lists every
`maps/*.rooms.txt`, builds the chosen one with `greybox.py` in memory, and draws it: zones coloured by
floor level, walls sectioned at each zone's own floor + 40, steel, rails, the track, entities and
notes. Clicking a zone opens its inspector — what it is, how big, how built, what it connects to, what
is in it, which textures it shows with their theme slots, and what the generator warns about it.

- **It views and discusses; it does not edit.** The spec is the agent's to write, as step 1 says.
  Dragging rooms was considered and left for later, if notes turn out not to be enough.
- **Notes live in `maps/<name>.notes.json`**, beside the spec, and are committed with it: threads
  pinned to a room (its name plus an offset, so a pin follows the room when the spec moves it), each
  open or resolved. When Andrei says there are notes, the agent reads the file, changes the spec, and
  replies in the same thread as `{"by": "agent", ...}`; Andrei resolves. Resolved threads stay, the
  record of why a room is where it is.
- **New map** in the app writes the grill's answers (step 0) as `docs/<NAME>.md` and a one-room spec,
  for the agent to write the layout from.
- **The PNG plan stays**: `greybox.py --plan` is still how the agent looks at a spec from the terminal.

### The grammar

One item per line, `#` comments, `key=value` options after the numbers, quotes for a value with spaces.
Coordinates are map units, x east, y north, z up, absolute — or `@ROOM dx dy dz`, offsets from that
room's minimum corner. A doorway is a small room touching two big ones; no line opens it, touching is
enough. The header's text lines (`brief`, `gate`, `message` and the rest) are prose and are taken raw, so
an apostrophe in them is not an open quote; `message` may be quoted or not. The full text is at the top
of `greybox.py`.

| Line | Makes |
| --- | --- |
| `map NAME`, `message TEXT`, `wad A;B;C` | The header; `wad` defaults to valve's four |
| `wall TEX`, `floor TEX`, `ceil TEX` | The default texture of every wall, floor and ceiling face |
| `brief TEXT`, `entrance TEXT`, `exit TEXT` | The map's brief; continuation lines start with whitespace |
| `gate NAME hard` / `gate NAME soft: intended X, alternative Y` | One line per gate, counted and echoed |
| `room NAME x0 y0 z0 x1 y1 z1 [tex=T]` | An interior volume; `tex=` is one texture all round, for a duct |
| `solid x0 y0 z0 x1 y1 z1 [tex=T]` | A world brush inside a room, never subtracted: a ledge, a pillar, cover, a crate that must not break |
| `stairs x0 y0 z0 x1 y1 z1 dir=+x [tread=32] [rise=16] [tex=T]` | Stepped solids climbing along `dir` from `z0` to `z1`; the proving map's stairs exactly. `tread=32 rise=8` reads as a ramp |
| `sets x0 y0 z0 x1 y1 z1 along=x [every=128] [post=16] [tex=T]` | Support sets down a drift: two posts and a cap beam every `every` units, the box being the drift's interior. Steel or timber is the texture |
| `brushent CLASS x0 y0 z0 x1 y1 z1 tex=T [key=value ...]` | Any brush entity: `func_door`, `func_button`, `func_breakable`, `func_deposit`, `func_station`, `trigger_*` |
| `door x0 y0 z0 x1 y1 z1 [tex=T] [key=value ...]` | A `func_door` with the generators' defaults: rises, speed 100, lip 8, wait 4 (or -1 with a `targetname`). A wait -1 door answers a second trigger only with `spawnflags=32` (Toggle); a lift or a cage needs it, a gate that opens once does not |
| `point CLASS x y z [key=value ...]` | Any point entity |
| `pickup CLASS x y z ...`, `encounter CLASS x y z ...` | The same, counted for the brief |
| `light x y z [R G B BRIGHT] [style=N]` | A `light`; default `255 255 255 200` |
| `node x y z` | An `info_node`; monsters need them |
| `copy FILE x0 y0 z0 x1 y1 z1 shift=dx,dy,dz [skip=CLASS,...]` | The box of another `.map` (FILE from the spec's folder), moved by the shift: brushes clipped to the box, point entities inside it, less `skip` (default `info_target,info_node,info_landmark`). The moved box is a room here: the rock closes round it, nothing is laid in it. For a place two maps share across a change, made by hand in one (2026-12-03, `mines2`'s airlock from `mines1`). `mapcopy.py` alone prints the same |
| `room … profile=arch` | A drift's blasted section, lined inside the room's box as one `func_detail`: an arch of `facets` (4) wedges from `spring` (0.6 of the height) up; per `round` (128) a wall inset each side and a roof drop of 0..`rough` (16) in 8s, so the drift steps round to round. A side road's mouth is kept clear; the ends stay open, framed by the arch. `along=x\|y` if the long side is not the axis |
| `room … profile=flat` | The same, with rounded shoulders (`shoulder`, 48) and a straight back: the haulage way's section |
| `room … profile=vault` | A junction's or a bend's roof: the barrels along x and y both, so the roof comes down to all four walls; springs at the highest roof of the rooms meeting it, so every mouth fits under |
| `room … profile=geode [sides=12] [spring=¼ of the height] [facets=3]` | A chamber lined as a geode (2026-12-02, for `mines2`): upright walls of `sides` faces to `spring`, then a dome of `facets` rings closing to a point at the box's top, centred in the box; one `func_detail` piece per sector and ring, the box's corners filled. A room meeting the box gets a passage clear from its mouth to the centre |
| `room … rock=TEX` | With any profile: the lining's walls and roof in `TEX` instead of the spec's default — the veins thickening toward `mines2`'s node. Spill keeps the floor's, a fault its own |
| `crystals PRESET x y z [normal=+z\|x,y,z] [aim=x,y,z] [seed=1] [class=func_illusionary] [KEY=value …]` | A cluster of crystals from a preset in `maps/crystals.txt` (hl-tools' `map/crystal.py`; the app's Crystals page tunes them), flush on the surface through x y z facing `normal`, its axis turned to `aim`. Any preset key on the line overrides the preset. Props default to `func_illusionary` with `zhlt_noclip 1`; `class=func_deposit` (with `yield`, `health`) makes mineable crystal, a hitbox a crystal; `class=func_detail` a solid one; `heroclass=func_detail` puts the heroes apart in a solid entity of their own (a spire solid, its mass not); `herotex=T` gives the heroes a texture of their own (a texlight for them alone); `ribbeams=NAME` runs a wavering `env_beam` up each hero edge, all named NAME; `tipname=NAME` puts an `info_target` just under the first hero's tip. Written with decimals; slivers are re-rolled (2026-12-02) |
| `deposit TIER x y z [normal=] [seed=] [count=a,b] [radius=] [hole=] [rocktex=] [patch=] [yield=3] [health=120] [spawnflags=]` | A deposit zone of a tier (`zone` lines in `maps/crystals.txt`: b, a, s): boulders (`func_detail`, they stay) with chunky ore out of their upper faces, each boulder's ore its own `func_deposit`; props round them and a rock patch, one `func_illusionary` without hulls. Placement avoids crystals already placed, not the room's rock: a zone near a wall or toe may need a smaller `radius` (the overlap check says so) |
| `room … supports=mouths\|all [mouth=2] [every=64]` | Steel sets: `mouths` for `mouth` rounds at each end meeting another room, `all` the whole drift; about `every` apart, spread inside each round. Arch: yielding sets on an 8-facet curve with four clamps and base plates; flat: flat-top sets with lagging bars on the back. 8 or more off the rock, in their own `func_detail` with `zhlt_noclip 1` (the lining keeps the player off the rock) |
| `supports ROOM from=A to=B [every=64] [fault=1]` | A zone of sets, distances from the room's low end. `fault=1` is a fault across the drift: the rock always steps in and the roof drops, every face there is `faultrock`, and a drip plays at its middle |
| `ramp x0 y0 z0 x1 y1 z1 dir=+x` | A sloped floor, one wedge rising from z0 to z1 along `dir`; a profile's wall steps stand on it |
| `room … toe=lo\|hi\|both` | Spill along the wall foot (flat, arch, skinned arch): a strip 24 wide, its wall edge 4..16 high at corners every 32, its inner edge on the floor; cut back at mouths and steel. Upright sides, so the vertex tool may lift or drop any top corner |
| `ditch x0 y0 x1 y1 [z=0] [depth=12] [water=8] [slope=6] [tex=T]` | A drainage channel cut into the floor at `z`, with a sloped bank `slope` wide along each long side (a trough, not a slot) and a `func_water` `water` deep in it. `tex=` gives its rock and the floor 32 either side one texture (OUT_MUD1, tried on strip 5, was too pink); set it 36 off the wall so a `toe` can run to its edge. **Left out of mines2** (strip 6, Andrei: "doesn't read well"); kept here for another try |
| `room … era=modern\|old` | The supports' era ([TEXTURE_THEME.md](../maps/TEXTURE_THEME.md), "Two eras"): `modern` steel sets, bolts and mesh; `old` timber sets (two posts and a cap, `mn_timber`, `profile=flat` only for now), no bolts or mesh. Modern is the default |
| `track … era=modern\|old` | The track's era, apart from the room's: modern creosoted sleepers, clean ballast and polished rail heads; old dry sleepers, muddy ballast and rusted rails |
| `track NAME x y z x y z [x y z ...] [gauge=96]` | A track down a centre line of floor points, each leg straight or 45° in plan and free to climb (a ramp): ballast 2 thick (solid), sleepers every 32, rails 11 high (head, web, foot; no collision), every piece mitred at the joints so nothing shares volume, and a `path_track` per point (`NAME_00`, `NAME_01`…) at rail height. A 45° bend's points 128 either side of a 256 vault's centre keep the ballast clear of the inner corner. 96 is mines1's gauge, so its wagons fit |
| `room … profile=arch skin=24 [grid=64] [jitter=0]` | A small drift's arch (upright walls to `spring`, an ellipse of `facets` over), smooth along the drift and inset `skin` from the box on the sides and roof — so the box is the arch plus 2 × skin wide, plus skin tall. No rounds, rough or supports: the variance is the vertex tool's. The rock between is a skin of tetrahedra, one triangle showing each, corners about `grid` apart: **safe for J.A.C.K.'s vertex tool** — marquee-select a corner (every brush sharing it) and drag it in or out up to about `skin` − 8; every face stays flat. A mouth gets a solid 16-deep collar; leave the collar's ring of corners alone. `jitter` pre-moves the corners by up to that much, in 4s, seeded by the room's name. A `supports … fault=1` zone on it (no steel) is broken ground: corners moved by up to `faultjitter` (twice the jitter, 8 to skin − 8), mostly inward, faces `faultrock`, a drip. Openings at the ends only. A 176 × 152 box gives strip 3's 128 × 128 arch |

**Drifts and supports, settled 2026-11-22 on three test strips** (`maps/striptest*.rooms.txt`, practice,
uncommitted): side roads `profile=arch`, 128–160 wide; the haulage way `profile=flat`, 224 × 176; junctions
and bends `profile=vault`. Steel is scarce on purpose — a mine sets steel only where the rock cannot hold
itself: two rounds at each mouth and junction, and faults; elsewhere bare rock (bolts and mesh next). The
textures `steelset`, `steelclamp` and `faultrock` are placeholders derived into `generated\`
([ART_DEBT.md](../debt/ART_DEBT.md)).

**2026-11-23, strip 4:** steel sets locked for the big areas (the flat haulage); the arch sets in small
drifts go to the backlog (too thick for a tight drift). Small drifts keep strip 3's arch, built as a triangle skin for the vertex tool (`skin=`); an
eight-sided drilled bore was tried and dropped as unrealistic. Rails on the haulage only, at mines1's 96
gauge (Andrei: "I like the rails"). **One rock texture for walls and roofs, `-0TNNL_RCK1`**: `-0OUT_RK3` on
the roofs was too far from it. Every
generated `func_detail` now carries `zhlt_detaillevel 1` and J.A.C.K.'s other detail keys: without them
VHLT compiled the lining as world, and VIS ran minutes on a five-room strip (1,184 portal leaves; 7 with).

## Decompiled Half-Life maps

Since 2026-09-19 Andrei keeps decompiles of the stock campaign under `E:\Projects\hl-materials\maps\decompiled\`,
made with the Half-Life Unified SDK's map decompiler (the log says "Decompiling map using Tree strategy",
which is that tool's name for its brush-rebuilding mode). Each map comes as `<name>.map` in Valve 220, a
`<name>_generated.wad` holding the textures the tool pulled out of the BSP, and a `<name>.log`. Present so
far: the tram ride, `c0a0` to `c0a0e`, and Anomalous Materials, `c1a0` to `c1a0e` — the locker room, the
lab corridors, the test chamber.

**Not yet used, and whether to use them is an open grill** (ROADMAP.md, "Open questions"). The two
readings: a reference for proportions and construction, to be read with `mapplan.py` and in J.A.C.K. and
learned from (how wide a Black Mesa corridor is, how a tram track is built from `func_tracktrain` and
`path_track`, how the locker room is furnished); or brushwork to lift into this mod's maps, which is
Valve's copyrighted level geometry and a licensing question before it is a design one. A decompile is
never a source of truth here: the `.map` it writes is a reconstruction, with the tool's own warnings about
tiny volumes and unsplit brushes in the log.

## The mod's WAD

Settled 2026-09-18. The mod has used valve's textures alone; the first it needs of its own is the
crystal, which no stock WAD carries and which ART_DEBT.md wants to agree in hue with the Shard, the
arcs and the Heart, so the vein and the model are painted from one source.

- **The source tier is `E:\Projects\hl-materials\textures\wad\<name>.png`**, painted by Andrei at final size:
  sides multiples of 16, 256 or under to sit beside valve's, the file name the texture name (15
  characters or fewer), and valve's name conventions for the special ones (`{` masked, with alpha 0 as
  the clear colour; `!` water; `sky`, `aaatrigger`, `null`, `clip`). **No script writes into that
  folder**, the rule every hand-made tier shares (CLAUDE.md, *Hand-made art*), with one exception
  Andrei made on 2026-10-03: **`generated\`**, where the agent may write textures derived from his
  (the lab panels recoloured from red into five colours, `drd`/`blu`/`lbl`/`pur`/`grn` in place of
  `lab1` in the name). `to_alter\` holds stock textures waiting to be reworked and is not packed.
- **`wadpack.py` builds `topmod.wad` from it** (the folder and `generated\`, no other subfolder), quantising each texture to its own 256-colour palette
  and building the mips. The result ships like a compiled model: a copy in the repo under `wads/`, and
  `topmod/topmod.wad` in the mod directory (`--install`), by hand, in the same sitting.
- **A map names it** in `worldspawn`'s `wad` key beside valve's, on the same drive-relative form
  (`/apps/steam/steamapps/common/Half-Life/topmod/topmod.wad`); `greybox.py`'s `wad` header line is
  where. Until a map does, CSG never looks for it.
- **In J.A.C.K., add the installed copy, never the repo's.** J.A.C.K. writes the `wad` key from its game
  profile with the drive letter stripped, and the compile runs on `D:`. The repo copy on `E:` became
  `/Projects/halflife-updated/wads/topmod.wad`, read as `D:\Projects\...`, and CSG stopped on "Could not
  open wad file" (2026-09-27). The entry is `D:\apps\steam\steamapps\common\Half-Life\topmod\topmod.wad`.
- **Judging a texture is Andrei's**, in J.A.C.K.'s browser and in the game. The agent can read the WAD
  back (`--list`, `--dump`) and say whether the quantise banded a gradient; it cannot say whether a
  wall looks right.

## Where the agent stands

Recorded so the division of labour is explicit rather than discovered mid-task. "Comfortable" means done
here and checked by a compile or a plan; "not" means either impossible from the terminal or unverified.

### Comfortable

- **Generating axis-aligned geometry from a written spec.** Rooms, corridors, stairs, ledges, ducts,
  pillars, doorways: anything that is a box or a stack of boxes. The proving map's 331 brushes came out
  sealed on the first compile. Since 2026-09-18 the spec is a text file, `maps/<name>.rooms.txt`, and
  the plan is drawn from it before the map exists.
- **Packing a WAD** from painted PNGs, and reading any WAD back to check it.
- **Reading a `.map`.** Counting what it places, finding where, drawing the plan, checking the placement
  table in the brief against what is actually there. The same works on the sandbox `topmap.map`.
- **Editing entities in the text.** Keyvalues, origins, adding point entities, wiring `targetname` to
  `target`, `multi_manager` sequences, door and button keys. This is search-and-replace on a text file.
  Since 2026-09-22 it is the *only* text edit made to a map J.A.C.K. has opened, and only when Andrei
  asks, and only with J.A.C.K. closed.
- **Reading a map that is not in the repo.** A practice map in `topmod/maps/` can have its region listed
  and its log read without a repo copy; only the semantic diff needs a committed baseline.
- **Running the compile chain and reading the log.** Leaks, missing textures, warnings, light and patch
  counts. The four tools are invoked from a shell exactly as J.A.C.K. invokes them.
- **The FGD.** Adding and correcting entity definitions, keeping the two copies identical.
- **Placement against the economy.** Which pickup goes where and why, from PILLARS and the brief.
- **GoldSrc scale.** The numbers in PROVING_MAP.md (hulls, steps, door and corridor sizes) are standard
  and the map is built to them. The jump heights are the customary values, not measured in this mod —
  see below.

### Not comfortable

- **Seeing the result.** The agent cannot launch the game or take a screenshot. Everything about how a
  map *plays* — whether the climb works, whether the vent reads as a hint, whether E is dark enough,
  whether the crate hides the grille — is Andrei's to observe, per the capture workflow in the memory
  notes. The plan shows layout; it shows nothing about height, light or texture.
- **Anything that is not a box.** Ramps, arches, angled walls, vertex-edited brushes. The generator does
  not make them; the plan draws them as their bounding box; a hand-written non-axis-aligned plane has not
  been tried and is easy to get wrong (the point order sets the normal, and a flipped normal is a leak).
  **The division that works, from 2026-09-20:** Andrei builds the shape in J.A.C.K. from steps the agent
  writes, and the agent reads the save back with `mapsemdiff.py` and `brushes_near.py`, then compiles.
  The record of those sessions is [CRAFT_LOG.md](CRAFT_LOG.md).
- **Texturing and lighting as craft.** Alignment, scale, trims, which textures suit a room, light colour
  and falloff. The agent can place a `light` and choose a name that exists; it cannot judge the look.
  Painting a texture is Andrei's too; the agent packs it.
- **J.A.C.K. itself.** The agent does not drive it. What it says about dialogs and hotkeys comes from
  the editor's own manual, `D:\Apps\J.A.C.K\VDKManual.pdf` (89 pages; hotkeys on pages 81–83; the text
  extracts with `pypdf`), checked by Andrei's hands in the sessions CRAFT_LOG.md records. The `.jmf`
  format is binary; the one thing done to it, `themetex.py maps`, rewrites texture names in place (each
  sits in a fixed 64-byte zero-padded field).
- **Editing a hand-edited map with the generator.** It would overwrite the edits. After J.A.C.K. has
  touched a map, the agent edits the `.map` text directly, or the `.ent` via ripent.
- **Monster behaviour in the space.** `info_node` density, `path_corner` loops, whether a grunt actually
  patrols a ring rather than sticking in a corner. Untested. Placing them is easy; knowing they work is a
  play.
- **VIS and performance.** Hint brushes, `func_detail`, leaf counts. Nothing in this map is large enough
  to need it, and none of it has been exercised.
- **Two numbers to check in play.** Jump heights: the map assumes a plain jump reaches 44 units and a
  crouch-jump 60, and the ledge climb in C is built on that (crates at 48 and 96, ledge at 128). And
  `func_door` direction: `angles "0 -1 0"` is up and a yaw slides sideways, from `SetMovedir` in the SDK;
  correct by reading, unconfirmed by a door opening.

## The loop for a change

For a map J.A.C.K. has already saved. A new map starts with [the loop above](#the-loop-for-a-new-map).

1. Andrei edits `maps/<name>.map` in J.A.C.K., writes it back with F4, and compiles with Run Map as often
   as he likes: build, walk, fix, nobody watching. An agent entity edit in the text, when asked for, is
   made with J.A.C.K. closed (or the map closed in it) and picked up on his next open.
2. When he says "done": `python ../hl-tools/map/mapcheck.py maps/<name>.map` (the `/map-check` skill).
   It warns if the `.jmf` and `.map` have drifted, says what changed since `HEAD`, copies to
   `topmod/maps/`, compiles (`--layout-only` for CSG and BSP while the layout moves, all four for
   anything the player will judge) and summarises the log.
3. Read its summary: a leak, any error, warnings by kind, and that RAD reports the expected number of
   direct lights. Report the diff in his terms — the unit, the flag — and what to test.
4. Draw the plan if the layout moved; compare against the brief's placement table.
5. Andrei plays it. Findings go to PILLARS.md if they move a number, to PROVING_MAP.md if they change the
   map, to this file if they change how maps are made. What the session *taught* goes to CRAFT_LOG.md as
   bullets, and only if it taught something; what was built is the commit message's job.
6. Commit the exported `.map`, never the `.bsp`.

**A practice map** — a throwaway room for one technique, a leak to chase — lives in `topmod/maps/` and
nowhere in git, like `topmap`. It joins the repo with a first commit on the day Andrei wants a diff
against last time, and not before. **`maps/archive/`** keeps what is finished with but worth a look
back (2026-12-02): the test strips 1–7 that settled the drifts, supports, floor and track, and
`mines1_2026-10-08.map`, the abandoned polish pass on mines1.

## Prefabs

J.A.C.K. has no prefab library (its manual does not mention one). **`maps/prefabs.map` is the container
instead**, Andrei's file since 2026-09-20: a lit 576-unit box with a player start, holding every
hand-built unit meant to be reused, the crystal deposit unit first. J.A.C.K. switches between open maps
freely, so a unit travels by Ctrl+C in `prefabs.map` and Ctrl+V in the target, then a drag into place.
A unit is kept as world brushes, or as the entity it will be in play if every paste is one entity of its
own, as the deposit unit is. **Its latest state is still `maps/jmf/prefabs.jmf`** (2026-10-01, newer
than the `.map` of 2026-09-22): open it once, F4 it to `maps/prefabs.map`, then the `.jmf` goes. The
export is committed like any other map. A unit is built once here and cloned in the target with Shift-drag on the grid — sixteen
timber sets down a drift is minutes that way, and never sixteen builds.
