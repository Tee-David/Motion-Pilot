# Sound

Sound is half of what makes a piece feel like a real commercial, and a silent film is noticed before any frame is judged. Plan it on purpose: choose the bed from the brand's mood, give every visible event that deserves one a sound, duck everything under a voice, and master to the platform.

## When there is sound

- A film over about 15 s that tells something gets a bed and sounds on its visible actions, unless it is made to play muted.
- A website hero loop, a preloader on first load and most UI motion are silent. Design them to work with no sound at all.
- Short pieces (a logo sting, a 6 s bumper) follow the request: often one riser into one impact.
- Each storyline states its sound in one line: the bed's feel and tempo, the one moment the music changes, which actions get effects, or silence and why.

## Sound first

- **Lay the sound before the pictures.** Voice, music and three or four effects on a timeline, no picture, played from start to finish. Lines that are too long show at once, and so do places with no energy. Fix them now, while they cost nothing.
- **Name what leads**: the voice, the music or the effects. One of them. The other two are cut and mixed to serve it. Attention is one box that picture and sound share: when one fills, the other thins out.
- **Choose music by its shape**: a slow build and a clean drop you can see in the waveform. Cut the track to the story (its quiet part, its build, its peak, its fall), never the story to the track. One song playing evenly from start to end decides the pace of everything over it.
- **State the key.** Tuned effects (dings, risers, pads) sit in the key of the track (`sound.py --key D`); deep booms have no clear pitch and go anywhere.
- **Write the silence in.** One planned stop of 0.5 to 0.9 s right before the biggest picture, with something still glowing on screen so the eye waits (`--silence 12.4-13.1`). A silence with no reason either side of it reads as a fault.

## The clock

- **With a voice, the voice is the clock.** Each beat starts on its anchor word; text lands on the word that says it (`craft/voice.md`).
- **With music only, the music is the clock.** Land the payoff and the mark on strong beats; cuts follow the motion, not every drum.
- Let the sound act the story: the old way sits near silence, the music opens when the brand arrives, holds back before the payoff.

## Beds (`scripts/sound.py --palette`)

| Palette | For | Bed | Drums | Character |
| --- | --- | --- | --- | --- |
| clean-tech | Product films, SaaS, finance, studios | Saw pads, minor ninths, bass, about 120 BPM | Four on the floor from the first impact | Mid |
| bright-pop | Consumer apps, delivery | Major pads and a plucked arpeggio | Half-time kick and snap | Bright |
| warm-lofi | Personal brands, creative | Sine pads, dark | Lazy swung kick and snare | Dark |
| bold-poster | Events, drops | Heavy bass and sub kick | Four on the floor, big impacts | Mid-bright |
| dreamy-glass | AI, wellness, luxury | Long sine pads and a bell arpeggio | None | Bright, long reverb |
| minimal-ui | Minimal, fintech, trust | None | None | Ticks, clicks and soft whooshes only |
| cinematic | Brand films, trailers | Low drones | Hits only | Dark, big risers |
| none | Voice only, silent heroes | None | None | Effects only |

The synthesiser makes clean, usable commercial beds and effects. It is not a composer: for an emotional film a real licensed track beats it, and you should say so when proposing the sound.

## Effects

### Four jobs

Every effect has one of four jobs. Label each cue with its job before mixing; a film that is all whooshes shows it at once.

| Job | Says | Cues |
| --- | --- | --- |
| **Move** | "Come this way" | `whoosh`, `swipe`, `swap` |
| **Wait** | "Something is coming" | `riser`, `build`, `reverse` |
| **Matter** | "This is it" | `impact`, `hit`, `ding`, `success`, `notify` |
| **Count** | "One, two, three" | `click`, `tick`, `pop`, `type` |

- **No build without a landing.** A riser that ends on nothing is a promise broken. It lands on an impact, a hit or a silence; `sound.py` names any that do not.
- **Weight matches the picture.** Slow and low for big or close things, short and light for small or funny ones. The same shot turns serious or comic on this choice alone.
- **Length matches the move.** A whoosh lasts as long as its movement (`dur`), and its loudest moment sits on the fastest frame (`align: 'peak'`), not on the start of the shot.
- **Place it.** A sound on the right of the frame comes from the right, and a crossing object crosses the speakers (`pan`, `panTo`).
- **One event, one sound.** Three angles of one pass get one whoosh, starting before the first cut, loudest on the middle angle, gone after the last. Three whooshes make three passes. When each quick shot is a new place, do the opposite: a few frames of its own sound for each, and together they read as a city.
- **Bridge the cut.** A tail that rings on into the next shot, or a sound that starts just before it, glues the two.
- **Take the shine off.** A stock effect sounds stock because it is too bright and too clean for its place. A low-pass near 1300 Hz settles it, 500 Hz is very muffled; a high-pass near 300 Hz makes it small, like a radio (`lp`, `hp`).
- **Balance air with mechanics.** Ratchets, clicks and gears give energy back to a film full of whooshes. The product's own real sound brings it back to what it is about.
- **Remove what is only true.** A sound that is real but adds nothing is noise.

### Work in passes

One layer at a time over the whole film: voice or music, then moves, then builds, then counts, then the subject's own sounds, then room and small close details. Structure first, tuned effects next, levels last. Hold the low end back until the turn, so the film has somewhere to grow (`--hold-lows` with a supplied track).

### The effects-only test

Export the effects alone (`sound.py --stems DIR` writes `sfx.wav`) and check each against its picture. With no music and no voice, every sound should still explain a movement. Cut the ones that do not. You cannot hear it, so read the cue list beside the shots, and ask the person to listen to this file once.

### The cues

Few and exact. Every effect has a cause on screen; too many read as a template. Take them from the subject's own world where you can (a coin press, a needle, a shop bell): stock whooshes are the first thing a client calls generic.

| Cue | Only on |
| --- | --- |
| `click` | A real cursor or finger press on screen |
| `type` | Each typed character (or every second one when typing is fast) |
| `tick` | Light UI changes, a chip landing, a guide drawing |
| `pop` | A badge, dot, rivet or number landing |
| `swap` | A word or stat swapping on one stage |
| `whoosh`, `swipe` | A scene change or a large object moving fast |
| `notify` | A toast or notification arriving |
| `riser` then `impact` | The payoff or the mark, once in a film, twice at most. Give the riser the impact's time and `align: 'end'` |
| `reverse` | A hit played backwards and cut dead: a build with a hard edge. Ends on its time, just before a silence or a cut |
| `build` | Even clicks, each a semitone higher (`dur`, `n`): counting up to a number or a list's last item |
| `ding`, `success` | A completed state, sparingly |

- Declare each cue next to the animation that causes it: `M.cue(t, 'pop')`. The time map moves cues with the picture.
- A sound's peak lands one frame after its picture: light arrives before sound, and a sound early feels wrong sooner than one late.
- A repeated sound never repeats exactly: `sound.py` shifts each by up to a semitone. Lower and longer for slow moves, higher and shorter for quick ones (`pitch`). The same whoosh on every cut is the most common tell.
- For social, the first 0.5 s has a hit or a click.
- Over a strong music bed, a typing-heavy film can drop the keys.

## Mix

- Social: about −14 LUFS integrated, true peak at −1 dBTP or lower. Website video that may be heard: −16 to −18 LUFS.
- A voice sits on top. Bed and effects duck 40 to 55% under it with about a 0.3 s envelope; effects under a voice drop another 20 to 30%.
- Each hit sits 3 to 6 dB over the bed. `sound.py` measures the bed around every cue and lifts an effect the bed would hide; `--no-fit` keeps fixed levels. A bed with most of its energy under 150 Hz plays as nothing on a phone speaker.
- Fade the last 0.25 s; give endings 1.5 to 2 s of tail. When the music stops, only its last note echoes on (`--ring 28.2`); echo over the whole track blurs every beat before it. Skip the echo when the stop is the point, or when a voice starts under it.
- Pads sit 15 to 20 dB under whatever leads.
- Reverb 0.3 to 0.9 s for UI palettes, 1.5 to 1.8 s for cinematic and glassy ones.
- Measured on references: hooky social ads sit around −7 to −13 LUFS; premium pieces −17 to −20 with wide dynamics; launch films around −13.5 with 3 to 4 onsets a second.

## Real music

`sound.py --music track.mp3` loops or trims a supplied track, fades it in and out and ducks it, with effects on top. Enter at the track's strongest bar, not a quiet intro; end on a bar line with a short fade under the end card. Sync cuts to its beats with `--bpm` and the time map, or find transients with `scripts/analyze_reference.py` (its tempo is rough: check the waveform). Licensing is the client's responsibility: ask for the source. Never use a track lifted from a reference video.

## Per format

- **Hero (muted):** design silent; export a sounded version only if asked.
- **9:16 and 16:9:** the same mix; re-time the picture, never the audio.

## You cannot hear it

Verify duration, loudness, true peak, clipping and where the hits land by measurement (`qc.py --audio`, `review.py`), and say plainly that tone, balance and feel need a human ear.
