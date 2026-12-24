---
id: 01-daw-basics
title: Finding Your Way Around Bitwig
duration_minutes: 65
prerequisites: [00-absolute-zero]
objectives:
  - Name the main areas of the Bitwig window
  - Create, name and delete a track
  - Play back and stop a project using the transport
  - Play an instrument from your computer keyboard and drag in a sample
  - Save a project and open it again
bitwig_version: "5.2.7"
edition: 8-Track
---

<!-- Facts checked against the Bitwig Studio 5.2 User Guide (July 2024): Dashboard 0.2,
     window anatomy ch. 2, tracks ch. 3, Arranger playback 5.5, projects ch. 14. -->

## Why this matters

Every song you make in this course starts in the same window. If you know where things
live, you can spend your energy on music instead of hunting for buttons. This lesson is a
guided tour of the program you already made a loop in. By the end you will move around Bitwig
with confidence, and you will have played it like an instrument.

## Concepts

### What a DAW is

A **DAW** (digital audio workstation) is a program for recording, writing, editing and
mixing music on a computer. Bitwig Studio is a DAW.

Think of a DAW as a recording studio inside your computer. It holds the instruments, the
recorder and the mixing desk in one place.

### Projects

A **project** is one piece of work in Bitwig, usually one song. Bitwig saves it as a file
ending in `.bwproject`, inside a folder of its own. Anything the project creates later,
such as recordings, goes into that folder too.

### Tracks

A **track** is a lane that holds one part of your song, such as the drums or the bass.
Tracks are stacked on top of each other, so all the parts can play at the same time.

There are two kinds of track you will use most. They match the two kinds of material from
module 00: **MIDI** (instructions) and **audio** (the sound itself).

- An **instrument track** plays notes through a virtual instrument. A note here is an
  instruction such as "play this pitch, now, for this long". The track turns it into sound.
  Its icon is a set of piano keys.
- An **audio track** plays recorded sound, such as a vocal or a drum loop. Its icon is a
  wave shape.

Every project also has one **master track**. All the other tracks flow into it, and it is
what you finally hear. Its icon is a crown. A new project also includes an FX track (a
downward arrow icon). You will meet FX tracks in module 08.

Your edition, Bitwig Studio **8-Track**, allows up to 8 tracks in a project. Only
instrument and audio tracks count toward the 8. FX tracks, group tracks and the master
track do not. If you try to add a ninth, Bitwig shows a "License Required" message. Eight is
still plenty for a full song if you plan a little.

### Clips

A **clip** is a block of music that sits on a track. It holds either notes (on an instrument
track) or recorded sound (on an audio track). Songs are built by placing clips one after
another.

### The main areas of the window

The Bitwig window is split into areas called panels. Each one has a single job. Here is the
whole window with every area outlined. The pictures below show one area at a time.

![The Bitwig window with every main area outlined and labelled](images/11-window-areas.png)

- The **Arranger** fills the middle of the window. Time runs from left to right, and each
  track is a row. This is where you lay out a finished song.

    ![The Arranger outlined in the middle of the window](images/12-area-arranger.png)

- The *track headers* sit just left of the Arranger, one per track. Each shows the track's
  name, a volume slider and small buttons. Click a header to select that track.

    ![The track headers outlined on the left of the Arranger](images/12-area-tracks.png)

    Up close, the buttons are *arm* (get ready to record), *solo* (hear only this track) and
    *mute* (silence this track). The thin strip on the right is the meter. It moves when the
    track makes sound.

    ![One track header up close: arm, solo, mute, volume and meter](images/14-track-header.png)

- The **Clip Launcher** is a grid of slots where you can start clips in any order. It is
  useful for trying out ideas. You can show it next to the Arranger. You will use it
  properly in module 06.

    ![The Clip Launcher outlined between the track headers and the Arranger](images/12-area-launcher.png)

- The **Inspector** is the panel on the left. It shows details and settings for whatever
  you have selected.

    ![The Inspector outlined along the left edge](images/12-area-inspector.png)

- The **Browser** is a panel on the right. It is where you find instruments, effects and
  sounds to add to a track.

    ![The Browser outlined along the right edge](images/12-area-browser.png)

- The **Device panel** opens along the bottom of the window. It shows the instruments and
  effects loaded on the selected track. Other panels, such as the Mixer, can take its place
  there.

    ![The Device panel outlined along the bottom](images/12-area-device.png)

- The **transport** is the row of controls near the top of the window, just under the
  project tabs. It holds play, stop and record, plus the tempo and the metronome button.

    ![The transport row outlined along the top](images/12-area-transport.png)

The **footer** is the thin strip along the very bottom of the window. Its small icons show
and hide the panels.

![The footer outlined along the bottom edge](images/12-area-footer.png)

### A tour of a finished song

An empty window is hard to understand, so here is a full one. Each track is one part of the
song, and you can read the whole story from left to right.

![A finished song, with the drums, bass, chords and melody outlined](../00-absolute-zero/images/01-song-tour.png)

- *Drums* (yellow) hold a Drum Machine. The tiny marks inside each block are drum hits.
- *Bass* (red) plays one low note at a time, so its marks sit in a single line.
- *Chords* (green) play several notes at once. You can see them stacked as thick bars.
- *Lead* (purple) is the melody. It waits until bar 33, so its entry feels special.
- The blue line under the chords is a knob moving by itself. You will draw one in module 06.

*Look for the gaps.* The drums and bass disappear at bar 49. A silent part is a choice, and
often a good one.

### Time: tempo, bars and beats

The **tempo** is the speed of the music. It is measured in **BPM** (beats per minute). A
higher number is faster.

Hear the difference between a plain pulse, beats grouped into bars, and beats split into
smaller steps:

:demo-count:

A **beat** is one steady pulse, the thing you tap your foot to. A **bar** (also called a
measure) is a small group of beats, usually four. Bitwig numbers the bars along the top of
the Arranger, in a strip called the Beat Ruler. "Bar 9" is a position in the song.

The **playhead** is the vertical line that shows where you are in the song. It moves to the
right during playback. Bitwig calls it the Global Playhead.

The **metronome** is a click that sounds on every beat. It helps you hear the tempo.

!!! flavor "How tempo feels"
    The same beat changes mood completely with tempo.

    - *70 to 90 BPM:* laid back and heavy. Hip-hop and lo-fi live here.
    - *110 to 130 BPM:* the body starts to move. Pop, house and disco.
    - *140 to 175 BPM:* urgent and driving. Dubstep, trap (felt at half speed) and
      drum and bass.

    Speed it up and a song feels more excited. Slow it down and it feels heavier and dreamier.

## Walkthrough

**What you will build:** a project with a named track, a tempo you chose, an instrument you can
play from your computer keyboard and one sample. Most of it is about getting comfortable, so
the window stops feeling like an aeroplane cockpit.

Take it slowly. Every later module assumes you can find these panels without thinking, so it
is worth doing this tour twice if the first time feels shaky.

### 1. Open a new project

The Dashboard is the lobby of Bitwig. Everything starts here: new songs, recent songs and the
settings that make sound come out of your speakers.

1. Start Bitwig Studio. The **Dashboard** opens. It is Bitwig's start screen.
2. Click **New Project...** on the left of the Dashboard.

    ![The Dashboard, with the New Project button on the left](images/06-dashboard.png)

3. An empty project opens. It already has a few tracks: an instrument track, an audio
   track, an FX track and the master track.

*You should see:* a big grey area in the middle (the Arranger) with a few rows on the left.
Nothing plays yet, and that is fine.

You can return to the Dashboard at any time by clicking the Bitwig logo in the middle of the
very top of the window.

![The Bitwig window with no labels](images/01-window-overview.png)

*Quick check:* the picture above has no labels. Point at each area and name it: Arranger,
track headers, Clip Launcher, Inspector, Browser, Device panel, transport, footer. Stuck?
Scroll up to the outlined pictures in Concepts.

### 2. Find each area of the window

Think of the window as a kitchen. The Arranger is the counter where the food is laid out, the
transport is the oven controls, and the panels are cupboards you open when you need them.
Closing cupboards you are not using keeps the counter clear.

1. Find the **Arranger** in the middle. Look for the bar numbers along its top edge.
2. Find the **transport** near the top: the play, stop and record buttons. To their right
   are the tempo and the metronome button.
3. Find the **footer** at the very bottom. Hover over each small icon. The footer tells you
   what it is.
4. Click :bw-inspector: (the **i** icon) in the footer to show or hide the Inspector. You can
   also press **I**.
5. Click :bw-browser-panel: (the magnifying glass at the right end of the footer) to show
   or hide the Browser.
6. Click :bw-device-panel: (a rounded box) to show the Device panel. You can also
   press **D**.

![The footer: panel icons on the left, the Browser's magnifying glass on the right](images/07-footer.png)

![The transport controls near the top of the window](images/02-transport.png)

*You should see:* each click makes a panel slide in or out. The Arranger shrinks or grows to
make room.

*Why it matters:* most "where did that go?" moments in Bitwig are just a hidden panel. Now you
know the footer is where you bring them back.

Lost? Hover the mouse over anything. The footer describes it and lists what you can do with
it. This is the single most useful habit in Bitwig: hover first, then click.

### 3. Create a track

A track is a lane for one part of your song. Drums get one, bass gets one, the melody gets
one. Instrument tracks play notes; you will fill this one with a drum kit in module 03.

1. Click the **Add** button in the transport row, just left of the **Edit** button.
2. Choose **Add Instrument Track**.
3. A new track appears. Its name is shown at the left end of its row, in the
   **track header**.

You can also right-click the empty space below the track headers and choose
**Add Instrument Track** from the menu that appears. Or click :bw-add-track:, the small plus
just below the last track header.
<!-- VERIFY: the + below the last track header offers Add Instrument Track (icon captured, menu not checked) -->

![The menu for adding a track](images/03-add-track-menu.png)

*You should see:* a new row under the existing tracks, with a small piano-keys icon in its
header.

### 4. Name the track

Names feel like a chore now, but by the time you have eight tracks called "Instrument 1" to
"Instrument 8" you will wish you had named them. Name every track the moment you make it.

1. Right-click the new track's header.
2. Choose **Rename**.
3. Type `Drums` and press **Enter**.

    ![The track header's right-click menu, with Rename and the DELETE button](images/08-track-menu.png)

4. Click the track header once to select it. A selected header turns light silver. The
   Inspector now shows the track's settings, with its name at the top.

![A track named Drums, selected, with the Inspector open](images/04-named-track.png)

*Why it matters:* the Inspector and the Device panel always show whatever is *selected*.
Clicking a header before you change anything is how you make sure you change the right track.

### 5. Delete a track

The 8-Track edition allows eight instrument and audio tracks. Deleting empty ones is how you
keep room for the parts that matter.

1. Add a second instrument track, as in step 3.
2. Click its header to select it.
3. Press **Delete** or **Backspace**. You can also right-click the header and click the
   **DELETE** button in the row of icons at the top of the menu.
4. Made a mistake? Click :bw-undo:, the curved arrow just right of the **Edit**
   button at the top of the window. Or press **Ctrl+Z**. To redo, click :bw-redo: just right of
   it, or press **Ctrl+Shift+Z**.
   <!-- VERIFY: macOS equivalents of Ctrl+Z / Ctrl+Shift+Z (only checked on Windows) -->

*Try it:* delete the track, undo, redo. Undo is your safety net for everything in this
course, so get used to reaching for it.

### 6. Play and stop

The metronome is your practice partner. With it on, you can hear the tempo even in an empty
project, which makes the transport easy to learn.

1. Turn on :bw-metronome: in the transport: the small metronome icon to the
   right of the time display. When it is on, the icon lights up blue.
2. Press the **Space bar**. Playback starts, the playhead moves right and you hear the click.
3. Press the **Space bar** again to stop.
4. Click :bw-play: and then :bw-stop: in the transport. They do the same thing
   as the Space bar.
5. Click the stop button a second time while stopped. Bitwig jumps back to the start of the
   song.
6. Single-click in the top half of the Beat Ruler, above bar 5. A small blue triangle, the
   **Play Start Marker**, moves there. Press play. Playback starts from that point.

![The Play Start Marker moved to bar 5 in the Beat Ruler](images/09-play-start-marker.png)

*You should hear:* a click on every beat, with the first beat of each bar slightly different
so you can count "ONE two three four".

*If you hear nothing:* check that the metronome icon is blue, then check your audio device in
the Dashboard (see Common mistakes).

Careful: click and *drag* in the Beat Ruler zooms in and out instead. If that happens, it is
harmless. Let go and try a single click.

### 7. Change the tempo

Tempo is the heartbeat of a song. The same notes at 85 BPM and at 128 BPM feel like two
different genres, so it is one of the first choices you make.

1. Find the tempo value in the transport.
2. Click it and drag up or down. Or double-click it, type a new number such as `90` and
   press Enter.
3. Play again. The metronome clicks more slowly.

*Listen for:* how your body reacts. At 90 you nod your head; at 128 you want to tap your foot
on every beat. That gut feeling is what you will use to pick tempos later.

!!! play "Play around"
    - *Tap along.* Play the metronome at 90, then 120, then 170 BPM and nod your head.
      Which one feels like your kind of music?
    - *Find a song's tempo.* Play a song you love and change Bitwig's tempo until the click
      lines up with its beat.
    - *Panel juggling.* Hide every panel with the footer icons, then bring them back one by
      one. Notice what each one shows.
    - *Undo spree.* Make five changes, then press Ctrl+Z five times. Nothing you do here is
      permanent.

### 8. Play something

Before you save, put some sound in here. First you *play notes* into an instrument (MIDI).
Then you drop in a *recording* (audio). Feel how different they are.

**Play an instrument:**

1. Add an instrument track with **Ctrl+T**. Rename it `Keys`.
2. Click :bw-add-device: in the Device panel and type `Polymer`. In the list on the left,
   click **Electric Piano**. Pick a preset and press **Enter**.
3. Press **Caps Lock**. Your computer keyboard is now a piano. The keys **A S D F G H J K**
   are the white keys.
4. It starts very low. Press **X** twice to go two octaves up. (**Z** goes down.)
5. Play. Try **A**, **D** and **G** together. Then try only **H**, **G**, **D** and **S**, in
   any order.
6. Press **Caps Lock** again when you finish. While it is on, most shortcuts do not work.

**Drop in a sample:**

1. Show the Browser with :bw-browser-panel:. Type `kick` in its search box.
2. The first results are presets, not recordings. Click **File Kind** under the search box and
   pick **Samples**. Now the list holds only recorded sounds.
3. Click a result to hear it. Click a few.
4. Drag one onto the audio track's row in the Arranger. An audio clip appears, with the shape
   of the sound drawn inside it. The track takes the sample's name. Rename it if you like.

![A kick sample dropped on the audio track](images/15-sample-on-track.png)

*You should notice:* the keys track changes its sound if you pick another preset. The kick
sample does not. It is a recording, so it is always that kick.

*If the keys are silent:* click the `Keys` track's name to select it, and check that Caps Lock
is on. Still nothing? See [troubleshooting](../../pages/troubleshooting.md).

### 9. Save and reopen

Bitwig does not save for you. Saving often, and checking you can reopen your work, is the
habit that saves you from losing an evening of ideas.

1. Open the **File** menu at the top left and choose **Save**. The shortcut is **Ctrl+S**.
   <!-- VERIFY: macOS equivalent of Ctrl+S (only checked on Windows) -->

    ![The File menu, with Save and Close](images/10-file-menu.png)

2. The first time you save, Bitwig asks for a name and a place. Name it `Module 01 Tour`.
3. Look at the project's tab at the top left of the window. An asterisk (`*`) after the name
   means there are unsaved changes. After saving, it disappears.
4. Close the project: open the **File** menu and choose **Close** (**Ctrl+W**). The
   Dashboard opens.
5. In the Dashboard, open **Recent Projects** and double-click `Module 01 Tour`.

![The project saved and reopened](images/05-saved-project.png)

**Checkpoint:** your `Drums` track and your tempo are still there after reopening. If they
are, you have everything you need for module 02. Get into the habit of pressing Ctrl+S every
time you finish a step that you would be sad to lose.

## Course track

From here to module 09 you will build **one song**, a little more in every module. We call
it your *course track*. By module 09 you will have mixed and exported it. Module 10 then
takes it into other genres.

Each module's lessons teach a skill on a practice project. This section then adds that skill
to your course track, so nothing you learn stays a one-off.

**The song's starting choices** are made for you, so you can focus on learning:

- *Tempo:* 120 BPM. Fast enough to move, slow enough to hear every hit.
- *Key:* A minor. Slightly moody, and it is easy to find on the keyboard. Module 04 explains keys.
- *Shape:* a four-bar loop first, then a full song in module 06.

| Module | What it adds to your course track |
|---|---|
| 01 | The project, the tempo and four named tracks |
| 02 | Safe levels: a first listen through the meters |
| 03 | The beat: kick, clap and hi-hats |
| 04 | Chords, a bass line and a melody |
| 05 | Sounds of your own for those parts, plus a pad |
| 06 | The loop becomes a full song with an intro, a drop and an outro |
| 07 | A vocal chop and some ear candy from audio |
| 08 | Effects and movement: space, grit and a sidechain pump |
| 09 | A balanced mix, exported as a WAV file |

*Plan your tracks.* 8-Track gives you eight instrument and audio tracks. That is enough for
this song with one spare, if each track has one job.

![Eight track slots and the module that fills each one](figures/course-track-plan.svg)

### Set up your course track

1. Open the Dashboard (click the Bitwig logo at the top) and click **New Project...**.
2. Rename the instrument track `Drums` (right-click its header, then **Rename**).
3. Click the audio track's header (`Audio 2`, the one with the wave icon) and press
   **Delete**. You will add audio tracks back in module 07, when you have audio to put on
   them.
4. Add three instrument tracks with the **Add** button. Name them `Bass`, `Chords` and
   `Melody`, top to bottom.

    *Shortcut:* **Ctrl+T** adds an instrument track, and **Ctrl+R** renames the selected
    track. Press Ctrl+T, then Ctrl+R, type the name and press **Enter**.
5. Double-click the tempo in the transport, type `120` and press **Enter**.
6. Open the **File** menu and choose **Save**. Name the project `My Track`.

*You should see:* four instrument tracks in the order Drums, Bass, Chords, Melody, then the FX
track and the master track. The tempo reads `120.00`.

![Your course track after module 01: four named tracks at 120 BPM](images/13-course-track.png)

### Save a version

Every module ends with a numbered copy of your song. If a later change goes wrong, you can
open the last good version.

1. Open the **File** menu and choose **Save as...** (**Ctrl+Shift+S**).
2. Name the copy `My Track v01` and save it in the same place.

The project you now have open is `My Track v01`. In module 02 you will open it and carry on.

??? note "Catch-up: start the course track here"
    Skipped ahead, or lost your file? Make a new project with four instrument tracks named
    Drums, Bass, Chords and Melody (top to bottom), set the tempo to 120 and save it as
    `My Track v01`. Delete any audio track. That is everything module 01 adds.

## Common mistakes

- **Looking for menus in the wrong place.** Many actions live in right-click menus. If you
  cannot find something, right-click the thing you want to change.
- **Forgetting which track is selected.** The Inspector and Device panel follow the selected
  track. Click a track header before changing settings.
- **Zooming by accident.** Dragging in the bar numbers zooms. Single-click to move the Play
  Start Marker.
- **Running out of tracks.** The 8-Track edition caps the track count. Delete tracks you are
  not using instead of leaving empty ones around.
- **Not saving.** Watch for the `*` on the project tab. If you see it, save.
- **No sound from the metronome.** Check that the metronome icon is lit blue. Then open the
  Dashboard, go to the **Settings** tab and the **Audio** page, and make sure a
  **Device** is selected. Bitwig makes no sound without one.

## Recap

- The Bitwig window has the Arranger in the middle, the Inspector on the left, the Browser on
  the right, the Device panel at the bottom and the transport near the top. Footer icons
  show and hide panels.
- You add a track from the Add menu, rename it with right-click and Rename, and delete it
  with Delete or Backspace.
- The Space bar, or the transport's play and stop buttons, start and stop playback.
  Stopping twice returns to the start.
- You save from the File menu and reopen work from the Dashboard's Recent Projects page.
