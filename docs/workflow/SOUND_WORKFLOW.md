# Sound Workflow

How the mod's sounds are made, converted, reviewed and shipped. Andrei makes a sound in FL Studio and
exports it to the hand-made tier; `hl-tools/sound/convert.py` turns it into what the engine plays and
writes the repo's `sound/`; it is copied to the install and judged in game, in the sequence it plays in.
The pipeline is built, but no real sound has been through it yet — the converter was tested on a
synthetic burst only.

## Action points

- First sounds through the pipeline: the Panthereye's growl, then the Pulse set (ART_DEBT entries).
- Sentences for a new voice (the friendly slave's English): cut the samples and write the
  `sentences.txt` entries — the converter handles only the samples.

## Agreed

- The hand-made tier is `D:\Projects\halflife\hl-materials\sounds\src\<engine path>`; nothing writes there but
  Andrei, and the converter refuses to.
- The path under the tier is the engine path; the export may be any format FL Studio writes, and what
  ships is always `sound/<path>.wav`.
- The FL Studio project stays his; the export is the source; the repo holds the converted file.
- Converter defaults: mono, 16-bit, 22050 Hz, leading silence trimmed, peak normalised to one level
  for the whole set. Trailing silence is kept.
- A sound is judged in the sequence it plays in, never alone. Every request names what plays within
  half a second of it.
- A sound is asked for as an ART_DEBT entry or row: when it fires, what plays beside it, what it must
  say; plus whether it loops and any pitch offsets.
- A new sound is made at pitch 100; pitch is applied in code.
- Monster voices are sentences in `sound/sentences.txt` built from word samples.
- Every borrowed sound says where it came from in ART_DEBT.md; a sound made here says so.
- Review is two steps: the converter's `--check` against each neighbour, then Andrei in play, in
  sequence. Only the second closes the entry.
- Music is not this pipeline: the engine streams `media/*.mp3` by track number.

Detail for agents and the workflow: [SOUND_WORKFLOW_ag.md](SOUND_WORKFLOW_ag.md).
