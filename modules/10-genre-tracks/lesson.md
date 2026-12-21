---
id: 10-genre-tracks
title: Building Tracks in Three Genres
duration_minutes: 180
prerequisites: [01-daw-basics, 02-sound-fundamentals, 03-rhythm-and-drums]
objectives:
  - Describe the tempo, drums, bass and lead parts that define a genre
  - Recognise common bass and lead patterns in different genres
  - Build an instrumental house track from an empty project within 8 tracks
  - Build a lo-fi hip hop track and a synthwave track from an empty project
  - Record your voice, cut it into vocal chops and play them with Sampler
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

Up to now you have learned one skill at a time. This module puts them together. You will
build three short instrumental tracks from an empty project, each in a different genre. Along
the way you will learn what makes a genre sound like itself, so you can make music in any
style you like.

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

You learned the drum side of this in module 03. This module adds the bass and the lead.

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
pitches and rhythms. Chops add a human sound without any lyrics.

!!! flavor "What makes a genre feel like itself"
    - *House* feels bright and bouncy: open hats on the off-beat, bass between the kicks.
    - *Lo-fi* feels warm and lazy: slow tempo, swung drums, muffled keys, a little dust.
    - *Synthwave* feels big and nostalgic: roomy snares, octave basses, wide pads.

    Change one of those ingredients and the genre starts to drift. That is how new styles
    are born.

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

#### Trap

A dark bell, pluck or piano plays a short two-bar loop high above the 808. The melody repeats
almost unchanged for the whole song, so it must be catchy.

#### Drum and bass

Wide pads and short stabs float over the drums at half speed. Leads, when there are any, are
long and smooth to contrast with the busy beat.

#### Pop and most other genres

A hook, repeated. Writers often use call and response: two bars that ask, two bars that
answer, then the whole four bars again.

## Walkthrough

**What you will build:** three short finished tracks, one each of house, lo-fi hip hop and
synthwave, plus vocal chops made from your own voice. Each one is a recipe you can reuse:
once you know what makes a genre tick, you can start any new track in that style in minutes.

Work like the pros do: get the drums and bass grooving first, then add harmony, then the hook,
and only then arrange. If the first two parts do not make you nod your head, more parts will
not fix it.

!!! note "Before you start"
    This module uses skills from every earlier module. If a step mentions something you do not
    know yet, the earlier module named in brackets explains it. Each track is 32 bars long:
    about one minute.

All three tracks use the key of A minor and only the white keys of the keyboard, so you do
not need to worry about wrong notes.

### 1. House track (124 BPM)

House lives on its four-on-the-floor kick and its off-beat bass. The kick says "dance", and
the bass in the gaps between kicks makes the groove bounce. Get those two right and the track
already works.


Plan: five tracks. Drums, Bass, Stabs, Lead and Vocal chops.

1. Create a new project. Set the tempo to `124`.
2. **Drums.** Rename the instrument track to `Drums` and load a kit into Drum Machine
   (module 03). Make a one-bar clip with the house beat from module 03: kick on every beat,
   clap on 2 and 4, open hi-hat on the off-beats. Loop it to bar 33.
3. **Bass.** Add an instrument track named `Bass`. Add **Polymer** and pick a bass preset:
   click Polymer in the Pop-up Browser, then **Show Presets for Polymer**, and try names that
   sound like a bass.
4. Make a four-bar clip on the Bass track. Program the house off-beat bass from the chart in
   Concepts, one root note per bar: A in bar 1, F in bar 2, C in bar 3, G in bar 4. Play the
   notes around the C2 octave.
5. **Stabs.** Add an instrument track named `Stabs` with a Polymer preset that sounds like a
   short chord or pluck. Program these chords as short stabs, using the house chord rhythm:

    | Bar | Chord | Notes |
    |-----|-------|-------|
    | 1 | A minor | A C E |
    | 2 | F major | F A C |
    | 3 | C major | C E G |
    | 4 | G major | G B D |

6. **Lead.** Add an instrument track named `Lead`. Write a one-bar hook using only the notes
   A, C, D and E. Repeat it for four bars, changing just the last note of bar 4.
7. **Space.** Add **Reverb** to the Stabs track after Polymer so the stabs sound roomy
   (module 08).
8. **Arrange.** Copy the clips so the track builds up over 32 bars:

    | Bars | Playing |
    |------|---------|
    | 1 to 8 | Drums only |
    | 9 to 16 | Drums, Bass |
    | 17 to 24 | Drums, Bass, Stabs, Lead |
    | 25 to 32 | Drums, Bass, Stabs, Lead, Vocal chops (section 4) |

9. Save the project as `Module 10 House`.

![The house track arranged over 32 bars](images/01-house-arrangement.png)

*Listen for:* after step 4, solo Drums and Bass. The bass should land between the kicks, never
on top of them: kick, bass, kick, bass. That push and pull is the house bounce. When the stabs
come in at bar 17, the track should feel like it lifts.

**Checkpoint:** 32 bars that build from drums alone to the full track.

### 2. Lo-fi hip hop track (85 BPM)

Lo-fi is about mood, not perfection. Lazy swing, jazzy chords and a worn, dusty sound make it
feel like an old record playing in the next room. Here the "mistakes" are the point.


Plan: four tracks. Drums, Bass, Keys and Vocal chops.

1. Create a new project. Set the tempo to `85`.
2. **Drums.** Load a kit and program the boom bap beat from module 03. Keep the hi-hats soft
   and lower the velocity of every second one. Turn up the **Shuffle** amount in the
   **Groove** section of the **Play** menu until the beat sways (module 03 exercises).
3. **Keys.** Add an instrument track named `Keys` with a soft keys or electric piano preset.
   Program these four chords, one per bar, held for the whole bar:

    | Bar | Chord | Notes |
    |-----|-------|-------|
    | 1 | Fmaj7 | F A C E |
    | 2 | Em7 | E G B D |
    | 3 | Dm7 | D F A C |
    | 4 | Cmaj7 | C E G B |

4. Drag a few chord notes a little to the right so they start just after the beat. Lower some
   velocities. Small imperfections make it feel played by hand.
5. **Bass.** Add a track named `Bass` with a warm, round bass preset. Play the lo-fi bass
   pattern from Concepts: the root of each chord (F, E, D, C), held almost to the end of the
   bar.
6. **Lo-fi sound.** On the Keys track, add **Filter** after the instrument and lower its
   cutoff until the keys sound muffled, like an old record. Then add **Bit-8** and turn it
   down until you only just hear the grit (module 08).
7. **Arrange.** 8 bars of keys alone, then 24 bars of everything. Let the vocal chops from
   section 4 take the melody in bars 17 to 32.
8. Save the project as `Module 10 Lofi`.

![The lo-fi keys track with Filter and Bit-8 after the instrument](images/02-lofi-keys-chain.png)

*Listen for:* with Shuffle up, the hi-hats lean back and the beat sways instead of marching.
With the Filter and Bit-8 on the keys, they should sound warm and a little far away, never
harsh. If they sound broken, turn Bit-8 down until you only just notice it.

**Checkpoint:** a 32-bar loop that you would happily leave playing in the background.

### 3. Synthwave track (100 BPM)

Synthwave borrows from 1980s film soundtracks: driving octave bass, big roomy snares,
shimmering pads and arpeggios that never stop moving. Bright synths over a steady pulse give
it that night-drive feeling.


Plan: five tracks. Drums, Bass, Pad, Arp and Lead.

1. Create a new project. Set the tempo to `100`.
2. **Drums.** Program the synthwave beat from module 03: kick on 1 and 3, snare on 2 and 4,
   sixteenth hi-hats. Add **Reverb** to the Drums track and raise its mix until the snare
   sounds big and roomy.
3. **Bass.** Add a track named `Bass` with a Polymer bass preset. Program the synthwave octave
   bass: eighth notes alternating between the root and the octave above, following A, F, C, G,
   one chord per bar.
4. **Pad.** Add a track named `Pad` with a soft, slow Polymer pad preset. Hold the house
   chords from section 1 (Am, F, C, G), each for a whole bar.
5. **Arp.** Add a track named `Arp`. Add the **Arpeggiator** first, then Polymer after it, so
   the arpeggiator feeds the synth. Hold the same chords, one per bar. The arpeggiator turns
   each chord into a run of single notes. Check that its rate (the **1/16** field at the
   top of the device) is set to sixteenth notes; that is the default.
6. **Shimmer.** 8-Track has no Chorus effect. Add **Phaser** or **Flanger** to the Pad track
   at a low mix for a similar slow, swirling movement.
7. **Lead.** Add a track named `Lead` with a bright lead preset. Write a call-and-response
   melody: bar 1 plays a short phrase that ends on C, bar 2 answers and ends on A. Repeat for
   bars 3 and 4 with a small change.
8. **Arrange.** Pad and Arp alone for 8 bars, add Drums and Bass for bars 9 to 16, add the
   Lead for bars 17 to 32.
9. Save the project as `Module 10 Synthwave`.

![The Arp track with Arpeggiator in front of Polymer](images/03-synthwave-arp-chain.png)

*Listen for:* the arp and the octave bass both run in steady notes, so together they make a
constant forward pulse. The reverb on the drums should make the snare sound like it was hit
in a big hall.

**Checkpoint:** 32 bars that build from pad and arp to the full track with a lead on top.

### 4. Vocal chops

Vocal chops add a human touch without lyrics. Short slices of "ooh" and "ah" turn into a new
instrument that sounds like a voice but plays like a synth, which is why chops are all over
house and lo-fi.


You need a microphone for this section. A headset or laptop microphone is fine. If you have
none, use one of Bitwig's **Vocal Drum-Percussion** samples instead: search for `vocal` in the
Browser and skip to step 4.

1. Add an audio track named `Vox`. Arm it for recording with :bw-arm: in its track header. With the track selected, the Inspector shows its input near the bottom
   (**Stereo In** by default). Make sure it is the input your microphone is connected to.
2. Press :bw-record: in the transport. Sing or hum a few long, steady sounds with no words:
   "ooh", "ah", "mm". Hold each one for about a bar, at different pitches. Stop recording.
3. Open the recording in :bw-detail-editor:. Right-click an empty spot and choose
   :bw-knife-tool: from the row of tools at the top of the menu. Click inside the audio to cut
   it into short pieces, each about one beat long. Switch back to :bw-pointer: (press **1**).
4. Add an instrument track named `Chops`. Show its Device panel. Drag your favourite piece
   from the Arranger into the empty Device panel. Bitwig creates a **Sampler** with that
   piece loaded.
5. Make a clip on the Chops track and play the piece with notes. **C3** plays it at its
   original pitch. Higher notes play it higher, lower notes lower.
6. Program a short rhythm of chops, for example on the off-beats in the house track or as a
   slow melody in the lo-fi track. Use only the notes A, C, D, E and G so the chops fit the
   key.
7. To change a single cut piece in the Arranger without Sampler, select it and use the
   **Pitch** buttons in the Inspector's **Expressions** section: **+1** and **-1** move it
   one semitone, **+12** and **-12** one octave.
8. Add **Reverb** and **Delay+** after Sampler. Chops sound best with a little space around
   them.

![A vocal chop loaded in Sampler on an instrument track](images/04-vocal-chop-sampler.png)

![The Pitch buttons for a single audio event in the Inspector](images/05-event-pitch.png)

*Listen for:* the best chops are short, steady and in tune. A piece with a click at the start
or a breath at the end will stand out; cut it tighter or pick another piece.

**Checkpoint:** a Chops track playing in at least one of your three projects. Save each
project again. You now have three finished sketches in three genres, all made from scratch.

!!! play "Play around"
    - *Genre swap.* Take the house project, drop the tempo to 85 and swap in the boom bap
      beat. Keep the chords. Is it lo-fi now?
    - *Steal the bass.* Put the synthwave octave bass under the house track. Disco!
    - *Chop the lead.* Replace the lead in any track with vocal chops playing the same notes.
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
- **Loud vocal recordings that clip.** Watch the audio track's meter while you record and stay
  well below the top (module 02).

## Recap

- A genre is defined mainly by tempo, drum pattern, bass pattern and the sound of its chords
  and lead.
- Bass patterns differ by genre: off-beat in house, rolling in techno, long and warm in lo-fi,
  driving octaves in synthwave, long 808s in trap and slow notes in drum and bass.
- Leads and chords also follow genre habits: stabs in house, soft jazzy keys in lo-fi,
  arpeggios and pads in synthwave, short repeated loops in trap.
- A short track builds up over 32 bars by adding one part at a time, and all of it fits within
  8 tracks.
- Vocal chops are short pieces of your own voice, played with Sampler or repitched with the
  Pitch buttons, and they add a human sound without lyrics.
