---
id: 10-genre-tracks
title: Building Tracks in Three Genres
duration_minutes: 240
prerequisites: [04-notes-scales-chords, 05-synthesis-basics, 06-clips-and-arranging, 07-audio-and-sampling, 08-effects-and-modulation, 09-mixing-and-export]
objectives:
  - Describe the tempo, drums, bass and lead parts that define a genre
  - Recognise common bass and lead patterns in different genres
  - Build an instrumental house track from an empty project within 8 tracks
  - Build a lo-fi hip hop track and a synthwave track from an empty project
  - Record your voice, cut it into vocal chops and play them with Sampler
  - Write, arrange and export a track of your own from an empty project
bitwig_version: "5.2.7"
edition: 8-Track
---

<!-- Checked in Bitwig Studio 8-Track 5.2.7: the instrument list (Drum Machine, Organ,
     Polymer, Sampler), the effect list (Arpeggiator, Bit-8, Delay+, Filter, Flanger, Phaser,
     Reverb and others; there is no Chorus), Polymer presets, dragging an audio sample or an
     Arranger audio clip onto an instrument track's Device panel to create a Sampler (root
     C3, Repitch mode), the Knife tool in the right-click tool row, and the per-event Pitch
     expression with -12/-1/+1/+12 buttons in the Inspector. -->

## Why this matters

In modules 01 to 09 you built one song, My Track, one skill at a time. Now you take those
skills into three new genres and build a short instrumental track in each, from an empty
project. Along the way you will learn what makes a genre sound like itself. Then you will put
the recipes away and write a track of your own.

## Concepts

### What makes a genre

A **genre** is a family of music that shares a sound and a feel. You can describe most
genres with the same five questions:

| Question | Example answer for house |
|----------|--------------------------|
| How fast? | 120 to 128 BPM |
| What do the drums do? | Four on the floor, clap on 2 and 4, off-beat open hi-hat |
| What does the bass do? | Short notes between the kicks |
| What plays the chords and melody? | Short piano or synth stabs |
| What sounds are typical? | Bright, punchy, a little roomy |

You learned the drums in module 03, and the bass, chords and melody in modules 04 and 05.
This module shows how each genre changes them.

!!! flavor "What makes a genre feel like itself"
    - *House* feels bright and bouncy: open hats on the off-beat, bass between the kicks.
    - *Lo-fi* feels warm and lazy: slow tempo, swung drums, muffled keys, a little dust.
    - *Synthwave* feels big and nostalgic: roomy snares, octave basses, wide pads.

    Change one of those ingredients and the genre starts to drift. That is how new styles
    are born.

### Bass

A **bassline** is the low part that connects the drums to the harmony. It usually plays the
**root note** of each chord: the note the chord is named after. A C chord has the root C.

The bass and the kick share the low end. In most genres they take turns, or hit together on
purpose. If they both ring at once all the time, the mix gets muddy.

### Chords, pads and stabs

A **chord progression** is a short list of chords that repeats, often one chord per bar. Four
chords that loop every four bars is the most common shape.

The same chords can be played in very different ways:

- A **pad** holds each chord for a long time with a soft, smooth sound. It fills space.
- A **stab** plays the chord as one short, punchy hit. It adds rhythm.

!!! flavor "Same chords, different mood"
    - *Long pad:* dreamy, floating, emotional. The chords become a cloud.
    - *Short stab:* bouncy and danceable. The chords become part of the groove.
    - *Arpeggio:* restless and sparkly. The chords become motion.
    - *Muffled keys:* warm and nostalgic, like a record from another room.

### Leads, hooks and arpeggios

The **lead** is the main melody, the part you would hum. A **hook** is a short, catchy idea
that repeats, often just one or two bars long. A short repeating pattern of notes that loops
under or around the lead is a **riff**.

An **arpeggio** plays the notes of a chord one at a time instead of all together. Bitwig's
**Arpeggiator** does this for you: hold a chord and it plays the notes in turn, in time with
the project.

**Call and response** is a lead pattern where one phrase "asks" and the next one "answers",
like a conversation. Bar 1 plays an idea, bar 2 replies with a variation. It is one of the
oldest tricks in music.

### Vocal chops

A **vocal chop** is a tiny slice of a recorded voice, used like an instrument. You record a
syllable such as "ooh" or "ah", cut it into short pieces, and play the pieces back at new
pitches and rhythms. Chops add a human sound without any lyrics. You made one for My Track in
module 07; here you make a new set for the house track.

In Bitwig you play chops with **Sampler**, an instrument that plays back a piece of audio. A
key in the middle of the keyboard plays the sound at its original pitch. Higher keys play it
higher and faster, lower keys lower and slower.

### Bass patterns in different genres

The charts work like the drum charts in module 03. Each column is one sixteenth-note step.
A letter is the note to play. A lowercase letter is the same note one octave higher. A `-`
means "keep holding the note".

Under each chart is the same part in Bitwig's piano roll. Higher notes sit higher up, and a
longer block is a longer note. The numbers along the top are the beats: 1.1, 1.2, 1.3 and 1.4
are steps 1, 5, 9 and 13. The kick is not shown, because it lives on your drum track.

#### House (120 to 128 BPM)

Short bass notes land on the off-beats, between the kicks. Kick, bass, kick, bass. This
bounce is the core of house.

```
Step:  1 . . . 5 . . . 9 . . . 13. . .
Kick:  x . . . x . . . x . . . x . . .
Bass:  . . A . . . A . . . A . . . A .
```

![House off-beat bass in the piano roll](images/06-bass-house.png)

#### Techno (125 to 140 BPM)

A rolling bass plays three short notes after every kick. The rhythm is repetitive on purpose;
the interest comes from slowly changing the sound.

```
Step:  1 . . . 5 . . . 9 . . . 13. . .
Kick:  x . . . x . . . x . . . x . . .
Bass:  . A A A . A A A . A A A . A A A
```

![Techno rolling bass in the piano roll](images/07-bass-techno.png)

#### Lo-fi and boom bap hip hop (80 to 95 BPM)

A warm bass plays long root notes that follow the chords, often landing with the kick and
sliding to the next chord near the end of the bar. Fewer notes, more space.

```
Step:  1 . . . 5 . . . 9 . . . 13. . .
Kick:  x . . . . . . x . . x . . . . .
Bass:  F - - - - - - F - - - - - - E -
```

![Lo-fi bass in the piano roll: long notes, then a step down to E](images/08-bass-lofi.png)

#### Synthwave (85 to 118 BPM)

A driving bass plays steady eighth notes, often jumping between the root and the octave above.
It sounds like a motor running under the song.

```
Step:  1 . . . 5 . . . 9 . . . 13. . .
Bass:  A . a . A . a . A . a . A . a .
```

![Synthwave octave bass in the piano roll](images/09-bass-synthwave.png)

#### Trap (130 to 150 BPM, half-time)

A deep, booming bass called an **808** plays long notes that usually start with the kick. It
often slides in pitch between notes. The bass is so low and loud that it acts as the kick's
tail.

```
Step:  1 . . . 5 . . . 9 . . . 13. . .
Kick:  x . . . . . . . . . x . . . . .
Bass:  A - - - - - - - - - C - - - - -
```

![Trap 808 bass in the piano roll: two long notes](images/10-bass-trap.png)

#### Drum and bass (160 to 180 BPM)

Long, slow bass notes move at half the speed of the drums, often one note per bar. This
contrast between fast drums and slow bass is the genre's signature.

```
Step:  1 . . . 5 . . . 9 . . . 13. . .
Bass:  A - - - - - - - - - - - - - - -
```

![Drum and bass sub in the piano roll: one note for the whole bar](images/11-bass-drum-and-bass.png)

#### Reggaeton (88 to 100 BPM)

The bass copies the kick and the dembow snare rhythm, so the whole groove moves as one.

```
Step:  1 . . . 5 . . . 9 . . . 13. . .
Kick:  x . . . x . . . x . . . x . . .
Bass:  A . . A . . A . A . . A . . A .
```

![Reggaeton bass in the piano roll](images/12-bass-reggaeton.png)

### Lead and chord patterns in different genres

#### House

Piano or synth chord stabs play on the off-beats, or in a short repeating rhythm. Melodies
are often just one short hook repeated many times, with small changes every eight bars.

```
Step:   1 . . . 5 . . . 9 . . . 13. . .
Chords: . . x . . . x . . . x . . x . x
```

![House chord stabs in the piano roll, using A minor](images/13-chords-house.png)

Here the chord is A minor: A, C and E stacked up and played together.

#### Lo-fi hip hop

Soft electric piano or keys play jazzy chords. These are usually four-note chords, such as
Fmaj7 or Dm7, which sound richer and softer than three-note chords. Chords are played a little
late and a little uneven, like a real player. Melodies are short and sparse, and vocal chops often
take the lead.

![Lo-fi seventh chords in the piano roll: Fmaj7, Em7, Dm7, Cmaj7, one bar each](images/14-chords-lofi.png)

One chord per bar: Fmaj7, Em7, Dm7, Cmaj7. Four blocks in a stack means four notes in the
chord.

#### Synthwave

A pad holds the chords while an arpeggio runs through them in sixteenth notes. The lead is a
bright, singing synth that plays long notes and simple, memorable melodies, often in call and
response with the arpeggio.

```
Step:  1 . . . 5 . . . 9 . . . 13. . .
Arp:   A C E a A C E a A C E a A C E a
```

![Synthwave arpeggio in the piano roll: A minor climbing in sixteenths](images/15-arp-synthwave.png)

The next three leads are longer than one bar, so each row of the chart is one bar. Play the
rows in order, from top to bottom.

#### Trap

A dark bell, pluck or piano plays a short two-bar loop high above the 808. The melody repeats
almost unchanged for the whole song, so it must be catchy.

```
Step:   1 . . . 5 . . . 9 . . . 13. . .
Bar 1:  E . . E . . D . C . . . B . . .
Bar 2:  C . . C . . B . A - - - . . . .
```

![Trap bell loop in the piano roll: it falls from E5 to A4 over two bars](images/16-lead-trap.png)

The tune only ever falls, from E5 down to A4. That is where the dark mood comes from. The gaps
matter too: they leave room for the fast hi-hats. Try a *Bell* preset in Polymer.

#### Drum and bass

Wide pads and short stabs float over the drums at half speed. Leads, when there are any, are
long and smooth to contrast with the busy beat.

```
Step:   1 . . . 5 . . . 9 . . . 13. . .
Bar 1:  E - - - - - - - - - - - D - - -
Bar 2:  C - - - - - - - B - - - - - - -
```

![Drum and bass lead in the piano roll: four long notes over two bars](images/17-lead-drum-and-bass.png)

Four notes in two whole bars, while the drums race past underneath. It feels like watching
clouds from a fast train. Use E5, D5, C5 and B4 with plenty of reverb.

#### Pop and most other genres

A hook, repeated. Writers often use call and response: two bars that ask, two bars that
answer, then the whole four bars again.

```
Step:   1 . . . 5 . . . 9 . . . 13. . .
Bar 1:  E . E . G . E . D . C . . . . .
Bar 2:  D . D . E . G . D - - - . . . .
Bar 3:  E . E . G . E . D . C . . . . .
Bar 4:  D . D . E . D . C - - - . . . .
```

![Pop hook in the piano roll: four bars, with bars 1 and 3 the same](images/18-lead-pop.png)

Bars 1 and 3 are the same, so your ear learns the tune quickly. Bar 2 stops on D, which feels
like a question. Bar 4 stops on C, which feels like the answer. Play it over the chords C, G,
Am and F, one per bar.

## Walkthrough

**What you will build:** three short finished tracks, one each of house, lo-fi hip hop and
synthwave, plus vocal chops made from your own voice. Every note is written out for you, so
you can copy first. Then, in section 5, you write a full track of your own.

Work like the pros do: get the drums and bass grooving first, then add harmony, then the hook,
and only then arrange. If the first two parts do not make you nod your head, more parts will
not fix it.

!!! note "Before you start"
    Each track is 32 bars long: about one minute. You do not have to do all three in one
    sitting. One track is a great evening. Stop at any checkpoint, save, and come back.

All three tracks are in A minor and use only the white keys, so it is hard to play a wrong
note. That is the same key as My Track, so the notes will look familiar. What changes is the
tempo, the beat and the sounds.

### Five moves you will use in every track

You will repeat the same five moves again and again. Read them once now. Come back here
whenever a step says "move 2" and you are not sure what to click.

#### Move 1: Add a track with a sound

1. Right-click the empty space below the track headers and choose **Add Instrument Track**.
2. Right-click the new header, choose **Rename**, type the name and press **Enter**.
3. Press **D** to show the Device panel, then click :bw-add-device:. The Pop-up Browser opens.
4. Type `Polymer`.
5. On the left, find the list of categories: *Bell*, *Lead*, *Pad*, *Synth Bass* and so on.
   Click the one the step asks for. If the list is hidden, click **Category** first. You may
   need to scroll down to find *Synth Bass*.
6. Click a preset name, then click **OK**.

![The Pop-up Browser with Polymer typed in and the Synth Bass category selected](images/19-polymer-presets.png)

*If a preset named in this lesson is not in your list:* pick another from the same category.
The notes matter more than the exact sound.

#### Move 2: Make a four-bar clip

1. Press **1** for :bw-pointer:.
2. Double-click the track's empty lane at bar 1. A one-bar clip appears.
3. Hover over the clip's **top** right edge until the cursor changes. Drag it right to bar 5.
   The clip now covers bars 1, 2, 3 and 4.
4. Double-click the clip to open it in :bw-detail-editor:.
5. Check that the grid value at the bottom right says **1/16**. If not, click it, turn off
   **Adaptive** and set it to **1/16** (module 03).

#### Move 3: Copy a chart into the piano roll

1. Find the note's row using the keyboard on the left. C2, C3 and C4 are labelled. Scroll up
   or down if the row you need is out of view.
2. Count the steps from the left edge of the bar. Each beat is four steps, so step 5 is where
   beat 2 starts.
3. Double-click the box to add a note.
4. For a long note, drag the note's right edge until it covers all of its `-` steps.
5. Added a wrong one? Click it and press **Delete**, or press **Ctrl+Z**.

*To check a note's name:* click the note and look at **Key** in the Inspector on the left.

#### Move 4: Copy a bar and move it to a new chord

This move saves you a lot of clicking. You draw one bar, and Bitwig makes the others.

1. In the piano roll, press on an empty spot at the very start of bar 1, above the notes. Drag
   down and right to the end of bar 1, so the whole bar lights up.
2. Press **Ctrl+D**. A copy appears in the next bar, already selected.
3. Press the **Down** or **Up** arrow key. Each press moves the copy by one **semitone**, the
   smallest step on the keyboard.

![Bar 1 selected from edge to edge, ready to copy](images/20-select-a-bar.png)

*If the copy lands in the wrong place:* you selected the notes but not the whole bar. Bitwig
puts the copy right after whatever you selected. Press **Ctrl+Z** and drag again, from the
bar's left edge to its right edge.

#### Move 5: Repeat a clip along the timeline

1. In the Arranger, hover over the clip's **bottom** right edge until the loop cursor appears.
2. Drag right to the bar where the part should stop.

*Top edge or bottom edge?* The top edge makes the clip *longer*, with empty space to fill. The
bottom edge makes it *repeat*.

### 1. House track (124 BPM)

House lives on its four-on-the-floor kick and its off-beat bass. The kick says "dance", and
the bass in the gaps between kicks makes the groove bounce. Get those two right and the track
already works.

**The plan:** five tracks, built in this order: Drums, Bass, Stabs, Lead, Vocal chops.

#### 1a. Set up the project

1. Create a new project.
2. Double-click the tempo in the transport, type `124` and press **Enter**.
3. Save it straight away as `Module 10 House`. Then press **Ctrl+S** after every part you
   finish.

#### 1b. Build the drums

The drums come first because everything else has to lock to them.

1. Rename the instrument track to `Drums` and load a kit into Drum Machine (module 03).
2. Double-click the lane at bar 1 to make a one-bar clip. Leave it one bar long.
3. Double-click the clip, then click the drum pads icon to see one row per drum.
4. Add the **kick** on steps 1, 5, 9 and 13. Play it. *You should hear:* a steady thump on
   every beat.
5. Add the **clap** on steps 5 and 13. No clap in your kit? Use the snare.
6. Add the **open hi-hat** on steps 3, 7, 11 and 15.

    ```
    Step:   1 . . . 5 . . . 9 . . . 13. . .
    Kick:   x . . . x . . . x . . . x . . .
    Clap:   . . . . x . . . . . . . x . . .
    Hi-hat: . . o . . . o . . . o . . . o .
    ```

    ![The house beat in the drum editor](images/21-house-drums.png)

7. Repeat the clip all the way to bar 33 (move 5). That gives you 32 bars of drums.
8. Click in the top half of the Beat Ruler at bar 1 and press **Space**.

*Listen for:* "boom, tss, boom, tss". The open hat should feel like it lifts you off the
ground between the kicks.

*If it feels stiff or wrong:* check the hats first. If they sit on steps 1, 5, 9 and 13 they
hide behind the kick, and the bounce disappears.

#### 1c. Add the bass

1. Add a track named `Bass` (move 1). Choose the category *Synth Bass* and try the preset
   `101 Thick`.
2. Make a four-bar clip at bar 1 (move 2).
3. Scroll down in the piano roll until you see C1 and C2. The bass lives down there.
4. In bar 1, add a short note on **A1** at steps 3, 7, 11 and 15. A1 is the white key two
   below C2.
5. Select the whole of bar 1 and press **Ctrl+D** (move 4). Press **Down** 4 times. Bar 2 is
   now **F1**.
6. Press **Ctrl+D** again. Press **Up** 7 times. Bar 3 is now **C2**.
7. Press **Ctrl+D** once more. Press **Down** 5 times. Bar 4 is now **G1**.

    ```
    Step:   1 . . . 5 . . . 9 . . . 13. . .
    Bar 1:  . . A . . . A . . . A . . . A .
    Bar 2:  . . F . . . F . . . F . . . F .
    Bar 3:  . . C . . . C . . . C . . . C .
    Bar 4:  . . G . . . G . . . G . . . G .
    ```

    ![Four bars of house bass: A, F, C, G](images/22-house-bass.png)

8. Click :bw-solo: on Drums and on Bass, and play from bar 1.

*Why those counts:* A down to F is 4 semitones, F up to C is 7, and C down to G is 5. You do
not need to memorise that. It is just how far apart the keys are.

*Listen for:* kick, bass, kick, bass. The bass should land in the gaps, never on top of a
kick. That push and pull is the house bounce.

*If the low end sounds like mud:* the bass notes are too long. Drag their right edges back so
each one is a single step. If the bass drowns the kick, lower the volume slider in the Bass
track's header.

**Checkpoint:** drums and bass make you nod. Do not go on until they do.

#### 1d. Add the chord stabs

Stabs are the chords played short and punchy. They add the feeling on top of the groove.

1. Click :bw-solo: on Drums and Bass again to turn solo off.
2. Add a track named `Stabs` (move 1). Choose the category *Plucks* and try `Saw Pluck`.
3. Make a four-bar clip at bar 1 (move 2).
4. In bar 1, add a short note on **A3** at steps 3, 7, 11, 14 and 16. That is the stab rhythm.
5. Add the same five steps on **C4**, then on **E4**. Three notes stacked up make the chord A
   minor.

    ```
    Step:   1 . . . 5 . . . 9 . . . 13. . .
    Chord:  . . x . . . x . . . x . . x . x
    ```

6. Play it. Then fill the other three bars with the same rhythm and these chords:

    | Bar | Chord | Notes | Quick way to get there |
    |-----|-------|-------|------------------------|
    | 1 | A minor | A3 C4 E4 | Draw it by hand |
    | 2 | F major | F3 A3 C4 | Copy bar 1, **Down** 4, then fix the middle note (step 7) |
    | 3 | C major | C4 E4 G4 | Copy bar 2, **Up** 7 |
    | 4 | G major | G3 B3 D4 | Copy bar 3, **Down** 5 |

7. *The fix in bar 2:* after moving the copy down, its middle notes sit on a black key, G#3.
   Drag a box around just those five middle notes and press **Up** once. They move to A3.
   Then select the whole of bar 2 again before you copy it to bar 3.

![House stabs over four bars: Am, F, C, G](images/23-house-stabs.png)

!!! flavor "You just turned minor into major"
    Moving that one middle note is the whole difference between a minor chord and a major
    one. Press **Down** and **Up** on it while the clip plays. Down is moody. Up is sunny.

*Listen for:* the last two stabs, on steps 14 and 16, tumble into the next bar. That little
stumble keeps the loop rolling.

#### 1e. Write the hook

The lead is the part people hum. It uses only A, C, D and E, which sit well over all four chords.

1. Add a track named `Lead` (move 1). Choose the category *Lead* and try `2020 Lead`.
2. Make a four-bar clip at bar 1 (move 2).
3. Copy bar 1 of this chart. Use **A4** for the A, and **C5**, **D5** and **E5** just above it.
4. Copy bar 1 to bars 2, 3 and 4: select the whole bar, then press **Ctrl+D** three times. Do
   not press any arrow keys this time.
5. In bar 4, drag the very last note down from C5 to **A4**.

    ```
    Step:   1 . . . 5 . . . 9 . . . 13. . .
    Bar 1:  A . . C . . D . E - . . D . C .
    Bar 2:  A . . C . . D . E - . . D . C .
    Bar 3:  A . . C . . D . E - . . D . C .
    Bar 4:  A . . C . . D . E - . . D . A .
    ```

    ![The house hook: the same bar four times with a new last note](images/24-house-hook.png)

*Listen for:* bars 1 to 3 feel like they are waiting for something. The A at the end of bar 4
feels like coming home.

*If the lead shouts over everything:* lower its volume slider until you can still hear the
clap clearly.

#### 1f. Add some space

Right now everything sounds like it is pressed against your nose. Reverb moves the stabs back
into a room.

1. Click the `Stabs` header and press **D**.
2. Click :bw-add-device: to the **right** of Polymer. Type `Reverb`, click it and click **OK**.
3. Turn the Reverb's **Mix** all the way down. Play the track, then raise it slowly.
4. Stop when you notice the room. Then turn it back a little.

*Listen for:* the stabs should have a soft tail, but you should still hear each hit clearly.

#### 1g. Arrange it

You have a four-bar loop with everything playing. Now you decide *when* each part arrives.
Holding parts back is what makes them exciting.

| Bars | Playing | Feeling |
|------|---------|---------|
| 1 to 8 | Drums | "Something is coming" |
| 9 to 16 | Drums, Bass | The groove arrives |
| 17 to 24 | Drums, Bass, Stabs, Lead | Hands in the air |
| 25 to 32 | Everything, plus Vocal chops (section 4) | The peak |

1. **Drums:** already done. They run from bar 1 to bar 33.
2. **Bass:** drag the clip right until it starts at bar 9. Then repeat it to bar 33 (move 5).
3. **Stabs:** drag the clip to bar 17. Repeat it to bar 33.
4. **Lead:** drag the clip to bar 17. Repeat it to bar 33.
5. Leave bars 25 to 32 free for the chops. You will make them in section 4.
6. Play the whole thing from bar 1 without touching anything.

*Not sure where a clip starts?* Click it and read **Position** in the Inspector. `9.1.1.00`
means the start of bar 9.

![The house track arranged over 32 bars](images/01-house-arrangement.png)

*Listen for:* the moment at bar 17. The track should feel like it lifts. If it does not, turn
the Stabs up a little, or mute the drums for the last beat of bar 16.

**Checkpoint:** 32 bars that build from drums alone to the full track. Save. You made a house
track!

### 2. Lo-fi hip hop track (85 BPM)

Lo-fi is about mood, not perfection. Lazy swing, jazzy chords and a worn, dusty sound make it
feel like an old record playing in the next room. Here the "mistakes" are the point.

**The plan:** four tracks, built in this order: Drums, Keys, Bass, Vocal chops.

#### 2a. Set up the project

1. Create a new project and set the tempo to `85`.
2. Save it as `Module 10 Lofi`.

#### 2b. Build a lazy beat

1. Rename the instrument track to `Drums` and load a kit. A dusty or acoustic one suits this
   style.
2. Make a one-bar clip and open it. Click the drum pads icon.
3. Add the **kick** on steps 1, 8 and 11. The kick on step 8 comes a touch before beat 3. That
   is the stumble that makes it hip hop.
4. Add the **snare** on steps 5 and 13.
5. Add the **closed hi-hat** on every second step: 1, 3, 5, 7, 9, 11, 13 and 15.

    ```
    Step:   1 . . . 5 . . . 9 . . . 13. . .
    Kick:   x . . . . . . x . . x . . . . .
    Snare:  . . . . x . . . . . . . x . . .
    Hi-hat: x . x . x . x . x . x . x . x .
    ```

    ![The lo-fi beat in the drum editor](images/25-lofi-drums.png)

6. Soften the hats. Click **Show Note Expressions** at the bottom left, choose **Velocity**,
   and drag the hats on steps 3, 7, 11 and 15 down to about half.
7. Open the **Play** menu. Under **Groove**, raise **Shuffle** while the beat plays. Stop when
   it sways.
8. Repeat the clip to bar 33 (move 5).

*Listen for:* the beat leans back in its chair. Your head should nod slowly, not bounce.

*If Shuffle does nothing:* click the drum clip and check that its **Shuffle** button in the
Inspector is orange. Shuffle moves the "in between" steps, so listen to the kick on step 8.

#### 2c. Play the chords

These chords have four notes instead of three. The extra note adds that wistful, late-night
colour.

1. Add a track named `Keys` (move 1). Choose the category *Electric Piano* and try
   `Cosy Sofa Keys`.
2. Make a four-bar clip at bar 1 (move 2).
3. In bar 1, add **F3**, **A3**, **C4** and **E4** on step 1. Drag each note's right edge to
   the end of the bar. Notice the pattern: every *second* white key.
4. Do the same in the other bars. Each chord is the same shape, one white key lower:

    | Bar | Chord | Notes, from low to high |
    |-----|-------|-------------------------|
    | 1 | Fmaj7 | F3 A3 C4 E4 |
    | 2 | Em7 | E3 G3 B3 D4 |
    | 3 | Dm7 | D3 F3 A3 C4 |
    | 4 | Cmaj7 | C3 E3 G3 B3 |

    ![Lo-fi chords stepping down one white key per bar](images/14-chords-lofi.png)

5. Play it. *You should hear:* four soft chords walking slowly down a staircase.

#### 2d. Make the chords human

A real player never hits four keys at exactly the same moment. Two tiny changes fix that.

1. Press **,** twice to make the grid finer. It should now read **1/64**.
2. In each bar, pick one or two of the upper notes. Drag them one small box to the right.
   Leave the lowest note where it is.
3. Press **.** twice to go back to **1/16**.
4. Use **Velocity** again. Make the lowest note of each chord a little softer, and vary the
   others so no two are quite the same.

*Listen for:* the chords should roll open like a hand strumming, not thud like a door.

*If it sounds clumsy:* you moved a note too far. One small box is enough.

#### 2e. Add the bass

The bass plays long, warm notes. Near the end of each bar it steps down to meet the next
chord, like someone reaching for a door handle early.

1. Add a track named `Bass` (move 1). Choose the category *Synth Bass* and look for something
   round and soft, not buzzy. Try `Fat Bottom Bass`.
2. Make a four-bar clip at bar 1 and scroll down until you see C1.
3. Copy the chart. Use **F1**, **E1**, **D1** and **C1**. These are four white keys in a row.

    ```
    Step:   1 . . . 5 . . . 9 . . . 13. . .
    Bar 1:  F - - - - - - F - - - - - - E -
    Bar 2:  E - - - - - - E - - - - - - D -
    Bar 3:  D - - - - - - D - - - - - - C -
    Bar 4:  C - - - - - - C - - - - - - E -
    ```

    ![Lo-fi bass: long notes with a short step at the end of each bar](images/26-lofi-bass.png)

4. Play drums, keys and bass together.

*Listen for:* the second bass note lands together with the kick on step 8. They should feel
like one instrument.

*If you can hardly hear the bass:* small speakers cannot play notes this low. Try headphones,
or select all the notes with **Ctrl+A** and press **Up** 12 times to raise them one octave.

#### 2f. Make it sound old

This is where it turns from "keyboard demo" into lo-fi.

1. Click the `Keys` header and press **D**.
2. Click :bw-add-device: to the right of Polymer and add **Filter**. It starts quite closed,
   so the keys may nearly vanish.
3. Play, and slowly raise the Filter's cutoff until the keys come back but still sound
   muffled, as if from the next room.
4. Click :bw-add-device: to the right of Filter and add **Bit-8**.
5. Turn Bit-8's **Mix** all the way down, then raise it until you only *just* hear some grit.

![The lo-fi keys track with Filter and Bit-8 after the instrument](images/02-lofi-keys-chain.png)

*Listen for:* warm and a little far away, never harsh. If it sounds broken, turn down the
Bit-8 **Mix**. If it sounds dull, open the Filter a bit.

#### 2g. Arrange it

| Bars | Playing | Feeling |
|------|---------|---------|
| 1 to 8 | Keys | Rain on the window |
| 9 to 16 | Keys, Drums, Bass | The beat drops in |
| 17 to 32 | Everything, plus Vocal chops (section 4) | Settled and dreamy |

1. **Keys:** repeat the clip to bar 33 (move 5).
2. **Drums:** drag the clip so it starts at bar 9. It is now too long, so drag its bottom right
   edge back to bar 33.
3. **Bass:** drag the clip to bar 9 and repeat it to bar 33.
4. Leave space from bar 17 for the chops.

![The lo-fi track arranged over 32 bars, with chops from bar 17](images/27-lofi-arrangement.png)

**Checkpoint:** a 32-bar loop that you would happily leave playing in the background. Save.

### 3. Synthwave track (100 BPM)

Synthwave borrows from 1980s film soundtracks: driving octave bass, big roomy snares,
shimmering pads and arpeggios that never stop moving. Bright synths over a steady pulse give
it that night-drive feeling.

**The plan:** five tracks, built in this order: Drums, Bass, Pad, Arp, Lead.

#### 3a. Set up the project

1. Create a new project and set the tempo to `100`.
2. Save it as `Module 10 Synthwave`.

#### 3b. Build the big drums

1. Rename the instrument track to `Drums`, load a kit and make a one-bar clip.
2. Add the **kick** on steps 1 and 9.
3. Add the **snare** on steps 5 and 13.
4. Add the **closed hi-hat** on all sixteen steps. With the Pen (press **3**) one click adds
   one note. Press **1** when you are done.

    ```
    Step:   1 . . . 5 . . . 9 . . . 13. . .
    Kick:   x . . . . . . . x . . . . . . .
    Snare:  . . . . x . . . . . . . x . . .
    Hi-hat: x x x x x x x x x x x x x x x x
    ```

    ![The synthwave beat in the drum editor](images/28-synthwave-drums.png)

5. Click the `Drums` header, press **D** and add **Reverb** after Drum Machine.
6. Set the Reverb to **Hall**. Turn **Mix** all the way down, then raise it until the snare
   blooms.
7. Repeat the clip to bar 33 (move 5).

*Listen for:* a snare that sounds like it was hit in an empty arena.

*If the kick turns to fog:* there is too much reverb. Lower **Mix** until the kick is solid
again.

#### 3c. Add the engine: octave bass

1. Add a track named `Bass` (move 1). Choose *Synth Bass* and try `101 Thick`.
2. Make a four-bar clip at bar 1 and scroll down until you see C1 and C2.
3. In bar 1, add a short **A1** on steps 1, 5, 9 and 13.
4. Add a short **A2**, one octave higher, on steps 3, 7, 11 and 15. Play it: low, high, low,
   high.
5. Use move 4 for the rest, just like the house bass. Select bar 1, **Ctrl+D**, **Down** 4
   times. Then **Ctrl+D**, **Up** 7 times. Then **Ctrl+D**, **Down** 5 times.

    ```
    Step:   1 . . . 5 . . . 9 . . . 13. . .
    Bar 1:  A . a . A . a . A . a . A . a .
    Bar 2:  F . f . F . f . F . f . F . f .
    Bar 3:  C . c . C . c . C . c . C . c .
    Bar 4:  G . g . G . g . G . g . G . g .
    ```

    ![Synthwave octave bass over four bars](images/29-synthwave-bass.png)

*Listen for:* a motor. Drums and bass alone should already feel like headlights on a dark
road.

#### 3d. Lay down the pad

1. Add a track named `Pad` (move 1). Choose the category *Pad* and try `Glass Pad`.
2. Make a four-bar clip at bar 1.
3. Add these chords. Put each note on step 1 and drag it to the end of the bar. They are the
   same chords as the house stabs, but held.

    | Bar | Chord | Notes |
    |-----|-------|-------|
    | 1 | A minor | A3 C4 E4 |
    | 2 | F major | F3 A3 C4 |
    | 3 | C major | C4 E4 G4 |
    | 4 | G major | G3 B3 D4 |

    ![Synthwave pad: four long chords](images/30-synthwave-pad.png)

4. Add **Phaser** after Polymer. Turn its **Mix** down, then raise it until the pad starts to
   swirl slowly. (8-Track has no Chorus effect. Phaser gives you a similar shimmer.)

*Listen for:* the pad is the sky behind the car. You should miss it when it is muted, but not
notice it much when it plays.

#### 3e. Let the Arpeggiator play for you

You do not have to draw a single new note here.

1. Add a track named `Arp` (move 1). Choose the category *Plucks* and try `Saw Pluck`.
2. In the Device panel, click :bw-add-device: to the **left** of Polymer. Add
   **Arpeggiator**. It must come *before* the synth, because it changes the notes that the
   synth receives.
3. Copy the pad's chords. In the Arranger, click the Pad clip and press **Ctrl+C**.
4. Click the Arp track's empty lane at bar 1 and press **Ctrl+V**.
5. Check that the Arpeggiator's rate reads **1/16**. That is the default.
6. Press **Space**.

![The Arp track with Arpeggiator in front of Polymer](images/03-synthwave-arp-chain.png)

*You should hear:* the long chords have turned into a stream of quick single notes.

*If you still hear long chords:* the Arpeggiator is on the wrong side. Drag it by its title to
the left of Polymer.

*If the arp hurts your ears:* lower its volume slider. It should sparkle, not poke.

#### 3f. Write the lead

This melody is a conversation. Bar 1 asks, bar 2 answers. Bar 3 asks again with more feeling,
and bar 4 leaves the door open so the loop wants to start over.

1. Add a track named `Lead` (move 1). Choose the category *Lead* and try `Lazer Lead`.
2. Make a four-bar clip at bar 1.
3. Copy the chart one bar at a time, and play it after each bar. Use **C5**, **D5**, **E5** and
   **G5**. The A in bar 2 is the one *below* C5: **A4**.

    ```
    Step:   1 . . . 5 . . . 9 . . . 13. . .
    Bar 1:  E - - - D . E . C - - - - - - -
    Bar 2:  C . D . C . . . A - - - - - - -
    Bar 3:  E - - - D . E . G - - - - - - -
    Bar 4:  E . D . C . . . D - - - - - - -
    ```

    ![Synthwave lead: two questions and two answers](images/31-synthwave-lead.png)

4. Add **Delay+** after Polymer. Turn **Mix** down, then raise it until you hear soft echoes in
   the gaps.

*Listen for:* bar 2 lands on A and rests. Bar 3 climbs to G, the highest note of the tune.
That is the moment to turn it up.

#### 3g. Arrange it

| Bars | Playing | Feeling |
|------|---------|---------|
| 1 to 8 | Pad, Arp | City lights in the distance |
| 9 to 16 | Pad, Arp, Drums, Bass | Engine on |
| 17 to 32 | Everything | Open road |

1. **Pad and Arp:** repeat both clips to bar 33 (move 5).
2. **Drums:** drag the clip to bar 9. Drag its bottom right edge back to bar 33.
3. **Bass:** drag the clip to bar 9 and repeat it to bar 33.
4. **Lead:** drag the clip to bar 17 and repeat it to bar 33.
5. Play it from the top.

![The synthwave track arranged over 32 bars](images/32-synthwave-arrangement.png)

*Listen for:* the arp and the bass both run in steady notes, so together they make a constant
forward pulse. When the drums hit at bar 9, the track should feel like it pulls away.

**Checkpoint:** 32 bars that build from pad and arp to the full track with a lead on top.
Save.

### 4. Vocal chops

Vocal chops add a human touch without lyrics. Short slices of "ooh" and "ah" turn into a new
instrument that sounds like a voice but plays like a synth, which is why chops are all over
house and lo-fi.

You need a microphone for this section. A headset or laptop microphone is fine. If you have
none, use a sample instead, as in module 07: search the Browser for `vox` or `choir` with
**File Kind** set to **Samples**. Bitwig's *Vocal Drum-Percussion* samples work well too. In
section 4c, drag that sample in instead of your own recording.

Open `Module 10 House` first. You will add the chops there.

#### 4a. Record your voice

You do not need to be a singer. One steady "ooh" is enough.

1. Add an audio track named `Vox`.
2. Click the `Vox` header. The Inspector shows its input near the bottom (**Stereo In** by
   default). Make sure it is the input your microphone is connected to.
3. Click :bw-arm: in the track header to arm it.
4. Put on headphones, so the microphone does not pick up the track.
5. Make a sound and watch the meter. It should move clearly but stay well below the top.
6. Press :bw-record: in the transport. Sing or hum a few long, steady sounds with no words:
   "ooh", "ah", "mm". Hold each one for about a bar, at different pitches.
7. Press **Space** to stop. Click :bw-arm: again to turn it off.

*If nothing was recorded:* check that :bw-arm: was on and that the input is the right one.

#### 4b. Cut out the best bits

1. Double-click the recording to open it in :bw-detail-editor:.
2. Listen through it. Pick the moment that sounds steadiest.
3. Right-click an empty spot and choose :bw-knife-tool: from the row of tools at the top of
   the menu.
4. Click just after the sound starts, then click again about one beat later. You have cut out
   one piece.
5. Cut two or three more pieces from other sounds.
6. Press **1** to go back to :bw-pointer:.

*Listen for:* the best chops are short, steady and in tune. A click at the start or a breath at
the end will stand out. Cut it tighter or pick another piece.

#### 4c. Turn a piece into an instrument

1. Add an instrument track named `Chops`, but do not load a sound. Click its header and press
   **D**.
2. Drag your favourite piece from the Arranger into the empty Device panel. Bitwig creates a
   **Sampler** with that piece loaded.

![A vocal chop loaded in Sampler on an instrument track](images/04-vocal-chop-sampler.png)

Now your voice is a keyboard. **C3** plays it exactly as you sang it. Higher keys play it
higher, lower keys lower.

#### 4d. Play the chops in the house track

1. On the Chops track, double-click the lane at bar 25 to make a one-bar clip. Open it.
2. Copy this chart, using **C3**, **D3** and **E3**:

    ```
    Step:  1 . . . 5 . . . 9 . . . 13. . .
    Chop:  . . E . . E . . D . . . C . . .
    ```

    ![The house chop pattern in the piano roll](images/33-house-chops.png)

3. Play from bar 25. Does your voice fit the track?
4. *If it sounds sour:* you probably did not sing a C, and that is normal. Press **Ctrl+A** to
   select all the chop notes, then press **Up** or **Down** one step at a time while it plays.
   Stop when it clicks into place. The rhythm stays the same.
5. Repeat the clip to bar 33 (move 5).
6. Add **Reverb** and **Delay+** after Sampler. Raise each **Mix** only a little.

*Listen for:* the chops should peek out between the kicks, like someone singing along at the
back of the room.

#### 4e. Play slower chops in the lo-fi track

1. Save the house track and open `Module 10 Lofi`.
2. Make a `Chops` track the same way. Record a new "ooh" here, or use a Bitwig vocal sample.
3. At bar 17, make a clip and drag its **top** right edge so it is two bars long.
4. Copy this chart, using **C3**, **D3** and **E3**. Long notes suit the lazy mood.

    ```
    Step:   1 . . . 5 . . . 9 . . . 13. . .
    Bar 1:  E - - - . . . . D - - - . . . .
    Bar 2:  C - - - - - - - . . . . . . . .
    ```

    ![The lo-fi chop pattern in the piano roll](images/34-lofi-chops.png)

5. Move all the notes up or down until they fit, as in 4d. Then repeat the clip to bar 33.

*Why half of bar 2 is empty:* the silence lets the chords breathe. In lo-fi, the gaps are part
of the melody.

#### 4f. Change one piece without Sampler

You can also repitch a single cut piece right in the audio editor. Click the piece and use the
**Pitch** buttons in the Inspector's **Expressions** section. **+1** and **-1** move it one
semitone. **+12** and **-12** move it one octave.

![The Pitch buttons for a single audio event in the Inspector](images/05-event-pitch.png)

**Checkpoint:** a Chops track playing in at least one of your projects. Save each project
again. You now have three finished sketches in three genres, all made from scratch.

### 5. Write your own track

So far you have copied my notes. Now you choose them. The clicks are the same ones you have
used all module. What is new is *deciding*.

**What you will build:** a finished track of your own, about 64 bars long, with a beginning, a
quiet middle, a big return and a real ending.

Each step gives you a simple rule and a few choices. It also shows what I picked, under **My
example**. If you get stuck, copy my example for that step and carry on. You can change it
later.

!!! tip "Finished beats perfect"
    Give yourself about 15 minutes per step. Your first track is not supposed to be your best
    one. It is supposed to be *done*, because finishing teaches you things that starting
    never will.

    This section follows the workflow from module 06: one great loop first, then arrange,
    then details, and mix last.

#### 5a. Decide before you click

An empty project is scary because anything is possible. Make three quick choices and most of
that goes away.

1. Pick a mood from the table. Go with your first reaction.

    | Mood | Tempo | Chords, one per bar | Beat (module 03) |
    |------|-------|---------------------|------------------|
    | Rainy and thoughtful | 80 to 88 | Fmaj7 Em7 Dm7 Cmaj7 | Boom bap |
    | Driving at night | 95 to 105 | Am G F G | Synthwave |
    | Hopeful but tense | 115 to 122 | Am F G Em | House |
    | Sunny and open | 120 to 126 | C G Am F | House |

2. Create a new project and set the tempo.
3. Save it under a name that describes the mood, such as `Last Bus Home`. A name gives you
   something to aim at.
4. Play one song you love that has this mood. Write down three things you notice, such as
   "quiet start" or "the bass is simple".

**My example:** hopeful but tense, 118 BPM, Am F G Em, house beat.

#### 5b. Start with a borrowed beat

Nobody owns a kick on every beat. Borrow the groove and save your ideas for the parts people
hum.

1. Make a `Drums` track and load a kit.
2. Build the beat for your mood as a one-bar clip. Section 1b, 2b or 3b shows each step.
3. Repeat it to bar 9 (move 5), so you have something to play along with.
4. Change *one* thing. Move a kick, drop a hat or add a soft extra snare. Now it is yours.

*Listen for:* does your head move? If not, check the tempo first. A few BPM up or down can
wake a beat up.

#### 5c. Choose your chords

1. Add a track named `Chords` (move 1). Pick a soft sound from *Pad* or *Electric Piano*.
2. Make a four-bar clip at bar 1 (move 2) and draw your four chords as long notes.
3. Play it. The chords may jump around, because each one starts from its own root.
4. Smooth them out. Move single notes up or down by an octave (**Up** or **Down** 12 times)
   until each chord sits close to the one before it. It is the same chord with its notes in a
   new order.

**My example:** notice that every note only moves a little, or not at all.

| Bar | Chord | Notes, from low to high |
|-----|-------|-------------------------|
| 1 | A minor | A3 C4 E4 |
| 2 | F major | A3 C4 F4 |
| 3 | G major | B3 D4 G4 |
| 4 | E minor | B3 E4 G4 |

![Four chords that sit close together: Am, F, G, Em](images/35-own-chords.png)

*Listen for:* a smooth set of chords sounds like one person breathing. A jumpy set sounds like
someone climbing over furniture.

*If none of the progressions feel right:* swap the order of two bars, or play one chord for two
bars. Stop as soon as you want to hear it again.

#### 5d. Write the bass

You need only two rules. Play the *root* of each chord, the note it is named after. Then
choose a rhythm that fits around the kick.

1. Add a `Bass` track (move 1) with a *Synth Bass* preset, and make a four-bar clip.
2. In bar 1, put the root somewhere between C1 and C2.
3. Pick a rhythm:
    - *Between the kicks* bounces, like house.
    - *With the kick* hits hard, like hip hop.
    - *Steady eighths* drive, like synthwave.
4. Copy the bar and move it to each new root (move 4).
5. Take one note away. Basslines often get better when they get emptier.

**My example:** one long note with the kick, then three short bounces.

```
Step:   1 . . . 5 . . . 9 . . . 13. . .
Bar 1:  A - - . . . A . . . A . . . A .
Bar 2:  F - - . . . F . . . F . . . F .
Bar 3:  G - - . . . G . . . G . . . G .
Bar 4:  E - - . . . E . . . E . . . E .
```

![The example bass over four bars: A, F, G, E](images/36-own-bass.png)

To build it, draw bar 1 on A1. Copy it and press **Down** 4. Copy again and press **Up** 2. Copy
once more and press **Down** 3.

**Checkpoint:** drums, chords and bass loop together, and you would listen for a minute
without getting annoyed. Save.

#### 5e. Find a hook, rhythm first

Do not hunt for clever notes. Most hooks are a catchy *rhythm* with simple notes on top.

1. Loop the track and tap or mumble a rhythm over it. "Da, da, da-daaa" is perfect. Nobody is
   listening.
2. Add a `Lead` track (move 1) and make a four-bar clip.
3. Draw your rhythm in bar 1 using **one single note**. Four or five hits is plenty. Leave some
   steps empty at the end.

    ```
    Step:   1 . . . 5 . . . 9 . . . 13. . .
    Bar 1:  E . . E . . E . E - - - . . . .
    ```

    ![A hook rhythm on one repeated note](images/37-own-hook-rhythm.png)

4. Is it catchy on one note? If it is, the hook will work. If not, fix the rhythm before
   you touch the notes.
5. Copy bar 1 to all four bars.
6. Now move notes up and down, using these three rules:
    - Put the **first** note and the **longest** note of each bar on a note from that bar's
      chord.
    - Let the short notes in between step to a neighbour.
    - End bar 4 on a note that makes you want to hear bar 1 again.

**My example:** the rhythm never changes. Only the notes do.

```
Step:   1 . . . 5 . . . 9 . . . 13. . .
Bar 1:  E . . E . . D . C - - - . . . .
Bar 2:  C . . C . . D . A - - - . . . .
Bar 3:  D . . D . . E . G - - - . . . .
Bar 4:  E . . E . . D . B - - - . . . .
```

![The finished hook: the same rhythm, with new notes in each bar](images/38-own-hook.png)

Use A4, B4, C5, D5, E5 and G5. Check bar 2 against the rules: the chord is F major, which is F,
A and C. The first note is C and the longest is A. Both belong to the chord.

*The hum test:* stop playback, make a cup of tea, then try to hum your hook. If you can, keep
it. If you cannot, use fewer notes.

!!! flavor "Do the sounds suit each other?"
    Play everything at once and ask three questions.

    - *Can I hear each part?* If two parts blur, they live in the same place. Move one up or
      down an octave.
    - *Is only one part the star?* A bright lead wants soft chords. Bright chords want a
      simple, round lead.
    - *Do they share a mood?* A warm piano and a razor-sharp lead can feel like two different
      songs. Try three other presets before you change any notes.

#### 5f. Make a second version of each part

This is the step that turns a loop into a song. Your ear gets tired of anything it hears
unchanged for too long. You do not need new ideas, only *variations* on the ones you have.

Call the clips you have **A**. Now make a **B** for the hook and the drums:

1. In the Arranger, click the Lead clip and press **Ctrl+C**.
2. Click an empty spot on the same track, further right at bar 70, and press **Ctrl+V**. Bar 70
   is your parking space.
3. Open the copy and change *one* thing. For a hook, change the last bar.

    ```
    Step:   1 . . . 5 . . . 9 . . . 13. . .
    Bar 4:  E . . E . . G . E - - - - - - -
    ```

    This ending reaches up to G and then holds a long E, so it feels braver than the first one.

4. Do the same for the drums, but make a **fill**: one bar that breaks the pattern and says
   "something is coming".

    ```
    Step:   1 . . . 5 . . . 9 . . . 13. . .
    Kick:   x . . . x . . . . . . . . . . .
    Snare:  . . . . x . . . x . x . x x x x
    Hi-hat: . . o . . . o . . . . . . . . .
    ```

    ![A one-bar drum fill: the kick stops and the snare speeds up](images/39-own-fill.png)

*Listen for:* in the fill, the kick drops out halfway and the snare speeds up. It should feel
like running up to a jump.

More easy ways to make a B:

- Move the hook up one octave.
- Take out every second bass note.
- Turn long chords into short stabs, using the house rhythm from section 1d.

!!! tip "Want a different key?"
    Do it now, while you have few clips. Open each Chords, Bass and Lead clip, press **Ctrl+A**
    and press **Up** the *same* number of times in each one. Twice moves the whole song from A
    minor to B minor. Leave the drums alone, because their rows are drums, not notes.

#### 5g. Lay out the song

Your three earlier tracks only ever added parts. This one also takes them away. The quiet
section in the middle is what makes the return feel huge.

| Bars | Section | Drums | Bass | Chords | Lead |
|------|---------|-------|------|--------|------|
| 1 to 8 | Intro | | | A | |
| 9 to 16 | Groove | A | A | A | |
| 17 to 32 | Main part | A, fill in bar 32 | A | A | A |
| 33 to 40 | Breakdown | fill in bar 40 | | A | A |
| 41 to 56 | Big return | A | A | A | B |
| 57 to 64 | Outro | A | A | | |
| 65 | The end | | one note | one chord | |

Build it one track at a time, from top to bottom.

1. **Drums:** drag the clip to bar 9 and set its bottom right edge to bar 32. Copy the clip to
   bar 41 and repeat it to bar 65. Paste the fill at bar 32 and again at bar 40.
2. **Bass:** drag the clip to bar 9 and repeat it to bar 33. Copy it to bar 41 and repeat it to
   bar 65.
3. **Chords:** repeat the clip from bar 1 to bar 57.
4. **Lead:** drag hook A to bar 17 and repeat it to bar 41. Drag hook B from its parking space to
   bar 41 and repeat it to bar 57.
5. Delete anything still sitting at bar 70, or it will end up in your export.

*If a clip refuses to land on bar 32 or 40:* you are zoomed out too far, so clips snap to every
second bar. Zoom in until the ruler shows every bar number, then drag again.

![A full song layout: intro, groove, main part, breakdown, big return and outro](images/40-own-arrangement.png)

Now sit back and play it from bar 1 without touching anything. Note the bar number whenever you
get bored. That is where something should change.

*Listen for:* bar 33. When the drums vanish, the hook should suddenly feel lonely. Then the
fill rolls in at bar 40, and bar 41 should feel like the lights coming on.

#### 5h. Give it a real ending

A track that just stops sounds like a mistake. The simplest ending is to go home.

1. At bar 65, make a one-bar clip on the Chords track. Draw your *home* chord, held for the whole
   bar. If your chords use only the white keys and feel dark, home is A minor. If they feel
   sunny, it is C major. If you changed key in 5f, move this chord up by the same amount.
2. Do the same on the Bass track with one long home note.
3. Play from bar 61.

*Listen for:* a feeling of landing. If it still feels like it is asking a question, check that
the bass plays the chord's root.

#### 5i. Polish and export

You already know these moves. Keep each one short, and resist rewriting the song.

1. **Build a wave.** On Chords, automate the filter so it opens slowly over bars 1 to 8 (module
   06, step 6).
2. **Make room for the kick.** For a dance track, add the sidechain pump to the bass (module 08,
   step 7). For a slow track, skip it.
3. **Add space.** Put a little **Reverb** on Chords and **Delay+** on Lead. Leave the bass and
   kick dry.
4. **Balance.** Pull all the faders down. Bring up the kick, then bass, then lead, then chords
   (module 09, step 1).
5. **Protect.** Add **Peak Limiter** last on the master track (module 09, step 5).
6. **Export.** Choose **File > Export Audio...** and set the time range to **Arrangement**
   (module 09, step 6).
7. Listen on your phone tomorrow, not tonight. Write down one thing to do better in the *next*
   track, then leave this one alone.

**Checkpoint:** an audio file of a track that did not exist until you wrote it. You are not
copying any more. You are a producer.

!!! note "Stuck? Try one of these"
    - *Everything sounds boring:* mute the part you are proudest of. Sometimes it is in the
      way.
    - *I cannot find a hook:* use only A, C and E. Three notes, one good rhythm.
    - *It sounds messy:* mute parts until it sounds good, then bring them back one at a time.
    - *I keep changing sounds:* choose one, then do not open the browser again until 5i.
    - *I only have a loop:* skip ahead to 5g and lay it out anyway. Holes in the song tell you
      what is missing.
    - *I hate it today:* save it, sleep, and listen again. Tired ears are unkind.

!!! play "Play around"
    - *Genre swap.* Take the house project, drop the tempo to 85 and swap in the boom bap
      beat. Keep the chords. Is it lo-fi now?
    - *Steal the bass.* Put the synthwave octave bass under the house track. Disco!
    - *Chop the lead.* Replace the lead in any track with vocal chops playing the same notes.
    - *Rewrite one bar.* Keep bars 1 to 3 of any lead and invent your own bar 4.
    - *Strip it back.* Mute everything except bass and drums. Is the groove still there?
      If not, fix the groove before adding more.
    - *Make a hybrid.* Lo-fi chords, house drums, synthwave arp. Name your new genre.

## Common mistakes

- **Too many parts at once.** Start with drums and bass. Add one part at a time and check that
  each one earns its place. 8-Track's limit is a good discipline.
- **Bass and kick fighting.** If the low end sounds muddy, move bass notes off the kick (house)
  or shorten them so they stop before the next kick.
- **Wrong tempo for the genre.** The same beat at the wrong tempo feels like a different
  style. Set the tempo first.
- **Chords that never change sound.** Pads and stabs need movement. Change velocity, add a
  filter or vary the rhythm every eight bars.
- **Chops out of key.** Repitch chops to notes in the key. If one sounds wrong, move it up or
  down one semitone until it fits.
- **Living in the loop.** Polishing four bars for weeks feels like work, but it is not a song.
  Lay it out early, even if it is rough.
- **Loud vocal recordings that clip.** Watch the audio track's meter while you record and stay
  well below the top (module 02).

## Recap

- A genre is defined mainly by tempo, drum pattern, bass pattern and the sound of its chords
  and lead.
- Bass patterns differ by genre: off-beat in house, rolling in techno, long and warm in lo-fi,
  driving octaves in synthwave, long 808s in trap and slow notes in drum and bass.
- Leads and chords also follow genre habits: stabs in house, soft jazzy keys in lo-fi,
  arpeggios and pads in synthwave, short falling loops in trap, long smooth notes in drum and
  bass, and question-and-answer hooks in pop.
- A short track builds up by adding one part at a time within 8 tracks. Vocal chops, short
  pieces of your own voice played with Sampler, add a human sound without lyrics.
- To write your own track, decide the mood first, find the hook's rhythm before its notes, make a
  second version of each part, and take parts away so their return feels big.
