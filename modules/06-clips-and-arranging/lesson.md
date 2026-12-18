---
id: 06-clips-and-arranging
title: Clip Launcher and Arranging
duration_minutes: 75
prerequisites: [01-daw-basics, 03-rhythm-and-drums, 04-notes-scales-chords]
objectives:
  - Sketch ideas as clips and scenes in the Clip Launcher
  - Move a sketch into the Arranger and lay it out as a song
  - Name the common song sections and the job each one does
  - Build energy with adding, removing and changing parts
  - Join sections with transitions such as fills, drop-outs and filter sweeps
bitwig_version: "5.2.7"
edition: 8-Track
---

<!-- Checked in Bitwig Studio 8-Track 5.2.7 by hovering the controls: the Clip Launcher and
     Arranger Timeline buttons above the track headers, an empty slot's "Record clip" dot,
     the "Stop clip" square, each scene's "Launch scene" triangle, the "Switch playback to
     Arranger Timeline" button at the end of each track row, the arranger clip right-click
     buttons CUT / COPY / PASTE / DUPL. / DELETE, Split (Ctrl+E), Insert Silence
     (Ctrl+Shift+P) and Loop Selected Region (Ctrl+L), and the track header's Show
     Automation Lanes button. -->

## Why this matters

A great four-bar loop is not yet a song. Most unfinished tracks die right here, looping
forever. This module shows you how to jam ideas quickly, then stretch them into a track that
takes the listener somewhere.

## Concepts

### Two ways to play: the Launcher and the Arranger

Bitwig gives you two places to put clips.

The **Clip Launcher** is a grid of slots. Each track has a column of slots, and each slot can
hold one clip. You start and stop clips whenever you like, in any order. It is a sketchpad
for jamming.

A row of slots across all tracks is a **scene**. Launch a scene and every clip in that row
starts together. A scene is like one section of a song: "verse", "drop" and so on.

The **Arranger** is the timeline from module 01. Clips sit at fixed places in time and play
from left to right. It is where the finished song lives.

Most producers jam in the Launcher, then lay the song out in the Arranger.

### Song structure

**Song structure** is the order of the sections in a track. Each section has a job:

| Section | Job | Typical length |
|---------|-----|----------------|
| **Intro** | Set the mood, invite the listener in. Few parts. | 8 to 16 bars |
| **Verse** | Tell the story. Medium energy, room to breathe. | 16 bars |
| **Build-up** | Raise tension. Rising sounds, busier drums. | 8 bars |
| **Chorus** or **drop** | The payoff. Everything at once, the main hook. | 16 bars |
| **Breakdown** | Take things away. A breather, often just pads and melody. | 8 to 16 bars |
| **Outro** | Wind down. Remove parts until it ends. | 8 to 16 bars |

Pop songs say chorus; dance music says drop. Same job: the moment the listener was waiting
for.

![Energy over a typical dance track](figures/energy-curve.svg)

### The energy curve

Think of your track as a hill walk, not a flat road. The **energy** goes up and down: low in
the intro, rising in the build, peaking in the drop, falling in the breakdown, peaking again.

You change energy by:

- *Adding or removing parts.* The simplest and strongest move. Drums alone, then bass, then
  chords, then the lead.
- *Changing what a part plays.* Hi-hats from eighths to sixteenths, chords from long pads to
  short stabs.
- *Opening the filter.* Darker in the verse, brighter in the drop.
- *Changing the range.* Melodies higher, bass lower in the big moments.

!!! flavor "Make the drop hit harder"
    The drop feels big because of what came just before it. Take things *away* right before
    it: cut the kick for the last bar of the build, or leave a half-beat of silence. The
    contrast makes the return hit like a truck.

### Transitions

A **transition** is a small move that tells the listener "something new is coming". Without
them, sections feel stuck together with tape.

- A **fill** is a short burst of extra drum hits at the end of a section: a snare roll, a tom
  run, a busier hi-hat.
- A **drop-out** removes the drums (or everything) for one beat or one bar before the next
  section.
- A **riser** is a sound that climbs in pitch, volume or brightness to build tension, such as
  noise with a slowly opening filter.
- A **filter sweep** slowly opens or closes the filter on a part across the last bars.
- A **crash** cymbal on the first beat of a new section marks the start.

### Automation

**Automation** records a knob's movement on the timeline, so it moves by itself every time the
song plays. Filter sweeps for a build, a slow volume fade in the outro, more reverb in the
breakdown: all automation.

In the Arranger, each track can show automation lanes under it. A line in a lane shows the
knob's value over time, and you draw or drag its points.

## Walkthrough

### 1. Sketch in the Clip Launcher

1. Create a new project at 120 BPM. Make three instrument tracks: `Drums` (Drum Machine),
   `Bass` and `Chords` (Polymer presets). You can use parts from earlier modules.
2. Click :bw-clip-launcher: above the track headers if the Launcher is hidden.
3. Double-click an empty slot on the Drums track to make a clip there, and program a simple
   beat. Do the same for Bass and Chords in the same row.
   <!-- VERIFY: double-clicking an empty Clip Launcher slot creates a new clip -->
4. Click the triangle on a clip to launch it. Click the square on the track row to stop it.
5. Click the triangle on the scene's name at the top of the row to launch the whole row.

### 2. Make a few scenes

1. In the next row, copy the drum clip and make a busier version (add hi-hats or a fill).
2. In a third row, keep only the chords, maybe as a long pad.
3. Name the scenes `Verse`, `Drop` and `Break`.
   <!-- VERIFY: how to rename a scene (double-click its name, or the Inspector) -->
4. Launch the scenes one after another and listen to the song taking shape.

![Three scenes in the Clip Launcher](images/01-launcher-scenes.png)

### 3. Move it to the Arranger

1. Click :bw-arranger: to show the Arranger Timeline.
2. Drag each clip from the Launcher into the Arranger at the bar where you want it.
   <!-- VERIFY: dragging a Launcher clip onto the Arranger Timeline copies it there -->
3. If a track keeps playing its Launcher clip instead of the Arranger, click the **Switch
   playback to Arranger Timeline** button at the right end of that track's row. Launching a
   scene takes over every track, even ones with an empty slot in that row, so check them all.

### 4. Lay out the song

Aim for this 64-bar layout. Use the right-click menu's **DUPL.** to repeat clips, or copy and
paste them.

| Bars | Section | Parts |
|------|---------|-------|
| 1 to 8 | Intro | Chords only, filter low |
| 9 to 24 | Verse | Drums, bass, chords |
| 25 to 32 | Build-up | Busier drums, filter rising |
| 33 to 48 | Drop | Everything, busiest drums |
| 49 to 56 | Breakdown | Chords and lead only |
| 57 to 64 | Outro | Drums and bass, then fade |

### 5. Add transitions

1. At the end of the build, cut the kick for the last bar: select the kick notes in that bar
   and delete them, or **Split** the clip (**Ctrl+E**) and delete the end.
2. Draw a snare roll in the last two beats before the drop: sixteenths, then thirty-seconds.
3. Need more room before a section? Select a range and use **Insert Silence**
   (**Ctrl+Shift+P**) to push everything after it later.

### 6. Automate a filter sweep

1. On the Chords track, click :bw-automation-lanes: in its header.
2. An automation lane opens under the track, showing *Mixer Volume*. Click that name and
   choose **Polymer > Modules > Low-pass MG > Cutoff Frequency**.
3. Double-click in the lane at bar 25, near the bottom, to add a low point. Then double-click
   at bar 33, near the top, to add a high point. Bitwig draws a ramp between them.
4. Play from bar 21 and listen to the build lift into the drop.

![A finished 64-bar arrangement with a filter sweep](images/02-arrangement.png)

!!! play "Play around"
    - **Subtract, don't add.** Copy your drop, then make a breakdown from it by muting
      everything except one part. Which part carries the emotion on its own?
    - **Fake the drop.** End the build, then bring back only the bass for two bars before the
      full drop. Tease them.
    - **Silence is loud.** Put one beat of total silence before the drop. Then try half a
      beat.
    - **Swap the order.** Try starting the track with the breakdown. Does it work as an intro?
    - **Launcher jam.** Before arranging, launch scenes live in different orders while the
      transport runs. Remember the order that felt best.

## Common mistakes

- **The eternal loop.** Eight minutes of the same four bars. Change something every 8 bars,
  even if it is small.
- **Everything from bar 1.** If the intro already has every part, the drop has nowhere to go.
- **No contrast before the drop.** A build that just gets louder feels flat. Take something
  away right before the big moment.
- **Sections that do not line up.** Keep sections to multiples of 4 or 8 bars so they land on
  the downbeat.
- **Launcher clips overriding the Arranger.** If a track ignores your arrangement, switch its
  playback back to the Arranger Timeline.

## Recap

- The Clip Launcher is a jam grid; a scene is a row of clips that launch together.
- The Arranger is the finished timeline. Sketch in the Launcher, then lay the song out in the
  Arranger.
- Sections such as intro, verse, build-up, drop, breakdown and outro each have a job in the
  energy curve.
- Energy comes from adding and removing parts, changing patterns and opening filters, joined
  by transitions such as fills, drop-outs and sweeps.
