# Sound

Sound is half of what makes a piece feel real, and a silent film is noticed before any frame is judged. Decide it like the picture: a world, a leader, a shape, and a reason for each cue.

## When there is sound

- A film over about 15 s that tells something gets sound, unless it is made to play muted.
- Website hero loops, preloaders and most UI motion are silent. Design them to work with none.
- A logo sting or a 6 s bumper is often one build into one landing.

## Decide five things before the pictures

1. **What leads**: the voice, the music or the effects. One of them. The others are cut and mixed to serve it.
2. **The sound world.** Before the first cue, name one family of real things that all the effects come from, taken from the subject: a camera and its film, a kitchen, a counter with keys and coins, paper and pens. A film whose effects share a world sounds made. Effects picked one at a time sound bought. The world need not be the thing on screen: in the best film studied, a menu clicks like a camera button, a switch lands like a seat belt and a page arrives like film being wound, and no whoosh is used at all. Only a real place gets its own place: a street brings the train, the wet road and the tyres, all at once.
3. **The shape of the music.** Choose a track by its waveform: a slow build and a clean drop you can see. Cut the track to the story, never the story to the track.
4. **The key**, so that tuned effects sit in it (`sound.py --key D`). Deep booms go anywhere.
5. **The silence.** One planned stop of 0.5 to 0.9 s just before the biggest picture, with something still on screen so the eye waits (`--silence 12.4-13.1`). The loud layers stop; one low sound may continue. A silence with no reason on either side reads as a fault.

Then lay voice, music and three or four effects on a timeline with no picture, and read it from start to finish. Lines that are too long and places with no energy show at once, while they cost nothing.

**The clock.** With a voice, the voice. With music only, the music: land the payoff on a strong beat, and put the *action* on the beat rather than the cut. Let the sound act the story: the old way sits near silence and in a narrow band, and the full, wide sound opens on the exact frame of the change.

## Real sounds first

A recording of the true thing beats a synthesised one. `sound.py --kit DIR` plays your recordings in place of the built-in effects.

- **The kit.** Name files by cue (`click.wav`, `click-2.wav`, `whoosh.wav`), or put several takes in a folder of that name. A cue can ask for its own: `M.cue(4.2, 'pop', {sound: 'seat-belt'})`. A cue with no file uses the built-in effect, or stays quiet with `--kit-only`; the report says which.
- **Placed by arrival.** A recording has a quiet lead-in. The tool finds where the sound arrives and puts *that* on the time of the cue.
- **Takes, not copies.** One family for one thing, and never the same take twice running. A hand that types eight keys needs several.
- **Match the touch.** What moves, and what does it touch? Paper is paper, plastic is a small click, a bag is a soft thump. When no true sound exists, a neighbour with the right texture can stand in; if it is wrong, leave the moment quiet.
- **Where to find them.** Openverse and Freesound for recordings (take CC0 first, and read each licence), the free Sonniss GameAudioGDC bundles for professional ones (`tech/connect-more.md`), Earshot to make a sound from words, a phone held near the real object. File names lie: check the length and the brightness, and cut the cleanest single hit.
- **`credits.csv`** in the kit: file, source, licence. The report names any sound without a line there. The person must be able to use every one of them for this job.
- **`--room FILE`** lays a very quiet real room under a film without music (about -54 dBFS). Total digital silence sounds broken.

## Every cue has a job and a reason

Write the cue list as a table: time, sound, job, level, place, **reason**. An empty reason means that the cue goes.

| Job | Says | Cues |
| --- | --- | --- |
| **Move** | "Come this way" | `whoosh`, `swipe`, `swap` |
| **Wait** | "Something is coming" | `riser`, `build`, `reverse` |
| **Matter** | "This is it" | `impact`, `hit`, `ding`, `success`, `notify` |
| **Count** | "One, two, three" | `click`, `tick`, `pop`, `type` |

- **How many.** With a voice or music leading, 2 to 5 effects that stand out in 30 s, and the rest felt more than heard. With effects alone, about nine small gestures in 10 s and no hole longer than 3 s.
- **Weight and mood choose the sound.** Slow and low for big or close, short and light for small or funny. The same shot turns serious or comic on this alone.
- **Length matches the move.** Most whooshes last 0.3 to 1.4 s. The loudest moment sits on the fastest frame, or on the cut (`align: 'peak'`).
- **A build lands.** On an impact, a hit or a silence. Several layers may start apart, and they stop together. It can end 0.15 to 0.25 s early, so that the gap does the work. Builds grow through the film: 2 to 4 s early on, up to about 7 s before the last one.
- **One recording, three uses.** Cut a whoosh at its peak and you have a riser. Reverse it from the peak and you have the tail of an impact. The three line up on one point.
- **Hard against soft.** Ratchets, latches and gears give energy back to a film full of air.
- **One event, one sound.** Three angles of one pass get one whoosh. When each quick shot is a new place, do the opposite: a few frames of its own sound for each, all from one recording family and each a semitone from the last.
- **Place it.** A crossing object crosses the speakers (`pan`, `panTo`), while the sound is loud, and no further than about 60% to a side.
- **Small and fast is a real click at double speed; big and long is a real whoosh slowed down.** Repeats differ a little in speed and pitch.
- **Take the shine off.** A low-pass near 1300 Hz settles a stock effect, 500 Hz is muffled; a high-pass from 300 Hz up makes it small, like a radio (`lp`, `hp`).
- **Remove what is only true.** A real sound that adds nothing is noise.

### The cues

| Cue | Only on |
| --- | --- |
| `click` | A real press. A mouse is two sounds, down and up |
| `type` | Typed characters, 8 to 14 a second and uneven. Over a strong bed, drop most of them |
| `tick` | Light changes, a guide drawing, a chip landing |
| `pop` | A badge, dot or number landing |
| `swap` | A word or figure swapping in place |
| `whoosh`, `swipe` | A large thing moving fast |
| `notify` | A message arriving |
| `riser` then `impact` | The payoff or the mark, once in a film, twice at most. Give the riser the time of the impact and `align: 'end'` |
| `reverse` | A hard-edged build, ending on its time, just before a silence or a cut |
| `build` | Even clicks, each a semitone higher (`dur`, `n`): counting to the last item |
| `ding`, `success` | A completed state, sparingly. No bells or chimes unless the picture shows one |

Declare each cue beside the animation that causes it, at the time the thing *lands* in the code, not the time in the script. The time map then moves both. The peak falls one frame after its picture: early feels wrong sooner than late.

## Sound joins scenes

- **Voice before face.** Let a new scene's voice start a moment before its picture.
- **Bridge.** One sound begins before the cut or rings on after it, with a change of brightness on both sides. Two unrelated shots become one thought.
- **A filter change is a scene change.** Muffled to clear, narrow to full: the ear knows that the place changed.
- **A dip in the music is a door.** Put the new world there.
- **Effects belong at the joins.** Leave the middle of a passage alone.
- **The last sound outlives the last picture** by about a second. When the music stops, only its last note rings on (`--ring 28.2`), so a hard cut rolls off. Skip it when the stop is the point.
- **A track that is too long or too short** is cut on the same beat of the bar, or inside a stop. Insert whole beats only, and every later hit stays on the beat.

## Mix

| Thing | Start from |
| --- | --- |
| Social master | -14 to -15 LUFS, true peak -1 dBTP or lower |
| Website video that may be heard | -16 to -18 LUFS |
| Voice | On top. Bring each line to one level (about -20 dB RMS) before anything else |
| Music | About 8 dB under the voice, and about 7 dB lower again while someone speaks |
| Effects | 3 to 6 dB over the bed around them; about 5 dB lower under speech; clicks and whooshes lower still; hits in the pauses |
| Pads | 15 to 20 dB under what leads |
| Edges | Duck with an envelope of about 0.3 s. Fade the last 0.25 s; an ending keeps 1.5 to 2 s of tail |

- **Give each section an empty band** and write down which one. A voice, a bass and a boom cannot all live low. Hold the low end back until the turn, so the film has somewhere to grow (`--hold-lows`).
- **Equal peak is not equal loudness.** Bring sounds with one job to the same heard loudness first.
- **Check in mono**, and on a phone: a bed with most of its energy under 150 Hz plays as nothing there, and some stereo recordings vanish.
- The tall and the wide version share one mix: re-time the picture, never the audio.
- Work in passes, one layer at a time over the whole film: voice or music, moves, builds, counts, the subject's own sounds, the room. Levels last.
- `sound.py` lifts any effect that the bed would hide (`--no-fit` keeps fixed levels). Reverb: 0.3 to 0.9 s for interfaces, 1.5 to 1.8 s for wide, cinematic beds.

**The effects-only test.** `--stems DIR` writes `sfx.wav`. With no music and no voice, every sound should still explain a movement. Cut the ones that do not.

## Beds (`--palette`)

| Palette | For | Character |
| --- | --- | --- |
| clean-tech | Product films, finance, studios | Pads and bass at about 120 BPM; kick from the first impact |
| bright-pop | Consumer apps, delivery | Major pads, a plucked arpeggio, half-time kick and snap |
| warm-lofi | Personal brands, creative | Dark sine pads, a lazy swung kick |
| bold-poster | Events, drops | Heavy bass, four on the floor, big impacts |
| dreamy-glass | Wellness, luxury, AI | Long pads and bells, no drums, long reverb |
| cinematic | Brand films, trailers | Low drones and hits only |
| minimal-ui | Minimal, trust | No bed: ticks, clicks, soft whooshes |
| none | Voice only, or a kit alone | No bed |

The built-in beds are clean and usable, and they are not a composer. For a film that must move people, say that a licensed track or a musician will beat them.

**Real music.** `--music track.mp3` loops or trims a track, fades it and ducks it. Enter at its strongest bar, end on a bar line. A build made from the start of the same song, in its own key, beats a stock riser. The licence is the person's to confirm: ask where the track came from, and never lift one from a reference.

## You cannot hear it

Measure length, loudness, true peak, clipping and where the hits land (`qc.py --audio`, `review.py`, a one-second table of voice, music and effects). Then say plainly that tone, balance and feel need a human ear, on a phone and on headphones.
