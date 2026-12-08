# 2D Sprite Workflow

How the mod's HUD sprites are designed, built, reviewed and shipped. An icon comes from a Python script
that draws it, or from a greyscale PNG Andrei draws by hand; either way the pipeline turns it into `.spr`
files at every resolution bucket and the lines of a generated `hud.txt`. The Inventory Grid's Icons are a
separate kind: full-colour renders of each thing's world model. The Health Syringe is the worked example.

## Action points

- The Concealment eye: still to make, as a suit readout (flat glyph drawn as light).
- The Skill Tree's node icons: one fixed size at every bucket (64, fitted by the tree), every icon told
  from every other at 20 pixels, reviewed together on one sheet — open in ART_DEBT, the node-icons entry.

## Agreed

- The art is code or a hand-drawn PNG. An icon is changed by editing its script or its drawing and
  re-running, never by editing the `.spr`.
- A hand-drawn icon is one PNG, **greyscale on black**, about sixteen times its largest shipped size,
  at `D:\Projects\halflife\hl-materials\sprites\src\<name>.png`, named as its `hud.txt` name (or the weapon's
  classname). That folder is Andrei's: no script or agent writes there.
- The drawing's rules are the engine's: draw the highlights, not the outlines (black is transparent);
  no alpha; judge the 20-pixel version first, and make the part that names the thing heavier than in life.
- HUD sprites, Skill Tree icons and weapon selection sprites are one family: additive greyscale, coloured
  by code at draw time.
- Every HUD icon ships at all four buckets (320, 640, 1280, 2560).
- `sprites/hud.txt` is generated from `sprites/hud_additions.txt` and never hand-edited.
- The repo's `sprites/` is the source of truth; `hud.txt`, `top/*.spr` and `inv/*.spr` are copied to
  `topmod/sprites/` by hand in the same sitting as the change.
- A new HUD icon joins one of the two stock families: item icons (shaded greyscale objects, three-quarter
  view) or suit readouts (flat glyphs with a soft glow).
- Inventory Icons are renders of the world model, full colour, untinted, one size, found by classname
  under `sprites/inv/`; a missing one is not an error.
- Every icon is verified in game before committing, with its ART_DEBT entry updated in the same commit.

Detail for agents and the workflow: [SPRITE_WORKFLOW_ag.md](SPRITE_WORKFLOW_ag.md).
