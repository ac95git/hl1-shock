# J.A.C.K. techniques

The editor's own techniques, one per question Andrei has asked, as the keys to press. Each answer is
written as steps for him; the full steps and their traps are in the agent file, one section per question.

## Action points

- Test whether `Ctrl+T` on a world brush plus an existing entity adds the brush to that entity or makes a
  new one — not in the manual, untested.

## Agreed

- **Selecting faces:** only in Surface Properties (`Shift+A`); click a face, `Ctrl`+click for more. The
  ordinary Apply Current Texture (`Shift+T`) paints every face of the brush.
  [Steps](JACK_ag.md#selecting-faces-instead-of-the-whole-brush).
- **Adding vertices:** Vertex Manipulation (`Shift+V`) only moves what exists; new vertices come from
  Split Face (two opposing edges, `Ctrl+F`). A brush stays convex; undo only outside VM.
  [Steps](JACK_ag.md#adding-vertices), [traps](JACK_ag.md#two-things-worth-knowing-before-you-start-dragging).
- **An opening in an existing wall:** never Carve. Split the wall with the Clipping tool (`Shift+X`, mode
  keep both sides) and delete the piece where the hole goes; clone jambs instead when the wall is a bare
  slab. [Steps](JACK_ag.md#putting-a-door-or-any-opening-in-a-wall-that-already-exists).
- **Replacing a brush entity's brushes:** Copy its properties in Object Properties, build the new
  brushes, tie them to the same class, Paste, Apply — then delete the old one, never before.
  [Steps](JACK_ag.md#replacing-the-brushes-of-a-brush-entity-keeping-its-class-and-properties).

Detail for agents and the workflow: [JACK_ag.md](JACK_ag.md).
