# mines1 — the Pit Bottom

The campaign's first map, one file per map from here on. Designed with Andrei on 2026-09-22 in five
rounds of the plan, generated the same day and walked fullbright: "it's insane, I like it a lot", with
minor issues, listed below as work. Andrei has edited it by hand in J.A.C.K. since, so the `.map` is
the source now and `maps/mines1.rooms.txt` is the original intent only; nothing is regenerated. The
plans of that intent are `maps/mines1.plan_floor.png`, `_tier1`, `_tier2`, `_shaft` and the combined
`mines1.plan.png`; the traffic plans are below.

**The work left is queued in [MINES1_LEFT.md](MINES1_LEFT.md)** (since 2026-12-03); this file stays the
record of what each room is and why.

**What it is.** The foot of the shaft, built into a worked-out salt chamber 3072 by 2048 and 1536 high,
on three tiers: the yard on the floor, two terraces above it, each 192 wider than the one below. The
cage descends through the void in a mesh tower. The cold open passes through it twice: in through the
air doors into `shaft1`, and out at the end through the gate the old workings climb up to.
Not the game's hub (ROADMAP, "The structure"); CONTEXT.md, *The mine*, has the term.

**Sequence.** Cage descends (three seconds of rock, eighteen of chamber) → floor → security at the drift
door turns the player back → tag board says where the dry is → yard stair to the first terrace, top by
the no-entry gate → east along the ledge to the dry, suit and pick from the open locker → down → the air doors, the
inner shut behind before the outer opens → `shaft1`. Later: out through the gate → the sample hoist takes the Heart up its pipe →
dry, kit handed in → cage button → up → end text.

**Since the world grill (2026-12-02, `docs/design/WORLD.md`, kept local):** `mines1` is **the modern elite
mine**, the gate to the deep. The player arrives already suited, by the cage from a new map before it
(the mine gate, where the suit room is); the dry loses the suit and becomes the elite miners' room, the
lockers kept. The chapter ends back here, the Sample
handed in at the hoist under security's eyes and the experiment watched on a monitor. Its signs of
people: order, inventory, the suit room, the quota scale and lift, company posters; security,
technicians and elite miners in suits. The sequence above still reads the old cold open and changes at
the map's next session. **New room, from `mines2`'s grill:** an **explosives room** where the player
takes the satchels for the face.

**Gates.** All hard: the airlock's inner door on the suit's master; the outer door only once the inner one has shut; the
old-workings gate only from behind; the cage button after the hand-in.

## Work, from the walk of 2026-09-22

Andrei's findings go under each heading in his words; the fix goes to the spec; the map is regenerated
and walked again. A heading is closed when he says so.

### Fix stairs

Three runs, all `stairs` lines at tread 32 rise 16, 1024 long for 512 of climb: the yard stair up the
south wall (bottom east, top west by the gate), the terrace stair along the north ledge (bottom west,
top east by the lab door), and the conveyor, which is not walked. What is wrong with them:

- *(Andrei)*

**The lifts, second walk 2026-09-22:** "a lift cannot be called again if the button is pressed while
the lift moves; move the buttons closer to the platforms." Then, plainly: "the lifts don't go down once
they go up." The buttons moved to the platform's edge: on the wall beside it at the yard and on the
first ledge's east wall, on a post on the ledge where there is no wall (the first lift's top, the
second's top). The not-coming-down was read out of `doors.cpp`: a `func_door`'s Use at the top is
honoured only with the Toggle spawnflag (32); `wait -1` alone leaves the door open for good. Both lifts
have the flag now, and so does the cage, which would have failed the same way at the end of the map.
The rule is in the generator's grammar and the workflow's table.

**The skip, same walk:** "reads as a box and rises into the ceiling." Now three doors with one name
moving as one, bucket, rim and bail, and a tube of its own through the roof (`SKIPSHAFT`) beside the
cage's, so it rises into the shaft and not the rock.

### Fix level transition

**Grilled 2026-12-03: the seam moves into the airlock.** The level changes while the player stands
between the two air doors with both shut, so neither map ever shows what lies past the box.

- **The beat is a ventilation cycle split across the change.** In `mines1` the player presses the
  **cycle button** on the airlock wall: the inner door shuts behind, a warning lamp goes red, a hiss of
  air rises for about 2 s, and a use-only `cl_in` fires. `mines2` opens in the same sealed box with the hiss
  running; it dies away, the lamp goes green and the outer door opens onto the transit. The loading hitch
  falls inside the pause. The decontamination (steam, its text, the 6 s timer) goes, as decided 2026-10-02.
- **Both ways, any number of times, by the button**, never a walk-in trigger: the player arrives standing
  in the box, and a trigger there would send them straight back. Coming back from `mines2`, the cycle runs
  the other way and `mines1`'s inner door opens. The first time, a sign by the button says what it does.
- **`TRANSIT` is cut to rock.** The outer door never opens in `mines1` again; it stays as a door to look
  at. `lm_in` moves to the airlock's centre, 1376 0 16; `save_transit` goes, an autosave in the airlock
  takes its place.
- **`mines2` copies the box from here.** A `copy` line in its spec pastes every brush and entity of
  `mines1`'s airlock, moved 5120 west, on every regeneration, so polish done here arrives there and the two
  cannot drift. `mines1` is the one source of the airlock.

**Built the same night, not verified in game.** Andrei cut `TRANSIT` to rock (a 32 plug behind the
outer door); the agent wrote the entities. The decontamination is gone. In the box, and copied to
`mines2` with it: the doors `air_in` and `air_out` (Toggle, `wait -1`, speed 120, driven only by the
logic), `air_gate` (a `trigger_multiple` over the box's floor, `master air_armed`, fires `depart_mm`),
`trigger_transition lm_in` (only what stands in the box crosses, never the guard in the dry),
`air_hiss` (steam jet, a stand-in), and a red and a green `env_sprite` over each door, `lamp_red` and
`lamp_green`. Each map's own logic sits in the box's air too, at z 96 by the guard window, and the copy
skips it by class: `cycle_mm` shuts this map's door, turns the lamps red, starts the hiss and at 2.5 s
arms the gate; the gate fires `depart_mm` only if the player is still in the box, which disarms it,
puts lamps and hiss back to idle and at 0.1 s fires the use-only `cl_in` (`map mines2`,
`changetarget arrive_mm`); `arrive_mm` in the other map turns red and hiss on, then at 2 s back to green
and silent, and at 2.2 s opens that map's door. `lm_in` is 1376 0 16. The changes fire whatever the
player does in the box; the gate only checks that the player is in it.

**The inner door opens when the suit goes on**, as the guard's door always meant to (Andrei,
2026-12-03): `suit_on`, which the `item_suit` fires, is a `multi_manager` now (it was the door's
`multisource` master) and opens `air_in` a second later. A named door ignores touch, so nothing else
opens it from the dry: it stays open until a cycle shuts it, and every arrival from `mines2` opens it
again. No call button.

**The cycle button is Andrei's to add**: a `func_button` on the airlock's wall inside the box
(x 1184–1568, y −128–160, z 0–192), so `mines2` copies it, with `target cycle_mm`, `wait 6` (it cannot
be pressed again while a cycle runs), and `spawnflags 1` if it should not move. Then `mines2` is
regenerated to take it.

**Open:** after the quake the airlock in `mines2` should stop cycling (the way home is shut); nothing
does that yet. The hiss and the lamps are stand-ins, in [ART_DEBT.md](../../debt/ART_DEBT.md).

**Done 2026-12-02, without `shaft1`:** `cl_in` now changes to `mines2`, whose `TRANSIT` mirrors this
one about `lm_in`; `cl_old` to `dark1` (a stub until its grill), whose `END` mirrors `OLDWAY` about
`lm_old`. Only the two `map` keys changed in `mines1.map`. The note below is the old plan, kept for
the record.

Both `trigger_changelevel`s target `shaft1`, which has no matching landmarks yet, so the transition
fails today. The retune of `shaft1` is the fix: its station rooms go (`CAGE` to `GALLERY`), a west
vestibule mirrors `TRANSIT` about `lm_in`, the old workings' end mirrors `OLDWAY` about `lm_old`, and
its return triggers sit where the arriving player never stands. Recommended as a regeneration from a
retuned spec with the eight deposit units and the pillars re-pasted from `prefabs.map`. What else:

- *(Andrei)*

### Fix rooms

Every room in the spec, by tier. A doorway room is the 32-deep opening that joins two rooms; it is
listed so a fix can name it. Findings go in the last column.

| Room | Tier | Size (x × y × h) | What it is | Fix |
| --- | --- | --- | --- | --- |
| `SHAFT` | above the roof | 160 × 256 × 1024 | The tube the cage starts in, 1536 to 2560 | |
| `TIER2` | 1024 | 3072 × 2048 × 512 | The top of the chamber; the second terrace is its rim: the water tanks and the fire main west, the dispatcher's cabin with its window south, the caged inspection ladder and the catwalk to the tower's top west (unreachable), pallets and drums east, the upper bridge | **2026-10-02: the dispatcher's cabin is cut**; train control happens on the floor. Its place on the south wall takes the core store, the survey office and the shift boss's office, side by side. **The inspection ladder and its gate are cut.** The west tanks become the fire point: valves, a pressure gauge, a red hose reel between them, extinguishers, a fire alarm call point. **The east side of tier 2 goes** (Andrei, same day): unpopulated, no purpose. The ceiling is shaped down over it so it cannot be reached, and tier 2's footprint shrinks; the pallets and drums go with it. The plan draws the edge at x 1056, the blower room's east wall, as a placeholder. **Lift 2 is cut** with it (`lift2`, `lift2_call_lo`, `lift2_call_hi`): the west stairwell is the way to tier 2 until Andrei finds the lift a better place |
| `OLDMOUTH` / `BEHIND` | 1024 | 352 × 256 × 128 | The old salt working's mouth in the west wall, bricked but for a 24 gap; a lamp still burning behind | **2026-10-02: the bricks and the lamp are cut; the room opens onto the terrace as the water station.** The rising main from the sump's pump enters it: a valve manifold, a flow gauge, the main splitting in two, one branch into the two tanks outside, one up through the roof to the surface (the surplus). The tanks feed the fire main along the rim and the drill water down to the garage's drill bay. See `SUMP` |
| `SURVDOOR` / `SURVWIN` / `SURVEY` | 1024 | 448 × 256 × 128 | The company's locked survey store; steel door never opens; window | **2026-10-02, second pass: this room becomes the crib room**, by the stairwell's top (contents in `CANTEEN`). The core store, the survey office and the foreman's office move to **tier 2's south wall**, side by side where the dispatcher's cabin was, windows north over the void. **The core store**, beside **the survey office**, its own room. Through the window: racks of drill-core trays floor to ceiling, each labelled by hole and depth; a few trays out on the table showing the crystal seam as a streak of colour through grey rock, a hand lens, a lamp. On the back wall, a section drawing of the mine with the seams in colour and `shaft1`'s drift marked. The door: *SURVEY — AUTHORISED PERSONNEL*, locked for good. No crew |
| `OFFICEDOOR` / `OFFWIN` / `OFFICE` | 1024 | 384 × 256 × 128 | The foreman's office; window over the drop; the notebook Record; security at the desk | **2026-10-02, second pass: the survey office moves to the south wall** (see `SURVEY`); **this room is cut to rock**, with its window. **The survey office**, between the core store and the foreman. The mine's master plans in a plan chest with wide shallow drawers, one pulled out; a slanted drafting table under a lamp with the yard's loop half drawn on it; rolled plans in a rack; a theodolite on its tripod and staffs in the corner. **The shift boss's office** goes next to it on the south wall, its window over the void; as agreed for it: the desk faces the window: the notebook Record, a phone to the surface, a lamp. On the walls: a plan of the yard with the loop and the turntable, a shift roster board with name tags, a clock, a safety poster. A filing cabinet; a coat stand with a white helmet (the bosses wear white). **The foreman** at the desk, a miner in a white helmet if the model can take a helmet colour; the Barney leaves for the guard post or the dry |
| `CANTDOOR` / `CANTEEN` | 1024 | 512 × 256 × 128 | Two tables, two of the crew | **2026-10-02, second pass: cut to rock.** The shift boss's office moved here and then to the south wall (see `OFFICE`); the crib room went to `SURVEY`'s room by the stairwell. **The crib room**, the mine's one place to eat. **The yard's meal corner goes** (the lamp room takes its wall), and its two miners come up here. Two long tables with benches, a hot-water urn and mugs on a counter, a fridge, a rack of lunch tins, a notice board with the days-without-injury count, a radio. The miners stand until the Barney-rig crew can sit: one at the urn, one leaning on the counter |
| `MAINTDOOR` / `MAINT` | 1024 | 480 × 256 × 128 | Over the lab: the elevator's drive head, pipe run, bench, one fitter | **2026-10-02: the hoist's blower room.** The pipe from the lab's hoist comes up through the floor into a valve block and on up into the rock. A blower (motor and fan casing on a plinth) is joined to it by a short duct; when the Heart is sent, the push is a rising whine from here, heard on tier 2. A gauge panel with pressure and a *capsule in transit* lamp; the pipe run along the north wall; spare capsules on the bench; one fitter (a miner until the construction worker exists) |
| `TIER1` | 512 | 2688 × 1664 × 512 | The middle of the chamber; the first terrace is its rim; bridge across; the smokers at the fan door; the two goods lifts land on the east ledge | **2026-10-02, the ledge and the bridge:** Valve's yellow pipe railing (two rails, posts every 64, a kick plate); grating where the ledge overhangs the yard, rock where it sits on the terrace; caged bulkhead lamps on the wall every 256 at head height. The bridge on four truss legs (Steel, D), grated deck, same railing. Signs at the bridge's and the ledge's ends: *DRY*, *LAB*, *ELECTRICAL*, *LIFT* |
| `TOILDOOR` / `TOILET` | 512 | 192 × 216 × 112 | Off the dry, east: three stalls, a sink | **2026-10-02: cut to rock**, with the old dry; the new dry has its own |
| `OLDGATEWAY` / `OLDWAY` | 512 | 256 × 480 × 120 | Behind the no-entry gate; the button that opens it; `lm_old` and the change to `shaft1` | **2026-10-02:** old workings: timber sets every 64, some sagging or split; old rails half-buried, no sleepers; a rusted wagon on its side; the far end matches `shaft1`'s end of the drift. **No light inside**, only the flashlight and the spill from the yard. On the yard side, *DANGER — OLD WORKINGS — NO ENTRY* on the gate. **No button:** the gate is held shut by planks nailed across it on the tunnel side, a `func_breakable` (wood) whose `target` opens `old_gate`; the player smashes them from behind. The mesh between them and the yard blocks the pickaxe, so it still opens from behind only |
| `DRYDOOR` / `DRY` | 512 | 512 × 512 × 192 | Lockers on the south wall, the player's open; bench; the guard; hand-in button; the bench-note Record | **2026-10-02: moved** to the tier-1 room beside the lab (Left to do, item 1). The locker, pickaxe, `player_weaponstrip`, hand-in button, Record, `dry_greet_trig` and the guard's sentence go with it; its toilet is cut to rock. **This room becomes the bit shop**, moved here from `WORKSHOP` the same day: a grinder and a small forge for the drill steels, racks of them blunt and sharp, a lathe and a pillar drill, a welding bay behind a screen with gas bottles in a rack, a pump impeller on the bench waiting for the west pump; one fitter at the grinder (a miner until the construction worker exists). **A lift platform** in its floor goes down to the garage below, landing by the drill bay. The tool crib stays homeless and out |
| `WORKDOOR` / `WORKSHOP` | 512 | 512 × 640 × 192 | Bench, a car up on blocks, one of the crew | **2026-10-02:** its job, the bit shop, moves to the old dry (`DRY`), and **this room is cut to rock** with its doorway |
| `ELECDOOR` / `ELECTRICAL` | 512 | 256 × 256 × 128 | The plant room: panels on the back wall, the compressor, the air main leaving along the ledge and down the yard's east wall to the drift door | **2026-10-02: stays, polished**, with the pipe leaving it. The air main's end moves from the drift door, where it fed the refuge, to a hose reel at the garage's drill bay, because rock drills run on compressed air |
| `FANDOOR` / `FANROOM` | 512 | 512 × 512 × 256 | The fan, a box until built by hand; the smokers on the ledge outside | **2026-10-02: kept as it is, to be revisited.** The ventilation was drawn (https://claude.ai/artifact/Ae61AmGZgEsYoTCw62cEe9): intake down the cage shaft, an auxiliary fan by the inner air door with a yellow duct through the wall and along the transit's ceiling into `shaft1`, the return up a raise past the outer door to a main fan at the surface. In that model this room has no job, and a fan in the chamber's roof would be wrong (it would pull the intake straight out). Not decided. **The smokers stay** on the tier-1 ledge outside |
| `LABDOOR` / `LABWIN1` / `LABWIN2` / `LAB` | 512 | 640 × 416 × 192 | Over the hall's north end, sealed: steel door, two windows onto the ledge; the pipe comes up into the lab's machine and a second pipe leaves it; benches, glass, the technician and one more | **2026-10-02: opened, and the hoist is here.** Curated crystals arrive from processing on a small belt; the Heart goes into a container on the bench, rides a tiny conveyor into the hoist, and goes up. The full sequence is in "Create hoist machine" |
| `YARD` | 0 | 2304 × 1280 × 512 | The floor: the tower and the skip beside it, the onsetter's hut and tag board, the meal corner and the first-aid cabinet, the main line east to the portal with the working loco and two cars, the spur to the hall, the branch to the garage, the crusher and the stockpile bay, the conveyor to the bin, the sump and pump, the stair, the first goods lift | **2026-10-02:** the meal corner goes (its miners to the crib room on tier 2) and the lamp room with the tag board takes the north wall. **Train control happens on the floor**, since the dispatcher's cabin on tier 2 is cut; where on the floor is open. The Barneys from the office and the cabin go to the air doors' guard post and the dry |
| `LAMPDOOR` / `LAMPROOM` | 0 | 256 × 256 × 112 | Counter | **2026-10-02:** gone since the export of 2026-09-30, when the west stairwell was built over it (it stood at x −1504..−1184, y 544..864). It comes back somewhere else with **the tag board**: a panel of hooks with brass tags, a few gaps for the men underground. Maybe also the lamp helmet, if the flashlight moves from the suit to a helmet picked up here: Andrei is still deciding. **Placed:** against the yard's north wall at about x −1100..−700, at the stairwell's foot, beside the meal corner and under the new dry. The counter hatch faces south, and the board is seen from the cage. The way out to work runs dry → stairs → lamp room → cage |
| `CRIBDOOR` / `CRIB` | 0 | 256 × 256 × 112 | The tool crib; counter; one of the crew | |
| `PROCDOOR` / `PROCWIN` / `PROCESS` | 0 | 640 × 416 × 224 | The spur in through the wide door, loaded car, hopper, belt to the sample hoist, whose pipe rises to the lab; sorting benches, two of the crew, the window; the graded-crystal store behind chainlink in the south-east corner | **2026-10-02:** the hoist moves up to the lab (see "Create hoist machine"); the hall is emptied of everything and becomes **the medical bay**, moved here from the refuge the same day (its contents are in the `REFUGE` row) |
| `DUCT` | 224 to 512 | 96 × 96 × 288 | The pipe's shaft from the hall to the lab; 16 clear each side, impassable | **2026-10-02: goes**, with the hoist moved into the lab |
| `SUMP` | −128 | 256 × 128 × 128 | Water 104 deep; the pump beside it | **2026-10-02, the water's route:** grates in the yard floor over drain channels, all falling to the sump. The pump stays on the sump (a pump sucks only about 7–8 m, roughly 300 units, though it pushes far higher), with Valve's pumping mechanism (Left to do, item 3). From it **the rising main**, a thick pipe on brackets, climbs the west wall past tier 1, beside the stairwell, to the water station on tier 2 (`BEHIND`): one pipe to follow by eye from floor to roof |
| `MAGWAY` / `MAGAZINE` | 0 | 256 × 252 × 128 | The explosives store; mesh gate never opens; crates seen through it; the sign at the passage | **2026-10-02:** *EXPLOSIVES — NO NAKED LIGHTS* over the passage's mouth; a sand bucket and an extinguisher at the gate, which stays locked with a padlock. Inside: explosives crates with red labels on timber to the left, a steel detonator cabinet kept apart on the right, a rack of fuse coils, a logbook on a shelf by the gate. The inside light stays on, so the room reads through the mesh |
| `NICHE` | 256 (moved) | 96 × 80 × 96 | The miners' saint: figure, two candles, low rail | **2026-10-02: Saint Barbara**, the patron of miners and of explosives, with her tower beside her, over the magazine's passage where she belongs. Candles and rail as before |
| `REFDOOR` / `REFUGE` | 0 | 256 × 256 × 112 | Heavy door; benches, water tank, phone, stretcher, first-aid cabinet | **2026-10-02: the air doors' guard post.** First made a medical bay, which moved into the emptied hall (`PROCESS`) the same day. The post: a booth with a counter and a window onto the air doors, a log book, a phone, a board of the suits signed out, a rack for his gear; `air_guard` stands at the counter and steps out to stop the player, and his line changes once the suit is on. The medical bay, as first written: A white door with a red cross; an examination couch and screen, the floor's one wall-mounted health charger, glass-fronted cabinets, a stretcher on hooks, an eyewash and emergency shower by the door, a desk. Open: a `monster_technician` as the medic, or nobody. The pump stays west by its sump |
| `DOOR_IN` / `AIRLOCK` / `DOOR_OUT` | 0 | 384 × 320 × 192 | The decontamination airlock: inner door on `suit_on`, the cycle, outer door | **2026-10-02: the air doors, with no decontamination.** A mine's ventilation lock: two heavy yellow-and-black doors, each with a wheel, so one is always shut. The inner door stays on `suit_on`; the outer door opens on use, only once the inner one has shut. Rock between, timber or concrete collars at the frames. Out of the map: `decon_trig`, `decon_mm`, `decon_text`, the steam and `steam_off`. The transit stays rock, to match `shaft1` |
| `TRANSIT` | 0 | 384 × 256 × 176 | The drift's first 384: autosave, `lm_in`, the change to `shaft1` | |
| `PORTALWAY` / `HAULAGE` | 0 | 800 × 320 × 208 | The rail portal south of the airlock, its roller door never open; the haulage drift behind it with a loco idling; the rails go through | **2026-10-02:** the roller door becomes **a locked mesh gate** on rails, with a chain and a *HAULAGE — AUTHORISED ONLY* sign. Through it, the main line runs on into the drift under a few lamps fading into the dark. **The empty wagons (Left to do, item 9) park here**, a short line of them under a light, out of the loco's loop. The idling-loco box goes: the player's loco is the only one. The far end turns out of sight |
| `GARAGEWAY` / `GARAGE` | 0 | 640 × 416 × 256 | The rail plant's bay: the branch in through the shut rail gate in the fence, the digging machine, the battery loco on charge and the rack; placeholder boxes | **2026-10-02: a bay per road.** *South-east, the drill bay:* the jumbo on its road (Left to do, item 2), hoses and a drill-steel rack behind it. *South, the charging bay:* the charger moves here from beside the drill; spare batteries racked, cables to the wall, *NO SMOKING — CHARGING*. *South-west, the repair pit:* a pit between the rails, a beam with a chain hoist over it, wheelsets on stands, a broken wagon half over the pit with one wheelset off; the crew member works here (a miner until the construction worker exists). Between the bays: dividers or floor lines, oil drums, a bench with a vice, a tool board. The fence at y −656 gets a gate per road |

### Create hoist machine

**Andrei, 2026-09-22:** "essentially a pipe with a window in which a sample is inserted, the window
then closes and the sample is pushed up. The crystal will be inserted in a tube, and the tube will be
inserted in the hoist machine." A pneumatic sample line to the surface, not the cage.

**Moved into the processing hall the same day, and the lab sealed** (Andrei: "the sample reaches the
lab, then the lab pushes it further up, a scripted sequence; the lab becomes inaccessible and the
sequence is viewed through the windows").

In the spec, as placeholder boxes. In the hall: the machine's body at the end of the belt is the
`func_station` (stationtype 3, prompt *Sample hoist*), 96 by 96 by 112, its shutter door on the south
face starting open and closing on use for eight seconds; the push is a steam burst; the pipe rises from
its top through the duct into the lab. In the lab: the pipe comes up into the lab's own machine, whose
shutter faces the windows, and a second pipe leaves its top into the rock. The lab's door is a steel
`func_wall` that never opens; two windows either side of it look in from the north ledge. The sequence,
from the hall's use: shutter, push, then two seconds later the lab's manager: an arrival burst, the
technician walks to the machine and presses (`scripted_sequence`, `push_button` then `console`), the
lab's shutter closes, the second push, the text, and the hand-in unlocks. The cage no longer moves
when the Heart goes: the button sends it up at the end and that is its only ride after the descent.

**Superseded on 2026-10-02: the hoist moves into the lab, and the lab opens.** The hall keeps nothing
from this section and the duct goes. The lab's daily job: curated crystals come back from processing on
a small belt through the north wall, one at a time on a technician's button; they are reviewed, and the
good ones go up the hoist and the rest into a discard bin. The Heart takes the same way at the end:

1. The lab's door opens: no more steel `func_wall`, no more watching through the windows.
2. The player uses **a container** on the bench (a `func_station` with a prompt) and the Heart goes in.
3. The scientists and technicians react: "Fascinating!" and more of the same, printed lines until
   Andrei records.
4. One of them presses a button and the container rides a tiny conveyor straight into the hoist.
5. The hoist shuts and sends the crystal up, and the hand-in unlocks.

The emptied hall on the floor becomes the medical bay. Still to make, of what follows, only the hoist and
its pipe; the sample tube is replaced by the container.

Still to make: the two machines and the pipes as craft (J.A.C.K. from prefabs, or a model), and the
tube the crystal goes into, which is a model and an Item Type question (does the player hold a tube, or
does the Station supply it?). Open:

- *(Andrei)*

### Review of 2026-09-22, before the second generation

Andrei's four questions and the calls, all built the same day: the second tier was empty, so it got the
water tanks, the dispatcher's cabin, the inspection ladder and catwalk, and the pallets; travel between
tiers gets **one goods lift in two platforms** (yard to first terrace by the plant room, first to second
on the east ledge, a call button at each landing), and the stairs stay; bulk crystal is stored **in the
stockpile bay beside the crusher** before sorting and **in the mesh store in the hall** after; and the
rails get **their own portal** south of the airlock, since a loco cannot pass a decontamination lock (the lock is air doors since 2026-10-02).
The loco is in three places: working on the main line, on charge in the garage, idling behind the
roller door. The skip, the sealed working, the compressor, the toilets, the second first-aid cabinet and
the charging rack went in on "add all suggested".

### Traffic — settled 2026-09-27, not built

Andrei's hour of 2026-09-26 removed both stairs (the lifts are now the only way between tiers), the
old rails and trackbed, the crusher and stockpile placeholders; extended the yard north to y 896 and
the garage west to x −832; moved the lamp room north and the niche up to z 256; and hung two cables
on the cage (`lip −550`, the cables in the door entity so they ride with it). The traffic plan was
drawn over that export. **`maps/mines1.plan_traffic.png` is the chosen one**;
`mines1.plan_traffic_salt.png` is the first draft, in which salt was also a product.

- **Only the crystals are worth anything.** Everything else dug is waste.
- **Rails:** two rails 24 apart (narrow gauge), sleepers 48 every 32; straights and 45° only;
  turnouts, no turntables, all facing a train from the portal. One main line at y −368 from the portal
  west to the tip; turnouts to the hall spur (x 848), the garage (x 1088, two roads: the jumbo and the
  loco's charger) and the cage siding (x −560). The drill is a rail jumbo, static, in the garage.
- **Ore:** portal → hall spur, road A → tipped into the ore bunker → picking belt with benches →
  crystals by hand to the mesh store → crated → up in the cage with a guard, from the cage siding.
- **Waste:** the rest of the belt falls into a waste hopper over the hall's road B, and back out;
  waste from new tunnels comes in at the portal and runs straight through. Both go to **the tip**:
  the main line's west end, where cars dump into **the stope**, a worked-out void from the floor to
  tier 2 behind the west wall (x −1888..−1600, y −496..−240). The tier-2 bricked mouth moves south
  onto it, so the lamp behind the bricks looks down on the spoil. Named the stope, never "old
  workings", which is `OLDWAY`.
- **The skip becomes the cage's counterweight:** same compartment, same trigger as the cage, starting
  at the bottom and moving opposite. Its two triggers stood at the removed stair tops and go.
- **Moves:** the crib (the tip drift takes its door); the fan room (out of the stope's column, anywhere).
  The tier-1 conveyor has no job left. A player-driven train is not for mines1.
- **Open:** where the crib and the fan room go; whether `crashtrain` (a `func_tracktrain` with no
  `path_track`, so it never moves) is deleted; parked trains or one scripted straight run.

**Superseded in part on 2026-09-30** by "Ore out" below: the ore bunker, the picking belt, road B, the
waste hopper, the tip, the stope, the cage siding and the skip as counterweight are gone.

### Ore out — settled 2026-09-30, track built, the rest not

Andrei's export of 2026-09-30 added the west annex (the yard out to x −1632, a switchback stairwell
floor → tier 1 → tier 2 at x −1632..−1376, y 288..864, the sump under the fan room) and the north side
(the yard and the hall out to y 1280; on tier 1 a room at x −1120..352, y 864..1280, 192 high, beside
the lab and open to the north ledge along its length). A processing line on tier 1 was worked out the
same day and dropped: **mines1 shows extraction only.** The ore leaves the map on a belt and is
processed in the next map, *Residue Processing*, not built and closed for now. Andrei: "introducing too
many elements in the first map will keep me stuck into it for a month." **`maps/mines1.plan_process.png`**
draws it.

- **Track, as Andrei laid it on 2026-09-30 (the hour 21:10–22:10 and after, export of 23:30; rails not
  yet refined).** A **loop**: the main line at y −400 and a second line at y 400, joined by curved ends
  west of the cage (straight at about x −1290) and at about x 540, the curves built in 2:1 segments.
  Wagons run round to the bin without reversing. The main line runs east from the loop's east curve to
  the portal; it stops at x 1122 today and is to reach the portal door and on into the haulage drift.
- **The turntable** sits in the main line, centre about (−178, −400), deck about 260 across, and feeds
  **three garage roads** south: one curving south-west to x about −610, one straight at x −182, one 45°
  south-east to x about 255, each straight south into the garage. This supersedes "no turntables" in
  Traffic: small wagon turntables are what narrow-gauge mines used to reach roads at right angles. Each
  road crosses the garage fence at y −656 and wants a gate: the fence's one gate is at x 704..832.
- **The loco**, set up 2026-10-01 at Andrei's request, not verified in game: `crashtrain`, `dmg` 5 so it
  shoves rather than kills, the `globalname c2a1_train` copied from Valve's map removed, speed 80.
  **It moves only when the player drives it or a script starts it** (Andrei). Parked at spawn
  (`startspeed 0`); driven from the cab well through a `func_traincontrols` box (x −662..−602,
  y −456..−344, z 24..104), throttle in Valve's five notches; the relays `crash_go` / `crash_park` stay
  for scripts. Its path is the loop clockwise, `mt01`..`mt16` (facing west, as built), or anticlockwise,
  `ma01`..`ma16`, once the turntable has turned it round. Its ORIGIN brush sits at x −624 on a body
  −768..−512 (moved by Andrei from −544 at its rear), so its nose is 144 ahead of where it pivots and
  its tail 112 behind.
  Its two loaded wagons stand on the second line and are left for Andrei: the loco passes through them.
- **The turntable, working**: a `func_turntable` (new, `dlls/plats.cpp`): `func_trackchange` for any number of
  tracks. `turntable`, about its ORIGIN brush at (−176, −400), `startyaw 45` so home is the main line.
  A valve (`func_rot_button`, Andrei's to place) turns it one stop per use, always anticlockwise:
  home → SW road → S road → SE road → turned round (180°) → home. A loco standing still with its
  origin within 100 (its `wheels`) of the pivot is **carried**, and put on that stop's track: `mt15`
  (home), `sw00`, `s00`, `se00` (each road's chain starts at the pivot with nothing before it, so a
  loco reversing out of a garage stops on the table), `ma01` (turned round). A loco always faces along
  its path, so one carried facing against a stop's track was spun round on it (seen 2026-10-01); it is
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
  own side only: with just `mt14 ma16` (until 2026-10-01) a loco reversing onto the table rode
  straight on to the pivot, misaligned or not. With the loco over its swing,
  or moving closer than those, it will not turn and sounds Valve's alarm. **Seen in game 2026-10-01:**
  Andrei's valve (copied from a stock map) turns it, after a fix to the in-the-way test, which had
  measured the loco by the world box the engine grows round a turned brush entity. Not yet tried:
  driving, carrying, the roads, the gates, the alarm under a moving loco. The valve that turns on
  45° a use instead of winding back is an Idea in ROADMAP.md, "The step valve".
- **Remove:** the old garage road at x 720..816, which meets the main line at 90°, and its gate if no
  road uses it; the loaded car in the hall (x 508..564).
- **Gauge:** the new roads match the main line (rails 32 wide, centres 96 apart); the old garage road's
  16-wide rails go with it.
- **The bin.** On legs between the second line and the belt's tail, about x 180..276, y 480..560: rim
  about 56, so a wagon on the second line side-tips north into it. Its throat feeds the belt.
- **The belt**, as built: a flat `func_conveyor` at x 196..260 from y 560 north under the ledge and the
  tier-1 room to the north wall. Through the wall at x 180..276, a short tunnel with a strip curtain
  across it and a sealed end behind; the belt is the only way the ore leaves.
- **No waste in mines1.** The old stope box west (x −2488..−1664, y −656..112) goes, and with it the tip.
- **The hall** (superseded 2026-10-02: the hoist moved into the lab and the hall is empty) keeps the sample hoist, the Heart's route to the lab above; the loaded car, the bunker,
  the sorting benches, the old belt to the hoist and the store leave it. **The lab** receives the sample.
- **The processing door.** West of the belt, in the north wall at x 96..160, a steel door
  to processing that never opens: a `func_door` with a `targetname` and nothing targeting it, which
  plays its `locked_sound` on touch and never moves (`CBaseDoor::DoorTouch`). Behind it a sealed
  vestibule, 64 deep. The belt and the door read together as "processing is through there".
- **The tier-1 room beside the lab** is a **store room**: pallets, crates, drums, a gas-bottle rack,
  from props and prefabs already in hand; one or two of the crew.
- **The skip goes**, compartment, triggers and shaft tube. The crib and the fan room stay where they are.

Next: vanilla references for the bin and the belt, then the build in J.A.C.K.

### Left to do — listed 2026-10-02

Andrei's list, in his order; lower priority marked. Each item closes when he says so.

1. **The dry moves** to the tier-1 room beside the lab (x −1120..352, y 864..1280), where the vanilla
   suit holder stands now. It gains a lab and locker-room feel as in vanilla: lockers, several empty suit
   holders, the toilets and showers as designed for the old dry. **Supersedes the store room** in Ore
   out. The old dry on the south-east of tier 1 (x 750..1200, y −1290..−900) and its toilet are freed.
2. **The drill machine** (the rail jumbo in the garage) gets its shape.
3. **The pump** is connected to pipes, its pumping mechanism imported from vanilla on a rail, and
   grates are added in the floor for the water to drain into. The pipes were settled in the room pass
   (the `SUMP` and `BEHIND` rows): the rising main up the west wall to a water station on tier 2.
4. **The bin** the conveyor picks the crystals up from.
5. **The door to processing**, locked.
6. **The stairwell**: doors, lights, and smooth slopes.
7. **The lab floor**, polished.
8. **Rock sculpting**: variation, so the walls read as natural rock and not flat faces.
9. **Empty ore wagons**, parked: in the haulage drift, seen through its gate (the room pass, 2026-10-02).
10. *Lower priority:* **the cage**, polished.
11. *Lower priority:* **the rails and the turntable**, redesigned.

Then every room still unshaped, tier by tier, is taken to its final version. **Done the same day**:
the decisions are in the Fix column of the rooms table below, and drawn over the export of
2026-10-02 01:03 in `maps/mines1.plan_rooms_floor.png`, `_tier1` and `_tier2` (by
`hl-tools/archive/mines1_room_plans.py`, run from the repo root; the rooms' rectangles are in the script).
The tier-2 south-wall rooms are drawn where they would go, into the rock behind the wall. Cut rooms are
left off the plans, walls and all.

#### The sessions — scheduled 2026-10-02, 1 and 2 done

One hour each, timed, no cards. Andrei builds in J.A.C.K.; the agent writes the steps and the entities
asked for, reads the export back and compiles. Mark a session done here when it is.

**Paused 2026-11-21.** Some polish after session 2 went down a rabbit hole and was abandoned. mines1 is
somewhat playable and is **not regenerated**; it is repurposed instead. First: **the suit room (the dry)
moves to another map, most probably the one before mines1**, so sessions 3 and 4 go with it. New maps
go through the reset loop in [MAP_WORKFLOW.md](../../workflow/MAP_WORKFLOW.md#the-loop-for-a-new-map): a grill, then
plans, then a generated sketch.

| # | Session | Andrei builds | The agent does | Done when |
| --- | --- | --- | --- | --- |
| 1 | Clear-out — **done 2026-10-02**: kept the bricked mouth as the water station's placeholder; `lift2_call_hi` left by choice (Andrei may keep a lift by the stairs); the duct's hole in the hall ceiling waits for session 5. Also started 2 (south-wall rooms), 3 (dry entities moved) and 8 (old way and magazine widened) | Delete what was cut or moves out: workshop, toilet, cabin, the two north tier-2 rooms, bricked mouth and lamp, ladder and gate, lift 2, meal corner, duct, the hall's car, track and benches | Lists every brush and entity to delete; checks nothing else went | Only staying rooms in the export; compiles without a leak |
| 2 | Tier 2 reshaped — **done 2026-10-03**: tier 2 ends at a wall at x 1344; rooms A (x −1216..−768), B (−768..−256, door and window) and C (−256..384, open front, walls at −255 and 417 off grid); the whole ceiling sculpted as `func_detail` wedges under a flat world lid, `-0OUT_RK5`. Left: a seam of half-cells with holes at x −896..−832, room C's front, the three lights that were in the rock not replaced; J.A.C.K. dropped the empty `lift1`, its buttons, `lift2_call_hi` and the survey/office entities | Ceiling down over the east side; the three south-wall shells with windows north | Positions and sizes against the plan | Tier 2 ends at its new edge; three empty rooms on the south wall |
| 3 | The dry, part 1 (item 1) | Shell and layout beside the lab; lockers, empty suit holders | Moves the locker, pickaxe, `player_weaponstrip`, hand-in, Record, `dry_greet_trig`, `dry_guard` | Suit and pick from the dry; hand-in at the end |
| 4 | The dry, part 2 | Toilets, showers, benches, lights | Read-back, compile | Reads as a locker room |
| 5 | The lab and the hoist | Door opened, hoist and pipe moved in, bench, tiny conveyor, belt in from processing; lab floor (item 7) | The chain: container `func_station`, reaction lines, button, container ride, shutter, push, hand-in unlock | The Heart goes in and up, end to end |
| 6 | Air doors and guard post | Two heavy doors with collars; the booth, counter, window | Outer door only once the inner has shut (fire on close, a master); decontamination entities out; the guard's line after the suit | Through to `shaft1` with the suit, turned back without |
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
| Last, 2 h | Scripted sequences: the rails, the hoist, the security guard opening the way to `shaft1` | Marks and triggers where each one starts | The `scripted_sequence`s, relays and timing for each | Each plays from its trigger, end to end |

A walk of the whole cold open after sessions 6, 11 and 15. Not scheduled until decided: the fan room
and ventilation, where train control sits on the floor, the medic, the lamp helmet, lift 2's place.
Sessions 5 and 10 are the likeliest to overrun.

### Steel — proposed 2026-09-27, not built

Andrei's lattice pillar (`{truss_*` in `topmod.wad`, 2026-09-27) wanted a place. The rock holds itself
up: a chamber this size stands on its walls, rock left in place and roof bolts, and a steel column
1536 tall holding a roof would read as dressing. So the steel carries machines and people only.
`maps/mines1.plan_steel.png` draws it over the traffic plan:

- **A, the cage headframe:** truss posts at the corners of the cage and skip compartment and two on
  their shared wall, 0 to 1536; the mesh stays between. The chamber's one full-height column.
- **B and C, the lift towers:** four posts round each platform, `lift1` 0 to 640 and `lift2` 512 to
  1152, a head over the top landing; panels only on the faces not against rock or used as entry.
- **D, the tier-1 bridge:** four legs down to the yard at y ±256, clear of the main line.
- **E, the tier-2 bridge:** hung from the roof on twelve rods, since the main line runs under it.
- **F, the ore bunker and waste hopper:** four short legs each, cars beneath; when they are built.

Offered with it and not taken yet: roof bolts and mesh where people work, one or two salt pillars left
standing in the yard, steel arch sets in the drifts. Build tip: a column's faces as thin separate
brushes, since a box shows only its near side through the mask.

### The cage landing — session card, 2026-09-28

The corner to finish first, as the style reference: x −1184 to −560, y −460 to 560. The card
(https://claude.ai/artifact/9rU347qsdsgLcdqwr4mSyw) has the corner's plan, a palette measured from Valve's
three landings of the same lift (`floathumanlift` in `c2a2e` and `t0a0`, the grunt lift in `c2a2b1`), the
`setpos` lines to go and look at them, and the done-when list. The cage is textured like Valve's
`floathumanlift` and targets `floathumanlift1`. The onsetter's hut and the tag board are in the spec but not
in this corner.

## The cast — the Crew, grilled 2026-09-24

The 26 stand-ins become the Crew (ROADMAP, "The Crew — grilled 2026-09-24"), placed by Andrei by hand:
the seven Barneys `monster_security`; the lab's two `monster_technician`; the workshop's and the
garage's `monster_construction` once that model exists, miners until then; the other ten
`monster_miner`. The three who gate the sequence — the drift-door guard (`air_guard`), the dry guard
(`dry_guard`) and the lab technician (`lab_tech`) — carry a game-over trigger on death, set in the map.
The technician's push uses Barney's `buttonpush`, not the scientist's `console`. The miners are on the
maddened's rig and cannot sit: the canteen's two and the meal corner stand or crouch until the Barney-rig
crew exist. Everyone answers a use press with one printed line from the lines file; nothing is voiced
until Andrei records.

## Names, for J.A.C.K.

Every brush entity has a `targetname` that says where and what: `tower_w`, `skip_n`, `t1_rail_e_s`,
`t2_bridge_rail_n`, `lab_door`, `lab_window_w`, `mag_gate`, `garage_gate`, `store_fence_n`, `lift1`,
`lift2_call_hi`, `portal_door`, `cl_in`, `save_oldway`. The refuge door opens on touch and is unnamed on
purpose: a named `func_door` stops answering touch. The airlock's doors are named (`air_in`, `air_out`)
since 2026-12-03, because the logic drives them. Lights
are never named: a named light is a switchable one and there are 64 styles in the engine. Rooms are
world brushes and cannot be named, so the generator drops an `info_target` called `room_<NAME>` just
inside each room's minimum corner; go-to-entity on it lands you in the room.

## Facts that bind this map

- The cage is a `func_door` placed at the floor with `lip -2288`, *Starts Open* and *Toggle*
  (spawnflags 33), so it spawns at the top, its first trigger brings it down, `wait -1` holds it there,
  and the next trigger takes it up again. The button (master `ride_ok`) sends it up with the player;
  nothing else moves it. Without Toggle a wait -1 door never answers a second trigger: the lifts' fault.
- The suit gate needs no code: `item_suit` fires its `target` on pickup, `suit_on`, a
  `multi_manager` that opens the inner door (`air_in`) a second later (2026-12-03; it was the door's
  `multisource` master).
- Two leak lessons from its first compile, now in MAP_WORKFLOW: a logic entity above a low room's
  ceiling, and a landmark at exactly floor height, both leak.
- The two bridge slabs are world brushes and split the chamber for VIS; `func_detail` is the better
  entity for them and is offered, not applied.
- Lit with point lights until the emitting-texture pass; RAD not yet run on it.
