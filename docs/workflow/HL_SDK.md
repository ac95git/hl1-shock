# The Half-Life SDK resources

Valve's official Half-Life SDK 2.3, installed through Steam at
`D:\GameLibrary\steam\steamapps\common\Half-Life SDK`, is the mod's reference library for tools and cut
content: Valve's own model sources (QC, SMDs, textures) for the cut monsters and for many that shipped,
plus the compilers, Hammer and Valve's design docs. Half-Life: Decay's folder is a second source, with
compiled models only.

## Action points

- A reading pass over Valve's `*.doc` files — none read yet. First: `PlayerPhysics.doc` (the prediction
  problem), `NetworkEntity.doc` (new state to the client), "Modeling for Half-Life.doc" (the model loop).
  What is useful goes in the doc for its area, with a pointer back here.
- Check the `Skeleton`, `Sphere`, `Turret` and `charger` monster sources.
- Verify Decay's `sound/ambience/alienflyby2.wav` as the alien flyer's sound.

## Agreed

- The SDK folder is read-only. What the mod takes from it is copied to `D:\Projects\halflife\hl-materials` or into
  the repo first.
- **Look here before asking for a decompile.** An SDK source is Valve's original, with the original
  sequence names, events and controllers.
- These are the sources as Valve left them, not necessarily what built the shipped `.mdl`: compare the
  QC with `mdlinfo.py` on the shipped model before relying on a detail.
- The SDK's map tools and Hammer are superseded: maps are built with VHLT in J.A.C.K.
- The SDK's `sprgen` is not used; sprites go through the repo's own `hl-tools/sprite/`.
- Decay holds no sources: a model from it needs a Crowbar decompile before it can gain sequences, and
  its AI is written new (the port's code ships only as a DLL).

Detail for agents and the workflow: [HL_SDK_ag.md](HL_SDK_ag.md).
