---
id: 03-rhythm-and-drums
title: Rhythm and Drums
duration_minutes: 90
prerequisites: [01-daw-basics, 02-sound-fundamentals]
objectives:
  - Explain beats, bars, time signatures and note subdivisions
  - Name the main parts of a drum kit and the job each one usually does
  - Load a drum kit with Drum Machine and create a note clip
  - Program a drum pattern in the Detail Editor on a 1/16 grid
  - Use velocity to make a pattern feel more human
  - Recognise and program the basic drum pattern of several genres
bitwig_version: "5.2.7"
edition: 8-Track
---

<!-- Facts checked against the Bitwig Studio 5.2 User Guide (July 2024): Pointer/Pen tools 3.1.4,
     beat grid 3.1.2, time signature 2.3.3, clip length and looping 5.1.3 / 5.1.8,
     Detail Editor for notes 11.1, drawing notes 11.1.1.1, velocity 11.1.2.1,
     Drum Machine 16.1.2.1 / 19.7.1, Groove 2.3.2. -->

## Why this matters

Drums are the heartbeat of most modern music. A simple, steady drum pattern makes even a
rough idea feel like a song. In this module you will program your first beat, note by note,
and learn the handful of words producers use to talk about rhythm.

## Concepts

### Beats, bars and time signatures

You met beats and bars in module 01. Quick reminder: the **pulse** is the steady heartbeat you
nod to. A beat is one count of it. A bar is a group of beats.

A **time signature** says how many beats are in each bar. It is written like a fraction.
**4/4** means four beats per bar, and it is by far the most common in pop, rock, hip hop and
dance music. You count it "1, 2, 3, 4, 1, 2, 3, 4". Bitwig shows the time signature in the
transport, next to the tempo. Every new project starts in 4/4, and this course stays there.

### Subdivisions

Beats can be split into smaller, equal steps. These are called **subdivisions**. In 4/4:

| Name | How many per bar | Counted |
|------|------------------|---------|
| Quarter notes | 4 | 1, 2, 3, 4 |
| Eighth notes | 8 | 1 and 2 and 3 and 4 and |
| Sixteenth notes | 16 | 1 e and a 2 e and a ... |

Bitwig writes these as fractions of a bar: 1/4, 1/8 and 1/16. Most drum patterns are built on
a **grid** of sixteenth notes: 16 equal steps per bar. Each step can hold a hit or stay empty.

Hear each row of the table. Say the counts out loud with it. It feels silly, and it works.

:demo-count:

The beat stays exactly as fast. Only the slices get thinner. That is the whole idea.

### The drum kit

A **drum kit** is a set of drum sounds that each do a different job. You will meet these all
the time:

- The **kick** (bass drum) is the low thump. It drives the music forward.
- The **snare** is the sharp crack. A **clap** often does the same job in electronic music.
- The **hi-hat** is a short "tss". A **closed hi-hat** is tight and short; an **open hi-hat**
  rings longer. Hi-hats usually keep time with steady eighths or sixteenths.
- **Toms** are pitched drums used for fills. **Cymbals** such as a **crash** mark big
  moments, like the start of a new section.

![Kick, snare and hi-hat: what each hit looks like](figures/drum-anatomy.svg)

!!! flavor "Make each drum hit harder"
    - *More boom* in the kick: pick a longer, lower kick, or pitch it down a little.
    - *More snap* in the snare: layer a clap on top, or choose a snare with a sharp start.
    - *More drive* from the hats: switch from eighths to sixteenths. Same tempo, more rush.
    - *More space:* take a hit away. A missing kick before a big moment hits harder than
      any extra one.

### Understanding the beat grid

A beat grid is 16 boxes. Time runs from left to right, then jumps back to the start. Here is one
you can play with. Press Play and go through the four steps while it runs.

:demo-beat-layers:

What you just heard, step by step:

1. *Kick on 1 and 3.* Two low thumps per bar. The first beat of the bar feels like landing, so
   many styles put weight there.
2. *Snare on 2 and 4.* It answers the kick: "boom, *crack*, boom, *crack*". The kick pulls down
   and the snare pushes back up. That see-saw is why you nod.
3. *Hi-hats in between.* They fill the gaps with eighth notes. The tempo has not changed, but
   the beat feels faster, because more is happening.
4. *Move one kick.* One hit slides two boxes to the right. Same sounds, same number of hits,
   and a completely new bounce.

Remember step 4. Moving a hit costs nothing, and it is the biggest change you can make.

### Two patterns to know

The **backbeat** is a snare or clap on beats 2 and 4. It is the backbone of most popular
music. Clap along to almost any pop song and you will clap on 2 and 4.

**Four on the floor** is a kick on every beat: 1, 2, 3 and 4. It is the classic dance music
beat.

Put them together with eighth-note hi-hats and you already have a complete house beat.

### Drum patterns in different genres

Most genres use the same few drums. What changes is the tempo and where the hits land. Once
you can read a step chart, you can copy the feel of almost any style.

In the charts below, each column is one sixteenth-note step, so one row is one bar. An `x`
is a hit, `o` is an open hi-hat and `.` is silence.

A hit that lands between the beats, where you would not expect it, is called
**syncopation**. It makes a beat feel bouncy instead of square. Compare where the kicks fall
in each chart.

Hear them all here first. Switch genre while it plays, and watch the kick row:

:demo-beat-genres:

Under each chart you will see the same beat in Bitwig's drum editor, so you know what to
aim for. Three things to look for:

- Each row is a drum, named on the left. The kick is at the bottom, so the rows run the other
  way up from the chart.
- Each vertical line is one step. Each block is one hit, or one `x`.
- The numbers along the top are the beats: 1.1, 1.2, 1.3 and 1.4 are steps 1, 5, 9 and 13.

#### House and techno (120 to 130 BPM)

Four on the floor, a clap on 2 and 4, and an open
hi-hat on every off-beat, the "and" between beats. That off-beat hat is what makes house
feel like it is pushing forward.

```
Step:   1 . . . 5 . . . 9 . . . 13. . .
Kick:   x . . . x . . . x . . . x . . .
Clap:   . . . . x . . . . . . . x . . .
Hi-hat: . . o . . . o . . . o . . . o .
```

![House beat in the drum editor: the clap part is on the Snare row](images/08-pattern-house.png)

This kit has no clap, so the snare plays that part. The open hi-hat has its own row, *HH
Open*, just above *HH Closed*.

#### Rock and pop (90 to 140 BPM)

The kick on beats 1 and 3, the snare on the backbeat, and
eighth-note hi-hats. Adding an extra kick just after beat 3 is the most common variation.

```
Step:   1 . . . 5 . . . 9 . . . 13. . .
Kick:   x . . . . . . . x . x . . . . .
Snare:  . . . . x . . . . . . . x . . .
Hi-hat: x . x . x . x . x . x . x . x .
```

![Rock beat in the drum editor](images/09-pattern-rock.png)

#### Boom bap and lo-fi hip hop (80 to 95 BPM)

A slow, heavy backbeat with syncopated kicks.
These beats usually have **swing**: every second sixteenth is pushed a little late, so the
groove lilts instead of marching. In Bitwig, swing is the Shuffle setting you meet in the
exercises.

```
Step:   1 . . . 5 . . . 9 . . . 13. . .
Kick:   x . . . . . . x . . x . . . . .
Snare:  . . . . x . . . . . . . x . . .
Hi-hat: x . x . x . x . x . x . x . x .
```

![Boom bap beat in the drum editor](images/10-pattern-boom-bap.png)

#### Trap (130 to 150 BPM, felt at half speed)

The snare lands only on beat 3 of each bar,
which makes the beat feel half as fast as the tempo. This is called **half-time**. Fast
hi-hats on every sixteenth, with short bursts of even faster hits called rolls (`r`), keep
it busy on top. The kick is sparse and syncopated.

```
Step:   1 . . . 5 . . . 9 . . . 13. . .
Kick:   x . . . . . . . . . x . . . . .
Snare:  . . . . . . . . x . . . . . . .
Hi-hat: x x x x x x x x x x x x x x r r
```

![Trap beat in the drum editor, with the hi-hat roll as four short notes at the end](images/11-pattern-trap.png)

See the last four hi-hats? They are half as long as the others. That is the roll: two quick
hits in the space of one step.

#### Drum and bass (160 to 180 BPM)

A fast **breakbeat**: a pattern built around a
syncopated kick instead of four on the floor. The basic "two-step" puts the kick on 1 and on
the "and" of 3, with the snare still on 2 and 4.

```
Step:   1 . . . 5 . . . 9 . . . 13. . .
Kick:   x . . . . . . . . . x . . . . .
Snare:  . . . . x . . . . . . . x . . .
Hi-hat: x . x . x . x . x . x . x . x .
```

![Drum and bass two-step in the drum editor](images/12-pattern-drum-and-bass.png)

#### Synthwave and 80s pop (85 to 118 BPM)

Plain and steady: the kick on 1 and 3, a big,
roomy snare on 2 and 4, and sixteenth-note hi-hats. The character comes from the snare's
long reverb, which you will add in module 08.

```
Step:   1 . . . 5 . . . 9 . . . 13. . .
Kick:   x . . . . . . . x . . . . . . .
Snare:  . . . . x . . . . . . . x . . .
Hi-hat: x x x x x x x x x x x x x x x x
```

![Synthwave beat in the drum editor](images/13-pattern-synthwave.png)

#### Reggaeton and dancehall (88 to 100 BPM)

The "dembow" rhythm: four on the floor under a
snare that plays a fixed, syncopated pattern, "boom, ch-boom, chick".

```
Step:   1 . . . 5 . . . 9 . . . 13. . .
Kick:   x . . . x . . . x . . . x . . .
Snare:  . . . x . . x . . . . x . . x .
```

![Dembow beat in the drum editor](images/14-pattern-reggaeton.png)

Notice the family resemblance. Almost every chart has a snare or clap on beat 2, beat 4 or
both. Genre lives mostly in the kick, the hi-hats and the tempo.

### Note clips and the Detail Editor

A **note clip** is a clip that holds notes instead of audio. On a drum track, each note says
"hit this drum, at this moment, this hard".

You draw and edit notes in the **Detail Editor**, Bitwig's piano roll. Time runs left to
right. Each row is a different note. With a drum kit loaded, each row is a different drum.

### Drum Machine

**Drum Machine** is a Bitwig instrument that holds a whole drum kit on one track. Each drum
sound sits in its own slot, called a **drum chain**, and each chain responds to one note.
For example, a kick might be triggered by the note C1 and a closed hi-hat by F#1.

This is a big help in 8-Track: one track holds the entire kit, so you save tracks for other
parts.

### Velocity

**Velocity** is how hard a note is played. It is stored for every note, from soft to full
strength. On drums, a higher velocity usually means a louder, punchier hit.

Real drummers never hit every note at exactly the same strength. Varying velocity, for
example making off-beat hi-hats softer, makes a programmed beat feel more human.

:demo-velocity:

## Walkthrough

**What you will build:** a four-bar house beat (kick, clap and hi-hats) that loops and has a
human feel. It is the classic "four on the floor" groove, and once you can build it you can
build almost any beat from the genre charts above.

The trick is to build it one drum at a time and *listen after every layer*. Each drum has a
job, and you will hear each job click into place.

### 1. Set up a drum track

1. Create a new project. Click the header of the instrument track that comes with it.
2. Rename it `Drums` (right-click the header, then **Rename**).
3. Set the tempo to `120` BPM.

*Why 120:* it sits right in house and pop territory. Fast enough to move, slow enough to hear
every hit clearly while you learn.

### 2. Load a drum kit

Drum Machine is a rack of drum sounds, one per key. Loading a ready-made kit gives you a
matched set of sounds that already work together, so you can focus on the rhythm.

1. Show the Device panel: press **D** or click :bw-device-panel:.
2. Click :bw-add-device:. The Pop-up Browser opens.
3. Type `Drum Machine`. Click the **Drum Machine** device, then click **Show Presets for
   Drum Machine** in the panel on the right of the browser. The list now shows only
   ready-made drum kits for it.

    ![The Pop-up Browser with Drum Machine selected and its Show Presets button](images/05-drum-machine-browser.png)

4. Click a kit, then press **Enter** (or click **OK**) to add it to the track.
5. In the Drum Machine, each filled slot shows the drum's name. Click the small preview
   button at the bottom of a slot to hear it. Find the kick, the snare or clap, and the
   closed hi-hat.

!!! note "No kits in the list?"
    Drum kits come in sound packages. Open the Dashboard, go to the **Packages** tab and
    install **Classic Drum Machines** (small) or **Acoustic Drums and Percussion** (large).
    Then try again.

![A drum kit loaded in Drum Machine](images/01-drum-machine-kit.png)

*Listen for:* the kick is a low thump you feel more than hear, the snare or clap is a sharp
crack in the middle, and the closed hat is a tiny "tss" at the top. Audition a few kits: the
rhythm you write next will sound different with each, so pick one you like.

### 3. Create a one-bar clip

A clip is the container for your notes. Starting with exactly one bar keeps things simple:
you write the pattern once, then loop it.

1. Make sure :bw-pointer: is active (press **1**).
2. In the Arranger, double-click in the `Drums` track's lane at bar 1. An empty note clip
   appears. It is one bar long, from bar 1 to bar 2.
3. If the clip is a different length, hover over its top right edge until the cursor
   changes, then drag the edge so the clip ends at bar 2.

![An empty one-bar clip on the Drums track](images/06-empty-clip.png)

### 4. Open the clip in the Detail Editor

The drum editor shows one row per drum, named after your kit, and a grid of sixteen steps
per bar. It works just like the step charts in Concepts, which makes programming beats feel
like filling in boxes.

1. Double-click the clip. The Detail Editor opens at the bottom of the window, focused on
   this clip. (Press **E**, or click :bw-detail-editor: in the footer, to show or hide it
   later.)
2. Click the drum pads icon to switch to the drum-style editor. Now each row is named after
   a drum in your kit.
3. Set the grid to sixteenth notes. Click the grid value at the bottom right of the editor.
   A small **GRID** panel opens. Turn off **Adaptive**. Then drag the value below it until
   it reads **1/16**: dragging up makes the grid finer, dragging down makes it coarser. With
   Adaptive off, you can also press **,** and **.** to step the grid down and up.

    ![The GRID panel with Adaptive off and the value at 1/16](images/07-grid-panel.png)

![The Detail Editor in drum mode with a 1/16 grid](images/02-detail-editor-drums.png)

*Why turn off Adaptive:* adaptive grids change size as you zoom, so the boxes would keep
moving under you. A fixed 1/16 grid matches the charts exactly.

### 5. Program the beat, one layer at a time

To add a note, double-click a grid cell with the Pointer tool. Or press **3** for the Pen
tool and single-click. To remove a note, select it and press **Delete**.

Start playback now and leave it running. Bitwig loops the clip while you edit, so you hear
every note the moment you add it.

1. **Kick:** add a note on each beat: steps 1, 5, 9 and 13.
   *Listen:* a steady heartbeat. This is the floor everything else stands on.
2. **Snare or clap:** add notes on beats 2 and 4: steps 5 and 13.
   *Listen:* the beat suddenly has a "boom, CLAP, boom, CLAP" shape. That backbeat is what
   makes people clap along.
3. **Closed hi-hat:** add a note on every eighth note: steps 1, 3, 5, 7, 9, 11, 13 and 15.
   *Listen:* the gaps fill in and the beat starts to drive forward.

Here is the pattern as a step chart. Each `x` is a hit.

```
Step:   1 . . . 5 . . . 9 . . . 13. . .
Beat:   1       2       3       4
Kick:   x . . . x . . . x . . . x . . .
Snare:  . . . . x . . . . . . . x . . .
Hi-hat: x . x . x . x . x . x . x . x .
```

![The finished one-bar beat](images/03-four-on-the-floor.png)

*If a hit lands in the wrong place:* drag the note left or right along its row, or delete it
and add it again. Count the steps from the left: step 1 is the first box.

### 6. Loop it and listen

One bar on repeat gets boring fast in a song, but looping it in the Arranger is how a beat
becomes a section. Four repeats is a typical phrase length.

1. In the Arranger, hover over the clip's **bottom** right edge until a loop cursor appears.
2. Drag right to bar 5. The clip now repeats four times. Dotted lines mark each repeat.
3. Click in the top half of the Beat Ruler at bar 1 and press **Space**.

Dragging the *top* right edge changes the clip's length. Dragging the *bottom* right edge
loops it. Watch the cursor shape.

### 7. Add some feel with velocity

Right now every hit is played at exactly the same strength. Real drummers never do that, and
your ear notices. Softening a few notes is the quickest way to turn a machine into a groove.

1. The note expressions are hidden at first. Click the **Show Note Expressions** button at
   the bottom left of the Detail Editor. A small panel appears under the drum names with
   **Velocity**, **Chance**, **Timbre**, **Pressure**, **Gain** and **Pan**. Click
   **Velocity**.
2. Hover over the velocity of the hi-hat on step 3 until a double-arrow cursor appears.
   Drag it down to about half.
3. Do the same for the hi-hats on steps 7, 11 and 15 (the "and" between beats).
4. Play again. The hi-hats now go "loud, soft, loud, soft", which feels more like a real
   drummer.

You can also set velocity while drawing: keep holding the mouse button after you click, then
drag up or down.

![Hi-hat velocities alternating loud and soft](images/04-velocity.png)

*Listen for:* the beat seems to sway. The loud hats land on the beat and the soft ones fill
the gaps. Switch back and forth by making them all loud again; the flat version suddenly
sounds stiff.

**Checkpoint:** four bars of kick, clap and hats with a loud-soft hat pattern. Save the
project as `Module 03 Beat`; you will reuse this beat in later modules.

!!! play "Play around"
    - *Genre swap.* Copy your beat, then reprogram it as each chart above: house, boom bap,
      trap. Change the tempo to match each one.
    - *Ghost notes.* Add a very soft snare one step before beat 4. Barely there, but the
      groove suddenly breathes.
    - *Open hat lift.* Replace the hat on every off-beat with an open hat. Instant disco.
    - *Half-time.* Keep the tempo, but move the snare to beat 3 only. The beat feels twice as
      slow and twice as heavy.
    - *Kick shuffle.* Move one kick to step 11 or 16. Tiny change, totally new bounce.

## Course track

Your song gets its heartbeat. You will build a house-style beat like the walkthrough's,
with one change: the hi-hats play only *between* the kicks. That leaves room for the bass,
which will bounce in those same gaps in module 04.

```
Step:   1 . . . 5 . . . 9 . . . 13. . .
Beat:   1       2       3       4
Kick:   x . . . x . . . x . . . x . . .
Clap:   . . . . x . . . . . . . x . . .
Hi-hat: . . x . . . x . . . x . . . x .
```

### Load the kit

1. Open `My Track v02` from the Dashboard's **Recent Projects**.
2. Click the `Drums` track's header and show the Device panel with :bw-device-panel:.
3. Click :bw-add-device:, type `909` and pick **Legend 909 Normal Kit**. Press **Enter**.
   No 909 kit in your list? Any electronic kit works; see the "No kits in the list?" box in
   step 2 of the walkthrough.

*Why a 909:* it is the drum machine behind classic house. Its kick is short and punchy and
its clap is bright, so both cut through a busy song.

### Program the beat

1. Press **1** for :bw-pointer:. Double-click the `Drums` lane at bar 1 to make a one-bar
   clip, then double-click the clip to open it in :bw-detail-editor:.
2. Switch to the drum-style editor and set the grid to **1/16**, as in walkthrough step 4.
3. Hover a row's name to see the full drum name. Find the kick (**Kick Legend**, key C1),
   the clap (**Clap Legend**, key F1) and the closed hi-hat (the **Hi-Hat** row whose full
   name ends in *Closed accent*, key D1).
4. Double-click the steps from the chart above: kick on 1, 5, 9 and 13, clap on 5 and 13,
   hi-hat on 3, 7, 11 and 15.

*Listen for:* "boom, tss, boom-CLAP, tss". The hi-hat now answers each kick instead of
doubling it, and the beat starts to bounce.

### Soften the hats

1. Press on an empty spot left of the first hi-hat, in its row, and drag right across all
   four hats. They light up.
2. In :bw-inspector:, Ctrl-click **Velocity**, type `65` and press **Enter**.

*Listen for:* the hats sit back and the kick and clap come forward. Loud hats sound busy;
soft hats sound smooth.

### Repeat it to four bars

1. In the Arranger, drag the clip's **bottom** right edge to bar 5, as in walkthrough step 6.
2. Click the clip and check **Length** in the Inspector. If it is not exactly `4.0.0.00`,
   double-click it, type `4.0.0.00` and press **Enter**.

![Your course track after module 03: a four-bar beat on the Drums track](images/15-course-track-beat.png)

### Save a version

Open the **File** menu, choose **Save as...** and name the copy `My Track v03`.

??? note "Catch-up: start the course track here"
    Follow the catch-up box in module 01. Then, on the `Drums` track, load
    **Legend 909 Normal Kit** (or any electronic kit) and make a one-bar clip on a 1/16
    grid. Kick (C1) on steps 1, 5, 9, 13; clap (F1) on 5 and 13; closed hi-hat (D1) on 3, 7,
    11 and 15 at velocity 65%. Loop the clip to bar 5 and save as `My Track v03`.

## Common mistakes

- **The grid keeps changing.** With Adaptive on, the grid changes as you zoom. Turn Adaptive
  off when programming drums.
- **Notes on the wrong drum.** In the drum-style editor, check the row name before drawing.
  Use the preview buttons in Drum Machine to learn which sound is which.
- **Resizing when you meant to loop.** The top edge changes length; the bottom edge loops.
- **Every hit at full strength.** Identical velocities sound mechanical. Soften the in-between
  hi-hats first.
- **Too busy, too soon.** A good beat often has fewer notes than you think. Get kick, snare
  and hats working before adding anything else.

## Recap

- 4/4 means four beats per bar. Beats split into eighths and sixteenths, and drum patterns
  usually sit on a 1/16 grid of 16 steps per bar.
- The kick drives, the snare or clap marks the backbeat on 2 and 4, and the hi-hat keeps
  time. Genres differ mostly in tempo, where the kicks land and what the hi-hats do.
- Drum Machine holds a whole kit on one track. Double-click an empty lane to create a note
  clip, then double-click the clip to edit it.
- In the Detail Editor's drum view on a 1/16 grid, double-click or use the Pen tool to add
  hits, and loop the clip from its bottom right edge.
- Lowering the velocity of off-beat hits makes a pattern feel human.
