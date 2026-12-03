# The Skill panel — the suit's circuit on the suit's screen

The look and behaviour of the Skill Tree's page in the Inventory Panel: the board drawn as the suit's
circuit, every Skill a chip on it, with a gauge strip and a Reset switch above. Presentation only; the
rules are in [SKILL_TREE.md](SKILL_TREE.md). Built 2026-09-15 in `cl_dll/vgui_skilltree.cpp` and
`cl_dll/vgui_inventory.cpp`, with rects and stock HUD sprites standing in for every piece of art.

## Action points

Art, briefed in [ART_DEBT.md](../debt/ART_DEBT_ag.md#the-skill-tree--the-circuit-substrate-traces-and-frames); each replaces a stand-in:
- The substrate: a tiled circuit-board TGA (a drawn grid stands in).
- The frames: one sprite per tier — pad, Minor, Medium, Major chip, the processor, the red keystone (rect chips with drawn pins stand in).
- The icons: monochrome glyphs, one motif per Route (stock HUD sprites stand in).
- The unlock sound (`common/wpn_select.wav` stands in).

## Agreed

- The board is drawn 1:1 on every screen and dragged to pan; never fitted, no zoom.
- Header `HEV MK IV  //  <CODENAME>`, the codename following the Suit Variant worn. The tab stays "Upgrades".
- The chrome follows the suit colour; the board does not — copper, with a faint wash per region and no region labels.
- Nothing is printed on a node. The tooltip is name and effect only.
- Frames are tinted by state: white held, gold available, grey locked.
- A hidden region shows as blank pads; hovering one reads `No signal`, never the Module's name.
- The Reset is a two-click switch: arm, then confirm, any other click disarms.
- Skill Points show as two digits (0–99); Reset Tokens as pips, never a number.
- One unlock sound for every node; hover and pan are silent.

Detail for agents and the workflow: [SKILL_PANEL_ag.md](SKILL_PANEL_ag.md).
