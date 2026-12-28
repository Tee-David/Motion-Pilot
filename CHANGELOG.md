# Changelog

All notable changes to Motion Pilot are documented here. The project follows Semantic Versioning.

## [1.3.1] - Unreleased

### Added

- One film in two shapes: how to direct each scene again for the tall frame, where captions go, and when to make the tall stills
- The pipeline: an order for long renders, and a frame check for films over about 30 s
- `references/tech/connect-more.md`: optional tools to connect (3D shots from Blender, recorded sound libraries, stock photos, a second computer for renders), what each gives back, and the rules for keys, licences and private setup notes
- Two lessons from the tall version of a finished film, and one rule for a drawn person who becomes a real one

### Fixed

- `render.py` and `new_project.py` run on Windows without WSL
- The install step in the getting started guide works for a skill install

## [1.3.0] - Unreleased

### Added

- `references/process/unslop.md`: a required pass that takes the generic out of a film, on the plan and again on the finished piece. Nine groups of signs (story, words, design and type, layout, movement, cuts, pictures and 3D, sound, voice), each with a check and a fix, a way to decide how much to change, and what to do about the tasteful look that is left. Method adapted from Damir Sokolovsky's Unslop (CC BY 4.0)
- Real sounds: `sound.py --kit DIR` plays your own recordings, placed by the moment they arrive, with takes in turn and a `credits.csv` check; `--kit-only`; `--room` for a quiet real room; `sound: 'name'` on any cue
- Sound: one sound world for a film, a reason for every cue, mix levels for voice, music and effects, a filter change as a scene change, music cut on the bar
- Transitions: speed ramps with their exact curve and frames, a drawn flash, flash safety, changes of form (recognise, hold, change, hold), a still that starts to move, the edge-on turn, the line that leads
- Pace: a measured energy map, rests inside fast films, whole then parts, what a pause is for
- Colour in order (light, all down, one up), depth only where life has it, one meaning for a material
- Story: ten questions before any film, the script read by someone who knows nothing, length agreed after the script is timed
- Labels: what they answer and how long they stay
- Fourteen lessons from a corrected two-minute film, a table of render faults, and four more client requests translated

### Changed

- `SKILL.md` is about 40% shorter. It keeps what changes a decision, and the detail is in the reference files
- The signs of generated motion stood in five places. They now stand in one, `unslop.md`; genre files keep only the signs of their own kind of piece
- The style library holds families, measured pace and loudness, and principles. It no longer names films, brands or people
- The storyboard comes after the first unslop pass, and sound is roughed in before the build

### Removed

All of it is still in version 1.2.0 in the git history.

- The entry for each of the 33 studied references (look, motion, sound, palette) and the files `taste/library/analysis.json` and `index.json`
- The ten calibration tells in `SKILL.md`, merged into the unslop pass
- From `SKILL.md`: the long paragraphs on motion principles, springs, overlap and rhythm, which repeated `craft/timing-and-easing.md` and `craft/principles.md`
- From `craft/sound.md`: repeated advice on beds, ducking and stock whooshes

## [1.2.0] - Unreleased

### Added

- The joins between shots are planned before the shots: a SEAMS line for each in the spec and the storyboard (what causes it, what survives it, where the eye is), and a budget of two showpiece moves
- Transitions: match cuts and match runs, a burn through, swell to ground, text that pushes picture, a drawn mark over the cut, return with a change, each with exact frames where they matter
- Energy over a whole film: loud and quiet moments marked first, pattern breaks, counters that open near their figure, a no-voice reading test, frame rate as a finish
- Sound: what leads, four jobs for every effect, work in passes, an effects-only test, one planned silence, tails and bridges, the key of the track
- Composition: the scene and the interface kept on separate layers, texture under clean words, muting the rest to light the one
- Words with pictures, finding the line before writing it, the line to post with the film, a script skip test
- `sound.py`: `--stems`, `--silence`, `--ring`, `--hold-lows`, `--key`; `reverse` and `build` cues; `dur`, `align`, `panTo`, `pitch`, `lp` and `hp` on any cue; repeats vary slightly; a report that counts the four jobs and names a build-up with nothing to land on
- `analyze_reference.py`: a seam sheet (five frames across every change), motion in each tenth of the film, where the sound stops, how many changes have a sound on them, and `--crop` for a film shown inside a bigger frame
- `review.py`: the same measurements, a one-pace flag and `--crop`; four defects (D16 to D19) and the scroll test
- Engine: `M.count`, `M.cfg.grainZ` and `M.cfg.grainFps`

### Fixed

- Synthesised effects were mostly hidden under the music. Each is now set against the bed around it (`--no-fit` for the old fixed levels), and the master keeps more headroom so it stays under -1 dBTP after AAC
- The keynote and kinetic templates started their riser so late that it peaked after the impact it announces
- Mixing under a voice took minutes and now takes seconds
- `sound.py` pointed to a file that does not exist, and skipped unknown cue types without saying so

## [1.1.0] - Unreleased

### Added

- `references/process/references.md`: studying a reference for why it holds people before how it moves, turning it into three principles, proving each reached the work, working in rounds, and keeping the lesson
- Story in the right dose: a table of how much each kind of piece needs, from none (hero loops, preloaders) through one question and its answer (logo reveals) to the full shape (20 s and over)
- In storylines, the spec and the storyboard: the one-breath retelling, the question and when it is answered, beats joined by "but" and "therefore", set-ups and payoffs, and a count of stages
- A first review pass that asks whether anyone would stay, four defects (D12 to D15) and more client requests translated into changes
- `analyze_reference.py` writes the opening two seconds, a beat sheet (one settled frame after every change event) and a half-filled study card
- Seven lessons from corrected work, and what nine library references teach about holding attention

### Changed

- Your references, lessons and brand profiles now live in `motion-notes/` in your own project. Before this they were kept inside the skill's folder, where reinstalling or updating the skill deleted them. Copy any you added there before you update.
- The skill agrees which files will be posted and finishes one master first, instead of rendering every format and theme by default

## [1.0.0] - 2026-10-26

### Added

- `SKILL.md`: the steering document, with Film, Web motion and Review modes, the house taste, principles as numbers, the tells of generated motion, a decide-twice process and the engine contract
- The brief: materials offered as a menu, where to find references, voice and music options, variants, and plain language for non-specialists
- Process references: storylines (devices and forms), the SPEC, storyboards, measured review with a defect table and ranked notes, delivery
- Craft references: principles in animator's terms, timing and easing, transitions with a cause, type in motion, logo construction, composition, sound, voice, copywriting
- Ten genre playbooks: brand film, product demo, explainer, launch ad, logo reveal, web motion, hero loop, data story, kinetic type, showreel
- A 33-reference style library with measured pacing, palette and loudness, and a ledger of lessons from approved work
- Engine: deterministic scenes, shared cubic-bezier curves by role, a damping spring, perceptual scale, posterise; components and three templates
- Scripts: brand probe, reference analysis with change events and holds, project scaffold with facts, storylines and spec files, font fetch, render, synthesised sound, voice alignment and time maps, ElevenLabs and local voices, QC and review
- The Motion Pilot logo: a paper plane at the end of a dotted loop-the-loop, with light, dark and stacked lockups, an outlined Space Grotesk wordmark and a favicon (`assets/logo/`)
- Worked examples: a voice-led social reel and two shipped preloaders with page transitions
