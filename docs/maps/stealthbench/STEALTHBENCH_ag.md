# stealthbench — agent detail

The bench of [STEALTHBENCH.md](STEALTHBENCH.md). Specs: `maps/stealthbench.rooms.txt`,
`maps/stealthbench2.rooms.txt` (the same SEAM and S3 at the same coordinates: change one, change both).
Built by `hl-tools/map/greybox.py` like every new map ([MAP_WORKFLOW](../../workflow/MAP_WORKFLOW_ag.md)).
The model under test is [PERCEPTION_ag.md](../../monsters/PERCEPTION_ag.md), part 2.

## Running it

- `sv_cheats 1`, `debug_schedule 1` (the meter of the grunt under the crosshair, and the Search lines in
  the console). `debug_invisible 1` to stand beside a Search unseen.
- Quicksave at a bay's start, run, quickload. Suspicion is saved, so a quickload restores every meter.
- Pick up the Night Vision Module first: the dark lane and the dark way are black without it. Collecting it
  also reveals the Stealth region of the tree.
- Skill Points: run the base numbers first, then buy a Stealth Skill and run the row again; a Reset Token
  takes it back.

## setpos lines

| Where | Line |
| --- | --- |
| Hub | `setpos 0 -128 36 90` |
| Lanes, foyer | `setpos 896 0 36 0` |
| Lane LIT at the 2048 mark | `setpos 1040 256 36 0` |
| Lane DIM at the 2048 mark | `setpos 1040 0 36 0` |
| Lane DARK at the 2048 mark | `setpos 1040 -256 36 0` |
| Search, dark way behind the sentry | `setpos 96 1100 36 90` |
| Search, post door | `setpos -416 980 36 90` |
| Captain, outside the door | `setpos -736 -320 36 180` |
| Seam, door | `setpos 448 -980 36 270` |
| Seam, the button | `setpos 448 -800 36 0` |

## The bays

**LANES** (east). Three lanes, 192 × 2112, walled apart: LIT (y 256, lights 300 every 256), DIM (y 0,
lights 80), DARK (y −256, no light). The lights start 128 into each lane so little spills round the foyer
into the dark lane's mouth; the 2048 mark is the one most likely to read some of it. One grunt at
x 3088 in each, facing down it. Yellow floor marks at 256, 512, 1024, 1536, 2048 from him (the lane end
nearest the foyer is the 2048 one). The foyer is past every grunt's 2048 sight range. No nodes: an
acquired grunt chases straight down the lane; quickload.

**SEARCH** (north). Squad `post`. The leader (spawnflags 32) at (−448, 1280) faces east, and the member
at (−336, 1376) faces north, so the post door (PW3, south) is behind both. The sentry at (0, 1296) in the
ALCOVE faces north up the U, and the dark way (DW1–DW3, unlit, 64 wide) comes in behind him. The U
(UA, UB, UC) runs about 1000 units from the post to the alcove; nodes every 128 and at the turns, a 4 × 4
grid in the post. The leader is 448 and the member 345 from the sentry, both inside the Disturbance's 512.

**CAPT** (west). Squad `capt`. Room 768², dim (80). The door is in the south-east corner (from W3). A
full-height pillar 128 inside the door hides it from the leader (−1408, 0) and the two on the far wall
(−1472, ±192), all facing east; M1 (−832, 304), north across the room facing south, is the only one with
a line to the door. Crates 48 high: they hide a crouched player and not a standing one. One crate stands
just inside the door, on M1's line. Nodes throughout.

**SEAM** (south). Two grunts at (96, −1152) and (96, −1280), facing east toward the door, unsquadded by
name (they recruit each other). `info_landmark` `lm_bench` at the room's centre and a `trigger_transition`
filling it. The `trigger_changelevel` is use-only (spawnflags 2), fired by the button in S3, 200 back up
the dark corridor and out of their sight. `stealthbench2` is SEAM and S3 again, a dead end, no grunts of
its own, and the same button back, so the player arrives beside the button either way.

## The rows

Report each as pass, fail or a number. A number is the time from first sight to the readout's change,
by stopwatch or capture ([measure, don't assert]).

**A. Lanes**: per lane (LIT, DIM, DARK) × stance (standing still, crouched), at each mark from 2048 in:

| # | Do | Record |
| --- | --- | --- |
| A1 | Step into the lane at the 2048 mark and hold | Time to Noticed (amber), time to Spotted (red), or "never" in 20 s |
| A2 | Same at 1536, 1024, 512, 256 | Same |
| A3 | Walk in from 2048 crouched, steadily | The mark at which he turns |
| A4 | Fire a shot in DARK at 1024 | Fill jumps for about a second (the muzzle flash) |
| A5 | Repeat one DARK row with Nightfall bought | Times roughly halve against A1–A2 |

The question A answers: does the dark feel like cover, and is the lit lane's near end fair?

**B. Search**: from the dark way, the sentry unaware:

| # | Do | Expect |
| --- | --- | --- |
| B1 | Kill the sentry with the silenced pistol or a backstab | `kill: hgrunt, 0 wit, Disturbance`; the leader sends the member (`search: hgrunt -> hgrunt`) |
| B2 | Watch the member (`debug_invisible 1`) | He walks the U on nodes, stops short of the body, says the no-sign line, walks back to his Post |
| B3 | B1 with Silent Kill bought | No Disturbance; nobody comes |
| B4 | From the post door, headshot the leader first | Squad dissolves; the member and the sentry are loners |
| B5 | Then kill the sentry from the dark way | The member goes to the body himself (C7's rule, round corners this time) |

**C. Captain**: from the door, crouched behind the crate:

| # | Do | Expect |
| --- | --- | --- |
| C1 | Stand up in M1's view until amber, then crouch | `captain: … leader lifts 3`; the leader says "stay alert"; every member's meter at 0.35 |
| C2 | Quickload; go round the pillar crouched, headshot the leader | Squad dissolves (`loner` in the readout) |
| C3 | Then stand in front of one member | Only he turns hostile; the others stay calm until they see you themselves |
| C4 | Let them acquire with the leader alive | A real fight with cover and flanking on nodes (never seen on topmap) |

**D. Seam (5g)**: from the door:

| # | Do | Expect |
| --- | --- | --- |
| D1 | Stand in their view to amber, step back, press the button | In `stealthbench2` both meters read 0, both IDLE |
| D2 | Quickload; silenced pistol on one from the door, so the other witnesses; step back before red; press | The witness arrives at 0, floor 0, IDLE (not ALERT) |
| D3 | Press the button back | The same two arrive back in `stealthbench` calm; none duplicated |
| D4 | Quicksave and quickload with a primed grunt, no transition | The meter is unchanged (a quickload calms no one) |

