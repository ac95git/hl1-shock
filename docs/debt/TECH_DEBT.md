# Technical Debt Register

Known issues in the code, each with acceptance criteria for closing it. Two are open: a Dash readout bug
seen once and not reproduced, and the VGUI draw-order workaround whose cause is still unknown. The rest
are resolved and kept for the hazard or rule they leave behind. Art that needs making is in
[ART_DEBT.md](ART_DEBT.md).

## Action points

- Dash readout repeating across the screen: when it reproduces, run `dash_debug` and paste the output; fix, then delete the command.
- VGUI draw order: find the state leak between VGUI text and `SPR_DrawAdditive`, reset it, and delete the deferral lists.
- Test in game: the deflected-melee fix (no hit-flesh sound on a deflect) and the shared `CDeferredText` collector.
- Watch for monsters stepping into doors that have not finished opening (the accepted cost of the move-wait fix).

## Agreed

- In a VGUI paint, draw every sprite first and every piece of text after, through `CDeferredText`.
- Never scissor a sprite drawn from a VGUI paint; clip by cutting the rect (`SPR_DrawFittedClipped`).
- Damage dealt from inside a `TakeDamage` handler saves and restores `gMultiDamage` around its own nested sequence.
- A new melee site reads `pbLanded` from `CheckTraceHullAttack`; a deflect plays no hit sound and no miss sound.
- The Pulse blocks the damage, not the blow: the shove stays and the view kick is scaled by `pulse_deflect_punch`.
- Button bits 0–15 are full; only `IN_ALT1` and `IN_CANCEL` can be reclaimed, which is why the Pulse and the Matrix hold use impulses.
- Skill state reaches predicted weapon code from `gmsgSkillTree`; predicted tuning cvars go through `CSkillTuning` by name.
- `CrowbarSpeed` stays reserved: a shorter swing cadence makes every swing count as a half-damage follow-up.
- A schedule change clears a monster's move-wait.
- The server owns every Grid position; the client never re-packs the Grid.
- Tooltips are measured with real font metrics, never fixed character widths.

Detail for agents and the workflow: [TECH_DEBT_ag.md](TECH_DEBT_ag.md).
