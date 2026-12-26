# Review: see it as the viewer will, then fix what is weak

You built the timeline, so you know what happens. The viewer sees it once, at full speed, often on a phone, often muted. Review is how you see it their way: as a harsh motion director, not a proud author. QC (`scripts/qc.py`) finds what is broken; review finds what is weak. Run it on every new piece and on any edit that changes timing or layout, before you reply or render the final.

Review mode also works on things you did not make: a client's existing film, a reference, a live preloader. The method is the same; the notes become recommendations.

## 1. Measure, then look

1. `python scripts/review.py out.mp4 --out review/` writes:
   - `sheet.jpg`: frames across the film with timestamps;
   - `phone.jpg`: the same frames at 360 px wide, to judge what can be read on a phone;
   - `cut-NN.jpg`: seven frames around every change event (−0.2 s to +0.2 s), to catch pops, flashes of the old scene and jumps;
   - `report.md` and `report.json`: first-frame check, change events per 10 s, motion in each tenth of the film, holds and their lengths, dead stretches over 3 s, frames where a blend shows colours the film's palette does not own, and, when there is audio, loudness, where the sound stops and how many changes have a sound on them.
2. For a web piece, record it first: a Playwright video or a screen recording at 60 fps, then the same command.
3. Open every sheet. A clipped label or a 0.6 s line looks fine on a contact sheet; trust the numbers where they disagree with your eye.
4. You cannot hear. The audio figures are measured; tone, accent and feel need a human ear. Say so.

## 2. Would anyone stay?

For anything with a story, ask this before craft. A perfect ease on a shot nobody reaches is wasted. The five jobs happen in order, so **fix the earliest one that fails first**.

| Job | When | Passes when | If it fails |
| --- | --- | --- | --- |
| Stop | Frame 0 to 0.5 s | A stranger knows what kind of thing this is and sees something off about it | A new opening shape or twist; not a louder effect |
| Stay | By 2 s | With the sound off, you can write the question the film will answer | Withhold something; move the brand later; show one true sign of worth |
| Feel | The middle | The beats are about the viewer's day, joined by "but" and "therefore" | Climb from what it is to what it means; cut the "and then" beats |
| Finish | The payoff and end | The question is answered in the biggest moment; every set-up is paid; nothing returns uninvited | Cut the unpaid; make the answer larger than the reveal of the logo |
| Send | After | One breath retells it, and saying it makes the teller look sharp | The idea is thin: back to storylines, not to polish |

A logo reveal answers only two: does it make you wonder what it is becoming, and is the answer worth the wait? A hero loop, preloader or UI motion skips this section.

**The scroll test.** Put frame 0 among other posts, muted, at phone size. Two questions: did my eyes stop? Then play it: when did I leave? Fix that second first. Say which one kind of person frame 0 was chosen for.

**The feed test.** For a social piece, place the clip in a real feed on a phone, muted, and scroll past it at normal speed. If your own thumb does not slow, the first shot fails.

**The first-time test.** Would someone seeing it once follow it, and would they want to? Edit for them, not for other animators. Leave it, come back later, and show it to someone who knows none of the tricks.

If there was a reference, open its study card now: which principle can you point to, and at what time?

## 3. What to look for

First describe each beat frame in one sentence as a stranger would, naming every object. An object you would have to explain ("those bars are listings") is a P0. Read the frames in order: does each cause the next? Compare each with its shot in `SPEC.md`. Then run the second unslop pass (`process/unslop.md`): name every sign the frames and the sound show, and fix it, or write why it stays, before anything else.

Then go through the sheets once per question:

| Question | What it catches |
| --- | --- |
| Does it read as what it is? | A shape that reads as another object, a product screen that reads as a mockup, a mark that reads as a blob |
| Does the subject separate? | Subject and ground too close in value, two focal points in one frame, the eye with nowhere to go |
| Framing and contact | Crops, text at the edge or under platform UI, collisions at a seam, things floating that should touch |
| Timing as a first-time viewer | A read shorter than its words, something that pops on with no move, a jump at a cut, everything moving at once on one curve |
| Accent and colour | More than one accent event per beat; a blend midpoint in a colour the brand does not own; glow standing in for light |
| Both grounds | The light version uses ink and shadow, not additive glow; every word passes 4.5:1 on its ground in both |
| The pictures alone | With the words covered, the beat frames still tell the story |
| The phone sheet | Every line meant to be read can be read at 360 px |
| The seams | Go through the cut strips: for each join, what caused it and what survived it. A join with neither is a P1; three in a row is a slideshow |
| Loops and seams | The last frame returns to the first on a hold; no jump in position or colour |

## 4. Defects that cap a piece

Each row gets PASS or FAIL with evidence: the file and the time (`cut-04 @ +0.10 s`, `phone 05 at 14.2 s`). A row without evidence counts as FAIL.

| # | Defect | Where |
| --- | --- | --- |
| D1 | Text overlapping text during a swap, a transition or a list build | cut strips, sheet |
| D2 | A line meant to be read cannot be read on a phone | phone sheet |
| D3 | Nothing striking and readable by 2 s (social and films) | sheet, first frames |
| D4 | A dead stretch: nothing new for more than 4 s that is not a deliberate hold | report, sheet |
| D5 | A blank frame that is not a beat, or a stutter at a cut | cut strips |
| D6 | Something pops in fully formed, or slides at constant speed where it should ease or spring | cut strips |
| D7 | A sign from `process/unslop.md` with no fix and no stated reason | `UNSLOP.md`, sheet |
| D8 | Copy covered or cropped by shapes, or under platform UI on 9:16 | sheet, phone sheet |
| D9 | A name, number or claim that differs from `facts.md`, or one number shown two ways | sheet, `facts.md` |
| D10 | An off-palette blend, or two accent events in one beat | report, sheet |
| D11 | A near-silent section in a film with sound, clipping, or more than two impacts | report |
| D12 | No question a stranger could name by 2 s (social and films) | sheet, first frames |
| D13 | A set-up that never pays off, or a spent object that drifts back into frame | sheet, cut strips, `SPEC.md` |
| D14 | One container carries more than half the beats and is not the idea | sheet |
| D15 | A principle promised from a reference that no frame shows, or a frame that copies it | sheet, study card |
| D16 | One pace from start to finish: no tenth of the film twice as busy as another, or no quiet before the biggest moment | report |
| D17 | More than two showpiece moves, or one that does not build rhythm, join two ideas or add meaning | cut strips, `SPEC.md` |
| D18 | A build-up with nothing to land on, or an effect that does not explain a movement | `sound.py` report, `sfx.wav` |
| D19 | Texture, blur or a flash over words that must be read; more than one flash in a second | cut strips, phone sheet |

## 5. Notes and fixes

Write each problem as one line: `t=4.2s · where · problem → exact change · what stays`. Rank them:

- **P0** breaks the read or the contract: unreadable, wrong, broken, a tell in the hero shot, any FAIL above.
- **P1** weakens the piece: a dead stretch, a soft payoff, a seam that jumps.
- **P2** polish.

Fix every P0 and the P1s worth their time: text first, then timing, then detail. Re-render only what changed and review it once. A second full pass only when a P0 is still open. Never score a piece out of ten: a score finds nothing to fix. When a fix does not hold, compare the frames either side of the problem, list every difference, and change only the line that causes it.

**Before you call it finished**, watch it once at full speed as a stranger would, then take out one move. Clear voice and a true idea beat a perfect picture: spend the last hour there.

A fresh pair of eyes helps when the host can start a separate reviewer: give it only this file, the sheets, `SPEC.md` and `facts.md`, never your build notes or opinion, and ask for P0 and P1 lines in the format above, starting with what it wondered at 2 s and how it would retell the piece.

## Requests, translated

| The client says | Change |
| --- | --- |
| "Too fast" | Slow every camera move and travel to about 0.7× of its speed; leave cuts and pops alone |
| "Speed it up" | Shorten holds and the beat by the same amount; later beats move up; leave the curves alone |
| "The titles move" | Land them, then hold them dead still until they leave |
| "It feels like slides" | Open the seam lines: give each join a cause and one thing that survives it. Then cut a move mid-flight; change the ground between worlds |
| "It's too much", "it's all over the place" | Not slower: fewer special moves. Keep two, make the rest plain cuts, put a quiet shot in the busiest part |
| "It looks like AI made it" | Run `process/unslop.md` from the top, story first. Usually the idea or the sound is the generic part, not the texture |
| "It feels like another scene", "disconnected" | Too much changed at once, or too fast. Keep one anchor, hold before and after the change, and let one object or voice cross over |
| "I don't see why it does that" | The move causes nothing. Remove it; a strong move works once |
| "The ending falls flat" | Bare the frames before it, stop the sound just before it, hold it twice as long |
| "It feels cheap" | Remove a third of the motion, give the arrivals longer tails, add a real shadow or material, cut the glow |
| "Make it pop" | One stronger hero move and one accent event, not more effects |
| "It's boring" | Check §2 first: is anything unanswered? Then dead stretches and identical entrances; add a payoff that plays at full speed |
| "It's too basic", "I want something brilliant" | A thin idea, not thin polish. Three new storylines from a truth about the subject; do not add effects to the old one |
| "Didn't you look at the reference?" | The surface was borrowed and the concept missed. Reopen the study card: stage count, question, turn; rebuild those shots |
| "Why is everything in a phone?" | Count the stages; take the action out into full-frame scenes; keep the device for the beats that need it |
| "Why are we seeing that again?" | The object was spent. Send it out on the beat that finishes with it, before the camera moves on |
| "The end card isn't clean" | Mark, one line, one action. Ink for the words, the accent on one thing, twice the space |
| "The sound is generic" | Take effects from the subject's own world (its tools, materials, machines), and one motif that could only be this brand |
