# The worker

`models/worker.mdl`: the ordinary miner of the Crew, built 2026-12-06 in the agent's lane under Andrei's
steer, and now the body of `monster_miner` and `monster_construction` in place of Ivan. Navy hoodie under
grey-green bib overalls, our black helmet with the cap lamp and the chip, the battery at the back, gloves and
rubber boots; the scientist Slick's head, weathered. Barney's skeleton and jaw. In mines1 and mines2.

## Action points

- See him in game in mines2: the mouth when he talks, the head following you, Barney's run on his body.
- The beard: minor issues, not urgent (Andrei).
- The lamp: its own small texture, fullbright, so it glows in the dark.
- The hoodie: drawstrings and a darker hood lining.
- The helmet's look: Andrei decides (the blue stripe was "not it").
- His own run (carrying the pickaxe) and dig; the dig needs the zombie's `attack1`/`attack2` decompiled (Andrei's job).
- The shelved kit: hammer, self-rescuer, respirator.
- Move the build scripts from `hl-materials\models\agent\worker\live\` into `hl-tools/model/agent/` with README rows.

## Agreed

- He replaces the maddened's body for the Crew miner; the hostile `monster_maddened` stays Ivan for now.
- No sculpt step: the agent builds the game mesh directly, one part per pass, judged from a shot.
- A whole stock head (Slick) rather than a face mask on our own skull: Valve's ears, hair and back of the head.
- Trousers over the boots; braces modelled, part of the overalls.
- The walk: leaned and heavy but not a zombie: arms hang under the shoulders, the leg straightens at each heel strike.
- Until his own exist, Barney's sequences stand in for everything but the idle and the walk.

Detail for agents: [WORKER_ag.md](WORKER_ag.md).
