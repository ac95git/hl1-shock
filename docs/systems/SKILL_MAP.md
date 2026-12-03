# The Skill map — the board, cell by cell

The Skill Tree's 15×15 board, cell by cell: which node sits where, the doors between regions, what each
destination costs from the suit, and the rules the placement follows. It is built — the rows in
`game_shared/skill_defs.h` sit on these cells — and `skill_map.csv` beside this file is the same grid as
data. The rules of the tree are in [SKILL_TREE.md](SKILL_TREE.md), the look in [SKILL_PANEL.md](SKILL_PANEL.md).

## Action points

- Find a new occupant for Pulse Discharge's cell (7,14), empty since the Discharge became innate.
- Gate the Air Dash (0,0) behind the double jump Module: one new `EGate` on its row. Not built.
- Decide whether the Dash Recovery node at (1,0) moves, since behind the Air Dash it waits on the double jump too — [detail](SKILL_MAP_ag.md#prices-from-the-suit).

## Agreed

- Cells are `(col, row)` from 0, top-left origin; the suit at (7,7) is held from the start.
- A node opens from any owned orthogonal neighbour; an empty cell is a wall.
- 154 nodes (153 buyable) against 100 findable points: a thorough player owns about 65%.
- Nine regions of 5×5; corner regions are reached only through their edge neighbours; doors are the listed seam cells.
- A door into a hidden region opens onto blank pads; a door from a hidden node is closed until its Module.
- 1:1 view sizes: 112 px step; nodes of 36 (Stat), 50 (Minor), 62 (Medium), 74 (Major), the suit 92.
- The Major frame means "a big Skill"; a region's end is told by position, not frame.
- A region's Major sits farthest from its entries, in a corner with one or two approaches.
- An entry Skill sits on the road from its door, not on the door cell, except in corner regions.
- Border rows and columns are mostly empty so doors are chosen, not incidental.
- Hidden nodes never sit on a road another Route needs.

Detail for agents and the workflow: [SKILL_MAP_ag.md](SKILL_MAP_ag.md).
