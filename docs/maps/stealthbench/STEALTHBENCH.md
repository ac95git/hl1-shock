# stealthbench — the stealth tuning bench

A test map for the perception model ([PERCEPTION.md](../../monsters/PERCEPTION.md)). It has four bays
off one hub, each isolating part of the model so its cvars can be tuned under `debug_schedule 1`. Grilled
2026-12-08. Specs `maps/stealthbench.rooms.txt` and `maps/stealthbench2.rooms.txt`. It is thrown away
once the numbers are tuned. Detail, `setpos` lines and test rows in [_ag](STEALTHBENCH_ag.md).

## Action points

1. Read the plan (`maps/stealthbench.plan.png`, or the Map Planner); pin notes on anything wrong.
2. Generate both `.map`s, compile, walk once for layout.
3. Run the rows in [_ag](STEALTHBENCH_ag.md#the-rows): the lanes first, then the Search, the captain, the seam.
4. Once the guards exist, tune them here.

## Agreed

- A tuning bench, not a gameplay slice: the slice is `dark1`/`dark2`'s job, once the guards are built.
- Four bays: the light lanes, the corner search, the captain's room, the transition pair.
- `monster_human_grunt` throughout.
- Reset by quicksave and quickload; `setpos` lines per bay.
- The light lanes are three walled lanes (lit, dim, dark), a grunt at the far end of each, floor marks by
  distance. Light varies between lanes, distance along one.
- The corner search is a post with the leader and a member, a U of corridor with nodes, and an alcove
  with the sentry facing away from a dark way in. There is a second door into the post.
- The captain's room is dim, with crate cover and a squad of four. Only the member across from the door
  can see it.
- The transition pair is a seam room with two grunts and a button-fired changelevel to
  `stealthbench2`, which is the same room and a button back.
- The hub holds the loadout (crowbar, pistol, silencer, MP5), the suit, the Night Vision Module, 30 Skill
  Points and 3 Reset Tokens.
- The look is the greybox defaults: no props, bare lights.
