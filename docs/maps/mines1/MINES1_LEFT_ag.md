# mines1 — the work left — agent detail

The human summary is [MINES1_LEFT.md](MINES1_LEFT.md). This file holds the detail agents and tools work from.

Started 2026-12-03, after the airlock seam was walked and committed (`dc69651`). [MINES1.md](MINES1.md)
and [MINES1_ag.md](MINES1_ag.md) stay the record of what each room is and why; this file is the queue.
A row closes when Andrei says so, and is then struck through with the date, not deleted.

Marked **S** are the agent's suggestions, offered 2026-12-03 and not yet agreed. Andrei's own go under
his heading at the end, in his words. Sizes: **S** an entity edit or a few brushes, **M** a session,
**L** more than one.

## The chapter plays through — suggested first

Since the world grill (2026-12-02) `mines1` is where chapter 1 starts and ends: in suited, out with the
Sample handed in. Today the way in works; nothing after the return does.

| # | Item | Why | Size | From |
| --- | --- | --- | --- | --- |
| 1 | **The way back in from `dark1`**: the planks on the old gate as a wood `func_breakable` that opens `old_gate`, breakable only from behind | `cl_old` lands the player behind the gate, and there is no `func_breakable` in the map: the chapter dead-ends there | S | S |
| 2 | **The explosives room**: where the player takes the satchels for `mines2`'s face. The magazine (`MAGAZINE`, mesh gate locked for good) is the obvious room | `mines2`'s blast needs satchels from here (MINES2_ag.md, *The blast*); there are none in the map | M | S |
| 3 | **The hand-in**: the lab's hoist sequence, the Sample in the container, the technicians' lines, the push up the pipe, the experiment on a monitor | The chapter's end beat (WORLD, step 5; MINES1_ag.md *Create hoist machine*, session 5) | L | S |
| 4 | **The end**: after the hand-in, the cage button (`ride_ok`) takes the player up, then the end text | There is no end: no `game_end`, no end text in the map | S | S |
| 5 | **How the player is suited**: the world grill has them arrive suited from the gate map; today they pick up the suit here, and the airlock opens on it | Decide whether the pickup stays as the stand-in until the gate map exists, or goes now | decision | S |
| 6 | **MINES1.md's *Sequence* rewritten** to the chapter as it now runs | It still reads the old cold open (in through the dry, out with the kit handed in) | S | S |

## Small, from the walk of 2026-12-03

| # | Item | Why | Size | From |
| --- | --- | --- | --- | --- |
| 7 | The cycle button flush on the wall: its back is at y −122, the wall at −128 | It floats; `mines2` copies it as it is | S | S |
| 8 | The hiss and the two lamp housings, made for the airlock | Steam and bare glows stand in ([ART_DEBT.md](../../debt/ART_DEBT.md), *The airlock's cycle*) | M | S |
| 9 | A Prompt on the cycle button (*Cycle airlock*) | The Prompt-on-everything rule; nothing says what the button does | S | S |
| 10 | The guard's line after the suit | `guard_trig` plays `BA_WAIT` once, suited or not; the REFUGE row wants a second line once the suit is on | S | S |
| 11 | `mines2`'s airlock stops cycling after the quake | The way home is shut in the story, open in the map | S | S |
| 12 | The two Illegal Brushes (the turntable valve's `func_rot_button` and a `func_rotating`) | One brush each with an edge and no face; CSG skips the face | S | S |

## From the recorded walk of 2026-12-03

Read from `2026-12-03 21-23.mkv` (mines1 is 0:00–2:05). The dark rooms (0:48, the climb at 1:00–1:09,
the suit room at 1:12–1:21) are row 14's; the cycle button's Prompt is row 9.

| # | Item | Why | Size | From |
| --- | --- | --- | --- | --- |
| 18 | The cage ride: shorten it, or give it something to pass (open sides, a level going by, the landing's lights coming up) | About 20 s of looking at the grating | S | S |
| 19 | The ledge over the pit: a rail or a clip along its edge, unless the drop is meant as a route | The walk dropped from it into the pit for 33 damage (1:48–1:52) | S | S |
| 20 | The sump's water: green today; amber like `mines2`'s pump room, or kept green as the mine before the node | The node's gradient starts with an amber glint in `mines2` | decision | S |
| 21 | The Crew's talk trips `ASSERT(pszSentence != nullptr)` on screen (`dlls/subs.cpp:445`): drop the assert, as the null check under it already returns | `CCrew::TalkInit` nulls the sentence groups by design; seen at 0:30, 0:57 and at `mines2`'s face | S | S |

## People

| # | Item | Why | Size | From |
| --- | --- | --- | --- | --- |
| 13 | **The Crew in place of the stand-ins**: the five Barneys to `monster_security`, the seven scientists and two technicians sorted, the miners kept; the game-over trigger on `air_guard`, `dry_guard` and `lab_tech` | Grilled 2026-09-24 (MINES1_ag.md, *The cast*), classes built since; the map still has stock monsters | M | S |

## The look

| # | Item | Why | Size | From |
| --- | --- | --- | --- | --- |
| 14 | **Lamps on a cable**, every working light from a lamp the player can see, as in `mines2` | `mines2` is lit that way since 2026-12-02 and walked well; `mines1` has 51 bare `light`s | M | S |
| 15 | **The textures to the theme**: the modern elite mine in `mn_` textures; `OUT_RK3` and `OUT_GRVL1` out | [TEXTURE_THEME.md](../TEXTURE_THEME.md); the two maps meet at the airlock and should read as one mine | M | S |
| 16 | **The loco and wagons rescaled** to gauge 36 | The track went to 36 on 2026-12-04 (the trial's rails carried in, `mines1_track.map` discarded); the loco and wagons are still sized for 96 | M | S |
| 17 | **Rock sculpting**, the cage landing first, then the yard | Item 8 of the 2026-10-02 list; sessions 16–17 | L | 2026-10-02 |

## The rooms still unshaped

The sessions table in [MINES1_ag.md](MINES1_ag.md#the-sessions--scheduled-2026-10-02-1-and-2-done) holds them,
each with what Andrei builds and what the agent does. Still open: **3–4** the dry (the elite miners' room
since the world grill), **5** the lab and the hoist (row 3 above), **7** the lamp room, the bin, the
processing door, **8** the old way and the magazine (rows 1 and 2), **9** the haulage and the wagons,
**10** the garage and the drill, **11** the bit shop and electrical, **12** the water, **13** the medical
bay and the stairwell, **14** tier 2's rooms, **15** the ledge and the bridge, **18** the cage, **19** the
rails and the turntable.

## Open decisions

- The fan room and the ventilation: the airlock now has a cycle, so an auxiliary fan and a duct over the
  inner door would give the room its job, or the room goes.
- Where train control sits on the floor; the medic, or nobody; the lamp helmet; lift 2's place.

## Andrei's

| # | Item | Why | Size |
| --- | --- | --- | --- |
| | | | |
