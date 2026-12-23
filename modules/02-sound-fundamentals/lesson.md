---
id: 02-sound-fundamentals
title: Sound and Audio Fundamentals
duration_minutes: 55
prerequisites: [01-daw-basics]
objectives:
  - Explain what sound is and how loudness is measured in decibels
  - Explain frequency and pitch, and how they relate to low and high sounds
  - Place a sound in the stereo field with the pan slider
  - Explain sample rate and bit depth, and find Bitwig's sample rate setting
  - Read a level meter and avoid clipping
bitwig_version: "5.2.7"
edition: 8-Track
---

<!-- Facts checked against the Bitwig Studio 5.2 User Guide (July 2024): Audio Settings 0.2.2.2,
     Mixer Panel 7.1, Device Panel 8, Test Tone 19.26.3, Tool 19.26.5, Spectrum 19.1.2,
     Export 14. Physics/audio facts are general knowledge, not Bitwig-specific. -->

## Why this matters

Every move you make in a mix comes down to three things: how loud, how high or low, and
where it sits. Once you can hear those, Bitwig's knobs stop being mysterious. This module
gives you just enough background, then lets you hear each idea with a test tone.

## Concepts

### What sound is

**Sound** is a vibration that travels through the air. A speaker cone pushes the air back
and forth, and your ear picks up those tiny pressure changes.

When we draw sound, we draw a **waveform**: a line that goes up and down over time. Up is
"air pushed", down is "air pulled". The rest of this lesson is about what the shape of that
line tells you.

![Sine, triangle, square and saw: four wave shapes](figures/waveshapes.svg)

### Loudness and decibels

The **amplitude** of a wave is how far it swings up and down. A bigger swing sounds louder.

Loudness is measured in **decibels**, written **dB**. Two things to know:

- dB measures a *change* or a *comparison*, not an amount like kilograms. "+3 dB" means
  "a bit louder than before".
- A change of about 1 dB is hard to notice. A change of 6 dB is clear. A change of 10 dB
  sounds roughly twice as loud.

![The same wave, quiet and loud](figures/loud-quiet.svg)

!!! flavor "How loudness feels"
    Louder sounds feel closer, bigger and more exciting. Quieter sounds sit back and let
    others shine. That is why your ears get fooled: when you compare two versions, the
    louder one almost always seems "better". Match volumes before you judge.

On a track's volume fader, 0 dB means "leave the volume as it is". Negative numbers turn
the track down. Positive numbers turn it up.

### Meters, clipping and headroom

A **level meter** is the moving bar next to each track. It shows how loud the signal is right
now. Taller means louder.

Digital audio has a hard ceiling. At the top of the master track's meter is the loudest level
the computer can represent. If a signal tries to go above it, the tops of the waves are cut
off flat. This is called **clipping**, and it sounds harsh and crackly.

**Headroom** is the space you leave between your loudest moments and that ceiling. Leaving a
few dB of headroom keeps your music clean.

![A clean wave and a clipped one](figures/clipping.svg)

!!! flavor "Clipping on purpose?"
    Hard digital clipping on the master just sounds broken. But a *little* clipping or
    saturation on a single drum can add crunch and attitude. Do it on a track, on purpose,
    never by accident on the master.

### Frequency and pitch

The **frequency** of a wave is how many times it vibrates each second. It is measured in
**hertz** (**Hz**). 1,000 Hz is written 1 kHz (kilohertz).

You hear frequency as **pitch**:

- A low frequency, such as 60 Hz, sounds deep, like a bass drum.
- A high frequency, such as 8 kHz, sounds bright and thin, like a cymbal.

Healthy young ears hear from about 20 Hz to about 20 kHz. The top end drops with age, so
do not worry if you cannot hear the highest tones.

Producers often split this range into three rough bands: lows (bass), mids and highs
(treble). You will use these words all the time when mixing.

![A low, slow wave and a high, fast one](figures/low-high.svg)

!!! flavor "Where the feelings live"
    - *Lows* are the boom and weight: kick drums, bass, the rumble you feel in your chest.
    - *Mids* are the body and the character: voices, guitars, keys, the crack of a snare.
    - *Highs* are the air and sparkle: hi-hats, breath, shimmer, the "tss" of a cymbal.

### Octaves

When you double a frequency, the pitch goes up one **octave**. It sounds like "the same
note, higher". For example, 220 Hz, 440 Hz and 880 Hz are all the note A, one octave apart.
You will meet note names properly in module 04.

### Pure and rich tones

A **sine wave** is the simplest sound there is: one frequency and nothing else. It sounds
smooth and plain, like a tuning fork.

Real instruments are richer. Along with the main frequency they contain quieter, higher
frequencies called **harmonics**. The mix of harmonics is what makes a piano sound different
from a violin playing the same note.

![A pure sine and a wave rich in harmonics](figures/harmonics.svg)

More harmonics sound brighter, buzzier and more present. Fewer sound softer, rounder and
further away. You will use this idea all the time with synths and EQ.

### Stereo and panning

**Mono** sound comes through a single channel. **Stereo** sound uses two channels, left and
right, so sounds can appear to come from different places between your speakers.

**Panning** means moving a sound to the left or right. Each track in Bitwig has a **pan**
slider for this. In the middle, the sound comes equally from both sides.

### Digital audio: samples, sample rate and bit depth

A computer cannot store a smooth wave directly. Instead, it measures the wave's height many
times each second. Each measurement is a **sample**.

The **sample rate** is how many samples are taken each second. Common rates are 44,100 per
second (44.1 kHz, used for CDs) and 48,000 per second (48 kHz, used for video). To capture a
frequency, you need more than two samples per vibration, so 44.1 kHz can capture everything
up to about 22 kHz. That covers all of human hearing.

The **bit depth** is how precisely each sample's height is stored. More bits means finer
steps and a lower hiss level. 16-bit is CD quality. 24-bit is the usual choice for
recording.

For this course, 44.1 kHz or 48 kHz is fine. What matters most is picking one and sticking
with it. You will choose a sample rate and bit depth again when you export in module 09.

## Walkthrough

**What you will build:** a test bench. One track with a Test Tone on it that you can bend,
move and push into the red, so every idea from Concepts becomes something you have heard with
your own ears. Keep this project: it is handy whenever you want to check your speakers or
headphones.

!!! warning "Protect your ears"
    Test tones can be loud and tiring. Turn your speakers or headphones down before you
    start, then raise them slowly. If a tone hurts, stop.

### 1. Check your audio settings

Before anything else, Bitwig needs to know which device to send sound to. If this is wrong,
nothing else in the course will make a sound, so it is worth checking once now.

1. Open the Dashboard (click the Bitwig logo at the top centre of the window).
2. Go to the **Settings** tab, then the **Audio** page.
3. At the top, under **Audio System**, check that a **Device** is selected. Bitwig makes no
   sound without one.
4. Just below, find the **Sample rate** setting, above **Block size**, and note its value.
   If it says **Automatic**, Bitwig uses whatever rate your audio device is set to.
5. Leave the Dashboard and go back to your project.

![The Audio page of the Dashboard settings](images/01-audio-settings.png)

*Why it matters:* the sample rate you see here is the one your projects will use. You do not
need to change it, just know where it lives.

### 2. Add a Test Tone

A Test Tone is the simplest possible sound: one steady note with nothing else going on. That
makes it perfect for learning, because any change you hear comes from the one knob you moved.

1. Create a new project. Select the audio track that comes with it by clicking its header.
2. Show the Device panel: press **D** or click :bw-device-panel: in the footer.
3. Click :bw-add-device: in the Device panel. The Pop-up Browser opens.
   Usually you can just start typing to search.
4. Type `Test Tone`. Click the **Test Tone** result, then press **Enter** (or click **OK**)
   to add it to the track.

    ![The Pop-up Browser with Test Tone found and selected](images/05-popup-browser.png)

5. The tone starts as soon as the device is added, even when playback is stopped. Its
   **Gain** knob starts low, at about -30 dB. Keep it there for now.
6. Look at the device. At the top is the **Waveform** selector (it starts on **Sine**).
   Below it are three knobs: the frequency (it starts at **1000 Hz**), **Gain** and **Mix**.

![A Test Tone device on an audio track](images/02-test-tone.png)

*You should hear:* a thin, steady beep. That is a 1000 Hz sine wave: one pure frequency.

*If you hear nothing:* check that the right track is selected and that the device's power
button is on, then check the audio device from step 1.

### 3. Hear volume

Volume is the first thing everyone reaches for, and the easiest to misjudge. This step
teaches your ears what a small change and a big change actually sound like.

1. Listen. You should hear a steady tone and see the track's meter move. You do not need to
   press play: Test Tone sounds all the time while it is switched on.
2. Slowly raise the track's volume fader. The tone gets louder and the meter climbs.
3. Double-click the fader to reset it to its default.
4. Move the fader down by about 6 dB, then by about 1 dB. Notice which change you can hear.

*Listen for:* the 6 dB drop is obvious; the 1 dB drop is barely there. Remember this when you
mix: tiny fader moves are subtle, and that is fine.

### 4. Hear frequency

Frequency is where the boom, the body and the sparkle of every sound live. Sweeping a pure
tone is the fastest way to learn the map.

1. Set the Test Tone's shape to **Sine**.
2. Set its frequency to about 110 Hz. It sounds low.
3. Slowly raise the frequency through 440 Hz, 2 kHz and 8 kHz. Listen to the pitch rise.
4. Go back to 220 Hz, then to 440 Hz. That jump is one octave.
5. To type an exact value such as `440`, Ctrl-click the control (Cmd-click on macOS). If the
   control shows a number instead of a knob, double-click it instead.

*Listen for:* the low tone feels round and warm, the middle tones feel present and "in your
face", and the high tones feel thin and piercing. The octave jump sounds like the same note,
just higher, which is why octaves are so useful in music.

*Tip:* on laptop speakers, 110 Hz may be very quiet or missing. That is the speakers, not
you. Try headphones.

### 5. Hear harmonics

Two instruments can play the same note and still sound different. Harmonics are why. This
step lets you hear them switch on and off.

1. Keep the frequency at 220 Hz.
2. Switch the shape from **Sine** to **Saw Up**. Same pitch, but a buzzier, brighter sound.
   That extra brightness is the harmonics.
3. Try **Square** and **Tri** (triangle), then **White Noise**, which has no single pitch at all.

To change the shape, click the **Waveform** selector at the top of the device and pick from
the list.

![The Test Tone's Waveform list](images/06-waveform-list.png)

*Listen for:* the note does not change, but the colour does. Saw is bright and buzzy, square
is hollow, triangle is soft, sine is plain. You will meet exactly these shapes again inside
Polymer in module 05.

### 6. Hear stereo

Panning gives each sound its own spot between your speakers. It is one of the cheapest ways
to make a busy song feel less crowded.

1. Switch to the Mix view: click **MIX** at the left of the footer.
2. Find the audio track's **pan** slider in its channel strip.
3. Drag it fully left, then fully right. The tone moves between your speakers.
4. Double-click the slider to return it to the centre.

![The Mixer panel with the pan slider highlighted](images/03-mixer-pan.png)

*Listen for:* in the centre, the tone seems to come from between the speakers. Fully left, it
sits in one ear. Halfway feels like "a little to the side", which is where most panned parts
in a mix end up.

### 7. Watch the meters and avoid clipping

The meter is your early warning system. Clipping can sneak in without you noticing, especially
on small speakers, so learn to read the meter before you trust your ears.

1. Stay in the Mix view. Look at the master track's meter.
2. Raise the audio track's fader until the master meter nears the top. Listen for harshness.
3. Each channel shows a **peak hold** readout: the loudest level since playback started.
   Click it to reset it.
4. Pull the fader down until the master peak stays a few dB below 0. That gap is your headroom.
5. Stop playback.

![Master meter close to clipping, with the peak hold readout](images/04-master-meter.png)

*Listen for:* on a pure sine, clipping adds a gritty, buzzy edge. On a full song it sounds
like crackles and a flat, squashed punch.

**Checkpoint:** you can find the audio settings, add a device from the Pop-up Browser, and
read the master meter. Save the project as `Module 02 Test Bench`.

!!! play "Play around"
    - *Find your range.* Sweep a sine from 20 Hz up to 20 kHz. Where does it disappear
      at the bottom and the top? Everyone's ears are different.
    - *Feel the sub.* Play a sine at 50 Hz on headphones. You may feel it more than hear
      it. That is the zone where kick and bass weight lives.
    - *Shape swap.* At 110 Hz, flip between Sine, Tri, Square and Saw Up. Describe each in
      one word: smooth, soft, hollow, buzzy?
    - *Annoying zone.* Sweep slowly between 2 and 5 kHz. Some spots feel piercing. Ears are
      extra sensitive there, which is why harsh mixes hurt.
    - *Pan dance.* Drag the pan slider slowly back and forth while you listen with your
      eyes closed.

## Course track

Your course track has four empty tracks so far. This module adds no notes. Instead it tunes
your ears to the song's *home note* and sets a listening level you will keep for the whole
course.

### Hear your song's home note

Your song is in A minor, so the note A is home. Hearing it now, low and pure, gives you
something to hum against when you write the bass in module 04.

1. Open the Dashboard, go to **Recent Projects** and open `My Track v01`.
2. Click the `Bass` track's header. Show the Device panel with :bw-device-panel:.
3. Click :bw-add-device:, type `Test Tone`, click the result and press **Enter**. Test Tone
   works on an instrument track too.
4. Ctrl-click the frequency knob (it starts at **1000 Hz**), type `110` and press **Enter**.

    ![Test Tone on the Bass track, set to 110 Hz](images/07-course-track-tone.png)

*You should hear:* a low, round hum. That is A, two octaves below the A at 440 Hz. Try
`220` and `440` too: the same note, higher each time.

### Set your listening level

Producers work at one steady, moderate volume. Too loud and everything sounds exciting, so
you cannot judge it. Too quiet and the bass disappears.

1. Set the frequency back to `440`. Leave the Test Tone's **Gain** where it starts.
2. Turn your speakers or headphones up until the tone is clear but calm, about as loud as
   a quiet conversation.
3. Remember where your volume knob sits. Some producers mark it with a strip of tape. Use
   this level every time you work on your course track.

*Look at the meters:* the Bass track and the master meter move, but stay far below the top.
That gap is your headroom, and your song starts with plenty of it.

### Pick a reference song

A *reference song* is a finished track you love that is close to what you are making. You
will compare against it when you arrange in module 06 and mix in module 09.

1. Pick a song that is moody but danceable, roughly 110 to 130 BPM.
2. Play it at your listening level. If it is much louder than your Test Tone, that is
   normal: finished songs are made loud at the very end.
3. Write down its name.

### Clean up and save a version

1. Click the Test Tone device in the Device panel and press **Delete**. The Bass track is
   empty again, ready for module 04.
2. Open the **File** menu, choose **Save as...** and name the copy `My Track v02`.

??? note "Catch-up: start the course track here"
    Follow the catch-up box in module 01, then save the project as `My Track v02`. This
    module adds no notes or devices to the song, only a listening level and a reference
    song.

## Common mistakes

- **Listening too loud.** Loud sound tires your ears quickly and makes everything seem
  better than it is. Work at a moderate level.
- **Fixing quiet sounds with the master fader.** Turn individual tracks down when the master
  meter gets too high, rather than pushing everything up.
- **Ignoring the meters.** If the master meter hits the top, you are clipping, even if it
  sounds fine on laptop speakers.
- **Mixing up frequency and volume.** A high note is not a loud note. Frequency is pitch;
  amplitude is loudness.
- **Changing the sample rate mid-project.** Pick 44.1 kHz or 48 kHz at the start and leave
  it.

## Recap

- Sound is vibration. Bigger waves are louder, and loudness changes are measured in decibels.
- Frequency is vibrations per second (Hz). Low frequencies sound deep, high ones bright, and
  doubling a frequency raises it one octave.
- The pan slider moves a track between the left and right speakers.
- Sample rate is samples per second (44.1 or 48 kHz is fine). Bit depth is the precision of
  each sample. You find the sample rate in Dashboard > Settings > Audio.
- Keep the master meter below the top to avoid clipping, and leave some headroom.
