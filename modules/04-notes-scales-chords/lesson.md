---
id: 04-notes-scales-chords
title: Notes, Scales and Chords
duration_minutes: 160
prerequisites: [01-daw-basics, 02-sound-fundamentals, 03-rhythm-and-drums]
objectives:
  - Find any note on the keyboard and in Bitwig's piano roll
  - Pick notes from a scale so a part always fits the song
  - Build major and minor chords and hear why they feel happy or sad
  - Write a chord progression and hear how chords create tension and release
  - Write a short melody using steps, leaps and question-and-answer phrases
  - Play notes in from a MIDI keyboard or the computer keyboard, record them and tidy them with Quantize
  - Make notes shorter or longer, and copy a bar of notes to the next bar
bitwig_version: "5.2.7"
edition: 8-Track
---

<!-- Checked in Bitwig Studio 8-Track 5.2.7: the Detail Editor and Pen tool (key 3) from
     module 03, the On-screen Keyboard button in the footer, Polymer presets in the
     Electric Piano, Pad and Lead categories of the Pop-up Browser, and the Key Filter and
     Note Transpose devices in the device list. Caps Lock note input (A to K = C1 to C2, W E T Y U
     = black keys, X and Z change octave), recording on an armed track with a one-bar pre-roll
     (Play menu > Recording Settings > Pre-roll None/1/2/4 plus a metronome toggle), Record
     quantization Off to 1/4, and right-click > Quantize > Quantize (Q) / Quantize... (Alt+Q)
     with Start Amount and OK. Adding a Generic MIDI Keyboard under Dashboard > Settings >
     Controllers is from the Bitwig Studio 5 User Guide (no MIDI keyboard here to test).
     Note editing, also checked: dragging a note's right end changes its length;
     Ctrl+Right / Ctrl+Left make selected notes one grid step longer or shorter; Ctrl+drag
     copies selected notes (snapped to the grid, originals stay); with only notes selected,
     Ctrl+D puts the copy straight after the last note ends (module 10's whole-bar selection
     puts it on the next bar); dragging down on
     the editor's ruler zooms out; the clip's Length in the Inspector sets its length. -->

## Why this matters

You do not need to read sheet music to write good music. You need a map of the keyboard, a
few safe sets of notes, and a feel for which notes pull against each other. This module gives
you that map, with plenty of sounds to try along the way.

## Concepts

### Take this module in four sittings

This is the biggest module in the course. Do not do it in one go. Each sitting has a little
reading, one part of the walkthrough and one exercise. Stop after each one, and come back
tomorrow. Each sitting starts by using what you heard in the one before.

| Sitting | Read in Concepts | Do in the walkthrough | Then |
|---|---|---|---|
| 1. Notes and scales | [The keyboard](#the-keyboard-is-a-pattern-that-repeats), [Scales](#scales-a-safe-set-of-notes) | Steps 1 to 3 | Exercise 1 |
| 2. Chords | [Chords](#chords-notes-that-ring-together), [Consonance](#consonance-and-dissonance), [Progressions](#chord-progressions) | Steps 4 and 5 | Exercises 2 to 4 |
| 3. Melody | [Melody](#melody) | Step 6 | Exercise 5 |
| 4. Playing and editing | [Playing notes in](#playing-notes-in), [Note length](#note-length-short-and-long), [Copying](#copying-a-bar) | Steps 7 and 8 | Exercises 6 and 7 |

The Course track comes last, once all four sittings are done.

### The keyboard is a pattern that repeats

There are only twelve **notes**. On a piano they repeat from left to right, each time a little
higher.

The white keys are named with letters: C, D, E, F, G, A, B. Then the next C starts the pattern
again. The black keys sit between them and borrow a neighbour's name: the black key just above
C is **C sharp** (C#), which is also **D flat** (Db). Same key, two names.

![Twelve notes on the keyboard, then the pattern repeats](figures/keyboard-octave.svg)

From one C to the next is an **octave**. Both Cs sound like "the same note", one higher.
Bitwig numbers octaves, so you will see names like C2, C3 and C4. Bass usually lives
around C1 to C2, chords around C3, and melodies around C4.

The distance between two neighbouring keys, black or white, is a **semitone** (a half step).
Two semitones make a **whole step**.

Try it. Click a C, then the next C up. Then click two keys right next to each other.

:demo-keyboard:

### Scales: a safe set of notes

A **scale** is a set of notes that sound good together. Pick a scale and use only its notes,
and almost nothing you play will sound wrong.

The **key** of a song is its home note plus its scale, such as "C major" or "A minor".

*C major* is all the white keys, starting on C. It sounds bright, open and familiar: think
nursery rhymes and big pop choruses.

![The C major scale](figures/c-major-scale.svg)

*A minor* uses exactly the same white keys, but treats A as home. It sounds darker, softer
and moodier. Most of the dance, lo-fi and synthwave you hear sits in a minor key.

![The A minor scale](figures/a-minor-scale.svg)

*Why always the white keys?* Only because they are easy to find. White keys are not special, and
black keys are not "wrong". A minor happens to land on all the white keys when you start from A.
Start the same pattern of steps from another note and you need some black keys, but the mood is
exactly the same. We pick A minor so you can think about music instead of counting keys.

Listen to how much the home note matters. The tune is the same both times:

:demo-home-note:

The pattern of steps between the notes (W for whole, H for half) is what gives each scale its
mood. You never need to memorise it: the white keys from C or from A do the work for you.

The **pentatonic scale** keeps only five notes and drops the two that clash most easily. A
minor pentatonic is A, C, D, E and G. It is almost impossible to play a wrong note with it,
which makes it perfect for **basslines**, **hooks** and improvising.

![A minor pentatonic](figures/a-minor-pentatonic.svg)

!!! flavor "Major or minor?"
    Same notes, different home. Hold A in the bass and noodle on the white keys: it feels like
    a rainy night drive. Hold C in the bass and play the same notes: it turns into a sunny
    morning. *Home note = mood.*

### Chords: notes that ring together

Start with your ears. Press the buttons from 1 to 5, slowly:

:demo-chord-steps:

Three notes that sound plain alone turn into something rich together. That is a **chord**: three
or more notes played at the same time. C, E and G together are *C major*.

Then one note moved. E went down by a single key, to E flat (the same black key as D#). The
bright chord turned sad. That is *C minor*. One key is the whole difference between happy and
sad.

Now the pattern behind it, so you can build your own. The simplest chord is a
**triad**: start on any note of the scale, skip one, take the next, skip one, take the next.
On white keys that is "every other key".

The bottom note is the **root**: the chord is named after it. The middle note is the
**third**, and the top note is the **fifth**.

The third decides the mood:

- A **major chord** has a wide gap (four semitones) from root to third. It sounds bright and
  settled. C major is C, E, G, as you just heard.
- A **minor chord** has a narrower gap (three semitones). It sounds soft, sad or moody.
  A minor is A, C, E.

![C major and A minor triads](figures/triads.svg)

Using only white keys, every triad you build is already in C major and A minor. The ones on
C, F and G are major. The ones on D, E and A are minor. (The one on B is a tense odd one out;
save it for later.)

!!! flavor "Richer chords"
    Add one more "skip a key" on top of a triad and you get a **seventh chord**: A, C, E, G is
    Am7. Seventh chords sound jazzy, warm and a little wistful. That is the secret sauce of
    lo-fi hip hop and neo-soul.

### Consonance and dissonance

Some notes blend when you play them together. Others rub. Neither is good or bad; they are
the salt and the pepper of music.

**Consonance** is the smooth, stable feeling of notes that blend. An octave, a fifth (C and
G) and a major or minor third all sound sweet and at rest.

**Dissonance** is the crunchy, restless feeling of notes that rub. Two neighbouring keys
(C and C#) or the "devil's interval", the **tritone** (C and F#), make the air wobble.

:demo-blend-or-rub:

![Two notes that blend vs two that rub](figures/consonance.svg)

You can see why in the picture: blending notes make a steady, repeating wave. Rubbing notes
make a wave that wobbles in and out. Your ear hears that wobble as tension.

![From sweet to spicy](figures/tension-meter.svg)

Dissonance is not a mistake. It is how music creates **tension**, the feeling that something
needs to happen next. When the rub resolves into a blend, you feel *release*. A song is a
string of small tensions and releases.

:demo-tension:

Some classic tension-and-release moves to try:

- *Sus to major.* Play C, F, G (a "suspended" chord, Csus4). The F leans on the E. Let it
  fall to E and the chord sighs home to C major.
- *The leading note.* In C major, B pulls hard up to C. End a melody on B and it feels
  unfinished; step up to C and it lands.
- *The half-step crunch.* Play E and F together for a moment in a pad, then drop the F.
  Instant cinematic drama.

![Csus4 resolving to C](figures/sus-resolve.svg)

!!! flavor "Spice levels"
    One rubbing note in a chord adds colour (think dreamy, film score). Two or three at once
    sounds like a horror movie. Add dissonance a little at a time and let it resolve.

### Chord progressions

A **chord progression** is a short list of chords that repeats, usually one chord per bar for
four bars.

Musicians number chords by their place in the scale with Roman numerals: I is the chord on
the first note, IV on the fourth, V on the fifth. Capital letters are major chords and small
letters are minor (vi is the minor chord on the sixth note). Numbers let you move a
progression to any key: the feel stays the same.

Some progressions to steal (all on white keys):

| Name | In C major / A minor | Feel | Heard in |
|------|----------------------|------|----------|
| The pop four | C - G - Am - F (I - V - vi - IV) | uplifting, anthemic | countless pop and EDM choruses |
| The sad four | Am - F - C - G (vi - IV - I - V) | emotional, yearning | ballads, melodic house |
| Minor drive | Am - G - F - G | driving, determined | synthwave, rock |
| Epic minor | Am - F - G - Em | heroic, cinematic | trailers, trance |
| Two-chord vamp | Am - G, or Dm - Am | hypnotic, groovy | house, funk |
| Jazzy lo-fi | Fmaj7 - Em7 - Dm7 - Cmaj7 | warm, nostalgic | lo-fi hip hop |

:demo-progressions:

![The pop four in C](figures/progression-pop.svg)

Here it is in Bitwig's piano roll. Each stack of three blocks is one chord, held for one bar.
Higher notes sit higher up.

![The pop four in the piano roll: C, G, Am, F, one bar each](images/02-pop-four.png)

Each chord has a job:

- The I chord (C) is *home*: rested, finished.
- The V chord (G) is *lift*: it wants to go back home.
- The IV chord (F) is *open*: a step away, hopeful.
- The vi chord (Am) is *ache*: home's sad twin.

Ending a section on V leaves the listener hanging. Ending on I closes the door.

### Melody

A **melody** is a line of single notes that you could hum. Good melodies are simple. Four
ideas go a long way:

- *Steps and leaps.* Moving to the next note in the scale is a **step**: smooth and easy to
  sing. Jumping further is a **leap**: dramatic. Mostly steps, with the odd leap for a big
  moment, is the classic recipe.
- *Repetition.* Repeat a short idea, then change it a little. Listeners love to recognise
  something, then be surprised.
- *Question and answer.* Bar 1 asks and ends on an unsettled note. Bar 2 answers and ends on
  the home note.
- *Land on chord notes.* Long notes and the first note of a bar sound best on a note of the
  chord underneath. Short passing notes in between can be anything from the scale.

:demo-melody:

![Steps and leaps](figures/melody-steps-leaps.svg)

![The same melody in the piano roll: steps in bar 1, a leap in bar 2](images/03-steps-and-leaps.png)

![Question and answer](figures/melody-question-answer.svg)

![The same melody in the piano roll: the question in bar 1, the answer in bar 2](images/04-question-and-answer.png)

### Playing notes in

So far you have drawn every note with the mouse. You can also *play* them, and Bitwig
records what you play as notes in a clip.

A **MIDI keyboard** is a piano-style keyboard that plugs into your computer, usually by USB.
It makes no sound itself. It tells Bitwig which keys you press and how hard, and Bitwig's
instrument makes the sound. No MIDI keyboard? Your computer keyboard can stand in for one.

Nobody plays perfectly in time. **Quantize** moves recorded notes towards the nearest grid
line, so a shaky performance lands on the beat. You choose how far: all the way sounds
tight and machine-like, part of the way keeps a human feel.

!!! flavor "Drawn or played?"
    - *Drawn* notes are perfectly even. Great for tight electronic parts and hard rhythms.
    - *Played* notes lean, rush and drag a little, and every key is a bit louder or softer.
      That wobble is what makes chords and melodies feel alive.
    - Most producers do both: play the idea in, then tidy it up by hand.

### Note length: short and long

How long a note lasts changes its feel as much as which note it is.

- **Staccato** means short and detached. Short notes leave gaps, so the part bounces and
  feels light. Think funky bass, plucked chords and house **stabs**.
- **Legato** means long and joined up. Each note runs into the next, so the part flows and
  feels smooth. Think pads, soulful chords and singing leads.

:demo-note-length:

![Short notes in bar 1, the same notes made longer in bar 2](images/08-note-lengths.png)

!!! flavor "Length is a mood knob"
    - Chop chords down to short stabs: instant *bounce* and *groove*.
    - Stretch a bass line so each note touches the next: *rolling*, smooth and heavy.
    - Make a melody's last note long: it *lands*, like a full stop.
    - Leave a gap before the drop: the silence makes the next hit feel *bigger*.

### Copying a bar

Most music repeats. A beat or riff plays, then plays again, maybe with one change at the
end. So producers rarely draw a part twice. They write one bar, copy it, then change the copy.

## Walkthrough

**What you will build:** a four-bar loop with chords, a bass line and a short melody, all in
C major and A minor. It uses the four chords that power thousands of pop songs, and by the end
you will know *why* they work, not just where to click.

Work in this order: chords first, then bass, then melody. That is how many producers write,
because the chords set the mood and everything else follows them.

### 1. Set up a keys sound

A soft keys sound is forgiving: every note is clear, so you can hear exactly how each chord
feels. Bright synths can hide clashes; electric piano shows them.

1. Create a new project. Rename the instrument track `Keys`.
2. Show the Device panel with :bw-device-panel:. Click :bw-add-device: to open the Pop-up
   Browser.
3. Type `Polymer`. In the categories on the left, click **Electric Piano** and pick any
   preset. Press **Enter**.
4. Click :bw-keyboard: at the right end of the footer to show the On-screen Keyboard. Click its
   keys to hear notes. In step 7 you will also play notes from your computer keyboard.

*Try it:* click C, then the white key two to its right (E), then two more (G). One at a time
they are just notes. Hold that shape in your head: in step 4 you will stack them.

### 2. Find the notes in the piano roll

The piano roll is a keyboard turned on its side with time running to the right. Once you can
find C3 in it, you can find every other note by counting keys.

1. Double-click in the Keys track's lane in the Arranger to make a clip, then double-click the
   clip to open it in :bw-detail-editor:.
2. Along the left edge of the Detail Editor is a piano keyboard turned on its side. Low notes
   are at the bottom, high notes at the top. Each row is one note.
3. Scroll up and down to find C3. Hover the keys at the left edge to see their names.
4. Press **3** for :bw-pen-tool: and click to draw notes. Press **1** for :bw-pointer: when you
   are done.

*Landmark:* every C sits just below a pair of black keys. Find one C and the rest of the
octave follows the same pattern.

### 3. Play a scale

A scale is your palette. Hearing the same white keys sound happy from C and sad from A is the
moment the "major vs minor" idea clicks.

1. Draw the C major scale up from C3: C, D, E, F, G, A, B, C4, one note per beat.
2. Loop the clip and listen. It should sound like "do re mi".
3. Now drag the whole run down so it starts on A2 and climbs the white keys to A3. Same keys,
   darker mood.

*Listen for:* the last note of the C run feels like arriving home. The A run feels moody and
a little unresolved until it lands on A. That feeling of "home" is the key of the song.

### 4. Build chords

Chords are where the emotion lives. Each one here is a stack of every other white key, and
the only difference between happy and sad is the middle note.

1. Make a new four-bar clip. In bar 1, draw C3, E3 and G3, stacked, each one bar long. That
   is C major.
2. In bar 2, draw A2, C3 and E3: A minor. Listen to the change in mood.
3. Fill bars 3 and 4 with F (F2, A2, C3) and G (G2, B2, D3).
4. Loop it. You just wrote C - Am - F - G, one of the most-used progressions there is.

![The chords C, Am, F and G drawn in the piano roll](images/01-chords-piano-roll.png)

*Listen for:* C feels settled, Am sinks a little, F opens up, and G leans forward as if it
wants to go back to C. When the loop wraps from G to C, you feel the release. That pull
from G back home is tension and release in action.

*Why the chords sit close together:* each chord shares notes with the next (C and Am share C
and E). Small moves between chords sound smooth, like singers changing notes together.

### 5. Add a bass line

The bass is the floor under the chords. Playing just the root of each chord, low and steady,
makes the whole progression feel solid.

1. Add a second instrument track named `Bass` with a Polymer bass preset.
2. Make a four-bar clip. Draw one long root note per bar, an octave or two below the chords:
   C, A, F, G.
3. Listen to chords and bass together. The bass makes each chord feel grounded.

*Listen for:* mute the bass, then unmute it. Without it the chords float; with it they have
weight. If the low end sounds muddy, move the bass up an octave or the chords up an octave so
they are not fighting in the same space.

### 6. Write a melody

A melody is a little conversation. The question-and-answer shape gives it a beginning and an
ending, so it sounds finished instead of wandering.

1. Add a third instrument track named `Lead` with a Polymer **Lead** preset.
2. Using only white keys between A3 and E4, write a two-bar question that ends on D.
3. Write a two-bar answer that ends on C or A.
4. Check the first note of each bar against the chord underneath. If it clashes, move it to
   the nearest chord note.

*Listen for:* ending on D sounds like a raised eyebrow, waiting for more. Ending on C or A
sounds like a full stop. Mostly step to neighbouring keys and save one bigger jump for the
most exciting moment.

*If something sounds wrong:* it is usually a long melody note rubbing against the chord.
Shorten it, or move it to a note in the chord (for C: C, E or G).

**Checkpoint:** a four-bar loop with chords, bass and a melody that sounds like it ends. Save
the project as `Module 04 Loop`; module 05 gives these parts sounds of your own.

### 7. Play it in

Drawing is precise, but playing is how ideas arrive. Ten seconds of noodling often finds a
melody that an hour of clicking never would. Here you record a new part by playing it.

**Choose your keyboard:**

- *No MIDI keyboard:* press **Caps Lock**. Your computer keyboard now plays notes on the
  selected instrument track. While Caps Lock is on, most of Bitwig's shortcuts stop working,
  so press it again when you finish.
- *A MIDI keyboard:* plug it in. Press a key with an instrument track selected. If the track's
  meter moves, you are ready. If not, open the Dashboard, go to **Settings**, then
  **Controllers**. Click **Add**, choose **Generic**, then **MIDI Keyboard**, and pick your
  keyboard as its input.

With Caps Lock on, the middle row of letters is the white keys and the row above is the black
keys, laid out like a piano:

```
Black keys:    W   E       T   Y   U
White keys:  A   S   D   F   G   H   J   K
Notes:       C   D   E   F   G   A   B   C
```

It starts low, at C1. Press **X** twice to move up two octaves to C3, where this module's notes
sit. **Z** moves down an octave.

Then record:

1. Open `Module 04 Loop` and add an instrument track named `Played` with a Polymer
   **Electric Piano** preset.
2. Mute the `Lead` track, so your new part has room.
3. Turn on :bw-metronome:. If the loop feels fast, lower the tempo for now. Recorded notes
   stay on the right beats when you raise it again.
4. Click **PLAY** at the left of the transport to open the Play menu. In its **Recording
   Settings** section, click **1** next to **Pre-roll**, and click the small metronome button
   at the end of that row so it lights up. Bitwig will now count you in for one bar before it
   records.
5. Click :bw-arm: in the `Played` track's header.
6. Click the top half of the Beat Ruler at bar 1. Click :bw-record: in the transport, then
   :bw-play:.
7. Wait for the count-in, then play. Keep it simple: use only A, C, D, E and G, the A minor
   pentatonic notes, over the loop.
8. Click :bw-stop: to stop. Your playing appears as a new note clip.

![A recording on an armed track, with the transport's Record button lit](images/05-record-notes.png)

*Listen for:* the feeling, not the mistakes. If one bar is great and the rest is not, keep the
clip and delete the bad notes later. If it is all wrong, press **Ctrl+Z** and go again. Takes
are free.

**Tidy the timing:**

1. Double-click the new clip to open it in :bw-detail-editor:, and press **Ctrl+A** to select
   every note.
2. Right-click one of the notes and choose **Quantize**, then **Quantize...**. The Quantize
   window opens.
3. Double-click **Start Amount**, type `50` and press **Enter**. Then click **OK**. Each note
   moves halfway to the grid.
4. Play it. Too loose? Right-click again and choose **Quantize**, then plain **Quantize** (or
   press **Q**). It repeats your last settings, and each time the notes move closer to the grid.

![The Quantize options in the right-click menu of a selected note](images/06-quantize-menu.png)

*Listen for:* at 100% every note lands exactly on the grid, and the part can sound stiff. At
around 50% it is tight but still sounds like a person played it. Trust your ears over the
numbers.

*If shortcuts stop working:* Caps Lock is still on. Press it once.

*Tip:* the Play menu's **Record quantization** row can snap notes to the grid while you record.
Leave it on **Off** for now, so you hear the difference Quantize makes.

**Checkpoint:** a part you played in, tidied with Quantize, playing along with your loop. Save
the project again.

### 8. Shape and copy your notes

Your notes are written. Now edit them like a producer: set their length, then copy a good bar
instead of drawing it again. These moves work on any clip, drawn or recorded.

**Make the clip longer first.** Copies need room to land.

1. Click the clip once in the Arranger. In :bw-inspector: on the left, find **Length**.
2. Double-click it, type `2.0.0.00` and press **Enter**. The clip is now two bars long.
3. In the Detail Editor, drag *down* on the ruler (the bar numbers along the top) to zoom out
   until you see both bars. Drag up to zoom back in.

**Make notes shorter or longer:**

1. Press **1** for :bw-pointer: and click a note to select it. To pick several, drag across
   them from an empty spot, or press **Ctrl+A** for all of them.
2. Hover over the right end of a note and drag right to make it longer, left to make it
   shorter. Every selected note changes together.
3. Or use the keyboard: **Ctrl+Right** makes the selected notes one grid step longer,
   **Ctrl+Left** one step shorter.

*Listen for:* chords made short start to bounce. The same chords made long turn into a smooth
wash. Try both on your loop and keep the one that suits the mood.

**Copy a bar to the next bar.** There are two ways. Try both and keep the one you like.

*Way 1: select the whole bar, then Ctrl+D.*

1. Press on an empty spot at the very start of bar 1, above the notes. Drag down and right to
   the end of bar 1, so the whole bar lights up.
2. Press **Ctrl+D**. A copy appears in bar 2, already selected.

*Way 2: Ctrl+drag.*

1. Select the notes in bar 1: drag across them from an empty spot, as in Way 1.
2. Hold **Ctrl**, click one of the selected notes and drag right. Let go when the first copy
   sits on the bar 2 line. The copies snap to the grid, and the originals stay put.

![Four notes in bar 1, copied to bar 2 with Ctrl+drag](images/07-copy-notes.png)

Then change one or two notes in the copy, such as the last note, so bar 2 *answers* bar 1.

*If the copy lands off the beat:* with Ctrl+D, you selected only the notes, not the whole
bar. Bitwig puts the copy straight after the last selected note *ends*. Press **Ctrl+Z**
and select the bar from its left edge to its right edge, or use Ctrl+drag.

**Checkpoint:** a two-bar clip where bar 2 is a copy of bar 1 with a small change, and at
least one part where you changed the note lengths on purpose. Save the project.

!!! play "Play around"
    - **Swap the home.** Move your chord clip so the progression starts on Am instead of C:
      Am - F - C - G. Same chords, sadder story.
    - **Add a seventh.** Put a fourth note on each chord (skip one more white key). Hear it go
      soft and jazzy.
    - **Sus it.** In the G chord, swap the B for C (G, C, D) for the first half of the bar,
      then back to B. Feel the tension and release.
    - **Crunch.** In a long pad chord, add the note one semitone above the root for a beat,
      then remove it. Spooky.
    - **Pentatonic jam.** Draw random notes using only A, C, D, E and G over the chords. It
      all fits.
    - **Wrong on purpose.** Add a black key to your melody on a short note, then step to a
      white key. Jazz players call this a passing note.

!!! tip "Two helper devices"
    8-Track includes **Note Transpose**, which shifts every note on a track up or down, and
    **Key Filter**, which keeps notes inside a set of keys. Put them before the instrument to
    try a progression in a new key or to keep a jam in scale.

    - *Note Transpose:* the **Oct** buttons move every note whole octaves (from +3 to -3).
      **Semi** moves them in semitones (one key at a time). **Fine** detunes by tiny amounts.
    - *Key Filter:* click the home note (**C** to **B**) and a scale such as **Major** or
      **Minor**. **Foreign Notes** are the notes outside that scale. Switch between
      **Constrain** and **Filter** while you play, and listen to what each does with them.

## Course track

Your beat gets harmony and a tune. You will add three parts to `My Track`: chords, a bass
line and a short melody, all in A minor. Along the way you will use this module's editing
moves (length, Ctrl+D, arrow keys) the way producers do, so most notes are copied, not
drawn.

The chords are the walkthrough's four, started on A minor: **Am - F - C - G**. Same chords,
sadder story. Each one lasts one bar, and the loop is four bars long.

### Load three sounds

Each part gets its own Polymer preset. Every sound has its own job: low and round for the
bass, soft and wide for the chords, short and bright for the melody.

1. Open `My Track v03` from the Dashboard's **Recent Projects**.
2. Click the `Chords` track's header. In the Device panel, click :bw-add-device: and type
   `Polymer`. In the category list on the left, click **Electric Piano**, then pick
   **Cosy Sofa Keys** and press **Enter**.
3. Do the same on the `Bass` track: category **Synth Bass**, preset **Fat Bottom Bass**.
4. And on the `Melody` track: category **Plucks**, preset **Pure Sun Pluck**.

*Scroll the category list* if you cannot see a category: it is longer than the panel.

### Make three empty four-bar clips

1. Press **1** for :bw-pointer:. Double-click the `Chords` lane at bar 1. A one-bar clip
   appears.
2. Click the clip once. In :bw-inspector:, double-click **Length**, type `4.0.0.00` and press
   **Enter**.
3. Do the same on the `Bass` and `Melody` lanes.

### Chords: draw one note, stretch to a bar

1. Double-click the chords clip to open it in :bw-detail-editor:. Check the grid says
   **1/16**.
2. On beat 1 of each bar, double-click these notes. Each starts as a short sixteenth.

    | Bar | Chord | Notes |
    |---|---|---|
    | 1 | Am | A2, C3, E3 |
    | 2 | F | F2, A2, C3 |
    | 3 | C | C3, E3, G3 |
    | 4 | G | G2, B2, D3 |

3. Press **Ctrl+A** to select all twelve notes. Press **Ctrl+Right** fifteen times. Every
   note now lasts a whole bar.

![The course track chords: Am, F, C and G, one bar each](images/09-course-track-chords.png)

*Check a note:* click it and read **Key** in the Inspector. A note one row off sounds sour
straight away.

*Listen for:* Am feels moody, F opens up, C brightens, and G leans back toward Am as the loop
comes round.

### Bass: draw one bar, copy three

The bass plays short notes *between* the kicks, on the same off-beats as your hi-hats. The
kick and bass take turns, and that is the bounce of house music.

1. Open the bass clip. Scroll down in the editor until you see C1 and C2.
2. In bar 1, double-click A1 on steps 3, 7, 11 and 15.
3. Press **Ctrl+A**, then **Ctrl+Right** once. Each note is now two steps long.
4. Select the whole of bar 1: press on an empty spot at the very start of the bar, above the
   notes, and drag to the end of the bar. Press **Ctrl+D** three times. Bars 2, 3 and 4 now
   hold copies.
5. Move each copy to its chord's root. Drag across just that bar's four notes, then press
   the arrow keys. Each press moves them one semitone.
    - Bar 2: **Down** 4 times (A1 to F1).
    - Bar 3: **Up** 3 times (A1 to C2).
    - Bar 4: **Down** 2 times (A1 to G1).

![The course track bass: A, F, C and G on the off-beats](images/10-course-track-bass.png)

*If the wrong notes move:* the editor can scroll sideways while you drag, so your selection
may catch a note from the next bar. Press **Ctrl+Z**, zoom out by dragging down on the ruler
until all four bars fit, and try again.

### Melody: write a question, copy the answer

The melody is two bars long, played twice. The second time, one note changes, so the tune
asks a question and then answers it.

1. Open the melody clip. Scroll up until you see C4 and E4.
2. Double-click these notes, one per beat. Leave beat 4 of each bar empty.

    | Bar | Beat 1 | Beat 2 | Beat 3 |
    |---|---|---|---|
    | 1 | E4 | D4 | C4 |
    | 2 | A3 | C4 | D4 |

3. Press **Ctrl+A**, then **Ctrl+Right** three times. Every note now lasts one beat.
4. Click the C4 on beat 3 of bar 1 and press **Ctrl+Right** four times, so it lasts two
   beats. Do the same for the D4 on beat 3 of bar 2.
5. Select bars 1 and 2 from edge to edge, as you did for the bass, and press **Ctrl+D**. The
   phrase appears again in bars 3 and 4.
6. Click the last note (the D4 in bar 4) and press **Down** 3 times. It becomes B3.

![The course track melody: a question in bars 1 and 2, the answer in bars 3 and 4](images/11-course-track-melody.png)

*Listen for:* bar 2 ends on D4 and hangs in the air, like a question. Bar 4 ends on B3, which
sits inside the G chord and leans down toward A, the home note. That one changed note
turns a repeat into a reply.

### Play the whole loop

1. Click in the top half of the Beat Ruler at bar 1 and press **Space**.
2. Mute and unmute each track with its **M** button. Hear what each part adds.

![Your course track after module 04: drums, bass, chords and melody](images/12-course-track-loop.png)

!!! flavor "Why it already sounds like a song"
    The kick says *dance*, the bass bounces in the gaps, the chords set the mood, and the
    melody gives you something to hum. Four parts, four jobs, no two fighting for the same
    spot. Every genre in module 10 uses this same split.

### Save a version

Open the **File** menu, choose **Save as...** and name the copy `My Track v04`.

??? note "Catch-up: start the course track here"
    Follow the catch-up box in module 03. Then add three four-bar clips (no loop) on a 1/16
    grid:

    - *Chords* (Polymer, Electric Piano, Cosy Sofa Keys): Am (A2, C3, E3), F (F2, A2, C3),
      C (C3, E3, G3), G (G2, B2, D3), one bar each.
    - *Bass* (Polymer, Synth Bass, Fat Bottom Bass): two-step notes on steps 3, 7, 11 and 15
      of each bar. A1 in bar 1, F1 in bar 2, C2 in bar 3, G1 in bar 4.
    - *Melody* (Polymer, Plucks, Pure Sun Pluck), one-beat notes unless marked:
      bar 1 E4, D4, C4 (two beats); bar 2 A3, C4, D4 (two beats); bar 3 E4, D4, C4 (two
      beats); bar 4 A3, C4, B3 (two beats).

    Save as `My Track v04`.

## Common mistakes

- **Forgetting Caps Lock.** If shortcuts suddenly do nothing, you left
  Caps Lock on after playing notes with the computer keyboard.
- **Quantizing everything to 100%.** It fixes the timing and removes the feel. Start at about
  half and listen.
- **Bass too high, chords too low.** Keep the bass in its own space, roughly C1 to C2, and
  chords around C3. If they overlap, the low end gets muddy.
- **Melody fighting the chords.** Long melody notes on a note that rubs with the chord sound
  like a mistake. Land long notes on chord notes.
- **Too many notes.** A melody with a note on every step has no room to breathe. Leave gaps.
- **Drawing the same bar twice.** Copy it (Ctrl+D or Ctrl+drag), then change the copy. It is
  faster, and the two bars stay perfectly in time.
- **Never resolving.** Tension is great, but if nothing ever lands, the music feels lost.
  End sections on the home chord.
- **Mixing scales by accident.** Stick to white keys until your ear can tell when a black key
  works.

## Recap

- There are twelve notes that repeat every octave. White keys are named C to B, black keys
  borrow a neighbour's name.
- A scale is a safe set of notes. C major and A minor share the white keys; the home note sets
  the mood.
- A triad stacks every other note: root, third, fifth. The third makes it major (bright) or
  minor (moody).
- Consonance blends, dissonance rubs. Tension that resolves into release is what makes music
  move.
- Progressions such as C - G - Am - F give each chord a job, and good melodies use steps, a few
  leaps and question-and-answer phrases. You can draw them, or play them in and tidy them with
  Quantize. Then set note lengths and copy good bars instead of drawing them twice.
