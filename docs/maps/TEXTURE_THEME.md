# The mine's texture theme

Grilled with Andrei on 2026-12-02, after the second sketch of `mines2` showed the vibe emerging — rock,
steel, mesh and water sitting well together — and the track and the floor not. This doc is the
palette, the slots and the rules every texture of the mine answers to, the painted ones Andrei will
make as much as the placeholders derived now. Placeholders come first so the palette can be judged in
game; his painted versions replace them slot by slot under the same names, tracked in
[ART_DEBT.md](../debt/ART_DEBT.md).

## Scope

**The whole mine:** `mines1`, `mines2` and the dark map after it, one palette. Placed in two stages:
`mines2` takes the placeholders now; `mines1`'s rock (`-0OUT_RK5`, brightness 68, red) is off the
palette and moves onto it when `mines1` is next opened.

**The mines are a society** — Andrei, 2026-12-02, in the spirit of *Metro 2033*. The theme will carry
the signs of the people in it: workers and those passing through, the work they do, their furniture and
what they build. That is a grill of its own, not yet held; see *Open* below.

## The palette

**The anchor is the rock, `-0TNNL_RCK1`**: brightness 44, mean colour 54 / 40 / 36, a dark warm brown.
Walls and roofs both take it (since strip 6: `-0OUT_RK3` on the roofs was too far from it).

**The rule.**

- **The base band: brightness 30 to 55**, warm brown, desaturated. Everything of the mine sits in it.
- **The exceptions**, the only things that may leave it: the modern rail's polished head; the crystals;
  light sources and their props; man-made marks that must be seen (paint, signs — set at the society
  grill).
- **No cold hues** (grey-green, blue) on large surfaces. The mesh is the one exception: small, and seen
  through.
- **Every new entry is weighed first**: base or exception, and why, written in the table below before
  the texture is made.

`hl-tools/map/themetex.py` derives the placeholders and checks the rule: it prints each texture's
brightness and mean colour and flags any outside its slot's range.

Brightness is the mean of 0.3 R + 0.59 G + 0.11 B over the full-size mip.

## Names

**Every texture of the mod carries its family's prefix**, after any engine prefix (`+0`, `-0`, `{`, `!`),
in 15 characters or fewer: `mn_` the mine (rock, track, steel, timber, trusses), `lb_` the lab and the
station (the recoloured computer panels). A new family gets a new prefix, written here. Andrei's painted
version of a slot keeps the slot's name, so a map never notices the swap.

## Two eras

The track and the supports come in two variants (Andrei, 2026-12-02):

- **Modern** — where the line is busy or important: dark steel sets, creosoted sleepers, clean grey
  ballast, rails with a polished head that catches the lamps.
- **Old** — left from the old days: timber sets, dry cracked sleepers, ballast gone to mud, rails rusted
  dull. Nothing on an old line shines.

The generator picks them with `era=modern|old`, separately on a room (its supports) and on a track (its
rails, sleepers, ballast), so an old drift can carry a relaid line and a modern one a dead stretch.
Modern is the default. **mines2 is modern throughout**, with one old line: `OLD`, a severed stub from
B's mouth into the caved drift, the cut where the main line was relaid. The dark map is the old era's
home.

## The slots

Brightness targets; the placeholder's source, recoloured onto the palette by `themetex.py`.

| Slot | Name | Era | Band | Target | Source | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Rock | `-0TNNL_RCK1` | both | base | 44 | valve, as is | the anchor |
| Fault rock | `mn_fault` | both | base | 28 | `-0TNNL_RCK1` darkened | was `faultrock` |
| Floor, gravel | `-0mn_floor` … `-2mn_floor` | both | base | 50 | `-0OUT_GRVL1` … `-2` | a shade over the walls so the floor catches the lamps; the random tiling kept |
| Floor, ground rock | `-0mn_ground` … `-2mn_ground` | both | base | 46 | `-0TNNL_RCK1` … `-2` | painted by hand over the gravel where bare rock breaks through |
| Ballast | `mn_ballast` | modern | base | 40 | `OUT_GRAVEL`, warmed | coarser and greyer than the floor: a built bed |
| Ballast | `mn_ballast_old` | old | base | 45 | `OUT_GRAVEL`, toward the floor | gone to mud |
| Sleeper | `mn_sleeper` | modern | base | 30 | `TRRM_WOOD` | creosoted, near black: dark bars on a lighter bed |
| Sleeper | `mn_sleeper_old` | old | base | 45 | `TRRM_WOOD` | dry, grey-brown, cracked |
| Rail head | `mn_railhead` | modern | **exception** | 105 | `STEEL`, lightened | the polished running surface: the two lines that read as track from afar |
| Rail head | `mn_railhd_old` | old | base | 50 | `C2A3RUSTDOOR1` | dull rust |
| Rail web and foot | `mn_railside` | modern | base | 45 | `C2A3RUSTDOOR1` | dark brown rust |
| Rail web and foot | `mn_railsd_old` | old | base | 50 | `C2A3RUSTDOOR1` | orange-brown rust, blotched |
| Steel sets | `mn_steel` | modern | base | 38 | valve `STEEL`, darkened | was `steelset`; like mines1's `{truss_dark`, no rust |
| Clamps, plates, bolts | `mn_clamp` | modern | base | 63 | valve `STEEL` | was `steelclamp` |
| Timber sets | `mn_timber` | old | base | 50 | `OUT_WD` | posts and a cap; old drifts only |
| Mesh | `{mn_mesh` | both | **exception** (cold) | — | drawn | was `{minemesh`; small and seen through |
| Trusses | `{mn_truss_dk`, `{mn_truss_bk`, `{mn_truss_xbk` | — | base | — | mines1's | were `{truss_dark`, `{truss_black`, `{truss_blackest` |

### The node and the front — grilled 2026-12-02 for `mines2`

Weighed before they are made, as the rule asks. Names are proposals; none exists yet.

| Slot | Name | Band | Note |
| --- | --- | --- | --- |
| Rock with veins, light / heavy | `-0mn_vein1`, `-0mn_vein2` | **exception** (crystal) | the rock with amber veins; the cheap ground of the gradient, laid ever denser toward the face; emits through `light_surface` like `CRYS_3A`; the veins carry a direction, aligned toward the face |
| Rock, slightly converted | `mn_conv1` | base, toward amber | the rock smoothing, glassy, Xen's organic patterns starting |
| Rock, fully converted | `mn_conv2` | **exception (the front)** | Xen's organic surface with crystal set in it: the chamber |
| Flesh with amber capillaries | `mn_flesh_cap` | **exception (the front)** | the junction: light running from the crystal into the tissue |
| Crystal base in tissue | `mn_crys_root` | **exception (the front)** | where a crystal's foot is wrapped |
| Rock with organic patches | `mn_patch` | **exception (the front)**, small | the first patches, around a cluster |
| Burnt patch | `mn_burnt` | base | where the militia burned a growth back |
| Blast mark | `mn_blastmark` | **exception** (a must-see mark) | paint on rock that can be blown: the secrets system |

**Settled in `mines2`'s passes the same day:** the xenified rock is **`XENO_14`, one texture for every
xenified zone** (`mn_conv1`/`mn_conv2` above become that); a zone that loses the Xen back to rock needs
transition textures between `XENO_14` and the rock, still to make. The crystal rock is
**`-0mn_crysrock`**, the rock warmed to amber with **no streaks** (the vein slots are dropped: the crystal
is props). Flora grows on **`XENO_MUC1A`** (`mn_patch` above). The mineable crystal is **`mn_crys_ore`**,
`CRYS_3A` lifted and warmed, brighter than the props' `CRYS_3A`. All derived by `themetex.py`.

**The front is a new exception: Xen's own organic hues**, cold and large, allowed only where the front has
won — from the first patch at `mines2`'s −128 to the chamber, and on in the dark map. It follows
Half-Life's Xen textures; **the crystal is the skeleton and the flesh grows on it**, so every organic
surface touches crystal and the junction textures carry the amber into it.

The lab family, renamed only: the computer panels `blu_`, `drd_`, `grn_`, `lbl_`, `pur_comp9*` become
`lb_<colour>_cmp9*` (with their `+0`…`+2` frames).

## Open

- **The society's slots and props.** The grill was held on 2026-12-02 and became the world as a whole
  (`docs/design/WORLD.md`, kept local): each map of the first chapter has a role and its signs of people —
  `mines1` order and privilege (the suit room, the quota scale and lift, company posters), `mines2` the
  working crew (tools, the quota board, a break corner, hand-written signs, a militia guard post), the
  dark map what was left behind (runaways' camps, the shrine, charges, old warnings). The Hazard Course,
  above, is the one place off this palette. Next: weigh each as base or exception and add its slot.
- **mines1's rock** onto the palette, when mines1 is next opened.
- **Timber sets and steel in the small drifts**: both in the backlog until a set fits a tight drift.
- **Andrei's painted versions**, slot by slot; floor and rails first.
