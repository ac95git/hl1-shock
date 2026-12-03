# mines1 — the Pit Bottom

The campaign's first map: the foot of the shaft, built into a worked-out salt chamber on three tiers,
the yard on the floor and two terraces above it, the cage descending through the void. Since the world
grill it is the modern elite mine, the gate to the deep, where chapter 1 starts and ends. Andrei has
edited it by hand, so the `.map` is the source and nothing is regenerated. The airlock seam into
`mines2` was built and walked on 2026-12-03; most rooms are still unshaped, and the work left is queued
in [MINES1_LEFT.md](MINES1_LEFT.md).

## Action points

The queue is [MINES1_LEFT.md](MINES1_LEFT.md). Open here and not in it:

- Session 2's leftovers on tier 2: a seam of half-cells with holes at x −896..−832, room C's front, the three lights left in the rock ([sessions](MINES1_ag.md#the-sessions--scheduled-2026-10-02-1-and-2-done)).
- The turntable, not yet tried: driving, carrying, the roads, the gates, the alarm under a moving loco.
- The two loaded wagons on the second line, left for Andrei (the loco passes through them).
- The main line from x 1122 on to the portal door and into the haulage drift.
- Remove the old garage road at x 720..816 and its gate if no road uses it.
- The bin and the belt: vanilla references first, then the build in J.A.C.K.
- The hoist: the machine and its pipe as craft; whether the player holds a tube or the container supplies it.
- The steel, proposed and not built: the cage headframe, the lift tower, the two bridges' legs and rods.
- Offered, not taken: roof bolts and mesh where people work, salt pillars in the yard, steel arch sets in the drifts; the bridge slabs as `func_detail`.
- The fan room and ventilation: drawn, not decided.
- RAD has not been run on the map.

## Agreed

- The modern elite mine: order, inventory, the quota scale and lift, company posters; security, technicians and elite miners in suits.
- The player arrives suited by the cage from the map before (the mine gate, where the suit room is).
- The dry becomes the elite miners' room, the lockers kept.
- The chapter ends here: the Sample handed in at the lab's hoist under security's eyes, the experiment watched on a monitor, then the cage up.
- A new room: the explosives room, where the player takes the satchels for `mines2`'s face.
- All gates are hard: the inner air door on the suit, the outer only once the inner has shut, the old-workings gate from behind only, the cage after the hand-in.
- The seam with `mines2` is the airlock: the player stands sealed between both doors while a ventilation cycle runs across the level change.
- The cycle runs both ways, any number of times, by a button, never a walk-in trigger.
- `TRANSIT` is cut to rock; the outer door stays shut in `mines1`.
- `mines1` is the one source of the airlock; `mines2` copies it on every regeneration.
- The inner door opens when the suit goes on; there is no call button.
- No decontamination; the airlock is a mine's ventilation lock.
- `mines1` shows extraction only: only the crystals are worth anything, no waste, the ore leaves on a belt to *Residue Processing*, the next map, not built.
- The hoist is in the lab, and the lab opens: the Heart goes in a container on the bench, rides a tiny conveyor into the hoist, and goes up.
- The loco moves only when the player drives it or a script starts it.
- The turntable turns one stop per use, always anticlockwise; small wagon turntables are allowed.
- Steel carries machines and people only; the rock holds itself up.
- Each room's final version is the Fix column of the rooms table, [Fix rooms](MINES1_ag.md#fix-rooms).
- The Crew in the map: Barneys `monster_security`, the lab's `monster_technician`, `monster_construction` in the garage once it exists, the rest `monster_miner`; the three who gate the sequence carry a game-over trigger on death.
- Lights are never named; the airlock doors are; a door that opens on touch stays unnamed.

Detail for agents and the workflow: [MINES1_ag.md](MINES1_ag.md).
