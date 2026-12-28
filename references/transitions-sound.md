# Transitions and sound

## Which transition where

| Transition | Looks like | Use it for | Sound (automatic) |
|---|---|---|---|
| `leak` | warm light spills over the frame for about 0.4 s | back to the presenter, new chapter | airy whoosh, soft boom, sparkle |
| `circle` | a small dot bounces and opens into the next picture | a playful reveal, twice per video at most. Put the dot where no caption stands, for example `('circle',540,1540)` | three ticks, reverse swish, boom |
| `curve` | a big curved sheet drops over the shot | into a designed scene or a device shot | swoosh, deep whoosh, thud |
| `up` | the same, rising from below | into the closing poster | same |
| `push` | the old scene is carried up, the new one follows | contrast, list | swoosh, panel, thud |
| `zoom` | whip zoom through the picture | between two footage shots | double whoosh, kick, shutter |
| `burn` | overexposed blurred flash | hard change of mood | shutter, zap, soft impact |
| `blur` | a short defocus on the new shot | gentle change of topic | small whoosh, click |
| `orb` | a white light ball grows and floods the frame | into light scenes or a wall | riser, reverse swish, boom, shine |
| `None` | straight cut | whenever the picture alone is strong enough | nothing |

These were rebuilt from the user's reference videos frame by frame. With a different reference, look at its transitions with `tools/refs.py zoom` and adjust or add one; put the sound that belongs to it into `sound.py`.

Order them so that neighbours differ. The orders of two finished ads are in `CUTS` at the end of `examples/course_ad_scenes.py` and `examples/security_ad_scenes.py`.

## Cues from scenes

`cap`, `tx`, `Label` scenes and the kit pieces register their sounds while they are built. Others by hand with `ev(kind,time,gain)`:

| Kind | For |
|---|---|
| `pop`, `pop2` | small word, big word (automatic) |
| `type`, `typing` | letters appearing, somebody typing |
| `label` | name plate |
| `hit`, `riser` | the key word of a scene, a build-up before it |
| `swoosh`, `swipe`, `whip` | big element moving, selection sweep or band, camera pan |
| `arc`, `strobe`, `flash`, `bolt` | light streak, silhouette flicker, burn inside a scene, opening bolt |
| `tick`, `shutter`, `click`, `mouse` | tiles, picture swap, selecting, the final click |
| `wrong`, `success`, `blip` | strike-through, done, chat message |
| `launch`, `scan`, `dust`, `paper`-like `bar`, `card`, `sparkle` | special pictures |
| `fire`, `sparkler` | fireworks bursting, a sparkler burning |

If a cue is far from the picture event, move the cue, not the sound file: every recording is placed with its loudest point on the given time.

## Levels that were approved

- Whole mix **-13.6 LUFS**, true peak about -1.3 dBFS.
- Voice first. In 50 ms windows: voice median about -16 dB, effects -37 dB median with peaks (99.5%) around -13 dB, music around -35 to -30 dB, ducked further while he speaks.
- One small sound per word, one real event per cut, nothing constant.
- The reference's own balance is the target. Its loudness and rough balance come from `tools/refs.py levels`; for the exact ratio separate its voice (for example with Demucs) and compare the same 50 ms numbers that `sound.py` prints.

If the user says the effects are too loud, lower the bus in `sound.py` (`db(-1.5)`) by 3 dB before touching single sounds.

## Sounds

`sfx/` holds 57 effects and a music bed, all CC0, with authors and pages in `CREDITS.md`. More: `tools/sfx_find.py "paper slide" 0.2 1.5`, then `get <id> <role>`, then register the file in `sound.py` with `b('role','file.mp3',...)`: `a`, `b` trim in seconds, `lo`, `hi` filter, `sp` speed, `fo` fade-out. Several recordings under one role rotate, which keeps repeated pops from sounding like a machine gun.

Synthesised effects were rejected in the first round. So was a single swoosh used everywhere.

Music: a quiet loop without melody that fights the voice. The bundled bed is CC0. For another one, check length, licence, and that nothing in 1-4 kHz covers the voice.
