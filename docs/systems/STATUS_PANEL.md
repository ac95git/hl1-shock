# The Status page — the suit's Modules and the build's numbers

The Inventory Panel's third tab. It answers what the player can do (the Modules found, as fixed Slots on
a doll of the suit) and how strong the build is now (the final numbers). Built 2026-09-16 as
`CStatusView` (`cl_dll/vgui_status.cpp`); what exists is in
[PILLARS pillar 5](../design/PILLARS_ag.md#5-inventory-management). Rects and HUD sprites stand in for the art.

## Action points

- The leg Slot: when the double jump Module is built, give it a row in `module_defs.h`, a glyph and a tooltip naming the jump key. Until then it draws empty.
- The Hook: when it is designed, decide whether it gets a sixth Slot or none.
- Art ([ART_DEBT.md](../debt/ART_DEBT_ag.md#the-status-page--suit-silhouette-and-module-glyphs)): the suit silhouette behind the Slots, and four Module glyphs (eye, wind, shield, hive).

## Agreed

- Five fixed Slots: Head Night Vision, Body Dash, Left arm Pulse, Right arm the Alien Module, Legs the double jump. Nothing is dragged; swappable Slots are rejected for now.
- An empty Slot is a dim, unlabelled frame with no tooltip; a filled one shows the glyph in the suit colour.
- A filled Slot's tooltip: name, bound key (looked up live), one sentence. No live readiness on this page.
- A Slot fills when its Module's gate opens.
- Chrome only, no circuit theme. Doll on the left, stats on the right, one screen, no scroll.
- A stat gets a line if the tree increments it often (every road stat) or it is a protection stat. Situational bonuses never get a line and are not folded into a number.
- Every number is the real final value, everything always-on folded in. An untouched multiplier reads x1.00.
- Bigger is better: resistances and Concealment are percents, not multipliers.
- Module stat lines stay hidden until their Module is found; the block until the first is.
- The server computes the numbers and sends them; the client never copies the formulas.
- Multipliers print as ASCII `x1.73`; the left arm is on the screen's left.

Detail for agents and the workflow: [STATUS_PANEL_ag.md](STATUS_PANEL_ag.md).
