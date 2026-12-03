# The mine's texture theme

The palette, the names and the rules every texture of the mine answers to: `mines1`, `mines2` and the
dark map after them. Placeholders are derived now by `hl-tools/map/themetex.py` so the palette can be
judged in game; Andrei's painted versions replace them slot by slot under the same names, tracked in
[ART_DEBT.md](../debt/ART_DEBT.md). `mines2` is on the palette; `mines1` is not yet.

## Action points

- `mines1`'s rock (`-0OUT_RK5`, red and too bright) onto the palette when `mines1` is next opened.
- The society's slots and props: weigh each map's signs of people as base or exception and add its slot ([Open](TEXTURE_THEME_ag.md#open)).
- Transition textures between `XENO_14` and the rock, for a zone that loses the Xen back to rock.
- Timber sets and steel that fit a tight drift (in the backlog).
- Andrei's painted versions, slot by slot; floor and rails first.

## Agreed

- One palette for the whole mine.
- The anchor is the rock, `-0TNNL_RCK1`, on walls and roofs.
- The base band is brightness 30 to 55, warm brown, desaturated; everything of the mine sits in it.
- Only these leave the band: the modern rail's polished head, the crystals, light sources and their props, man-made marks that must be seen.
- No cold hues on large surfaces; the mesh is the one exception, small and seen through.
- The front is an exception too: Xen's own organic hues, only where the front has won, from `mines2`'s −128 on.
- The crystal is the skeleton and the flesh grows on it: every organic surface touches crystal.
- Every new texture is weighed first, base or exception and why, in the slots table before it is made.
- Every mod texture carries its family's prefix after any engine prefix, in 15 characters or fewer: `mn_` the mine, `lb_` the lab and station; a new family gets a new prefix.
- A painted version keeps its slot's name, so a map never notices the swap.
- Track and supports come in two eras, modern and old; modern is the default.
- `mines2` is modern throughout but for one old line; the dark map is the old era's home.
- Every xenified zone takes `XENO_14`; the crystal rock is `-0mn_crysrock`, no streaks; flora grows on `XENO_MUC1A`; the mineable crystal is `mn_crys_ore`, brighter than the props.

Detail for agents and the workflow: [TEXTURE_THEME_ag.md](TEXTURE_THEME_ag.md).
