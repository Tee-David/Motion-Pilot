# Style library: looks, and what makes each one work

What a study of about 40 short films left behind, in words and numbers and with no names, because a look is only useful once it has left the film it came from. Use it to propose two or three directions, never to pick one in silence.

1. Offer families that fit the subject, with one line on why. A person who cannot name a feeling can point at one.
2. Start from the engine preset and template (`scripts/new_project.py --list`), then change ground, type and accent to the brand's.
3. A family is a starting point and also the fastest way to look like everyone else. Run `process/unslop.md` on the result.
4. Keep the person's own references in `motion-notes/references.md`, studied with `process/references.md`.

## Families

Pace is seconds for each shot or idea; loudness is integrated LUFS. Both were measured.

| Family | Signature | Pace | Loudness | Preset | Template |
| --- | --- | --- | --- | --- | --- |
| Keynote product film | A typed hook, one claim to a panel, interface cards with room around them, counters, giant cropped type as a wipe | 6 to 7 s | -15 to -18 | keynote-dark | keynote |
| App with a pointer | A brand-colour stage behind a real interface, clicks that drive every change, notifications, one action at the end | 2 to 3 s | -7 to -15 | app-promo | app |
| Monochrome interface | Black, white and greys; one pill and one status line to a beat | 2.3 s | -12 | mono-minimal | app |
| Kinetic type on paper | Words that scatter and snap into a sentence, a blinking underscore, a photograph in a small window | 1.3 to 2.9 s | -11 to -19 | kinetic-paper | kinetic |
| Brand floods and word beats | One word to a beat, full-frame colour as a chapter change, one object that tidies itself up as the story goes | 2 s, or one long morph | -10 to -13 | brand-flood | kinetic |
| Event poster | Two colours, huge condensed numerals, patterns; one held beat for the date and the place | 0.3 s | -10 | poster-duotone | kinetic, with custom pieces |
| Soft gradient and glass | Blurred colour with grain, few words, slow ambient sound with one big swell | 3 to 8 s | -10 to -19 | aurora-glass | keynote |
| Launch montage | A new ground every beat, objects carried across the joins, titles by the word, an ending that rhymes with the opening | About 6 changes in 10 s, few hard cuts | -13.5 | brand-flood | keynote, custom scenes |
| Print and machines | Paper strips, prints and cards that fold into each other; every move sounds like a camera, a cassette, a switch or a sheet | 11 hard cuts in 57 s, all else is transformation | -14.6, with 0.9 s of full silence | (custom) | custom scenes |
| Drawn by hand | Drawings that change every 2 to 3 frames on lit, creased paper; real hands press, swap and pull them; the pen shots run at full speed | 2 to 3 s | voice-led | (custom) | `M.poster`, real footage |
| Mark construction | The mark drawn, constructed on guides, gathered or morphed from its own parts | 2.5 to 8.6 s in all | often silent | (custom) | `craft/logo-construction.md`, `reference-implementations/wdc-preloaders/` |
| Page curtain | The short construction between pages, built in about 1 s | 2.7 to 3 s | silent | (web) | `genres/web-motion.md` |
| Studio 3D | Real objects, light shafts, a gliding camera | 9 s | -17.5 | (outside the engine) | three.js, Blender or supplied renders |

Formats rather than looks: before and after in one frame; one concept to a cell in a labelled grid; a making-of filmed off the timeline, for an audience of makers.

## What held people

| What it did | The principle |
| --- | --- |
| A listing buried in notes was put in order, one word at a time | Open with a mess the viewer wants tidied, and tidy it in front of them |
| A name, a face and a place came before the work | Let people meet someone before they are shown anything |
| A line about the viewer's own body came before any product | Open on a true line about the viewer that needs explaining |
| Before and after shared one frame | Let the viewer make the comparison |
| A question the viewer asks every day came before the brand | Ask the viewer's own question, then be the answer |
| A rider travelled, and we waited for the bell | Put something on its way, and end when it gets there |
| Every object turned into the next | Make each shot the cause of the next |
| A sun, a seed, a flower: each looked finished until it changed | Let every step look like the answer until the last |
| A line left a drawing and pulled the camera with it | Let one small thing lead the eye through the whole film |
| A real pen entered a drawn world, very close | One real object makes the rest believable |
| A phone turned until only its edge was left, and another world was behind it | A thing seen edge-on is the exact frame to change worlds |
| Black and white swapped for a moment | A shock can cost nothing new |
| Pain was shown plainly on white, before any brand | Say the thing everyone knows first |

## Choosing the sound from the look

- **Loud and hooky** (-7 to -11 LUFS, 3 to 4 onsets a second): social first, an effect on most beats.
- **Middle** (-12 to -15): interface sounds over a steady bed.
- **Quiet and wide** (-17 to -20, a big range): long breaths and few effects. Reads as premium.
- **Ambient with one swell** (0.4 onsets a second, a 27 dB swing): almost no rhythm, then everything.
- Dull and warm beds centre near 600 Hz; bright and glassy ones near 2.7 kHz.

## What to ask for

The engine draws planes, type, interfaces and CSS 3D. Modelled objects, photographic places and illustrated people need the client's files, a licence or another tool. Say so when the look is proposed, not after.
