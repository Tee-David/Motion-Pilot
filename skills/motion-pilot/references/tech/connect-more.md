# Connect more tools (all optional)

The skill is complete with Python, a browser and ffmpeg. Everything here is extra. What a person can reach depends on their machine, their accounts and what they want to make, so the same skill can end in a type-only teaser on a laptop or a film with modelled products and recorded sound.

**How to use this file.** Start from the film, never from the tool. Look at what the person already has (their files, their connected tools, their machine), name the one addition that would change this piece most, say what it costs in money, disk and time, and let them choose. Install nothing and open no account without a yes. If the answer is no, make the best film with what is there.

| The film needs | Connect | What comes back |
| --- | --- | --- |
| A modelled product, a room, a real camera move | Blender, by its command line or an MCP server for Blender | PNG frames with a clear background, or a finished shot |
| Sounds of real things | A recorded sound library, or a phone and a quiet room | A folder for `sound.py --kit` |
| Real places, people and objects | The person's own photos first, then a stock library with an API | Files in `assets/`, with a line each in `facts.md` |
| A voice | ElevenLabs, a local voice, or a person with a microphone | A voice file, which becomes the clock (`craft/voice.md`) |
| Longer or larger renders | A second computer or a rented server | The same frames, made while the laptop is free |
| Designs that exist already | A design tool's export or connector | SVG parts and exact values, never a redrawn copy |

## 3D shots

- **Decide what is 3D.** One hero object in a film is usually enough. Words and interfaces stay in the engine, where they are sharp.
- **Share the clock.** Same frame rate, same length, and the same start frame as the shot in the SPEC. Render with a clear background so that the ground stays in the engine:

```bash
blender -b shot.blend -o //frames/f_#### -F PNG -x 1 -a     # Film > Transparent on in the file
```

- **Bring it in as numbered pictures.** Create all the images once in `build`, and in `update` show only the picture for this time: `Math.min(n-1, Math.max(0, Math.floor(lt*fps)))`. The frame stays a pure function of time. A `<video>` element does not.
- **Grey first.** Block shape, camera and light in one plain grey, and check the stills before materials.
- **No graphics card?** Cycles works on the processor, slowly. Render one frame at full size, multiply by the number of frames, and tell the person the time before you start.

## Recorded sounds

- [Sonniss GameAudioGDC](https://sonniss.com/gameaudiogdc) gives away large bundles of professional recordings. At the time of writing, the licence allows paid work without credit. It does not allow selling the sounds on their own or using them to train AI. Freesound and Openverse have single sounds under several licences.
- Read the licence that comes with the files, keep a copy beside them, and write each sound in the kit's `credits.csv`.
- The bundles are many gigabytes. Ask before a large download, and take one part first.
- Choose five to ten sounds from one world (`craft/sound.md`), copy them into a kit named by cue, and leave the library where it is.

## A second computer

- Install the same things there: the skill, the Python packages, a Chromium for Playwright and ffmpeg. A small server without a screen works.
- **Test the whole chain first**: two seconds at 640x360 with one sound, then `scripts/qc.py`. It finds a missing library in a minute instead of in the middle of a night render.
- Set `CHROME_PATH` if the browser is not where Playwright puts it. On Linux, `python -m playwright install-deps chromium` adds the system libraries.
- Run the render detached, copy the finished parts back after each step, and compare one frame from both machines. Fonts are the usual difference.
- If it is rented by the hour, turn it off when the render ends and check that it is off.

## Rules that do not change

1. **Keys stay out of the project.** They go in the environment or a secret manager, never in a film's folder, a prompt, a log or a commit.
2. **Setup notes stay with the person.** Machine names, paths and accounts go in their private `motion-notes/`, never in a file that they share. An update of this skill wipes anything saved inside its folder.
3. **Each outside file has a source and a licence** before it is on screen or in the mix.
4. **Respect the site it comes from.** Use its download button or its official API, follow its terms, and leave a human check to the human.
5. **A tool is not an idea.** If the film is thin, 3D makes it an expensive thin film. Go back to the storylines.
