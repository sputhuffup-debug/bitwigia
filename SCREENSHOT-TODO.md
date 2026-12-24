# Screenshot to-do

Everything that still needs Bitwig itself: **11 screenshots, 7 quick checks and 11 project files**.
Do them in this order and you open each project only once.

**Status (2026-12-23):** all 11 screenshots are captured and checks A, B, C, D, F and G are
answered in the lessons. Still open: Check E (needs a Mac) and the project files (see Round 7).

The lessons already work without these. The site shows a dashed "Screenshot coming" box in each
spot, and the picture appears as soon as the file exists.

## Before you start

- [x] Bitwig Studio **5.2.7, 8-Track**, default theme, **Single Display (Large)** profile.
- [x] Window size **1600 x 1000**. Save as **PNG**.
- [x] No plug-ins, user names or file paths in view.
- [x] Capture plain pictures. Outlines and labels can be added later with
      `scripts/annotate_shots.py`.

## Round 1: First Loop (new project)

Follow the module 00 walkthrough from start to end. It doubles as a test of the new lesson.

- [x] **Shot 1:** `modules/00-absolute-zero/images/02-first-loop.png`
    - *Set up:* drum kit, Electric Piano chord and Synth Bass, each clip looped to bar 5. Tempo 110.
      Bass clip open in the editor (A1 on steps 3, 7, 11 and 15). Transport Loop on.
    - *Frame:* full window, bars 1 to 5 filling the Arranger.
- [x] **Check A:** in a *new* project, turn on Transport Loop and press play. Which bars repeat? The
      lesson expects bars 1 and 2.
- [x] **Check B:** note anything in the module 00 steps that did not match your screen.

## Round 2: Module 01 Tour

- [x] **Shot 2:** `modules/01-daw-basics/images/15-sample-on-track.png`
    - *Set up:* tracks `Drums`, `Keys` (Polymer, Electric Piano) and the audio track. Search `kick` in
      the Browser and drag one sample to bar 1 of the audio track.
    - *Frame:* full window with the Browser open, zoomed in so the kick's shape is easy to see.

## Round 3: a recording (new project, one audio track)

Use a microphone, or drag in a short percussion loop instead.

- [x] **Shot 3:** `modules/07-audio-and-sampling/images/03-recording.png`
    - *Set up:* audio track selected and armed, three or four claps recorded, Inspector open with the
      track's input showing near the bottom.
    - *Frame:* full window, the recording filling most of the Arranger.
- [x] **Shot 4:** `modules/07-audio-and-sampling/images/04-cut-and-fade.png`
    - *Set up:* same recording in the Detail Editor. Cut before each hit (Knife, **5**), select all,
      then Auto-Fade (**Ctrl+F**). Zoom in until the fades show.
    - *Frame:* crop to the Detail Editor.

## Round 4: the module 06 song (`Module 06 Song`)

- [x] **Shot 5:** `modules/08-effects-and-modulation/images/12-sidechain.png`
    - *Set up:* Tool on the bass track, with an Audio Sidechain modulator listening to the drums and
      mapped to **Gain** with a negative amount.
    - *Frame:* crop to the Tool device with its modulator column open.
- [x] **Check C:** exactly how do you set the *negative* amount? (Drag the knob down while mapping?)
- [x] **Shot 6:** `modules/09-mixing-and-export/images/04-peak-limiter-device.png`
    - *Set up:* master track selected, Peak Limiter last, the drop playing, Input raised until it just
      catches the loudest hits.
    - *Frame:* crop to the Peak Limiter device.

## Round 5: your course track

Build the Course track sections in order, saving each version. Take each shot before you go on.

- [x] **Shot 7:** `modules/05-synthesis-basics/images/03-course-track-pad.png`
    - *Set up:* `My Track v05`. Five tracks with four-bar clips. Pad clip open in the editor.
    - *Frame:* full window.
- [x] **Shot 8:** `modules/06-clips-and-arranging/images/04-course-track-song.png`
    - *Set up:* `My Track v06`, the whole song laid out, cutoff lane open on Chords.
    - *Frame:* full window, bars 1 to 65 filling the Arranger.
- [x] **Check F:** in the Chords automation menu, what is the filter called for *Cosy Sofa Keys*?
- [x] **Shot 9:** `modules/07-audio-and-sampling/images/05-course-track-audio.png`
    - *Set up:* `My Track v07`, seven tracks. Vocal Chop track selected so Sampler shows.
    - *Frame:* full window, bars 1 to 65 filling the Arranger.
- [x] **Check G:** does the Knife (**5**) cut an audio clip in the *Arranger* into separate clips?
- [x] **Shot 10:** `modules/08-effects-and-modulation/images/13-course-track-fx.png`
    - *Set up:* `My Track v08`, drop playing, Melody track selected so Polymer, its LFO and Delay+ show.
    - *Frame:* full window.
- [x] **Shot 11:** `modules/09-mixing-and-export/images/05-course-track-mix.png`
    - *Set up:* `My Track v09` in the Mixer, drop playing, faders balanced.
    - *Frame:* crop to the mixer strips.

## Round 6: two leftover checks

- [x] **Check D:** add **Key Filter** and **Note Transpose** to any track. Write down the names of
      their main controls (module 04).
- [ ] **Check E:** only if a Mac is handy: the Mac versions of Ctrl+Z, Ctrl+Shift+Z and Ctrl+S
      (module 01). Skip it otherwise.

## Round 7: checkpoint projects

These become downloads on the lesson pages, so a lost learner can carry on. Save each one as a
plain `.bwproject` file (no Collect and Save, no zip) and copy it into the module's `projects/`
folder.

**On hold:** Bitwig writes the account e-mail and the Windows user folder (in the paths to its
own sound packages) into every `.bwproject`. Do not commit a project file until that is solved,
for example with a separate Bitwig login and user account used only for the course. The files
for `First Loop` and `My Track v01` to `v09` exist on the capture PC.

- [ ] `First Loop` → `modules/00-absolute-zero/projects/First Loop.bwproject`
- [ ] `My Track v01` → `modules/01-daw-basics/projects/My Track v01.bwproject`
- [ ] `My Track v02` → `modules/02-sound-fundamentals/projects/My Track v02.bwproject`
- [ ] `My Track v03` → `modules/03-rhythm-and-drums/projects/My Track v03.bwproject`
- [ ] `My Track v04` → `modules/04-notes-scales-chords/projects/My Track v04.bwproject`
- [ ] `My Track v05` → `modules/05-synthesis-basics/projects/My Track v05.bwproject`
- [ ] `My Track v06` → `modules/06-clips-and-arranging/projects/My Track v06.bwproject`
- [ ] `My Track v07` → `modules/07-audio-and-sampling/projects/My Track v07.bwproject` (uses only
      Bitwig's own samples: a choir loop, a noise riser, a crash and a cabassa)
- [ ] `My Track v08` → `modules/08-effects-and-modulation/projects/My Track v08.bwproject`
- [ ] `My Track v09` → `modules/09-mixing-and-export/projects/My Track v09.bwproject`
- [ ] `Module 06 Song` → `modules/06-clips-and-arranging/projects/Module 06 Song.bwproject` (not
      on the capture PC; it has to be rebuilt first)

## When a shot is done

1. Save it under the exact path above.
2. In that module's `shots.yml`, change its `status` from `todo` to `captured`.
3. Run `python scripts/validate.py`. The "Shots still todo" list gets shorter.
4. When a check is answered, fix the lesson and remove its `VERIFY` comment.

## Already covered: do not capture these

Ten new pictures were cut from screenshots you already had, by `scripts/annotate_shots.py`:

| New picture | Cut from |
|---|---|
| 00 `01-song-tour` | 06 `02-arrangement` |
| 01 `14-track-header` | 06 `01-launcher-scenes` |
| 06 `03-song-sections` | 06 `02-arrangement` |
| 08 `06-eq5`, `07-compressor`, `08-distortion`, `09-delay`, `10-reverb` | 08 `01-effects-chain` |
| 08 `11-send-knob` | 01 `04-named-track` |
| 09 `03-peak-limiter` | 09 `02-mixer` |

*Optional, if you have time:* these are enlarged, so they look a little soft. A sharper
`08/01-effects-chain.png` (Bitwig zoomed in) would improve five of them at once. The crop positions in
the script would need updating to match.
