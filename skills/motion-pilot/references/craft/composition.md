# Composition, depth and the camera

## Safe areas

| Format | Keep everything inside | Words inside |
| --- | --- | --- |
| 16:9 (1920 × 1080) | 5% action-safe margin | 10% title-safe margin |
| 9:16 (1080 × 1920) | 8% side margins | Between 168 px and 1330 px from the top; nothing under the right-hand action rail; below 1330 px only texture |
| 1:1 (1080 × 1080) | 6% margin | 10% margin |
| 4:5 (1080 × 1350) | 6% margin | Clear of the bottom 15% on feeds that overlay captions |
| Website hero | Where the page's own headline and buttons sit, nothing busy | No headline-size type in the video; the page supplies it |

Recompose for each format; never crop 16:9 into 9:16. On 16:9 a feature beat often reads left-aligned text with the object on the right; on 9:16 the same beat stacks, text above the object.

## One film, two shapes

Story, sound and timing stay the same. Camera, size, place and text size are directed again for each shape.

- **Side by side becomes above and below.** Rebuild the group around the main person or object, and keep the order in which the eye reads it.
- **Go closer and follow the action.** A wide layout made to fit a tall frame becomes a thin strip with empty height above and below. It needs about twice the zoom, and a camera that follows the point of action. Show less, larger, or let rows fill the height.
- **Keep the face in.** A move planned for one width can push half a face out of the other. Follow the face in each shape, and check the first, middle and last frame of each move.
- **Captions make way.** When the picture already holds words (a sign, a tag, a screen), the caption moves away from them. Give each caption a place for each shape, and test it with those words on screen.
- **Find the faults early.** When a wide still is approved, make its tall still the same day. A tall version treated as the last export shows its faults last.

## The frame

- **The hero fills at least 40%** of the frame's width or height. Push in, crop, or give a small object a world.
- **One focal point per moment.** Contrast of value, size, motion and colour decides it. Two things moving with equal weight split the eye.
- **Centred is a choice.** Hooks, logo lockups and calls to action centre. Everything centred, all the time, is a tell.
- **Fill with intent.** Empty space is fine when it frames the hero; a dark void with small things floating in it is not a composition.
- **Keep the 1/3 rule for travel.** Nothing travels more than about a third of the frame in one move without a change of direction or a cut. With three or more elements, no more than a third of them move at once.

- **Mute the rest to light the one.** Lower every other colour in the shot together (saturation down by a third or more during the key beat), then lift the one that matters. Quieter neighbours cost less than a louder hero. Skip it when a second colour carries information, like a chart's key.
- **Keep the eyes on one line.** When faces follow each other, draw two guide lines and set every pair of eyes on them. The faces change, the look stays.
- **Get close.** One readable corner of a screen, at an angle, the rest out of focus, says more than the whole screen flat.
- **Design the edges.** The eye checks the part nobody is meant to look at. An empty corner or a lazy background undoes the hero.
- **A flat side or top view** makes a before and after readable at a glance. Save the dramatic angle for the thing itself.
- **Keep the frame bare until it needs to be full.** A crowd, a flood, a wall of work lands because everything before it was empty.

## Colour, in this order

1. **Light first.** Fix exposure and contrast before any hue. Keep the brightest whites a little under full (about 190 to 235 of 255) for anything that should feel filmed.
2. **All colours down.** Lower them together until nothing shouts.
3. **One colour up.** The one the story needs. Better still, build the set so that each shot already holds one strong colour and quiet neighbours.
4. **One treatment over everything**, then grain in the darks and the brights.

Change the treatment only when the story changes state.

## Two worlds: the scene and the interface

Keep what is *in* the picture apart from what speaks *about* it. Footage, products and places are the scene layer. Titles, counters, maps, labels and phone screens are the interface layer, drawn as flat graphics on their own layer so they stay sharp, change on any frame and can be corrected without touching the scene. Never bake text into a generated or filmed shot. When a graphic has to live inside the scene (on a wall, on a tilted phone), pin it to the surface and light it to match.

- **Fixed corners.** Interface parts keep one place for the whole film: the world jumps, the frame does not.
- **One number as the thread.** A single counter, date or marker in one corner, changing from shot to shot, can tell the whole rise while the pictures go anywhere.
- **Layer order:** scene, then grade, then grain, then bars, then words. Words that speak about the film sit above the grain and stay clean; labels that belong to the world sit under it (`M.cfg.grainZ`).

## Texture

- **Clean words, rough picture.** Texture never touches a line that must be read. Skip it on product screens whose detail matters, and for a brand built on precision.
- **Take it off the screen first.** Something that lives on a screen (a post, a chart, code) looks better re-photographed: show the pixel grid, a 1 to 2 px red and blue fringe at the edges, 4 to 8° of tilt, a shallow focus, 12 to 15 steps a second. Or treat it as print: paper, a torn edge, a real shadow.
- **Grain lives in the darks and the brights**, away from middle tones, where faces and text sit. More on close shots, less on wide ones.
- **One real object among drawings** (a coin, a key, a cup, photographed) makes the rest believable.
- **A material gets one meaning.** If glass is for things that arrive, it is for every thing that arrives and for nothing else.
- **One treatment joins mixed sources.** Footage from ten places becomes one film under one treatment: black and white, one contrast, one grain, one layer of dust. Generated shots need it most.
- **Marks of measuring** (a timecode, a tracking box, a focus scale) in small white type make a still look observed. Once a film.

## Depth

Build three planes: ground, subject, foreground accents. Move them at different rates for parallax (ground 0.3×, subject 1×, foreground 1.3×). Use a shadow only where a thing really stands on something, and one soft one at most: size, light and space separate things better. Give depth to things that have it in life; words and screens stay flat. Keep one light direction for the whole film: a key from the upper left, a soft rim from behind on dark grounds.

CSS 3D carries planes well: phones, cards, browser windows, rings. A phone presented as an object may yaw and pitch (about -14° and 6°) with a slow sway; keep yaw under about 15° whenever its screen text must be read. Modelled objects (a 3D coin, a product) need real renders with alpha, or an honest 2D alternative.

## The camera

- **Push in** 1.0 → 1.08 over a shot for slow emphasis; a **punch-in** to 1.6 to 2× on one control of a UI, 400 to 600 ms with blur, then hold while it acts.
- **Pull back** to reveal that the result was playing inside the product.
- **Counter-motion:** when the hero moves right, let the ground drift left at 20 to 30% of its speed.
- **Follow the action:** the camera arrives at the control before the cursor clicks it, never after.
- **A guide for the eye.** One small thing (a dot, a line, a cursor) can lead the camera through the whole film. It moves on arcs, squashes on contact, and always lands on what the voice is naming. Each of its moves causes something, or it goes.
- **A device belongs to someone, somewhere.** Keep the hand, the desk or the room in the picture with the phone.
- The camera is a wrapper. Move the wrapper; never animate the same property on a parent and its child to fake one move.

## Grounds

- Change the ground between worlds (dark, light, brand colour) and always through a cause (`craft/transitions.md`).
- Every piece has a light and a dark version. On paper, ink, solid fills and real shadows; on dark, white and rim light. Additive glow disappears on a light ground and turns muddy in compression.
- Pieces that hand off to each other (a reel of loops, a hero that cycles pieces) share one ground, so the hand-off never flashes.
- Full-screen linear gradients on dark grounds band under H.264: use a radial gradient, a solid, or a solid with a local glow, and grain at 4 to 7%.
- An accent at 5% opacity vanishes in compression: 15 to 25% for atmosphere, full strength for the focal element.

## Hero video and page text

When a film plays behind a website's copy, the film is the ground and the page owns the words. Keep the film's action out of the copy zone (the right half on desktop, the top third on a phone), keep headline-size type out of the film, and design a light version that needs no veil or shade over it. If a shade is needed for contrast, hang it off the copy block rather than percentages of the screen, so the text keeps its contrast at every height.
