# The proving map — level design and build plan

The level that answered [MAP_BRIEF.md](../workflow/MAP_BRIEF_ag.md#tier-2--the-proving-map): one indoor
facility on two floors, walked as a loop through a hub crossed twice, with three optional spaces at
rising discovery cost. Tested and closed on 2026-09-15 as a showcase of coworking on a map: the agent
generated the greybox from a written spec, Andrei edited it in J.A.C.K., and the map loop was proven end
to end. It is kept as a record of the rooms and as the reference for GoldSrc unit sizes and editor rules.
`maps/proving.map` in the repo, compiled to `topmod/maps/proving.bsp`.

## Action points

None. The map is closed and [the economy test](PROVING_MAP_ag.md#the-test-when-it-is-built) will not
be run.

## Agreed

- `topmap` is the default test map.
- The Skill Point economy is not an open question ([PILLARS](../design/PILLARS_ag.md#the-economy)).
- The greybox script is never re-run: the `.map` is edited in J.A.C.K. and exported before each commit.
- A map built to test progression needs nothing gated on a Module, on stealth or on a Skill.
- An inventory-pressure test runs with `inv_rows_start 2`, since a 60-Cell Grid will not fill on any honest map.

Detail for agents and the workflow: [PROVING_MAP_ag.md](PROVING_MAP_ag.md).
