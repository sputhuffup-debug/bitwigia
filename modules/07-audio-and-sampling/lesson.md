---
id: 07-audio-and-sampling
title: Audio and Sampling
duration_minutes: 125
prerequisites: [02-sound-fundamentals, 04-notes-scales-chords, 06-clips-and-arranging]
objectives:
  - Record your voice or an instrument onto an audio track
  - Bring in samples from Bitwig's Browser
  - Cut, move and fade audio events cleanly
  - Change an event's pitch and gain, and keep audio in time with the project
  - Play a sample from the keyboard with Sampler, as a one-shot or as chops
bitwig_version: "5.2.7"
edition: 8-Track
---

<!-- Checked in Bitwig Studio 8-Track 5.2.7: Record arm in the track header, the audio
     track's input (Stereo In) at the bottom of the Inspector, the Browser search finding
     audio samples, dragging a Browser sample onto an audio track to make an audio clip, the
     Knife tool (key 5) and Split (Ctrl+E), Auto-Fade (Ctrl+F) and Reset Fades (Ctrl+Alt+F)
     in the Detail Editor's right-click menu, the Inspector's AUDIO EVENT section (Length,
     Muted, Mode: Stretch, Grain size, Transients, Rate) and EXPRESSIONS (Gain -6/-1/+1/+6,
     Pitch -12/-1/+1/+12), and dragging audio into an empty Device panel to make a Sampler
     (ROOT C3, Repitch, LOOP, AHDSR, Glide). -->

## Why this matters

Synths make sounds from scratch, but some of the best sounds in music are recordings: a voice,
a guitar, a kitchen pan, a snippet of an old record. Sampling lets you capture any sound and
turn it into an instrument, even if you have never played one.

## Concepts

### Audio clips and events

An audio clip holds recorded sound instead of notes. Inside it, each separate piece of
recording is an **audio event**. When you cut a recording in two, you get two events.

Each event has its own settings in the Inspector: its gain (volume), its pitch, and how it
keeps in time with the project.

*Reminder:* notes (MIDI) are instructions, and audio is the sound itself. So far you have mostly
worked with notes. This module is about the other half.

### Recording

To record, a track needs to know two things: what to listen to and when to record.

- The **input** is where the sound comes from, such as your audio interface or microphone.
  An audio track's input is shown at the bottom of the Inspector.
- **Record arm** gets a track ready to record. Armed tracks show a red button in the header.

Then press the transport's Record button. Bitwig records onto every armed track.

!!! flavor "Getting a good recording"
    - *Close beats loud.* A quiet room and a mic close to the source sound fuller and more
      intimate than a loud room far away.
    - *Leave headroom.* Aim for the meter to dance around the middle while you perform. You
      can always turn up later; you can never un-clip a clipped recording.
    - *Weird is good.* Tapping a mug, clicking a pen, a breath, a whispered "tss": record it.
      Tiny everyday sounds make great percussion.

### Samples

A *sample* in a beat-making sense is a short recording you reuse: a single drum hit, a
vocal "hey", a two-bar drum loop. (This is different from the tiny digital measurements of
module 09. Same word, two meanings.)

- A **one-shot** is a single hit that plays once: a kick, a clap, a "hey".
- A **loop** is a recording that repeats seamlessly, usually a whole number of bars.

### Cutting and fading

Cutting audio in the wrong place can make a sharp *click*. It happens when the wave is cut
mid-swing instead of at a quiet point.

A **fade** is a tiny volume ramp at the start or end of an event. A fade-in of a few
milliseconds removes the click. A long fade-out makes a sound drift away.

![A chop with a click and a chop with short fades](figures/fades.svg)

:demo-fades:

### Keeping audio in time

Audio recorded at one tempo can be bent to fit another. **Time-stretching** changes the
length of audio without changing its pitch, so a drum loop can follow your project's tempo.
Bitwig does this for you when an event's mode is set to stretch.

The sharp starts of sounds, such as the hit of a drum, are called **transients**. Bitwig
finds them so it can stretch the audio between them and keep the hits tight.

### Sampler: audio you play from the keyboard

**Sampler** turns a piece of audio into an instrument. Load a sound into it and every key
plays it back. One key (the **root key**, C3 by default) plays the sound exactly as recorded.

In **Repitch** mode Sampler works like a tape machine: higher keys play the sound faster and
higher, lower keys play it slower and lower.

![The same chop at three pitches](figures/repitch.svg)

### Chopping

**Chopping** means cutting a recording into short pieces and playing them in a new order or
at new pitches. A **vocal chop** is a chop of a singing voice. Chopping turns one take into a
whole new instrument.

![One take, many chops](figures/slices.svg)

Hear how far one tiny recording can go:

:demo-chops:

The same half second became a high voice, a low voice, a tune and a rhythm. Nobody had to sing
in tune or play an instrument. That is why sampling is such a friendly way into music.

!!! flavor "What chops add"
    - *Pitched chops:* short vocal "ah"s played as a melody. Human, catchy, very modern.
    - *Rhythmic chops:* tiny slices on the off-beats. Bouncy and percussive.
    - *Down an octave:* monster voices, dark textures.
    - *Up an octave:* chipmunk sparkle, cute and playful.

## Walkthrough

**What you will build:** a short melody played entirely by a sound you recorded yourself.
You will start with Bitwig's own samples, record a few sounds of your own, cut them into
clean pieces and load the best one into Sampler so you can play it from the keyboard.

No microphone? Every step works with samples from the Browser instead of a recording. Search
for `vocal` or `perc` and carry on from step 3.

### 1. Bring in a sample

Bitwig ships with a library of drum hits, loops and vocal snippets. Browsing it is the
quickest way to get sounds into a project, and it shows you what a clean sample looks like
before you record your own.

1. Create a new project. Show :bw-browser-panel:.
2. Type `kick` in the Browser search. Click a result to hear it.
3. Drag a kick sample onto the audio track in the Arranger. An audio clip appears.
4. Try `vocal` and `loop` too. Drag a loop in and play it.

*You should see:* the clip shows the shape of the sound. A kick is a big spike that fades
quickly; a loop is a row of spikes, one per hit. Those spikes are the transients.

### 2. Record your own sound

Recording turns anything around you into music material. The two things that make or break
a recording are the input (is Bitwig listening to the right thing?) and the level (is it
loud enough without clipping?).

1. Select the audio track. In :bw-inspector:, check its input near the bottom (it starts on
   **Stereo In**). Make sure it is the input your mic or instrument is connected to.
2. Click :bw-arm: in the track header to arm it. Make a sound: the meter should move.
3. Press :bw-record: in the transport. Record a few bars: clap, tap, hum, say "ah".
4. Press :bw-stop:. Your recording appears as an audio clip.

![An armed audio track, its input in the Inspector and a fresh recording](images/03-recording.png)

*Check the level before you record:* make your loudest sound while armed. The meter should
jump well up but never touch the top. Too low and you will hear hiss when you turn it up;
too high and it crackles.

*If the meter does not move:* the input is wrong, the track is not armed, or your operating
system is blocking the microphone. Check them in that order.

### 3. Cut and fade

A raw recording has gaps, breaths and mistakes between the good bits. Cutting it into
pieces lets you keep only the gold, and fades make sure each cut is silent instead of
clicking.

1. Double-click the recording to open it in :bw-detail-editor:.
2. Press **5** for :bw-knife-tool:. Click at the start of each sound to cut it into pieces.
   Press **1** for :bw-pointer: when you are done.
3. Select all the events, right-click and choose **Auto-Fade** (**Ctrl+F**). Bitwig adds a
   short fade to each edge. **Reset Fades** (**Ctrl+Alt+F**) removes them. The **Create
   auto-fades** box at the bottom left of the editor is ticked from the start, so new cuts may
   already have tiny fades.
4. Drag events left and right to rearrange them. Delete the ones you do not like.

![One recording cut into pieces, with a short fade on every edge](images/04-cut-and-fade.png)

*Where to cut:* just before each spike, in the quiet gap. Cutting in the middle of a sound
chops off its attack and loses the snap.

*Listen for:* play the pieces back to back with and without fades. Without them you may hear
tiny clicks at the joins; with them, the joins disappear.

### 4. Change pitch and volume per event

Each piece can have its own pitch and volume without touching the others. That is how one
recording of "ah" turns into several notes, or how a too-loud clap gets tamed.

1. Select one event. In the Inspector, find **EXPRESSIONS**.
2. Click **+1** or **-1** next to **Pitch** to move it a semitone, **+12** or **-12** for an
   octave.
3. Click **+1** or **-1** next to **Gain** for small volume changes, **+6** or **-6** for big
   ones.
4. In the **AUDIO EVENT** section above it, **Mode** says **Stretch**: the event follows the
   project tempo. Change the project tempo and play a drum loop to hear it stay in time.

![Audio event settings and expressions in the Inspector](images/01-event-inspector.png)

*Listen for:* +12 on a voice sounds bright and small, -12 sounds deep and huge. With Stretch
on, changing the tempo keeps the loop in time but not its pitch, so the drums sound like the
same drummer playing faster.

### 5. Make a Sampler instrument

Sampler is where audio becomes an instrument. Instead of placing a piece by hand, you play
it with notes, at any pitch and any rhythm, as easily as a synth.

1. Add an instrument track. Show :bw-device-panel:.
2. Drag one of your cut pieces from the Arranger into the empty Device panel. Bitwig creates
   a **Sampler** with it.
3. Make a note clip and draw notes. **C3** plays the piece as recorded. Higher notes play it
   higher and faster, lower notes lower and slower.
4. Write a short melody with it using notes from A minor (module 04).

![A chop loaded into Sampler](images/02-sampler.png)

*Pick a good piece:* steady sounds with a clear pitch (a sung "ah", a hummed "mm") make the
best melodic instruments. Short, sharp sounds (taps, clicks) make better drums.

*Listen for:* a few notes either side of C3 sound natural. Go more than an octave away and
the sound turns chipmunky or monstrous. Both can be great, as long as you choose it.

### 6. Three more things to do with one sound

Pick one and spend ten minutes on it. Each one uses only moves you already know.

| Turn... | ...into | How |
|---|---|---|
| An everyday sound | Percussion | Record a mug tap. Load it into a Sampler. Play it at **C3** on beats 2 and 4, then try **C2** for a deeper hit |
| A held "ah" | A melody | Load it into a Sampler and play A, C, D, E and G |
| A drum loop | A new rhythm | Cut it at every hit with :bw-knife-tool:. Drag the pieces into a new order |

*Listen for:* the moment you stop hearing "a mug" and start hearing "a drum". That is the magic
trick of sampling.

**Checkpoint:** a melody played by your own sound. Save the project as `Module 07 Sampler`.

!!! play "Play around"
    - **Kitchen kit.** Record a mug tap, a pen click and a cupboard thud. Load each into its
      own Sampler and program a beat with them.
    - **Octave stack.** Play the same chop at C3 and C2 together. Instant thick, eerie voice.
    - **Rhythm from noise.** Record a long "shhhh", chop it into sixteenth notes and pan them
      left and right.
    - **Reverse the order.** Rearrange the events of a drum loop so the snare lands on beat 1.
      Same sounds, new groove.
    - **Tempo bend.** Drop a loop in, then change the project tempo from 90 to 140. Hear how
      far stretch can go before it gets weird. Sometimes weird is the point.

## Course track

Your song has a shape, but every sound in it comes from a machine. Now you add a human: one
**vocal chop**, plus some **ear candy**. *Ear candy* is a tiny sound that happens once or twice,
just to make the listener smile.

:demo-track-chop:

Two new tracks, two small jobs:

![The plan with two new rows: the chop in the verse and outro, and ear candy at the joins](figures/course-track-audio.svg)

*Why there?* The verse has no melody yet, so its second half needs something new. And the joins
between sections are where a small surprise does the most good.

### Collect your sounds

1. Open `My Track v06`. Choose **Save as...** and name the copy `My Track v07`.
2. Right-click below the track headers and add an audio track. Name it `Ear Candy`.
3. Move the Play Start Marker to bar 70, well past the end of the song. That is your workbench.
4. Arm the track with :bw-arm: and record three things, with a gap between each:
    - a steady "ooh" or "ah", about one bar long
    - a "shhhh" that starts quietly and gets louder for about one bar, then stops dead
    - one tap on a mug, a desk or a box
5. Press :bw-stop: and click :bw-arm: again to disarm the track.

*Nothing plays this far along,* so the microphone hears only you.

*No microphone?* Search the Browser for `choir` or `vox`, then `noise` and `perc`, and drag one
of each to bar 70 instead. Set **File Kind** to **Samples** first, so presets stay out of the
list. A noise that grows louder, such as *WA FX2 Noisetools Buildit*, makes a ready-made
"shhhh".

### Cut them clean

This time you cut the clip in the *Arranger*, not in the Detail Editor. Each sound becomes its own
clip, so you can move it anywhere in the song.

1. Zoom in on the recording. Press **5** for :bw-knife-tool: and click the clip just before and just
   after each of the three sounds. Each click splits the clip in two. Press **1** when you are
   done.
2. Click each quiet piece in between and press **Delete**.
3. Double-click each clip that is left to open it in :bw-detail-editor:. Press **Ctrl+A**, then
   **Ctrl+F** to add short fades.

:demo-fades:

### Make the chop an instrument

1. Press **Ctrl+T** for a new instrument track and name it `Vocal Chop`. Leave it empty.
2. Click its header and show :bw-device-panel:.
3. Drag your "ooh" into the empty Device panel. Bitwig makes a **Sampler**. **C3** now plays it
   just as you sang it.

![A vocal chop loaded in Sampler on an instrument track](../10-genre-tracks/images/04-vocal-chop-sampler.png)

### Play it in the verse

1. Double-click the Vocal Chop lane at bar 17 to make a one-bar clip, and open it.
2. Copy this chart, using **C3**, **D3** and **E3**. Keep every note short.

    ```
    Step:  1 . . . 5 . . . 9 . . . 13. . .
    Chop:  . . E . . E . . D . . . C . . .
    ```

    ![The chop pattern in the piano roll](../10-genre-tracks/images/33-house-chops.png)

3. Play from bar 15. *If it sounds sour,* you did not sing a C, and hardly anyone does. Press
   **Ctrl+A**, then **Up** or **Down** one step at a time while it plays. Stop when it clicks into
   place.
4. Drag the clip's **bottom** right edge to bar 25.
5. Copy the clip, paste a second one at bar 57 and drag its edge to bar 65. The voice that
   arrived in the verse now walks you out of the song.

*Listen for:* E, D, C is the start of your melody, played in a new rhythm. The listener hears a hint of
the tune before the drop gives it to them in full.

### Place the ear candy

Now go back to the `Ear Candy` track.

1. **The rush.** Move your "shhhh" so that it *ends* exactly at bar 33. Zoom in to line it up. It
   works as a homemade **riser**.
2. **The splash.** Search the Browser for `crash`. Drag one cymbal to bar 9 and another to bar 33.
   No crash in the list? Try `cymbal`.
3. **The tap.** Put your tap on beat 4 of bars 49, 51, 53 and 55. The breakdown has no drums, so one
   small knock keeps time. A dropped clip can land one beat late, so click each tap and check
   **Position** in the Inspector: `49.4.1.00` is beat 4 of bar 49. Double-click it to type.
4. Play from bar 29. If a sound jumps out, click it and lower its **Gain** in the Inspector.
5. Delete everything still sitting after bar 66, or it will end up in your export.

*Reminder:* a riser builds tension, and a crash marks the first beat of a new section.

*Listen for:* the "shhhh" pulls you toward bar 33, and the crash opens the door.

![Your course track after module 07: a vocal chop and ear candy](images/05-course-track-audio.png)

!!! flavor "Less is more"
    Ear candy works because it is rare. If you notice it every bar, it is not candy any more. It is
    just dinner.

### Save a version

You named this copy `My Track v07` at the start, so press **Ctrl+S**.

??? note "Catch-up: start the course track here"
    Follow the catch-up box in module 06. Then add two tracks:

    - *Vocal Chop* (instrument): drag any short vocal sample onto it to make a Sampler. One-bar
      clip with E3 on steps 3 and 6, D3 on 9 and C3 on 13. Move all the notes together until they fit.
      Play it from bar 17 to 25 and from 57 to 65.
    - *Ear Candy* (audio): a noise or "shhhh" that ends at bar 33, a crash at bars 9 and 33, and a tap
      on beat 4 of bars 49, 51, 53 and 55.

    Choose **Save as...** and name it `My Track v07`.

## Common mistakes

- **Recording too loud.** A clipped recording cannot be fixed. Keep the meter well below the
  top.
- **Forgetting to arm.** Nothing records on a track that is not armed.
- **Clicks at cut points.** Add short fades, or cut at a quiet moment just before a sound.
- **Wrong input.** If the meter does not move when you make a sound, check the track's input
  in the Inspector.
- **Chops out of key.** Pitch them to notes in your song's scale, and nudge one semitone if
  it clashes.

## Recap

- Audio clips hold recordings, and each piece inside is an audio event with its own gain,
  pitch and stretch settings.
- To record: set the input, arm the track, press Record.
- Cut with the Knife, add short fades to avoid clicks, and rearrange events freely.
- Sampler turns any audio into an instrument; chopping turns one recording into many new
  sounds.
