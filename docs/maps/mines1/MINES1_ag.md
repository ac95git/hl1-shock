# mines1 — the Pit Bottom — agent detail

The human summary is [MINES1.md](MINES1.md). This file holds the detail agents and tools work from.

Designed with Andrei on 2026-09-22 and generated from `maps/mines1.rooms.txt`. Andrei has edited it by
hand in J.A.C.K. since, so the `.map` is the source now and `maps/mines1.rooms.txt` is the original
intent only; nothing is regenerated. The plans of that intent are `maps/mines1.plan_floor.png`, `_tier1`,
`_tier2`, `_shaft` and the combined `mines1.plan.png`; the traffic and room plans are below.

**The work left is queued in [MINES1_LEFT.md](MINES1_LEFT.md)** (detail in
[MINES1_LEFT_ag.md](MINES1_LEFT_ag.md)); this file is the record of what each room is and why.

**What it is.** The foot of the shaft, built into a worked-out salt chamber 3072 by 2048 and 1536 high,
on three tiers: the yard on the floor, two terraces above it, each 192 wider than the one below. The
cage descends through the void in a mesh tower. Not the game's hub (ROADMAP, "The structure");
CONTEXT.md, *The mine*, has the term.

**Sequence** (the old cold open; to be rewritten, MINES1_LEFT row 6). Cage descends (three seconds of
rock, eighteen of chamber) → floor → security at the drift door turns the player back → tag board says
where the dry is → up to the first terrace → east along the ledge to the dry, suit and pick from the
open locker → down → the air doors, the inner shut behind before the outer opens → the next map. Later:
out through the gate → the sample hoist takes the Heart up its pipe → dry, kit handed in → cage button →
up → end text.

**Since the world grill (2026-12-02, `docs/design/WORLD.md`, kept local):** `mines1` is **the modern elite
mine**, the gate to the deep. The player arrives already suited, by the cage from a new map before it
(the mine gate, where the suit room is); the dry loses the suit and becomes the elite miners' room, the
lockers kept. The chapter ends back here, the Sample handed in at the hoist under security's eyes and
the experiment watched on a monitor. Its signs of people: order, inventory, the suit room, the quota
scale and lift, company posters; security, technicians and elite miners in suits. **New room, from
`mines2`'s grill:** an **explosives room** where the player takes the satchels for the face.

**Gates.** All hard: the airlock's inner door on the suit's pickup; the outer door only once the inner one
has shut; the old-workings gate only from behind; the cage button after the hand-in.

## Work, from the walk of 2026-09-22

Andrei's findings go under each heading in his words. A heading is closed when he says so. The `.map`
is no longer regenerated, so a fix is now made in J.A.C.K. or as entities.

### Fix stairs

The three stair runs of the first generation are gone: both walked stairs were removed by Andrei on
2026-09-26 and a switchback stairwell built at x −1632..−1376, y 288..864 on 2026-09-30 (see *Ore out*);
its polish is session 13.

The lift rule that came out of this heading still binds: a `func_door`'s Use at the top is honoured only
with the Toggle spawnflag (32); `wait -1` alone leaves the door open for good (read out of `doors.cpp`).
Every lift and the cage carry the flag. Call buttons sit at the platform's edge, on a post where there
is no wall. The rule is in the generator's grammar and the workflow's table.

### Fix level transition

**The seam is the airlock.** The level changes while the player stands between the two air doors with
both shut, so neither map ever shows what lies past the box.

- **The beat is a ventilation cycle split across the change.** In `mines1` the player presses the
  **cycle button** on the airlock wall: the inner door shuts behind, a warning lamp goes red, a hiss of
  air rises for about 2 s, and a use-only `cl_in` fires. `mines2` opens in the same sealed box with the hiss
  running; it dies away, the lamp goes green and the outer door opens onto the transit. The loading hitch
  falls inside the pause. No decontamination (steam, its text, the 6 s timer).
- **Both ways, any number of times, by the button**, never a walk-in trigger: the player arrives standing
  in the box, and a trigger there would send them straight back. Coming back from `mines2`, the cycle runs
  the other way and `mines1`'s inner door opens. The first time, a sign by the button says what it does.
- **`TRANSIT` is cut to rock.** The outer door never opens in `mines1`; it stays as a door to look
  at. `lm_in` is at the airlock's centre, 1376 0 16; an autosave in the airlock replaces `save_transit`.
- **`mines2` copies the box from here.** A `copy` line in its spec pastes every brush and entity of
  `mines1`'s airlock, moved 5120 west, on every regeneration, so polish done here arrives there and the two
  cannot drift. `mines1` is the one source of the airlock.

**Built 2026-12-03, walked the same day.** `TRANSIT` is a 32 plug behind the outer door. In the box, and
copied to `mines2` with it: the doors `air_in` and `air_out` (Toggle, `wait -1`, speed 120, driven only by
the logic), `air_gate` (a `trigger_multiple` over the box's floor, `master air_armed`, fires `depart_mm`),
`trigger_transition lm_in` (only what stands in the box crosses, never the guard in the dry),
`air_hiss` (steam jet, a stand-in), and a red and a green `env_sprite` over each door, `lamp_red` and
`lamp_green`. Each map's own logic sits in the box's air too, at z 96 by the guard window, and the copy
skips it by class: `cycle_mm` shuts this map's door, turns the lamps red, starts the hiss and at 2.5 s
arms the gate; the gate fires `depart_mm` only if the player is still in the box, which disarms it,
puts lamps and hiss back to idle and at 0.1 s fires the use-only `cl_in` (`map mines2`,
`changetarget arrive_mm`); `arrive_mm` in the other map turns red and hiss on, then at 2 s back to green
and silent, and at 2.2 s opens that map's door. The changes fire whatever the player does in the box;
the gate only checks that the player is in it.

**The inner door opens when the suit goes on:** `suit_on`, which the `item_suit` fires, is a
`multi_manager` and opens `air_in` a second later. A named door ignores touch, so nothing else opens it
from the dry: it stays open until a cycle shuts it, and every arrival from `mines2` opens it again. No
call button.

**The cycle button**: a `func_button` on the airlock's wall inside the box (x 1184–1568, y −128–160,
z 0–192), so `mines2` copies it, with `target cycle_mm`, `wait 6` (it cannot be pressed again while a
cycle runs), and `spawnflags 1` if it should not move; `mines2` is regenerated to take it. Its back is
at y −122 against a wall at −128 (MINES1_LEFT row 7).

**Open:** after the quake the airlock in `mines2` should stop cycling (the way home is shut); nothing
does that yet. The hiss and the lamps are stand-ins, in [ART_DEBT.md](../../debt/ART_DEBT.md).

**The other change:** `cl_old` goes to `dark1` (a stub until its grill), whose `END` mirrors `OLDWAY`
about `lm_old`.

### Fix rooms

Every room in the spec, by tier. A doorway room is the 32-deep opening that joins two rooms; it is
listed so a fix can name it. The Fix column is each room's settled final version (the room pass of
2026-10-02), drawn over the export of 2026-10-02 01:03 in `maps/mines1.plan_rooms_floor.png`, `_tier1`
and `_tier2` (by `hl-tools/archive/mines1_room_plans.py`, run from the repo root; the rooms' rectangles
are in the script). The tier-2 south-wall rooms are drawn into the rock behind the wall. Cut rooms are
left off the plans, walls and all. Where the Fix and the world grill disagree (the dry, the suit), the
world grill wins.

| Room | Tier | Size (x × y × h) | What it is | Fix |
| --- | --- | --- | --- | --- |
| `SHAFT` | above the roof | 160 × 256 × 1024 | The tube the cage starts in, 1536 to 2560 | |
| `TIER2` | 1024 | 3072 × 2048 × 512 | The top of the chamber; the second terrace is its rim: the water tanks and the fire main west, the dispatcher's cabin with its window south, the caged inspection ladder and the catwalk to the tower's top west (unreachable), pallets and drums east, the upper bridge | **The dispatcher's cabin is cut**; train control happens on the floor. Its place on the south wall takes the core store, the survey office and the shift boss's office, side by side. **The inspection ladder and its gate are cut.** The west tanks become the fire point: valves, a pressure gauge, a red hose reel between them, extinguishers, a fire alarm call point. **The east side of tier 2 goes**: unpopulated, no purpose. The ceiling is shaped down over it so it cannot be reached; tier 2 ends at a wall at x 1344 (session 2); the pallets and drums go with it. **Lift 2 is cut** with it (`lift2`, `lift2_call_lo`, `lift2_call_hi`): the west stairwell is the way to tier 2 until Andrei finds the lift a better place |
| `OLDMOUTH` / `BEHIND` | 1024 | 352 × 256 × 128 | The old salt working's mouth in the west wall, bricked but for a 24 gap; a lamp still burning behind | **The bricks and the lamp are cut; the room opens onto the terrace as the water station** (the bricked mouth kept as its placeholder for now, session 1). The rising main from the sump's pump enters it: a valve manifold, a flow gauge, the main splitting in two, one branch into the two tanks outside, one up through the roof to the surface (the surplus). The tanks feed the fire main along the rim and the drill water down to the garage's drill bay. See `SUMP` |
| `SURVDOOR` / `SURVWIN` / `SURVEY` | 1024 | 448 × 256 × 128 | The company's locked survey store; steel door never opens; window | **This room becomes the crib room**, by the stairwell's top (contents in `CANTEEN`). The core store, the survey office and the foreman's office move to **tier 2's south wall**, side by side where the dispatcher's cabin was, windows north over the void. **The core store**, beside **the survey office**, its own room. Through the window: racks of drill-core trays floor to ceiling, each labelled by hole and depth; a few trays out on the table showing the crystal seam as a streak of colour through grey rock, a hand lens, a lamp. On the back wall, a section drawing of the mine with the seams in colour and `mines2`'s drift marked. The door: *SURVEY — AUTHORISED PERSONNEL*, locked for good. No crew |
| `OFFICEDOOR` / `OFFWIN` / `OFFICE` | 1024 | 384 × 256 × 128 | The foreman's office; window over the drop; the notebook Record; security at the desk | **The survey office moves to the south wall** (see `SURVEY`); **this room is cut to rock**, with its window. **The survey office**, between the core store and the foreman. The mine's master plans in a plan chest with wide shallow drawers, one pulled out; a slanted drafting table under a lamp with the yard's loop half drawn on it; rolled plans in a rack; a theodolite on its tripod and staffs in the corner. **The shift boss's office** goes next to it on the south wall, its window over the void; the desk faces the window: the notebook Record, a phone to the surface, a lamp. On the walls: a plan of the yard with the loop and the turntable, a shift roster board with name tags, a clock, a safety poster. A filing cabinet; a coat stand with a white helmet (the bosses wear white). **The foreman** at the desk, a miner in a white helmet if the model can take a helmet colour; the Barney leaves for the guard post or the dry |
| `CANTDOOR` / `CANTEEN` | 1024 | 512 × 256 × 128 | Two tables, two of the crew | **Cut to rock.** The crib room went to `SURVEY`'s room by the stairwell. **The crib room**, the mine's one place to eat. **The yard's meal corner goes** (the lamp room takes its wall), and its two miners come up here. Two long tables with benches, a hot-water urn and mugs on a counter, a fridge, a rack of lunch tins, a notice board with the days-without-injury count, a radio. The miners stand until the Barney-rig crew can sit: one at the urn, one leaning on the counter |
| `MAINTDOOR` / `MAINT` | 1024 | 480 × 256 × 128 | Over the lab: the elevator's drive head, pipe run, bench, one fitter | **The hoist's blower room.** The pipe from the lab's hoist comes up through the floor into a valve block and on up into the rock. A blower (motor and fan casing on a plinth) is joined to it by a short duct; when the Heart is sent, the push is a rising whine from here, heard on tier 2. A gauge panel with pressure and a *capsule in transit* lamp; the pipe run along the north wall; spare capsules on the bench; one fitter (a miner until the construction worker exists) |
| `TIER1` | 512 | 2688 × 1664 × 512 | The middle of the chamber; the first terrace is its rim; bridge across; the smokers at the fan door; the goods lift lands on the east ledge | **The ledge and the bridge:** Valve's yellow pipe railing (two rails, posts every 64, a kick plate); grating where the ledge overhangs the yard, rock where it sits on the terrace; caged bulkhead lamps on the wall every 256 at head height. The bridge on four truss legs (Steel, D), grated deck, same railing. Signs at the bridge's and the ledge's ends: *DRY*, *LAB*, *ELECTRICAL*, *LIFT* |
| `TOILDOOR` / `TOILET` | 512 | 192 × 216 × 112 | Off the dry, east: three stalls, a sink | **Cut to rock**, with the old dry; the new dry has its own |
| `OLDGATEWAY` / `OLDWAY` | 512 | 256 × 480 × 120 | Behind the no-entry gate; `lm_old` and the change to `dark1` | Old workings: timber sets every 64, some sagging or split; old rails half-buried, no sleepers; a rusted wagon on its side; the far end matches `dark1`'s end of the drift. **No light inside**, only the flashlight and the spill from the yard. On the yard side, *DANGER — OLD WORKINGS — NO ENTRY* on the gate. **No button:** the gate is held shut by planks nailed across it on the tunnel side, a `func_breakable` (wood) whose `target` opens `old_gate`; the player smashes them from behind. The mesh between them and the yard blocks the pickaxe, so it still opens from behind only. Not built yet (MINES1_LEFT row 1) |
| `DRYDOOR` / `DRY` | 512 | 512 × 512 × 192 | Lockers on the south wall, the player's open; bench; the guard; hand-in button; the bench-note Record | **Moved** to the tier-1 room beside the lab (Left to do, item 1). The locker, pickaxe, `player_weaponstrip`, hand-in button, Record, `dry_greet_trig` and the guard's sentence go with it; its toilet is cut to rock. **This room becomes the bit shop**: a grinder and a small forge for the drill steels, racks of them blunt and sharp, a lathe and a pillar drill, a welding bay behind a screen with gas bottles in a rack, a pump impeller on the bench waiting for the west pump; one fitter at the grinder (a miner until the construction worker exists). **A lift platform** in its floor goes down to the garage below, landing by the drill bay. The tool crib stays homeless and out |
| `WORKDOOR` / `WORKSHOP` | 512 | 512 × 640 × 192 | Bench, a car up on blocks, one of the crew | Its job, the bit shop, moves to the old dry (`DRY`), and **this room is cut to rock** with its doorway |
| `ELECDOOR` / `ELECTRICAL` | 512 | 256 × 256 × 128 | The plant room: panels on the back wall, the compressor, the air main leaving along the ledge and down the yard's east wall to the drift door | **Stays, polished**, with the pipe leaving it. The air main's end moves from the drift door to a hose reel at the garage's drill bay, because rock drills run on compressed air |
| `FANDOOR` / `FANROOM` | 512 | 512 × 512 × 256 | The fan, a box until built by hand; the smokers on the ledge outside | **Kept as it is, to be revisited.** The ventilation was drawn (https://claude.ai/artifact/Ae61AmGZgEsYoTCw62cEe9): intake down the cage shaft, an auxiliary fan by the inner air door with a yellow duct through the wall and along the transit's ceiling, the return up a raise past the outer door to a main fan at the surface. In that model this room has no job, and a fan in the chamber's roof would be wrong (it would pull the intake straight out). Not decided. **The smokers stay** on the tier-1 ledge outside |
| `LABDOOR` / `LABWIN1` / `LABWIN2` / `LAB` | 512 | 640 × 416 × 192 | Over the hall's north end: steel door, two windows onto the ledge; benches, glass, the technician and one more | **Opened, and the hoist is here.** Curated crystals arrive from processing on a small belt; the Heart goes into a container on the bench, rides a tiny conveyor into the hoist, and goes up. The full sequence is in "Create hoist machine" |
| `YARD` | 0 | 2304 × 1280 × 512 | The floor: the tower beside the cage, the onsetter's hut and tag board, the first-aid cabinet, the main line east to the portal with the loco and two cars, the branch to the garage, the sump and pump, the goods lift | The meal corner goes (its miners to the crib room on tier 2) and the lamp room with the tag board takes the north wall. **Train control happens on the floor**, since the dispatcher's cabin on tier 2 is cut; where on the floor is open. The Barneys from the office and the cabin go to the air doors' guard post and the dry |
| `LAMPDOOR` / `LAMPROOM` | 0 | 256 × 256 × 112 | Counter | Gone since the export of 2026-09-30, when the west stairwell was built over it (it stood at x −1504..−1184, y 544..864). It comes back somewhere else with **the tag board**: a panel of hooks with brass tags, a few gaps for the men underground. Maybe also the lamp helmet, if the flashlight moves from the suit to a helmet picked up here: Andrei is still deciding. **Placed:** against the yard's north wall at about x −1100..−700, at the stairwell's foot, under the new dry. The counter hatch faces south, and the board is seen from the cage. The way out to work runs dry → stairs → lamp room → cage |
| `CRIBDOOR` / `CRIB` | 0 | 256 × 256 × 112 | The tool crib; counter; one of the crew | |
| `PROCDOOR` / `PROCWIN` / `PROCESS` | 0 | 640 × 416 × 224 | The hall: once the spur, the sorting and the sample hoist | The hoist moves up to the lab (see "Create hoist machine"); the hall is emptied of everything and becomes **the medical bay** (its contents are in the `REFUGE` row). The duct's hole in its ceiling waits for session 5 |
| `DUCT` | 224 to 512 | 96 × 96 × 288 | The pipe's shaft from the hall to the lab | **Goes**, with the hoist moved into the lab |
| `SUMP` | −128 | 256 × 128 × 128 | Water 104 deep; the pump beside it | **The water's route:** grates in the yard floor over drain channels, all falling to the sump. The pump stays on the sump (a pump sucks only about 7–8 m, roughly 300 units, though it pushes far higher), with Valve's pumping mechanism (Left to do, item 3). From it **the rising main**, a thick pipe on brackets, climbs the west wall past tier 1, beside the stairwell, to the water station on tier 2 (`BEHIND`): one pipe to follow by eye from floor to roof. The sump lies under the fan room since 2026-09-30 |
| `MAGWAY` / `MAGAZINE` | 0 | 256 × 252 × 128 | The explosives store; mesh gate never opens; crates seen through it; the sign at the passage | *EXPLOSIVES — NO NAKED LIGHTS* over the passage's mouth; a sand bucket and an extinguisher at the gate, which stays locked with a padlock. Inside: explosives crates with red labels on timber to the left, a steel detonator cabinet kept apart on the right, a rack of fuse coils, a logbook on a shelf by the gate. The inside light stays on, so the room reads through the mesh. The likely explosives room (MINES1_LEFT row 2) |
| `NICHE` | 256 (moved) | 96 × 80 × 96 | The miners' saint: figure, two candles, low rail | **Saint Barbara**, the patron of miners and of explosives, with her tower beside her, over the magazine's passage. Candles and rail as before |
| `REFDOOR` / `REFUGE` | 0 | 256 × 256 × 112 | Heavy door; benches, water tank, phone, stretcher, first-aid cabinet | **The air doors' guard post.** A booth with a counter and a window onto the air doors, a log book, a phone, a board of the suits signed out, a rack for his gear; `air_guard` stands at the counter and steps out to stop the player, and his line changes once the suit is on. **The medical bay** (in the hall, `PROCESS`): a white door with a red cross; an examination couch and screen, the floor's one wall-mounted health charger, glass-fronted cabinets, a stretcher on hooks, an eyewash and emergency shower by the door, a desk. Open: a `monster_technician` as the medic, or nobody. The pump stays west by its sump |
| `DOOR_IN` / `AIRLOCK` / `DOOR_OUT` | 0 | 384 × 320 × 192 | The air doors: inner door on `suit_on`, the cycle, outer door | **The air doors, with no decontamination.** A mine's ventilation lock: two heavy yellow-and-black doors, each with a wheel, so one is always shut. Rock between, timber or concrete collars at the frames. Out of the map: `decon_trig`, `decon_mm`, `decon_text`, the steam and `steam_off`. The seam since 2026-12-03: see *Fix level transition* |
| `TRANSIT` | 0 | 384 × 256 × 176 | Cut to rock 2026-12-03 | |
| `PORTALWAY` / `HAULAGE` | 0 | 800 × 320 × 208 | The rail portal south of the airlock; the haulage drift behind it; the rails go through | The roller door becomes **a locked mesh gate** on rails, with a chain and a *HAULAGE — AUTHORISED ONLY* sign. Through it, the main line runs on into the drift under a few lamps fading into the dark. **The empty wagons (Left to do, item 9) park here**, a short line of them under a light, out of the loco's loop. The idling-loco box goes: the player's loco is the only one. The far end turns out of sight |
| `GARAGEWAY` / `GARAGE` | 0 | 640 × 416 × 256 | The rail plant's bay: the branch in through the rail gate in the fence, the digging machine, the battery loco on charge and the rack; placeholder boxes | **A bay per road.** *South-east, the drill bay:* the jumbo on its road (Left to do, item 2), hoses and a drill-steel rack behind it. *South, the charging bay:* the charger moves here from beside the drill; spare batteries racked, cables to the wall, *NO SMOKING — CHARGING*. *South-west, the repair pit:* a pit between the rails, a beam with a chain hoist over it, wheelsets on stands, a broken wagon half over the pit with one wheelset off; the crew member works here (a miner until the construction worker exists). Between the bays: dividers or floor lines, oil drums, a bench with a vice, a tool board. The fence at y −656 gets a gate per road |

### Create hoist machine

**Andrei:** "essentially a pipe with a window in which a sample is inserted, the window then closes and
the sample is pushed up." A pneumatic sample line to the surface, not the cage.

**The hoist is in the lab, and the lab opens.** The hall keeps nothing of it and the duct goes. The
lab's daily job: curated crystals come back from processing on a small belt through the north wall, one
at a time on a technician's button; they are reviewed, and the good ones go up the hoist and the rest
into a discard bin. The Heart (the Sample, since the world grill) takes the same way at the end:

1. The lab's door opens: no steel `func_wall`, no watching through the windows.
2. The player uses **a container** on the bench (a `func_station` with a prompt) and the Heart goes in.
3. The scientists and technicians react: "Fascinating!" and more of the same, printed lines until
   Andrei records.
4. One of them presses a button and the container rides a tiny conveyor straight into the hoist.
5. The hoist shuts and sends the crystal up, and the hand-in unlocks.

The cage does not move when the Heart goes: the button sends it up at the end and that is its only ride
after the descent. The blower room over the lab (`MAINT`) gives the push its whine.

Still to make: the hoist and its pipe as craft (J.A.C.K. from prefabs, or a model). The sample tube is
replaced by the container; whether the player holds a tube is an Item Type question if it comes back.
Open:

- *(Andrei)*

### Review of 2026-09-22, before the second generation

What still holds of it: the rails have **their own portal** south of the airlock, since a loco cannot
pass the air doors; the stockpile and the mesh store are gone with *Ore out*; lift 2 is cut and the
dispatcher's cabin with it (the rooms table).

### Traffic — settled 2026-09-27, not built

Andrei's hour of 2026-09-26 removed both stairs, the old rails and trackbed, the crusher and stockpile
placeholders; extended the yard north to y 896 and the garage west to x −832; moved the lamp room north
and the niche up to z 256; and hung two cables on the cage (`lip −550`, the cables in the door entity so
they ride with it). The traffic plan is `maps/mines1.plan_traffic.png`.

- **Only the crystals are worth anything.** Everything else dug is waste, and no waste is shown in
  `mines1` (*Ore out*).
- The ore bunker, the picking belt, road B, the waste hopper, the tip, the stope, the cage siding and
  the skip as counterweight were all dropped on 2026-09-30; *Ore out* is the current traffic.

### Ore out — settled 2026-09-30, track built, the rest not

Andrei's export of 2026-09-30 added the west annex (the yard out to x −1632, a switchback stairwell
floor → tier 1 → tier 2 at x −1632..−1376, y 288..864, the sump under the fan room) and the north side
(the yard and the hall out to y 1280; on tier 1 a room at x −1120..352, y 864..1280, 192 high, beside
the lab and open to the north ledge along its length). **mines1 shows extraction only.** The ore leaves
the map on a belt and is processed in the next map, *Residue Processing*, not built and closed for now.
Andrei: "introducing too many elements in the first map will keep me stuck into it for a month."
**`maps/mines1.plan_process.png`** draws it.

- **Track, as Andrei laid it (export of 2026-09-30 23:30; rails not yet refined).** A **loop**: the main
  line at y −400 and a second line at y 400, joined by curved ends west of the cage (straight at about
  x −1290) and at about x 540, the curves built in 2:1 segments. Wagons run round to the bin without
  reversing. The main line runs east from the loop's east curve to the portal; it stops at x 1122 today
  and is to reach the portal door and on into the haulage drift.
- **The turntable** sits in the main line, centre about (−178, −400), deck about 260 across, and feeds
  **three garage roads** south: one curving south-west to x about −610, one straight at x −182, one 45°
  south-east to x about 255, each straight south into the garage. Small wagon turntables are what
  narrow-gauge mines used to reach roads at right angles. Each road crosses the garage fence at y −656
  and wants a gate: the fence's one gate is at x 704..832.
- **The loco**, not verified in game: `crashtrain`, `dmg` 5 so it shoves rather than kills, no
  `globalname` (Valve's `c2a1_train` removed), speed 80. **It moves only when the player drives it or a
  script starts it** (Andrei). Parked at spawn (`startspeed 0`); driven from the cab well through a
  `func_traincontrols` box (x −662..−602, y −456..−344, z 24..104), throttle in Valve's five notches; the
  relays `crash_go` / `crash_park` stay for scripts. Its path is the loop clockwise, `mt01`..`mt16`
  (facing west, as built), or anticlockwise, `ma01`..`ma16`, once the turntable has turned it round. Its
  ORIGIN brush sits at x −624 on a body −768..−512, so its nose is 144 ahead of where it pivots and its
  tail 112 behind. Its two loaded wagons stand on the second line and are left for Andrei: the loco
  passes through them.
- **The turntable, working**: a `func_turntable` (new, `dlls/plats.cpp`): `func_trackchange` for any number of
  tracks. `turntable`, about its ORIGIN brush at (−176, −400), `startyaw 45` so home is the main line.
  A valve (`func_rot_button`, Andrei's to place) turns it one stop per use, always anticlockwise:
  home → SW road → S road → SE road → turned round (180°) → home. A loco standing still with its
  origin within 100 (its `wheels`) of the pivot is **carried**, and put on that stop's track: `mt15`
  (home), `sw00`, `s00`, `se00` (each road's chain starts at the pivot with nothing before it, so a
  loco reversing out of a garage stops on the table), `ma01` (turned round). A loco always faces along
  its path, so one carried facing against a stop's track would be spun round on it; it is
  put on that stop's `backtracks` entry instead: `ma01 swb00 sb00 seb00 mt15`, the `b` chains running
  from the garage end to the pivot, ending there with nothing after it. **Gates:** every chain has
  one 160 out on each side of the table it reaches: `mt14 mt16 ma02 ma16` on the main line, `swgate`,
  `sgate`, `segate` on the roads and `swbgate`, `sbgate`, `sebgate` on their back chains. A gate is
  Disabled unless the deck is still and lined up with it, so a loco coming at the table finds the end
  of the line on the stop node before it: `mt13a` (x 184) and `ma02a` (x 152) from the east,
  `mt16a` (x −568, Andrei's) and `ma15` (x −536) from the west, `swstop`/`sstop`/`sestop` 328 out
  and `swbstop`/`sbstop`/`sebstop` 360 out on the roads. Each but `mt16a` leaves the leading end 216
  from the pivot (nose 144 ahead of the origin, tail 112 behind), just outside the table's swing of
  about 184, the corner of its box; Andrei set `mt13a` there by hand. A gate stops a train from its
  own side only, which is why both sides carry one. With the loco over its swing, or moving closer
  than those, it will not turn and sounds Valve's alarm. **Seen in game 2026-10-01:** Andrei's valve
  (copied from a stock map) turns it, after a fix to the in-the-way test, which had measured the loco by
  the world box the engine grows round a turned brush entity. Not yet tried: driving, carrying, the
  roads, the gates, the alarm under a moving loco. The valve that turns 45° a use instead of winding
  back is an Idea in ROADMAP.md, "The step valve".
- **Remove:** the old garage road at x 720..816, which meets the main line at 90°, and its gate if no
  road uses it.
- **Gauge:** the new roads match the main line (rails 32 wide, centres 96 apart); the old garage road's
  16-wide rails go with it. Gauge 36 is proposed (MINES1_LEFT row 16).
- **The bin.** On legs between the second line and the belt's tail, about x 180..276, y 480..560: rim
  about 56, so a wagon on the second line side-tips north into it. Its throat feeds the belt.
- **The belt**, as built: a flat `func_conveyor` at x 196..260 from y 560 north under the ledge and the
  tier-1 room to the north wall. Through the wall at x 180..276, a short tunnel with a strip curtain
  across it and a sealed end behind; the belt is the only way the ore leaves.
- **No waste in mines1.** The old stope box west (x −2488..−1664, y −656..112) goes, and with it the tip.
- **The processing door.** West of the belt, in the north wall at x 96..160, a steel door
  to processing that never opens: a `func_door` with a `targetname` and nothing targeting it, which
  plays its `locked_sound` on touch and never moves (`CBaseDoor::DoorTouch`). Behind it a sealed
  vestibule, 64 deep. The belt and the door read together as "processing is through there".
- **The skip goes**, compartment, triggers and shaft tube.

Next: vanilla references for the bin and the belt, then the build in J.A.C.K.

### Left to do — listed 2026-10-02

Andrei's list, in his order; lower priority marked. Each item closes when he says so. MINES1_LEFT.md
is the queue now; the numbers here are the ones the rooms table and the sessions cite.

1. **The dry moves** to the tier-1 room beside the lab (x −1120..352, y 864..1280), where the vanilla
   suit holder stands now. It gains a lab and locker-room feel as in vanilla: lockers, several empty suit
   holders, the toilets and showers as designed for the old dry. The old dry on the south-east of tier 1
   (x 750..1200, y −1290..−900) and its toilet are freed. Since the world grill the dry is the elite
   miners' room, without the suit.
2. **The drill machine** (the rail jumbo in the garage) gets its shape.
3. **The pump** is connected to pipes, its pumping mechanism imported from vanilla on a rail, and
   grates are added in the floor for the water to drain into. The pipes: the `SUMP` and `BEHIND` rows.
4. **The bin** the conveyor picks the crystals up from.
5. **The door to processing**, locked.
6. **The stairwell**: doors, lights, and smooth slopes.
7. **The lab floor**, polished.
8. **Rock sculpting**: variation, so the walls read as natural rock and not flat faces.
9. **Empty ore wagons**, parked: in the haulage drift, seen through its gate.
10. *Lower priority:* **the cage**, polished.
11. *Lower priority:* **the rails and the turntable**, redesigned.

#### The sessions — scheduled 2026-10-02, 1 and 2 done

One hour each, timed, no cards. Andrei builds in J.A.C.K.; the agent writes the steps and the entities
asked for, reads the export back and compiles. Mark a session done here when it is.

Paused 2026-11-21: `mines1` is somewhat playable, **not regenerated**, and repurposed by the world
grill. New maps go through the loop in
[MAP_WORKFLOW.md](../../workflow/MAP_WORKFLOW_ag.md#the-loop-for-a-new-map): a grill, then plans, then a
generated sketch. Sessions 3 and 4 (the dry) now build the elite miners' room.

| # | Session | Andrei builds | The agent does | Done when |
| --- | --- | --- | --- | --- |
| 1 | Clear-out — **done 2026-10-02**: kept the bricked mouth as the water station's placeholder; `lift2_call_hi` left by choice (Andrei may keep a lift by the stairs); the duct's hole in the hall ceiling waits for session 5. Also started 2 (south-wall rooms), 3 (dry entities moved) and 8 (old way and magazine widened) | Delete what was cut or moves out: workshop, toilet, cabin, the two north tier-2 rooms, bricked mouth and lamp, ladder and gate, lift 2, meal corner, duct, the hall's car, track and benches | Lists every brush and entity to delete; checks nothing else went | Only staying rooms in the export; compiles without a leak |
| 2 | Tier 2 reshaped — **done 2026-10-03**: tier 2 ends at a wall at x 1344; rooms A (x −1216..−768), B (−768..−256, door and window) and C (−256..384, open front, walls at −255 and 417 off grid); the whole ceiling sculpted as `func_detail` wedges under a flat world lid, `-0OUT_RK5`. Left: a seam of half-cells with holes at x −896..−832, room C's front, the three lights that were in the rock not replaced; J.A.C.K. dropped the empty `lift1`, its buttons, `lift2_call_hi` and the survey/office entities | Ceiling down over the east side; the three south-wall shells with windows north | Positions and sizes against the plan | Tier 2 ends at its new edge; three empty rooms on the south wall |
| 3 | The dry, part 1 (item 1) | Shell and layout beside the lab; lockers, empty suit holders | Moves the locker, pickaxe, `player_weaponstrip`, hand-in, Record, `dry_greet_trig`, `dry_guard` | Suit and pick from the dry; hand-in at the end |
| 4 | The dry, part 2 | Toilets, showers, benches, lights | Read-back, compile | Reads as a locker room |
| 5 | The lab and the hoist | Door opened, hoist and pipe moved in, bench, tiny conveyor, belt in from processing; lab floor (item 7) | The chain: container `func_station`, reaction lines, button, container ride, shutter, push, hand-in unlock | The Heart goes in and up, end to end |
| 6 | Air doors and guard post | Two heavy doors with collars; the booth, counter, window | Outer door only once the inner has shut (fire on close, a master); decontamination entities out; the guard's line after the suit | Through to the next map with the suit, turned back without |
| 7 | Lamp room, bin, processing door (items 4, 5) | Lamp room and tag board; bin on legs; locked steel door | The door's locked sound; the belt | Board seen from the cage; ore tips into the bin |
| 8 | Old way and magazine | Timber sets, buried rails, the wagon on its side; planks; magazine contents, St Barbara | Planks as a wood `func_breakable` targeting `old_gate`; `gate_button` out | Planks break with the pick from behind only |
| 9 | Haulage and wagons (item 9) | Mesh gate on rails, main line to the portal and down the drift, lamps, the parked empty wagons | Path chain only if needed | Wagons seen through the gate |
| 10 | Garage and the drill (item 2) | Three bays, charger moved, repair pit, the jumbo; a gate per road | Read-back, compile | Each road ends in its bay |
| 11 | Bit shop, electrical, air main | Bit shop, lift to the garage, electrical polish, air main to the drill's hose reel | The lift (Toggle 32) and its two call buttons | Down to the garage and back up |
| 12 | Water (item 3) | Grates and channels, the pump with Valve's mechanism, rising main, water station, tanks as fire point | Finds Valve's pump in the stock maps | One pipe from sump to roof |
| 13 | Medical bay and stairwell (item 6) | Couches, charger, drug cage, eyewash; stairwell doors, lights, smooth slopes | The health charger | Stairwell walks without stepping; charger works |
| 14 | Tier 2 dressing | Crib room, blower room, core store, survey office, shift boss | Moves the miners and the foreman; the blower whine on the push | Each room reads through its window or door |
| 15 | Ledge and bridge | Pipe railing, grating, lamps every 256, signs, truss legs | Read-back, compile, a lighting check | Tier 1 reads as a walkway from the yard |
| 16–17 | Rock sculpting (item 8) | Break up flat walls, the cage landing first, then the yard | Picks the walls by how visible they are | No long flat face in view from the main path |
| 18 | Cage polish (item 10), lower priority | | | |
| 19+ | Rails and turntable redesign (item 11), lower priority | | | |
| Last, 2 h | Scripted sequences: the rails, the hoist, the security guard opening the way on | Marks and triggers where each one starts | The `scripted_sequence`s, relays and timing for each | Each plays from its trigger, end to end |

A walk of the whole chapter's part here after sessions 6, 11 and 15. Not scheduled until decided: the
fan room and ventilation, where train control sits on the floor, the medic, the lamp helmet, lift 2's
place. Sessions 5 and 10 are the likeliest to overrun. Session 6 is largely done by the airlock seam of
2026-12-03; its guard's second line is MINES1_LEFT row 10.

### Steel — proposed 2026-09-27, not built

Andrei's lattice pillar (`{mn_truss_*` in `topmod.wad`, once `{truss_*`) wanted a place. The rock holds
itself up: a chamber this size stands on its walls, rock left in place and roof bolts, and a steel column
1536 tall holding a roof would read as dressing. So the steel carries machines and people only.
`maps/mines1.plan_steel.png` draws it over the traffic plan:

- **A, the cage headframe:** truss posts at the corners of the cage compartment, 0 to 1536; the mesh
  stays between. The chamber's one full-height column.
- **B, the lift tower:** four posts round the platform, `lift1` 0 to 640, a head over the top landing;
  panels only on the faces not against rock or used as entry. (C, `lift2`'s tower, went with lift 2.)
- **D, the tier-1 bridge:** four legs down to the yard at y ±256, clear of the main line.
- **E, the tier-2 bridge:** hung from the roof on twelve rods, since the main line runs under it.

(F, the ore bunker and waste hopper's legs, went with them.) Offered with it and not taken yet: roof
bolts and mesh where people work, one or two salt pillars left standing in the yard, steel arch sets in
the drifts. Build tip: a column's faces as thin separate brushes, since a box shows only its near side
through the mask.

### The cage landing — session card, 2026-09-28

The corner to finish first, as the style reference: x −1184 to −560, y −460 to 560. The card
(https://claude.ai/artifact/9rU347qsdsgLcdqwr4mSyw) has the corner's plan, a palette measured from Valve's
three landings of the same lift (`floathumanlift` in `c2a2e` and `t0a0`, the grunt lift in `c2a2b1`), the
`setpos` lines to go and look at them, and the done-when list. The cage is textured like Valve's
`floathumanlift` and targets `floathumanlift1`. The onsetter's hut and the tag board are in the spec but not
in this corner.

## The Junction — mines1_v2, grilled 2026-12-05

Started from the two garage roads that ran into the south wall, and grew into the floor's whole rail
system. **`mines1_v2` is an exploration**: generated from `maps/mines1_v2.rooms.txt` beside `mines1`, which
is untouched; it wins or loses against it when walked. The spec's header comment is the layout's
summary; the plans drawn during the grill were scratch.

**What it is.** The floor is **the Junction** (CONTEXT.md), the district's rail interchange: wagons from
several workings meet on one turntable and are routed on. It shows collection only, and collection now
means routing, not unloading: **ore wagons run straight through to processing**. Superseded by it, from
*Ore out*: the bin, the side tip, the belt to processing, the lab's belt back from processing, the
loop, the loco and its cab controls, the shed, the three garage roads, the rail portal at y −400.

**The wagons.** Driverless, one `func_tracktrain` each with no `func_traincontrols`, moved by scripts and
carried by the turntable: **ore wagons** and **crew wagons** (people and supplies). Coupled trains were
dropped with the loco: GoldSrc has no coupling, and single wagons need none.

**The lines**, every one a spoke off the turntable at (−608, 0) except the workshop line:

| Line | Way | Where |
| --- | --- | --- |
| East | in, from `mines2`: ore, crew, supplies | level along y 0, through the airlock: one door for wagons and people, widened to 384 × 192, doors 128 × 144 |
| North | in, from the district | x −608 to the north wall; two of its wagons stand waiting |
| South | out, to processing | x −608 to the south wall, under the sampler |
| Return | in, the empties back from processing | their own mouth at x −280, up past the return yard (two sidings), round onto a spoke at −62° |
| Workshop | out, crew and supplies | leaves at −45°, curves level along y −475: the workshop (a through-bay: pit, gantry, the mining machine; a wagon stops only for service), then the garage's dock, where people and crates come off. The explosives room opens off the garage |

The sampler is a gantry over the south line that lifts one crystal from a passing wagon into a tube up
to the lab; it replaces the lab's belt. The cage moves into the west wall where the sump and the fan
room were, both cut: the shaft stands behind the tiers' walls and its landing is a passage under the
ledges, so the cage no longer hangs in the void.

**What happens.** One ore wagon, as the player arrives: in through the airlock, onto the turntable,
turned south, under the sampler, into processing. **No puzzle** in `mines1` (Puzzles is the seventh
pillar; the first puzzle is in `mines2`): the one control is the valve. It still turns the turntable, and
the turntable's own alarm sounds when a wagon is in its way, the beat of the alarm button in
*Anomalous Materials*. If the player leaves the turntable facing wrong, an arriving wagon waits at its
gate until a technician walks to the valve and turns it, once to four times, until it lines up; then the
wagon runs on. The technician is not in v2.

**Numbers.** A wagon 160 × 80 × 64 on gauge 36, its origin 8 above the path (`height 8`), `wheels` 64,
speed 160. The deck 320 square, sunk 16 in a pit and standing 11 proud, level with the rails' heads;
its swing is its corner, 226, so every line's rails start 272 out and its stop node sits 400 out.
Tunnel mouths 128 × 144, 320 deep, dark. The yard's shell is `mines1`'s (x −1632..1152,
y −1280..1280); the tiers are bare ledges, 192 a step.

**How v2 runs**, as built (compiled clean and walked 2026-12-05: the wagon's run and the valve both work):
- `trigger_auto` → `intro`: the cage (`cage`, a down-moving `func_door`, 1544 in 12 s) at 1 s, both air
  doors at 6 s, `wagon1` at 8 s.
- `wagon1` runs `e_00`..`e_02` onto `e_piv`, the pivot, where its path ends and it stops aboard. `e_piv`'s
  message `junc_turn` uses the turntable 1.5 s later; on arrival the turntable's message `junc_go` starts
  the wagon down `s_piv` → `s_00`.. → `s_end`, whose message `wagon_gone` kills it in the processing
  tunnel.
- The turntable's stops are deck angles, a line serving both its ends: `0` east–west, `90` north–south,
  `118` the return spoke, `135` the workshop line; tracks `e_piv s_piv r_piv w_piv`; gates `e_02 s_00 n_02
  r_07 w_00`, each 272 out. `junc_go` fires on every arrival, the valve's too.
- Placeholders: the waiting and returned wagons, the crew wagons, the sampler, the machine, the dock
  and its crane, the medical bay and the magazine are blocks.

**The lighting Andrei preferred** on the walk of 2026-12-05, over `mines1`'s: plain `light` points, no
fixtures, the yard lit from overhead at z 400 by warm white `255 230 200` at 260–300 every 600–800 units
(eight over the floor, one over the turntable), the rooms and passages at 100–160 in `255 220 170` at
about head height or a little over, two at 200 in the void over the ledges. 18 lights for the whole map.

**greybox gained two keys for it** (2026-12-05): `brushent ... originbrush=x,y,z`, an ORIGIN cube for
anything that turns, and `track ... then=PATH`, the last path_track's target, so a line's path runs on
past its rails onto a path_track placed by hand at a turntable's pivot.

## The cast — the Crew, grilled 2026-09-24

The 26 stand-ins become the Crew (ROADMAP, "The Crew — grilled 2026-09-24"), placed by Andrei by hand:
the seven Barneys `monster_security`; the lab's two `monster_technician`; the workshop's and the
garage's `monster_construction` once that model exists, miners until then; the other ten
`monster_miner`. The three who gate the sequence — the drift-door guard (`air_guard`), the dry guard
(`dry_guard`) and the lab technician (`lab_tech`) — carry a game-over trigger on death, set in the map.
The technician's push uses Barney's `buttonpush`, not the scientist's `console`. The miners are on the
maddened's rig and cannot sit: the crib room's two stand or crouch until the Barney-rig crew exist.
Everyone answers a use press with one printed line from the lines file; nothing is voiced until Andrei
records. Not placed yet (MINES1_LEFT row 13).

## Names, for J.A.C.K.

Every brush entity has a `targetname` that says where and what: `tower_w`, `t1_rail_e_s`,
`t2_bridge_rail_n`, `lab_door`, `lab_window_w`, `mag_gate`, `garage_gate`, `store_fence_n`,
`portal_door`, `cl_in`, `save_oldway`. The refuge door opens on touch and is unnamed on purpose: a named
`func_door` stops answering touch. The airlock's doors are named (`air_in`, `air_out`) because the logic
drives them. Lights are never named: a named light is a switchable one and there are 64 styles in the
engine. Rooms are world brushes and cannot be named, so the generator dropped an `info_target` called
`room_<NAME>` just inside each room's minimum corner; go-to-entity on it lands you in the room.

## Facts that bind this map

- The cage is a `func_door` placed at the floor with `lip -2288`, *Starts Open* and *Toggle*
  (spawnflags 33), so it spawns at the top, its first trigger brings it down, `wait -1` holds it there,
  and the next trigger takes it up again. The button (master `ride_ok`) sends it up with the player;
  nothing else moves it. Without Toggle a wait -1 door never answers a second trigger. (The cables hung
  on it on 2026-09-26 changed its `lip` to −550; check the map before relying on either number.)
- The suit gate needs no code: `item_suit` fires its `target` on pickup, `suit_on`, a
  `multi_manager` that opens the inner door (`air_in`) a second later.
- Two leak lessons from its first compile, now in MAP_WORKFLOW: a logic entity above a low room's
  ceiling, and a landmark at exactly floor height, both leak.
- The two bridge slabs are world brushes and split the chamber for VIS; `func_detail` is the better
  entity for them and is offered, not applied.
- Lit with point lights (51 bare `light`s) until the lamps-on-a-cable pass; RAD not yet run on it.
