---
id: 00-absolute-zero
title: Music Production From Absolute Zero
duration_minutes: 45
prerequisites: []
objectives:
  - Say what music production is and what a DAW does
  - Pick out the drums, bass, chords and melody in a song by ear
  - Tell instruments, samples and synths apart, and MIDI from audio
  - Make, play and save a first loop in Bitwig
bitwig_version: "5.2.7"
edition: 8-Track
---

<!-- The Bitwig steps here reuse steps already checked in modules 01, 02, 03 and 04
     (Dashboard, Audio settings, Drum Machine presets, drum editor, 1/16 grid, looping a clip
     from its bottom right edge, Polymer categories, Ctrl+Right for note length). -->

## Why this matters

You do not need to play an instrument, read music or know any theory to start here. This
module shows you what a song is made of, by ear. Then you open Bitwig and make a loop of your
own, before anyone explains a single rule.

## Concepts

### What music production is

**Music production** is making a finished piece of music from start to end. It has five jobs:

1. *Find sounds.* A drum kit you like, a warm bass, a bright synth.
2. *Write parts.* What the drums play, what the bass plays, the tune on top.
3. *Arrange.* Decide what happens when, so a short idea becomes a whole song.
4. *Mix.* Balance the parts so you can hear all of them.
5. *Export.* Save the song as a file that anyone can play.

You will do all five in this course, one at a time.

### What a DAW does

A **DAW** (digital audio workstation) is the program you do all of that in. Bitwig Studio is a
DAW. Think of it as a whole recording studio inside your computer: the instruments, the
recorder and the mixing desk.

Learning music and learning the program are two different skills. This course teaches them side
by side. If something feels hard, ask yourself which one it is: *"I cannot find the button"*
or *"I do not know which note to pick"*. They have different answers.

### What a song is made of

Most electronic songs are built from four parts. Each one has a job:

| Part | Its job | Try it with your mouth |
|---|---|---|
| *Drums* | Keep time and make you move | "boom, tss, boom, tss" |
| *Bass* | The low, heavy part you feel in your chest | "dum, dum, dum" |
| *Chords* | Set the mood: happy, sad, dreamy | a choir singing "aaah" |
| *Melody* | The tune you hum afterwards | "la la laaa" |

This is a small song with those four parts. It is the same song you will build during the
course, so you are hearing where you are going.

:demo-song-parts:

*Try this:* switch everything off except the drums. Then add one part at a time. Notice how
the chords change the *mood*, and how the melody gives you something to follow.

And this is what a whole song with those parts looks like in Bitwig. Time runs from left to
right. Each coloured row is one part. Where a row is empty, that part is silent.

![A finished song in Bitwig, with the drums, bass, chords and melody outlined](images/01-song-tour.png)

You can already read it. The chords start alone. The drums and bass join at bar 9. The melody
only arrives at bar 33, for the big moment.

!!! flavor "What each part does to the feeling"
    - *Only chords:* floating, waiting, dreamy.
    - *Add drums:* it wakes up. Your head starts to nod.
    - *Add bass:* it gets heavy and warm.
    - *Add melody:* now it is a *song*, because there is something to remember.

### The words for what you just heard

You will meet each of these again, slowly, with its own sounds. For now, one line each:

- The **pulse** is the steady heartbeat you nod your head to.
- A **beat** is one count of that pulse. A **bar** is a group of beats, usually four.
- The **tempo** is how fast the pulse goes.
- A note's **pitch** is how high or low it sounds.
- A **melody** is one note after another. **Harmony** is notes sounding *together*, and a
  **chord** is the most common kind of harmony.
- A **loop** is a short piece of music that repeats. Most songs start life as one.

### Where sounds come from: instruments, samples and synths

- An **instrument** in Bitwig turns notes into sound. You say *what* to play; it makes the
  noise.
- A **sample** is a short recording that you reuse: one kick drum, one clap, a voice saying
  "hey".
- A **synthesizer** (synth) is an instrument that makes sound from nothing, with no recording
  at all.

A drum kit in Bitwig is often a set of samples that you play like an instrument. The words
overlap, and that is fine.

### MIDI and audio

This one difference explains half of what you see in a DAW.

- **MIDI** is *instructions*. "Play this note, now, this long, this hard." It has no sound of
  its own, like a recipe or sheet music. Bitwig just calls them *notes*.
- **Audio** is the *sound itself*, like a cooked meal or a photograph. A recording of your
  voice is audio.

:demo-midi-audio:

Because notes are only instructions, you can change your mind for ever: swap the sound, move a
note, make it longer. Audio is fixed when it is recorded. You can still cut it and bend it,
which is a lot of fun, and module 07 is all about that.

### What you will make

From module 01 to module 09 you build one song, called *My Track*, a little more in each
module. Every module ends by saving a new version of it.

| You will have | After module |
|---|---|
| Your first loop | 00, today |
| My Track: a beat you programmed | 03 |
| My Track: chords, a bass line and a melody that belong together | 04 |
| My Track: sounds you shaped yourself | 05 |
| My Track: a full song with a beginning, a big moment and an end | 06 |
| My Track: finished, mixed and exported | 09 |
| Three genre tracks, then a track of your own with no instructions | 10 |

The [milestones page](../../pages/milestones.md) turns this into a checklist.

## Walkthrough

**What you will build:** a loop with drums, one chord and a bass, playing round and round. It
takes about 20 minutes. Do not try to understand everything. Every step comes back later, with
the reasons. Today is only about hearing something *you* made.

### 1. Make sure you can hear Bitwig

1. Start Bitwig Studio. The start screen is called the Dashboard.
2. Click the **Settings** tab at the top, then **Audio** on the left.
3. Check that **Device** shows your speakers or headphones. If it does not, click it and pick
   them. Bitwig makes no sound without a device.

![The Audio page: Device is the setting that matters](../02-sound-fundamentals/images/01-audio-settings.png)

Ignore everything else on this page for now.

### 2. Open an empty project

1. Click the **User** tab, then **New Project...** on the left.

    ![The Dashboard, with New Project on the left](../01-daw-basics/images/06-dashboard.png)

2. An empty song opens. This picture names the areas. You need only three today: the *track
   headers*, the big grey *Arranger* and the *Device panel* at the bottom.

![The areas of the Bitwig window](../01-daw-basics/images/11-window-areas.png)

*If something looks different:* trust your screen, and carry on. Module 01 is a slow tour of
this window.

### 3. Load a drum kit

1. Click the name of the first track (**Inst 1**) on the left. It is now selected.
2. Look at the bottom of the window. If the Device panel is not there, press **D**.
3. Click :bw-add-device: in the Device panel. A browser opens.
4. Type `Drum Machine`. Click **Drum Machine** in the list, then click **Show Presets for Drum
   Machine** on the right.

    ![The browser with Drum Machine selected](../03-rhythm-and-drums/images/05-drum-machine-browser.png)

5. Click any name with *Kit* in it and press **Enter**.

*You should see:* a block of named drum pads at the bottom: Kick, Snare and so on.

*If the list has no kits:* open the Dashboard, go to **Packages** and install **Classic Drum
Machines**. Then try again.

### 4. Draw your first beat

1. In the big grey Arranger, double-click in the first track's row, at the very left (bar 1).
   A coloured block appears. That is a *clip*, an empty box for notes.

    ![An empty one-bar clip](../03-rhythm-and-drums/images/06-empty-clip.png)

2. Double-click the clip. An editor opens at the bottom. Click the drum pads icon at its top
   left, so each row shows the name of a drum.
3. Click the grid value at the bottom right of the editor. In the small panel, turn off
   **Adaptive** and drag the value until it says **1/16**. Now there are 16 boxes in a row.

    ![The grid panel, with Adaptive off and 1/16](../03-rhythm-and-drums/images/07-grid-panel.png)

4. Find the **Kick** row. Double-click boxes 1, 5, 9 and 13.
5. Press the **Space bar** to play. Leave it playing.
6. Find the **Snare** row (or **Clap**). Double-click boxes 5 and 13.
7. Find the **HH Closed** row (the closed hi-hat). Double-click boxes 1, 3, 5, 7, 9, 11, 13
   and 15.

![A finished beat: kick, snare and hi-hats](../03-rhythm-and-drums/images/03-four-on-the-floor.png)

*You should hear:* "boom, tss, boom-CRACK, tss". You just programmed the beat behind thousands
of dance records.

*If a note is in the wrong box:* drag it, or click it and press **Delete**. You can always
press **Ctrl+Z** to undo.

### 5. Make it repeat

1. Press **Space** to stop.
2. In the Arranger, move the mouse to the **bottom** right corner of your clip, until the
   cursor turns into a loop shape.
3. Drag right to bar 5. The beat now repeats four times.

*If it stops a hair past bar 5:* that is easy to miss. Click the clip, find **Length** in the
Inspector on the left, double-click it and type `4.0.0.00`. Press **Enter**.

### 6. Add one chord

You do not need to know what a chord is yet. Copy these three notes and listen.

1. Click the drum track's name, then press **Ctrl+T**. A new instrument track appears below
   it. *Nothing happens?* Ctrl+T needs a selected track, so click a track name first.
2. If the Device panel at the bottom is empty or gone, press **D**. Click :bw-add-device:, type
   `Polymer`, then click **Electric Piano** in the list on the left. Pick any preset and press
   **Enter**.
3. Double-click in the new track's row at bar 1. Double-click the clip that appears.
4. Every new clip starts on the **Adaptive** grid again. Set it to **1/16**, as in step 4.
5. The editor now shows a piano on its side. Low notes are at the bottom. Scroll until you see
   **C3**.
6. In the first column, double-click **A2**, **C3** and **E3**. Hover the piano keys to read
   their names.
7. Press **Ctrl+A** to select all three. Press **Ctrl+Right** 15 times. Each press makes them
   a little longer, until they fill the bar.
8. Drag the clip's **bottom** right corner to bar 5, as in step 5.

The first bar of this picture shows the same shape: three long notes, stacked.

![Three stacked notes make a chord; look at bar 1](../04-notes-scales-chords/images/09-course-track-chords.png)

*You should hear:* a soft, slightly sad chord behind your beat. That is A minor.

### 7. Add a bass

1. Click the chord track's name and press **Ctrl+T** again. Click :bw-add-device:, type
   `Polymer`, click **Synth Bass** and pick any preset. Press **Enter**.
2. Double-click in the new row at bar 1, then double-click the clip. Set the grid to **1/16**.
3. Scroll down until you see **C1** and **C2**. Double-click **A1** in boxes 3, 7, 11 and 15.

    ![Four short bass notes, between the beats](../10-genre-tracks/images/06-bass-house.png)

4. Drag the clip's **bottom** right corner to bar 5.

### 8. Play it, then save it

1. Click :bw-stop: twice to go back to the start. Press **Space**.
2. To hear it go round, click :bw-loop: in the transport at the top.
   In a new project it repeats bars 1 and 2. That is enough to hear the beat go round.
3. Press **Ctrl+S**. Name it `First Loop`.

![Your first loop: drums, one chord and a bass](images/02-first-loop.png)

*Listen for:* the kick and the bass taking turns. "Boom, *dum*, boom, *dum*." That bounce is
what makes people dance.

*If a part is silent:* go to [troubleshooting](../../pages/troubleshooting.md). The first
section fixes almost everything.

**Checkpoint:** you have a loop with three parts, and it is saved. You made music today. Play
it to someone.

!!! play "Play around"
    - *Swap the sound.* Click the piano track, click the preset's name in the Device panel and
      pick another one. The notes stay; the mood changes. That is MIDI at work.
    - *Move a drum.* Drag one kick to a different box. Better or worse? There is no wrong
      answer.
    - *Change the speed.* Double-click the tempo at the top. Try `90`, then `140`.
    - *Move the chord.* Select its three notes and press **Up** or **Down**. Then undo.

## Common mistakes

- **Trying to understand everything first.** You learn this by doing. Copy the steps, listen,
  then read why in the next modules.
- **Waiting for a perfect loop.** The first one is allowed to be bad. Everyone's is.
- **Working in silence.** Keep the loop playing while you change things. Your ears are the
  teacher.
- **Dragging the wrong corner.** The bottom right corner repeats a clip. The top right corner
  makes it longer and leaves empty space.
- **Forgetting to select the track.** A new sound loads onto the *selected* track. Click the
  track's name first.

## Recap

- Producing is five jobs: find sounds, write parts, arrange, mix and export. A DAW is the
  studio you do them in.
- Most songs have drums, bass, chords and a melody, and each part has its own job.
- MIDI is instructions for an instrument; audio is the sound itself.
- You made a loop: a beat, a chord and a bass, repeating. Everything else in the course grows
  from that.
