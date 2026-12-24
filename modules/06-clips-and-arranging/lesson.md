---
id: 06-clips-and-arranging
title: Clip Launcher and Arranging
duration_minutes: 140
prerequisites: [01-daw-basics, 03-rhythm-and-drums, 04-notes-scales-chords]
objectives:
  - Sketch ideas as clips and scenes in the Clip Launcher
  - Move a sketch into the Arranger and lay it out as a song
  - Name the common song sections and the job each one does
  - Build energy with adding, removing and changing parts
  - Join sections with transitions such as fills, drop-outs and filter sweeps
  - Follow a typical producer workflow, from loop to finished arrangement
bitwig_version: "5.2.7"
edition: 8-Track
---

<!-- Checked in Bitwig Studio 8-Track 5.2.7 by hovering the controls: the Clip Launcher and
     Arranger Timeline buttons above the track headers, an empty slot's "Record clip" dot,
     the "Stop clip" square, each scene's "Launch scene" triangle, the "Switch playback to
     Arranger Timeline" button at the end of each track row, the arranger clip right-click
     buttons CUT / COPY / PASTE / DUPL. / DELETE, Split (Ctrl+E), Insert Silence
     (Ctrl+Shift+P) and Loop Selected Region (Ctrl+L), and the track header's Show
     Automation Lanes button. Also: double-clicking an empty Launcher slot makes a clip,
     a scene is renamed in the Inspector's Scene Name field (its right-click menu has no
     rename), dragging a Launcher clip onto the Arranger copies it there, the automation
     lane chooser path Polymer > Modules > Low-pass MG > Cutoff Frequency, double-click adds
     an automation point, and Launch Quantization defaults to 1 bar. -->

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

Hear it in half a minute. This tiny song squeezes six sections into two bars each:

:demo-song-sections:

And here is the same idea at full length in Bitwig. This is the song you will build in the
walkthrough:

![A 64-bar song with its six sections outlined](images/03-song-sections.png)

Read it like a story:

- *Bars 1 to 8, intro.* One part, muffled. It says "come in" without giving the song away.
- *Bars 9 to 24, verse.* Drums and bass join. The listener now has something to move to.
- *Bars 25 to 32, build.* The blue line climbs: the chords get brighter. Something is coming.
- *Bars 33 to 48, drop.* Everything plays, and the melody arrives for the first time.
- *Bars 49 to 56, breakdown.* Drums and bass leave. You get a rest, and you miss them.
- *Bars 57 to 64, outro.* The tune is gone. Only the groove is left to say goodbye.

These bar numbers are one example, not a rule. Many songs go round again with a second drop. What
matters is that every part enters or leaves *for a reason*.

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

### How producers actually work

There is no single right way to make a track. But ask around the Bitwig community, and in
forums, tutorials and interviews, and most producers describe a similar path. It is worth
copying until you find your own.

![Six stages from set-up to export](figures/workflow.svg)

1. *Set up fast.* Same tracks every time: drums, bass, chords, lead. Many producers keep an
   empty starting project with these ready, so they can make music within a minute.
2. *Make one great loop.* Build the busiest, most exciting 8 bars first: the drop or chorus.
   Jam it in the Launcher, or draw it straight on the timeline.
3. *Arrange.* Stretch the loop into a song (see below).
4. *Add the details.* Fills, risers, filter sweeps, vocal chops, little surprises.
5. *Mix later.* Balance levels and tone in a separate session, ideally the next day, with
   fresh ears.
6. *Export and listen away from the computer.* In the car, on a phone, on headphones. Make
   notes, fix them, export again.

The big idea is to split *creative* work from *technical* work. Writing is quick and
messy. Mixing is slow and careful. Trying to do both at once is how a loop turns into three
hours of tweaking one hi-hat.

**Subtractive arranging** is the most common way to escape the loop. Instead of adding parts
one by one, copy your full loop across the whole song length, then *take things away* to
make each section. The intro loses the drums, the breakdown loses everything but the chords,
and so on. It is much easier to remove than to invent.

Some producers never touch the Clip Launcher and work only on the timeline. Others jam for
an hour in the Launcher before arranging anything. Both are fine. The steps are the same.

!!! flavor "Habits that finish tracks"
    - *Set a timer.* Give the loop one session. When time is up, move on to arranging, even
      if the loop is not perfect.
    - *Keep a reference track.* A finished song you love in the same style. Flip back to
      it to check your energy, length and sound.
    - *Save versions.* Use Save As with a number (`My Track v06`, `v07`) before big
      changes, so you can always go back.
    - *Finish, then improve.* A finished rough track teaches you more than a perfect loop.

## Walkthrough

**What you will build:** a 64-bar song with an intro, verse, build-up, drop, breakdown and
outro, starting from a few loops. You will jam the loops in the Clip Launcher first, then lay
them out on the timeline, then add the transitions and the filter sweep that make the drop
land.

This is the module where loops turn into songs. Take your time on step 2: deciding *what
changes between sections* is the real skill, and the clicking is the easy part.

### 1. Sketch in the Clip Launcher

The Launcher is a jam space. Nothing is fixed in time, so you can try ideas in any order
without committing to a song structure yet.

1. Create a new project at 120 BPM. Make three instrument tracks: `Drums` (Drum Machine),
   `Bass` and `Chords` (Polymer presets). You can use parts from earlier modules.
2. Click :bw-clip-launcher: above the track headers if the Launcher is hidden. A new project
   already has three empty scenes (rows).
3. Double-click an empty slot on the Drums track to make a clip there, and program a simple
   beat. Do the same for Bass and Chords in the same row.
4. Click the triangle on a clip to launch it. Click the square on the track row to stop it.
5. Click the triangle on the scene's name at the top of the row to launch the whole row.

*You should hear:* clips start on the next bar, not the instant you click, so they always
stay in time with each other. That short wait is on purpose.

### 2. Make a few scenes

Each scene is a version of your song with a different energy. Making three contrasting
scenes now gives you the raw material for every section later.

1. In the next row, copy the drum clip and make a busier version (add hi-hats or a fill).
2. In a third row, keep only the chords, maybe as a long pad.
3. Name the scenes `Verse`, `Drop` and `Break`: click a scene's name, then type in the
   **Scene Name** field at the top of :bw-inspector:.
4. Launch the scenes one after another and listen to the song taking shape.

![Three scenes in the Clip Launcher](images/01-launcher-scenes.png)

*Listen for:* each scene should feel clearly bigger or smaller than the others. If Verse and
Drop feel the same, make the difference bigger: add a part, remove a part, or make the drums
busier.

### 3. Move it to the Arranger

The Arranger fixes your ideas in time. Once clips are on the timeline, the song plays the
same way every time, start to finish, which is what you need for a finished track.

1. Click :bw-arranger: to show the Arranger Timeline.
2. Drag each clip from the Launcher into the Arranger at the bar where you want it. The
   Launcher keeps its own copy, so you can keep jamming.
3. If a track keeps playing its Launcher clip instead of the Arranger, click the **Switch
   playback to Arranger Timeline** button at the right end of that track's row. Launching a
   scene takes over every track, even ones with an empty slot in that row, so check them all.

*If a track is silent or greyed out in the Arranger:* it is still following the Launcher.
That is the switch-back button's job.

### 4. Lay out the song

Use the energy curve from Concepts as your map. Every 8 or 16 bars, something should change,
so the listener always feels the song moving.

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

*Listen for:* play from bar 1 to the end without stopping. Notice where you get bored; that
is where something needs to change. Notice where you lean in; that is where the energy is
working.

### 5. Add transitions

Transitions are the signposts between sections. Without them, the drop just *starts*; with
them, the listener feels it coming and the arrival hits harder.

1. At the end of the build, cut the kick for the last bar: select the kick notes in that bar
   and delete them, or **Split** the clip (**Ctrl+E**) and delete the end.
2. Draw a snare roll in the last two beats before the drop: sixteenths, then thirty-seconds.
   This one starts slowly and gets busier, which works too:

    ![A snare roll that gets busier towards the end of the bar](../10-genre-tracks/images/39-own-fill.png)

3. Need more room before a section? Select a range and use **Insert Silence**
   (**Ctrl+Shift+P**) to push everything after it later.

*Listen for:* the bar without a kick feels like holding your breath. When the kick comes back
on the first beat of the drop, it feels twice as heavy as before.

### 6. Automate a filter sweep

Automation is a knob that moves by itself on the timeline. A cutoff rising across the build
is the classic way to raise tension: the chords get brighter and brighter until the drop.

1. On the Chords track, click :bw-automation-lanes: in its header.
2. An automation lane opens under the track, showing *Mixer Volume*. Click that name and
   choose **Polymer > Modules > Low-pass MG > Cutoff Frequency**.
3. Double-click in the lane at bar 25, near the bottom, to add a low point. Then double-click
   at bar 33, near the top, to add a high point. Bitwig draws a ramp between them.
4. Play from bar 21 and listen to the build lift into the drop.

![A finished 64-bar arrangement with a filter sweep](images/02-arrangement.png)

*Listen for:* the chords start muffled and gradually open up, as if a door is slowly swinging
open, until they are fully bright on the first beat of the drop.

**Checkpoint:** a 64-bar song that plays start to finish on its own, with a build that lifts
into the drop. Save it as `Module 06 Song`; you will mix this one in module 09. Step 7 makes
a second version with a different method.

### 7. Arrange by subtracting

Now try the community's favourite way to arrange. You will build the same kind of song as
in step 4, but starting full and taking away. Compare which way felt easier.

1. Save your song, then use **Save As** to make a copy named `Module 06 Subtract`.
2. Delete everything in the Arranger except your fullest section (your drop).
3. Select all the drop's clips, right-click and click **DUPL.** until they fill bars 1 to 64.
   Every bar of the song now plays everything.
4. Go section by section and delete what does not belong. Use the step 4 table as your guide:
   the intro keeps only the chords, the breakdown keeps chords and lead, and so on.
5. Re-add the transitions from step 5 and the sweep from step 6.

*Listen for:* every section already sounds like part of the same song, because it is made of
the same material. That is why so many producers work this way.

*If a section sounds empty:* bring one part back, or keep a quieter version of the drums
(only hi-hats, say) instead of removing them completely.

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

## Course track

This is the big one. Your four-bar loop becomes a full song, a little over two minutes long.

You will not write anything new, apart from one small drum fill and one last chord. You only
decide *when* each part plays.

Here is the plan. Each row is a track, and each block shows where it plays:

![The plan for your song: five tracks across 64 bars, plus a last chord at bar 65](figures/course-track-song.svg)

Listen to it before you build it. Press a section to jump there:

:demo-track-song:

*Notice two tricks.* The bass leaves during the build, so its return makes the drop feel heavy.
The melody waits until bar 33, so the drop has something new to give.

### Before you start

1. Open `My Track v05`. Choose **Save as...** and name the copy `My Track v06`.
2. Turn off the Transport Loop, so the song can play past bar 4.
3. Zoom out on the bar numbers until you can see bar 65.

You will use three moves again and again:

- *Move a clip:* drag it by its middle.
- *Repeat a clip:* drag its **bottom** right edge. Do not type a longer **Length** in the
  Inspector instead: the clips you drew in module 04 would play once and then go silent.
- *Copy a clip:* click it, press **Ctrl+C**, click an empty spot on the same track, press
  **Ctrl+V**, then drag the copy into place.

*Not sure where a clip starts?* Click it and read **Position** in the Inspector. `33.1.1.00`
means the start of bar 33.

### Place each track

Work through one track at a time. Make the copies *first*, while the clip is still short. Then
stretch them.

1. **Drums:** drag the clip to bar 9. Put one copy at bar 33 and one at bar 57. Repeat the first
   to bar 32, the second to bar 49 and the third to bar 65. Leave bar 32 empty for now.
2. **Bass:** drag the clip to bar 9. Put copies at bars 33 and 57. Repeat the first to bar 25, the
   second to bar 49 and the third to bar 65.
3. **Chords:** drag the clip to bar 9 and repeat it to bar 49.
4. **Melody:** drag the clip to bar 33 and repeat it to bar 57.
5. **Pad:** leave the clip at bar 1. Put a copy at bar 25. Repeat the first to bar 9 and the copy
   to bar 57.

*If a clip refuses to land on bar 32:* you are zoomed out too far, so clips snap to every second
bar. Zoom in until the ruler shows every bar number, then try again.

**Quick check:** play from bar 1. The sections should change at bars 9, 25, 33, 49 and 57.

### Make the drop busier

The drop uses the same beat as the verse. A few quiet extra hats make it run faster without
changing the tempo.

1. Double-click the *second* drum clip, the one at bar 33.
2. In the closed hi-hat row, add hats on steps 4, 8, 12 and 16.
3. Click each new hat in turn and set its **Velocity** to `40` in the Inspector.

```
Step:   1 . . . 5 . . . 9 . . . 13. . .
Hi-hat: . . x o . . x o . . x o . . x o
```

The `o` hits are the quiet ones.

*Listen for:* "tss" becomes "ts-ka". The other two drum clips do not change, because each copy
is separate.

### Draw the fill

A **fill** is a short burst of drums that says "here it comes". Yours fills the gap at bar 32.

1. Double-click the empty space on the Drums track at bar 32. A one-bar clip appears.
2. Open it and copy this chart. Use the same kick and clap rows as before.

```
Step:   1 . . . 5 . . . 9 . . . 13. . .
Kick:   x . . . x . . . . . . . . . . .
Clap:   . . . . x . . . x . x . x x x x
```

Here is the same idea drawn with a snare, plus two hats:

![A one-bar drum fill: the kick stops and the hits speed up](../10-genre-tracks/images/39-own-fill.png)

*Listen for:* the kick vanishes halfway through the bar. Then everything lands together on bar
33.

### Open the filter

The chords start a little dark and get brighter through the build.

1. On the Chords track, click :bw-automation-lanes:.
2. Click the lane's name. It may say *Mixer Volume*, or the last knob you turned. Choose
   **Polymer > Modules > Sallen-Key > Cutoff/Center Frequency**. Sallen-Key is the filter that
   Cosy Sofa Keys uses. A plain Polymer shows **Low-pass MG** in its place.
3. Double-click in the lane at bar 25, about a third of the way up. *No point appears?*
   Double-click once more.
4. Double-click again at bar 33, near the top.

*Why the verse changes too:* before the first point, the line stays flat at that point's height.
So the verse is slightly darker as well, and that is what you want.

*If the chords nearly vanish in the verse:* drag the bar 25 point up until you like the sound.

*If you cannot find the filter:* leave the lane on **Mixer Volume** and draw a gentle rise. You
still get a lift into the drop.

### Give it an ending

Your loop's last chord is G, which leaves the song hanging. One last A minor takes it home.

1. Double-click the Pad track's empty lane at bar 65 to make a one-bar clip. Check that
   **Position** in the Inspector says `65.1.1.00`. If not, double-click it and type that.
2. Draw A3, C4 and E4 on step 1. Drag each one to the end of the bar.

*Listen for:* the feeling of a door closing softly.

### Listen like a stranger

Play the whole song from bar 1 without touching anything. Keep a pencil nearby and write down
only two things:

- the bar where you got *bored*
- the bar where you *smiled*

![Your course track after module 06: a full song in five tracks](images/04-course-track-song.png)

Do not fix anything yet. Modules 07 and 08 add details in exactly the places where songs like this
get dull.

!!! flavor "Your song has a shape now"
    *Pad alone:* mist. *Drums, bass and chords:* walking. *Build:* running uphill. *Drop:* the
    view from the top. *Breakdown:* sitting down for a moment. *Outro:* walking home.

### Save a version

You named this copy `My Track v06` at the start, so press **Ctrl+S**.

??? note "Catch-up: start the course track here"
    Follow the catch-up box in module 05. Then place the clips like this. The end bar is where the
    clip stops, so "9 to 25" plays bars 9 to 24.

    | Track | Clips |
    |---|---|
    | Drums | 9 to 32, a fill at bar 32, 33 to 49, 57 to 65 |
    | Bass | 9 to 25, 33 to 49, 57 to 65 |
    | Chords | 9 to 49 |
    | Melody | 33 to 57 |
    | Pad | 1 to 9, 25 to 57, one A minor chord at bar 65 |

    *Fill:* kick on steps 1 and 5, clap on 5, 9, 11, 13, 14, 15 and 16. *Drop drums:* extra hats
    on 4, 8, 12 and 16 at velocity 40. *Chords:* cutoff automation from a third at bar 25 to
    nearly full at bar 33. Choose **Save as...** and name it `My Track v06`.

## Common mistakes

- **The eternal loop.** Eight minutes of the same four bars. Change something every 8 bars,
  even if it is small.
- **Everything from bar 1.** If the intro already has every part, the drop has nowhere to go.
- **No contrast before the drop.** A build that just gets louder feels flat. Take something
  away right before the big moment.
- **Sections that do not line up.** Keep sections to multiples of 4 or 8 bars so they land on
  the downbeat.
- **Mixing while writing.** Tweaking EQ on a four-bar loop kills momentum. Get the song
  arranged first; mix it in a separate session.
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
- Most producers make one great loop, arrange it by copying and taking away, add details,
  then mix later with fresh ears.
