# Transitions with a cause

A transition is a sentence that joins two ideas. When something on screen causes it, the film reads as one continuous thought. When nothing does, it reads as the next slide. Use three to five kinds in a film, chosen for what each joins. Between story beats, at most a third of the joins are bare hard cuts, and two worlds never crossfade into each other.

## Plan the seams before the scenes

Scenes are easy to imagine and easy to join badly. Write the seams first. For every pair of shots, one line with four answers:

| Ask | A good answer |
| --- | --- |
| **What causes it?** | A thing the viewer has already noticed: a click, a swelling button, a finger on a key, a word |
| **What survives it?** | One thing on both sides in the same place and at the same size: a card, a word, a colour, a pair of eyes. The viewer never has to search |
| **Where is the eye?** | The spot it rests on at the end of A is where the subject of B appears, and travel keeps its direction (out to the left, in from the right) |
| **What is it for?** | It builds rhythm, joins two ideas or adds meaning. If none, use a plain cut |

- **Cue, look, move.** A camera move works when the viewer already wants to look that way. Give the cue first (a sound, a glance, a cursor setting off), leave 100 to 250 ms for the look, then move.
- **Budget the showpieces.** One or two moves per film that people could describe afterwards. When every seam is special, none is. Everything else is a plain cut or the scene's own motion carried on.
- **Keep the material, change its shape.** Paper folds, then unfolds as a map, then becomes a wall of prints. A new scene made of known stuff costs the viewer nothing to enter.
- **Follow the neighbour's idea.** In a chain of places, each join belongs to what the two places share: into a cup, out of a drain; into a pocket, out of a bag. Travelling through the dark inside of a thing hides the cut for free.
- **Something crosses the border.** When the film changes medium or mood, one object, one voice or one rhythm goes over with it, or it reads as two films.
- **When things fight, the later one wins:** matching movement, then rhythm, then story, then feeling. A cut that jars slightly and lands the feeling is right; a silky one that kills the pause is wrong.

## Rules

- **Cause.** Every transition starts from something already on screen: a click, a cursor, an object, the edge of a sheet, the mark itself.
- **Cut on the fastest frame.** A cut hidden inside fast motion, with matching direction and speed on both sides, disappears. Mirror the curves across the seam (the outgoing move eases in, the incoming one eases out).
- **No saturated crossfades.** An opacity blend of two strong grounds passes through a colour neither owns (navy into royal blue makes lavender). Cut, wipe with a shaped mask, or carry one object across. When a blend is unavoidable, check its midpoint frame (`scripts/review.py` flags off-palette blends).
- **Never reveal the edge of the world.** A whip or slide that shows a gap at the frame's edge reads as "next page". Overscan the moving layer or move the camera, not the world.
- **Leave by moving, not by fading.** An object that passes the camera leaves by sliding past the lens, not by turning translucent over the next shot.
- **Exits answer entrances.** A sheet that came down from the top goes back up the same way; a curtain that closed from the middle opens from the middle.
- **Finish the movement in the next shot.** Cut in the middle of a gesture (a head lowering, a lid closing, a card turning) and let the next shot complete it with the same direction and speed. The eye follows the movement and misses the join.
- **Match speed as well as position.** Two moves that meet at a cut share a speed at that frame: read it off both curves. Slow down only for the words.
- **Land the action on the beat, not the cut.** The drop, the step, the click falls on the hit, so the cut comes a few frames before it.
- **Match the pose, not only the path.** The part the eye is on has the same shape and angle on both sides, and the camera shakes the same way.
- **Mark the spot.** A ring, a glance or a light on the place where the change will happen, 100 to 200 ms before it, and nobody misses it.
- **Keep the effect short.** An effect that takes more than a quarter of its shot has become the shot. In a run of quick cuts, more than half of the frames stay still and sharp.

## The catalogue

| Transition | How it is built | Good for |
| --- | --- | --- |
| **Iris from the cause** | `clip-path: circle()` opens from the clicked point, the nib or the dot onto the next world, 150 to 450 ms on exponential in-out, with a thin ring of the accent at its edge | A click that opens something; the end of a construction |
| **Object becomes the world** | A pill, card or tile grows past the frame (650 ms, both ways), its radius shrinking; what was around it blurs about 15 px and fades; the new content fades in while it still grows | Entering the product; a chip that becomes a page |
| **Morph** | One container widens into the next (an icon card into a prompt box, 110 to 880 px in about 200 ms) with a horizontal blur 12 → 0 | UI states; one thing turning into the next |
| **Carry across** | The result shrinks 1 → 0.6 with blur peaking mid-move and lands inside the next scene as it builds around it | Output travelling into the next tool |
| **Colour flood** | The hero object stays while the whole ground changes colour in about 400 ms both ways | A chapter change; brand colour arriving |
| **The sheet** | A full-screen sheet of the ground rises or drops over the frame (480 to 520 ms on `.77,0,.18,1`), its leading edge bowed by an ellipse of the same colour that flattens as it lands; after the hold the trailing edge bows as it lifts away (640 to 680 ms) | Page transitions; a calm studio cut |
| **Halves part** | Two halves of the ground close from top and bottom (460 ms) and part again (600 ms), no seam colour | A blueprint or technical brand |
| **Cursor wipe** | The text cursor grows to full height (both ways), widens to full width (exponential in), then exits, uncovering the next scene | A typed hook handing over to the story |
| **Giant type wipe** | A word set at two or three times the frame's width slides through and uncovers the next scene | Word-beat films, launches |
| **Gather and implode** | A cloud of items (vendors, coins, chips) orbits with rising jitter, then collapses to a point with exponential in, scale to 0.1 and blur; the point becomes the next object | "Many things become one"; a hero object arrives |
| **Match cut** | One shape holds while everything around it changes: a ring becomes a lens becomes the logo; a dot becomes a planet becomes a button. Same centre, same size, same speed of travel; matching a moving position beats matching a fixed one. Recipe below | Bookends; rhymes between worlds |
| **Match run** | Four to eight pictures flash past inside one locked shape, 3 to 5 frames each, and land on the one that matters. Recipe below | "Out of all of these, this one" |
| **Swell to ground** | The pill or key holding the key word grows until it is the background; the word stays exactly where it is and changes from the product's type to the film's type | Leaving the interface for a statement |
| **Text pushes picture** | As a sentence grows word by word, it squeezes, slides or shoves the picture beside it, until the words own the frame | A line taking over from footage |
| **Pull back to belong** | The camera backs away and the full frame turns out to be one tile, print or screen among many; it stays the only one in colour | "You are one of thousands"; scale |
| **Whip** | A smear of 130 to 300 ms along the move's axis, with a real picture of the next place inside the smear; the arriving element sharpens in about 130 ms | Energy, montage |
| **Speed ramp** | The end of one move and the start of the next, both at full speed, joined where they are fastest. Recipe below | Travel, sport, products in the hand |
| **The tool grows** | A search bar, a lens or a cursor that is looking for something grows until it is the next scene | The answer to a search |
| **Edge-on turn** | A phone, a card or a coin turns until only its edge is left; behind it is the next world | Leaving the old way for the new |
| **The line leads** | A line leaves a drawing and pulls the camera to the next place | Hand-drawn films; a journey |
| **A thing passes in front** | A foreground object wipes the frame on its way through; the cut hides behind it | Entering and leaving a run of matched shots |
| **Blur swap on one stage** | Out: fade with about 8 px of blur in 130 to 200 ms. In: blur to 0 in about 130 ms. The ground never cuts | Rotating words or stats on one stage |
| **Burn through** | The outgoing shot brightens in steps and the cut hides in the light. Recipe below; once a film | A leap in time; a memory; the turn |
| **Drawn mark over the cut** | A scratch, brush stroke or underline crosses the frame for about 6 frames, starting before the cut and ending after it | Joining footage from many sources; hand-made brands |
| **Return with a change** | A shot the viewer has seen comes back wider, brighter, crowded or solved. No effort goes into reading it, so all of it goes into what is different | The turn; the ending |
| **Dip cut** | The outgoing frame darkens about 40% for three frames before a hard cut, so the cut reads as meant | Hard cuts in a calm film |
| **Zoom through** | The camera tracks to a button (600 ms with blur), then the button scales from about 8% to 250% of the frame in 350 ms, strong ease-in; its fill becomes the next frame | One per film at most |

## Recipes that need exact frames

**Match cut.** Put a marker at the shared centre and scale every picture to one diameter before anything is timed. For faces, draw two guide lines and set every pair of eyes on them. For a **match run**, change in two steps: for one frame the next picture shows outside the shape while the old one stays inside, then the inside changes too. Turn the whole run as one group, oversized so a corner never shows. Without the locked centre the same speed is noise. Skip it when the pictures have to be read one by one. Hold about 6 frames on the first and the last picture of the run, and one picture in the middle for 0.5 to 0.8 s, so that the run has a shape.

**Burn through** (at 24 to 30 fps). Outgoing shot only: over its last 4 frames raise the brightness by about 5, 35, 40, then 50%, with a blur along its movement growing from 0. Over the cut lay an off-white, never pure white, for 3 frames at 0, 85 and 0%. A faint echo of the light about 5 frames later, gone in 4, makes it belong to the scene. The subject stays faintly visible all through, which is why nobody loses their place. It needs its sound (a tick or two, a short build, a hit on the cut).

**Drawn flash.** For graphic work, make the flash from the shot itself: one frame of lines running from its edges to the subject, in the shot's own colour. Shape it as a stair (one frame full, one half, gone), never as a fade.

**Flash safety.** Never more than one flash in any second, no strobing, and no full-frame red. Repeated flashes can harm people.

**Speed ramp** (at 24 to 30 fps). Cut the shots first, then the ramps, then the moves, then the effects. Give every shot the same curve: fast at both ends and slow in the middle, about 5× in, 0.2× on the thing worth seeing, 5× out, over 17 frames or so (`cubic-bezier(.12,.70,.79,.04)` on the clip's time). Join on the fastest frames, with 3 to 5 frames of overlap in speed, and be sharp again within 2 to 3. Blur and any extra push rise for about 6 frames up to the cut and fall for about 9 after it. Mirror the picture past its edges so that no gap shows. Exit right means enter left.

**A change of form** (a drawing to a photo, an old thing to a new one). Order: recognise, hold, change, hold. The viewer must know who it is before it changes. When a drawn person becomes a real one, choose the real person first and draw from them, so that the face is the same in every form. Fit the two pictures line by line first (eyes, shoulders, edges), then change **one thing at a time around that anchor**: the face, then the clothes, then the room. A change that has to be understood takes 1 s or more.

**A still that starts to move.** Use a frame of the clip as the still. Start the clip at almost zero speed and ease up to full, so that movement has begun before anyone sees that it can.

**Same outline, changed inside.** For before and after, both states share one outline, one angle and one size: make the "after" from the "before", never as a new picture. If the outline shifts, it reads as two things, and the repair never happened.

**A run of angles.** Three or more angles of one pass (a car, a hand, a page turning) are one event. Cut them to equal lengths, carry the direction through, and lay one sound over all of them (`craft/sound.md`).

**Rescue for a weak cut.** Lift the highlights for two frames on each side and place one short glassy ping on it. If it still jars, the shot is wrong, not the seam.

## Hard cuts

Hard cuts belong inside a scene (a punch-in on a detail, a reframe) and on the beat in a montage. Between worlds, a hard cut needs a reason: a sound hit on the cut, matched motion across it, or a dip. Never hard-cut between two saturated grounds without one.

## Durations, at a glance

Full-screen sheets and floods 400 to 700 ms. Irises 150 to 450 ms. Morphs and carries 200 to 650 ms. Whips 130 to 300 ms. A transition shorter than about 120 ms reads as a glitch unless it is on a hard beat.
