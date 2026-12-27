# Render pipeline, delivery and QC

## Fast loop
1. `new_project.py DIR --style X` → edit `project.js` (copy, assets, timing).
2. `render.py DIR --w 1920 --h 1080 --dur N --sheet 0.5,2,4,6 --sheet-out s.jpg` → **look at it** (both orientations, both themes).
3. Fix layout, then sound: `sound.py ... --stems audio/` → read its report (jobs, build-ups with no landing), check `sfx.wav` against the picture, then loudness and peak.
4. Full render, detached: `setsid nohup python scripts/render.py DIR ... > log.txt 2>&1 &` and poll the log. Output parts cache in `DIR/.parts/` so a stopped job resumes.

**Three sizes.** Stills at 640 px while you design, one full rough cut at 720p for timing, then full size. Look at 12 to 20 stills after each change.

**Render slow parts once** (3D, drawn scenes, cut-outs) and reuse them. Write to a temporary name and rename when done, so that a half file never counts as finished. **When seconds are added late**, keep a map from old time to new time, move the finished frames and render only the new ones.

## Long renders

1. **List every rendered part first**: drawn scenes, single inserts, device bodies, mouth shapes, backgrounds, in each shape. One missing part stops the last render.
2. **Render one frame of each scene in each shape.** It finds missing parts and wrong sizes in minutes.
3. **Keep the order**: parts that are rendered once, then frames, then sound, then the file. Start a step only when a check shows that the step before is complete. A finished marker is not proof: count the frames.
4. **One queue uses the whole processor.** Two heavy renders side by side gain nothing. Log each frame, and watch the count rather than the running program.
5. **After a stop or a fix**, keep the finished frames and delete only those that the fix touches. Copy code and finished parts off the machine after each step, with a line on what is done and what is next.
6. **On simple 3D parts**, try fewer samples with a denoiser. In one film, 16 samples in place of 28 took about a quarter off each part.

## Formats
- Always re-layout per aspect ratio (`M.V` flag, `u=Math.min(W,H)/1080`); never crop 16:9 into 9:16.
- A filmed look: `--fps 24 --sub 4 --shutter 0.5`. A hand-made look: step the pictures with `M.poster`, keep words and interface smooth.
- Social masters: 1920x1080 and 1080x1920, 30fps, `--sub 2` motion blur, final `-crf 17-18`, AAC 256k, `+faststart`.
- **Website hero:** muted, seamless loop (last frame = first frame), 15-30s, 2.5-4 MB per file (`-crf 26 -maxrate 2200k -bufsize 4400k -g 60`), plus a poster JPG. Design for text zones: no big type where the page headline/buttons sit; bake a dark/light shade where HTML text lands; remove headline-size type from the video (the page has its own). Offer `<video autoplay muted loop playsinline>` with desktop/mobile `<source media>` variants, and a reduced-motion still.
- Hero loop: finish with a circular reveal of the opening frame; check first/last mean diff < 1.
- Light + dark variants: ship both from one build (`?theme=` + tokens). The hero text colour on the site must flip too; tell the developer.

## Hard-won gotchas
- **Background jobs die when the chat turn ends.** Always `setsid nohup`, one script per pipeline, write a `*_ok.txt` after each stage; on resume check what finished.
- **Never run two pipelines on the same outputs** (corrupted MP4s). `render.py` takes a project lock; ffmpeg encodes that write the same file must be sequenced in one script. Never `pkill -f` a pattern that matches your own command.
- **Shell command cap ~300 s:** keep long work in the background and poll.
- **Warm the scene state:** a chunk starting mid-scene works here because scenes are pure functions of time; if you add state, don't.
- **Re-cut by splicing** with ffmpeg `trim`+`concat` filter from CRF 14 masters, then encode once. Inspect frames either side of each join.
- **Fonts/images must be loaded before frame 1** (`M.ready()` does it).
- **Playwright Chrome needs `--allow-file-access` only for some setups;** the renderer opens `file://` pages directly.
- **Next.js `/_next/image` rejects most widths:** fetch originals.
- **Whisper:** pass a numpy array, not a path.
- **Emoji:** don't rely on an emoji font; use inline SVG icons.
- When a transform misbehaves, read back computed values with a debug evaluate instead of guessing.

## Faults, and what fixes them

| You see | Cause and fix |
| --- | --- |
| White haze in a deep scene | Transparent layers add up. Make the far layers opaque, tint them, then blur |
| A cut-out with a hard edge after blur | It touches the edge of its own texture. Leave empty space around it first |
| A flash over the whole picture during a camera move | An object went behind the camera. Skip it there |
| A shadow that appears before its paper | Two objects. Move them as one |
| Bodies visible under a desk | Clip each layer at the front edge of the furniture |
| A sound earlier than its picture | The cue was timed from the script. Take the landing time from the code |
| Words missing only in the tall version | One module kept its own frame size. Set the size in one place, and check the tall version from the first still |
| Halo round a cut-out person | Check hair, ears and glasses on white and on dark before use |
| A drawn mouth that does not speak | Drive a few mouth shapes from the loudness of the voice in 10 ms steps, smoothed. Never on a real face |

## The frame check (a film over about 30 s, in each shape)

1. Count the frames and look for gaps.
2. Make sheets of stills about 2 s apart over the whole film.
3. At each join, look at the frame before, on and after it.
4. In each change of form, look at every eighth frame.
5. Look at one full-size frame of the busiest scene, and at the same frame in the small copy.
6. Measure the finished file, as below.

## QC (every file, before saying done)
`python scripts/qc.py out.mp4 --expect-frames N --expect-dur S --audio [--loop] --sheet 1,3,5,... --black --freeze`
Then look at the sheet: text fits, hook centered, nothing clipped, no tile over a headline, splices clean, correct theme. Say what you checked by measurement and what by eye; you cannot hear the audio. Then run `scripts/review.py` (`process/review.md`).

## Hand-off note (always include)
Files + sizes + durations; what changed; claims/stats in the copy to be confirmed; assets that are recreated rather than real; developer notes for heroes (chapter times if any, theme switching, autoplay attributes).
