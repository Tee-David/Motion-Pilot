# How Motion Pilot works

## A steering document, then depth on demand

`SKILL.md` is short on purpose. It sets the stance (a motion director whose client has rejected generated-looking work), the house taste, the main numbers, the unslop pass, the process and the engine contract. Everything else is in `references/`, loaded only when the request needs it: a logo reveal reads the logo playbook and the construction craft; a preloader reads the web motion rules; a review reads the defect table.

## Every reference is a lesson

A reference is studied for its concept first and its craft second. `analyze_reference.py` writes the opening two seconds as a strip, one settled frame after every change so the film can be read as a story, the measurements, and a study card with its measured half filled in. The agent fills the rest: the retelling, the question and where it is answered, the stages, and three principles that name nothing from the film. Each principle has to be visible in the storyboard and in the first render. The lessons go into `motion-notes/` in your own project, outside the skill's folder, because an update replaces that folder.

## Story, in the right dose

A film of 20 s or more is planned around a question the viewer wants answered, beats joined by "but" and "therefore", and a payoff that can be retold in a sentence. A social clip gets one question and one turn. A logo reveal gets one question and its answer. Hero loops, preloaders and UI motion get none.

## Decide twice, then build

Generated motion goes wrong in the same places: no story, adjectives instead of decisions, and nobody looking at the frames. Motion Pilot puts a decision before each:

1. **Storylines.** Three different films in words, each pairing a device (what the story is) with a form (how the camera carries it). The person picks.
2. **The SPEC.** The picked film as numbers: hex values and where the accent may appear, type sizes, easing curves by role, every shot with its hero move, every join with its cause and the thing that carries across it, what leads the sound and where it stops, and a BANNED line of defaults this film must not fall into.
3. **The storyboard.** Stills from the real build, approved before any timing.

## Take out the generic, twice

`references/process/unslop.md` lists the signs of work nobody decided on, in nine groups from story to voice. Each has a check (a number or a still where possible) and a fix. The pass runs on the plan, where a sign is still only a sentence, and again on the finished film. A sign is a reason to look again and not a ban: a choice with a stated reason stays. The method is adapted from Damir Sokolovsky's Unslop, which does this for web interfaces.

## Deterministic rendering

Every frame is a pure function of time: `M.render(t)` never depends on a previous call. That makes any frame renderable on its own, renders resumable after a stop, splices clean, and the same film reproducible next month. The renderer drives a headless Chromium frame by frame, blends sub-frames for motion blur, and encodes with ffmpeg. A time map fits a film to a voiceover without stretching the voice.

## One set of curves for film and web

The engine's named curves (`M.ease.arrive`, `exit`, `travel`, `sheet`, `reach` and more) are the same cubic-beziers a website uses in CSS, so a brand's film and its site move alike. A spring is named by its damping ratio, and zooms interpolate in log space so they do not appear to slow as they grow.

## Measured review

`review.py` measures what a contact sheet hides: whether the first frame is empty, every change event and the strips around it, holds and dead stretches, the pace in each tenth of the film, how many changes have a sound on them, blends whose midpoint shows a colour neither shot owns, and loudness and true peak. The agent then judges the frames against a defect table, writes notes as `t=4.2s · where · problem → exact change · what stays`, ranks them P0 to P2, and fixes every P0 before delivery. It says plainly that sound was measured, not heard.

## Taste with a memory

`references/taste/lessons.md` records the corrections behind the rules: what happened, the wrong assumption, and the rule that prevents it. `references/taste/style-library.md` holds thirteen families of look with their pace and loudness, and what held people in the films they came from. Your own lessons and references collect in `motion-notes/` in your project, and the skill reads them before every piece, so it gets better at your taste with use.
