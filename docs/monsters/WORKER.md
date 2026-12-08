# The worker

`models/worker.mdl`: the ordinary miner of the Crew, built 2026-12-06 in the agent's lane under Andrei's
steer, and now the body of `monster_miner` and `monster_construction` in place of Ivan. Navy hoodie under
grey-green bib overalls, our black helmet with the cap lamp and the chip, the battery at the back, gloves and
rubber boots; the scientist Slick's head, weathered. Barney's skeleton and jaw. In mines1 and mines2.

## Action points

- See the athletic body in game in mines2 (v3l: the dark work shirt, the darker overalls, the worn bib
  and braces, smaller worn gloves half-clenched, the helmet closed underneath, the belt tools and the
  random third tool): installed with the server DLL, not yet seen. Watch the mouth when he talks (its
  pivot moved further from the jaw when the head went back), the crotch and knees in the walk, the head
  following you, Barney's run on his body.
- Watch the trouser folds at the knees and over the boots: sharp facets there may fight the texture (not
  urgent, Andrei).
- The beard: minor issues, not urgent (Andrei).
- The lamp: its own small texture, fullbright, so it glows in the dark.
- The hoodie: drawstrings and a darker hood lining.
- The helmet's look: Andrei decides (the blue stripe was "not it").
- The pickaxe in hand: a `p_pickaxe` third-person model, from `w_pickaxe`, for him and the player (the
  player still shows `p_crowbar`). Moved here from the pickaxe's ART_DEBT entry (2026-12-09).
- His own run (carrying the pickaxe) and dig; the dig needs the zombie's `attack1`/`attack2` decompiled (Andrei's job).
- The shelved kit: hammer, self-rescuer, respirator.
- Move the build scripts from `hl-materials\models\agent\worker\live\` into `hl-tools/model/agent/` with README rows.

## Agreed

- He replaces the maddened's body for the Crew miner; the hostile `monster_maddened` stays Ivan for now.
- Athletic, not stocky (2026-12-06, overriding the grill): a V of broad shoulders and back over a narrow,
  belted waist, a thicker neck, the hoodie fitted and its sleeves pushed up to bare forearms.
- Built detailed, then reduced to the budget, the way Valve's lower-detail models were made; HL2 Barney is
  the shape reference, studied and never shipped. Replaces "the game mesh directly, one part per pass".
- The profile matches HL2 Barney's: the chest no further forward than the bib needs, the head over the neck.
- Crisp, not round: hard edges on the belt, bib, pocket, gloves and boots; flat-planed leather gloves with
  fingers and a slim cuff; boots with a sole edge and a flat toe cap. "Looks quite good" (2026-12-06).
- A whole stock head (Slick) rather than a face mask on our own skull: Valve's ears, hair and back of the head.
- Trousers over the boots; braces modelled, part of the overalls.
- A dark work shirt, not a hoodie (2026-12-06); the overalls darker; everything worn and dirty.
- One half-clenched hand for both rest and a tool; a second hand only if a tool looks wrong in it.
- On every belt: a self-rescuer, a hammer, a pouch with pliers. A wrench, a tape measure or a knife is a
  variant (the "tool" submodel), one or none per worker, picked at random. The knife is strapped to his
  right thigh, not the belt.
- "90% ready to be delivered" (2026-12-06).
- The walk: leaned and heavy but not a zombie: arms hang under the shoulders, the leg straightens at each heel strike.
- Until his own exist, Barney's sequences stand in for everything but the idle and the walk.

Detail for agents: [WORKER_ag.md](WORKER_ag.md).
