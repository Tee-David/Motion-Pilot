# Storyboard: approve the stills before anything is timed

A storyboard is the cheapest place to change a film. Once shots are timed and sound is cued, a change of story costs the whole build. Make one for every new film over about 15 s, for every new logo construction, and whenever the client wants to see the direction before the motion.

## Make the stills from the real build

1. Build each shot in the project at its key moment only: real words, real fonts, real colours, the hero big enough to read on a phone. No timing yet; a shot can be a static pose inside its scene's `update` at one `lt`.
2. Render them all at once: `python scripts/render.py DIR --w 1920 --h 1080 --dur N --sheet 1.5,4,7.2,... --sheet-out board-16x9.jpg`, and again at `--w 1080 --h 1920` when the tall cut ships, and with `--theme light` when both themes ship.
3. Look at every still. Fix and re-render until each one reads as what it is to a stranger.
4. Write `STORYBOARD.md` beside the sheets: one heading per frame, `## 01 The hook (0.0 to 3.0 s)`, then one line of what happens, one line of what is read, one line of sound, one line on **the seam into the next frame** (what causes it, what survives it), and, for a film with a story, one line on **what the viewer is wondering**.
5. Show the client the sheet (a web page with the stills and their lines is easiest to comment on) and stop.

## Notes change only their frames

When the client marks a frame, re-pose and re-render only that frame and keep the approved ones as they are. Once they say go, time the film from the approved stills: each still is the pose its shot must pass through.

## Approve the start and end of a move, then move it

When a shot changes from one state to another (broken to mended, crowded to clear, wall to globe), make both stills and get both approved before anything moves between them. Make the second from the first, so outline, angle and size match. Then build one scene at a time, each with its own line, its exact length, its two stills and one sentence on how it moves. **A shot that still fails after two honest tries goes**: tell the beat another way.

## What a good board shows

- Frame 0 is already a picture: never black, never the logo alone.
- Each frame names its objects without a caption; an object you would have to explain is a problem now, not later.
- Something is still unanswered in every frame until the payoff. Two frames in a row with nothing to wonder about is where people leave.
- Worlds change across the board (ground, scale, light), and each change has a cause in the frame before. Count the stages: no container holds more than about half the frames unless it is the idea.
- Lay the frames side by side in pairs. In each pair something sits in the same place at the same size, or the join has a stated reason not to.
- One frame is clearly the biggest, and the ones before it are clearly barer.
- Every object is paid off or cut, and nothing comes back once its job is done unless it has changed.
- Each reference principle has a frame you can point to (`process/references.md` §4). Beside the reference, the board looks like a different film.
- The end card is composed as its own poster: the mark, one line, one action, room around them, the accent on one thing and never spread across the words.
- The accent appears once per frame at most.
- The tall and wide boards are recomposed, not cropped: stacked vertically on 9:16, side by side on 16:9. Make each tall still as soon as its wide still is approved (`craft/composition.md`, "One film, two shapes"), and board the tall one in full before timing it: words clear of device frames and dark edges, objects whole rather than zoomed until they crop.
- Covering the words, the pictures still tell the story. Covering the pictures, the words still make the pitch.

## Logo constructions and preloaders

For a mark that builds itself, board the construction as five to eight stills: the first gesture, the parts arriving, the moment the parts become the mark, the mark complete, the lockup, the hold. Show it on both grounds. Agree the order of the reveal (mark first, then the name slides out from behind it; or the name typed beside a finished mark) before timing a single curve.
