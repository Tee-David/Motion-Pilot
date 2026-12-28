![Motion Pilot](assets/social-preview.png)

[![Check](https://github.com/Tee-David/Motion-Pilot/actions/workflows/check.yml/badge.svg)](https://github.com/Tee-David/Motion-Pilot/actions/workflows/check.yml)
[![skills.sh](https://skills.sh/b/Tee-David/Motion-Pilot)](https://skills.sh/Tee-David/Motion-Pilot)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-motion--pilot-111118.svg)](skills/motion-pilot/SKILL.md)

Motion Pilot is an Agent Skill: a set of instructions, references and scripts that makes your coding agent work like a motion director. It plans, builds and checks brand films, product demos, explainers, ads, logo reveals, website loops and preloaders. It also reviews motion made by anyone.

It is for founders, marketers, designers and developers who want motion that belongs to their brand. You do not need to know motion design: it asks in plain words, and "just go" is always a valid answer.

The current version is **1.3**. [See what is new](#what-is-new-in-13).

[![The Motion Pilot intro: a paper plane glides in, loops once laying a dotted trail, lands and becomes the logo, then the install command types out](assets/intro/motion-pilot-intro.gif)](assets/intro/motion-pilot-intro-dark.mp4)

*Made with Motion Pilot 1.0. Watch with sound: [navy](assets/intro/motion-pilot-intro-dark.mp4) · [paper](assets/intro/motion-pilot-intro-light.mp4)*

## Install

```bash
npx skills add Tee-David/Motion-Pilot
```

This needs Node.js. It works with Claude Code, Codex, Cursor, OpenCode and the other agents that the [skills CLI](https://skills.sh) supports. Restart your agent after the install.

To install by hand, copy the folder `skills/motion-pilot` into your agent's skills folder, for example `.claude/skills/` or `.agents/skills/`.

To update later, run `npx skills update motion-pilot`. An update replaces the skill's folder, so keep your own notes in `motion-notes/` in your project.

### Tools for rendering

You need no extra tools to plan, pitch or write the spec. To make stills and video files, install these:

```bash
pip install "playwright>=1.40" "numpy>=1.24" "pillow>=10.0" "scipy>=1.10"
python -m playwright install chromium
```

You also need Python 3, and `ffmpeg` on your PATH. In a clone of this repository, `pip install -r requirements.txt` installs the same Python packages.

**On Windows,** version 1.3.1 and later render without WSL. Version 1.3.0 needs WSL, because its file lock exists only on Linux and macOS.

| Optional | For |
| --- | --- |
| `pip install faster-whisper` | Matching the picture to a voice recording |
| `pip install kokoro-onnx soundfile`, and the Kokoro model files | A free local voice for drafts |
| `ELEVENLABS_API_KEY` in your environment | A voice from ElevenLabs |

## Start a job

Ask your agent for what you want. You do not need to name the skill.

> Make a 15 second launch reel for my app, tall and wide. Here is the site: example.com. I like how this one moves: [link].

> Turn my logo into a preloader for my website. The SVG is attached.

> Review this animation and tell me why it feels cheap.

There are four ways to use it:

| Mode | Use it for | What you get |
| --- | --- | --- |
| **Film** | Brand film, product demo, explainer, ad, reel, data story, logo reveal, hero loop | An MP4 in the shapes and themes that you agree on, such as 16:9 and 9:16, light and dark |
| **Web motion** | Preloader, page transition, hero motion, button states | CSS motion that never blocks the page and respects reduced motion |
| **Review** | Any finished video or web animation | Measurements, contact sheets and ranked notes: what is wrong, where, and the exact change |
| **Study** | A film that you like | Why it holds people, and three principles to use without copying it |

The more you give, the more the piece is yours. All of this is optional:

- **Your brand:** the logo as SVG, colours and fonts, or only your website address.
- **Your material:** real screens, photos, past work.
- **A reference that you love:** a link or a screen recording, and the moment that made you save it.
- **Your idea of the flow:** "starts with the problem, ends on the logo", or a rough list of scenes.
- **Voice and music:** your own files, a generated voice, a built-in music bed, or silence.

## Go further

Motion Pilot works alone. It can also use what you connect to your agent, and how far it goes depends on you:

- **3D:** Blender for a modelled product or a real camera move.
- **Recorded sound:** a sound library, or recordings from your phone.
- **Pictures and voice:** your own photos, a stock library, a generated or a real voice.
- **More power:** a second computer or a server for long renders.

All of it is optional. The [guide to connecting more tools](skills/motion-pilot/references/tech/connect-more.md) says what each one gives a film, how to test it, and how to keep your keys and your setup private.

## From brief to finished film

1. **Brief.** The agent studies your site, files and references. Then it asks at most five questions in one message.
2. **Three storylines.** You get three different films in words, with one recommended. **You pick one.**
3. **Spec.** The film becomes numbers: colours, type sizes, curves, each shot, each join between shots, and the sound.
4. **First unslop pass.** The agent looks for generic choices in the plan, while a fix is still only a sentence.
5. **Storyboard.** You see one still for each shot, taken from the real build. **You approve it** before anything is timed.
6. **Sound and voice.** The words, the shape of the music and the silence set the timing.
7. **Build.** First stills, then a rough cut at 720p, then full size.
8. **Review and second unslop pass.** Would anyone stay? Is it well made? Is it yours? The agent looks at the frames and fixes what fails.
9. **Delivery.** You get the files, what was measured, what was only looked at, and every claim to confirm.
10. **Rounds.** Your notes change only the shots they touch. The lessons go into `motion-notes/` for your next piece.

The dose of story depends on the piece. A logo reveal gets one question and its answer. A hero loop, a preloader or a small interface move skips the storylines.

## What is new in 1.3

- **The video study.** The findings from about 40 short films are now in the skill, in words and numbers and with no names. They cover joins between shots, speed ramps, changes of form, pace, and thirteen families of look. See the [style library](skills/motion-pilot/references/taste/style-library.md) and [transitions](skills/motion-pilot/references/craft/transitions.md).
- **Sound tools.** `sound.py --kit` plays your own recordings and places each one by the moment its sound arrives. It names any sound without a line in the kit's credits file. `--room` lays a quiet real room under a film with no music. See the [sound guide](skills/motion-pilot/references/craft/sound.md).
- **Film lessons.** Fourteen lessons from one corrected two-minute film were added. Each gives what happened, why, and the rule that prevents it. See the [lessons](skills/motion-pilot/references/taste/lessons.md).
- **The unslop pass.** This required check looks for generic choices in nine groups: story, words, design and type, layout, movement, cuts, pictures and 3D, sound, and voice. A sign is a reason to look again, not a ban. See the [unslop pass](skills/motion-pilot/references/process/unslop.md).
- **A shorter `SKILL.md`.** It is about 40% shorter, and the detail is in the reference files.

Versions 1.1 and 1.2 came to `main` together with 1.3. They added the way to study references, the plan for joins between shots, and more sound controls. The [changelog](CHANGELOG.md) has the full list.

## What is in the repository

| Folder in `skills/motion-pilot/` | What it holds |
| --- | --- |
| `SKILL.md` | The main instructions, which your agent reads first |
| `references/process/` | The steps: brief, references, storylines, spec, unslop, storyboard, review, delivery |
| `references/craft/` | Principles, timing, transitions, composition, type, logos, copy, sound and voice |
| `references/genres/` | Ten playbooks, one for each kind of piece |
| `references/taste/` | The style library and the lessons |
| `references/brands/` | A brand profile template and one worked profile |
| `references/tech/` | The engine's functions and the render steps |
| `engine/` | The code that draws each frame from the time alone, so any frame can be made again |
| `templates/` | Three starting points: `keynote`, `app` and `kinetic` |
| `scripts/` | Tools to read a brand site, study a reference, start a project, render, make sound, fit a voice, and check the result |
| `fonts/` | Space Grotesk and Outfit, with their licences |
| `reference-implementations/` | A voice-led reel and two preloaders, to read as examples. They do not run on their own |

Outside the skill, `docs/` holds the guides and `assets/` holds the logo and the intro film.

## Limits

- **No film has been made with 1.3 yet.** The automatic checks pass, but they only confirm that the code and links are sound, not how a film looks.
- **It cannot hear.** It measures loudness, peaks and timing. A person must listen to the mix and the voice.
- **It cannot model or illustrate.** The engine draws type, interfaces, flat shapes and simple CSS 3D. Modelled objects, real places and illustrated people need your files or another tool.
- **The built-in music is simple.** For a film that must move people, a licensed track or a musician is better.
- **The ElevenLabs script has not been tested with a live key.** Use `--dry-run` first, or make the voice in the ElevenLabs web app and give the file to the agent.
- **Rights and claims stay with you.** Confirm the licence of each track, sound, font and clip, and each number or name on screen.

## Documentation

- [Getting started](docs/getting-started.md), with the commands that your agent runs
- [How Motion Pilot works](docs/how-it-works.md)
- [Roadmap](ROADMAP.md)
- [Changelog](CHANGELOG.md)
- [Contributing](CONTRIBUTING.md): open an issue before a large change
- [Security](SECURITY.md): what the scripts open and download

## Licence and credits

Motion Pilot is created and maintained by **Taiwo David Dayomola**, Senior Software Engineer. It is under the Apache License 2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).

- The Space Grotesk and Outfit fonts are under the SIL Open Font License 1.1. The licence texts are in [`fonts/`](skills/motion-pilot/fonts).
- The unslop pass adapts the method of [Unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky, under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). It was rewritten for motion.
- The story method adapts an article by Tuan Le. The credit is in [storylines.md](skills/motion-pilot/references/process/storylines.md).
