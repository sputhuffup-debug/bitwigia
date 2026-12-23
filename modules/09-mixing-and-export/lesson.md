---
id: 09-mixing-and-export
title: Mixing and Export
duration_minutes: 90
prerequisites: [08-effects-and-modulation]
objectives:
  - Balance track levels with the Mixer's faders
  - Place sounds left and right with panning
  - Give every part its own space with EQ and simple depth
  - Leave headroom and protect the master with a limiter
  - Export a finished mix as an audio file
bitwig_version: "5.2.7"
edition: 8-Track
---

<!-- Checked in Bitwig Studio 8-Track 5.2.7: the Mixer panel button in the footer; File >
     Export Audio... (Ctrl+Shift+B) and its dialog: formats WAVE, FLAC, Opus, Vorbis and MP3
     (several at once), 24-bit and 16-bit, MP3 VBR rates, Tracks (Project Master and each
     track), Time Range with Arrangement and Loop Region, Sample Rate Current, and the
     options Real-time, Dither, Pre-fader and Open target folder when done. -->

## Why this matters

Mixing is what turns a pile of good parts into one record. A good mix lets every sound be
heard, hits hard on any speaker, and does not tire the ears. Then you export it so you can
share it with the world.

## Concepts

### What a mix is

A **mix** is the balance of all your tracks: how loud each one is, where it sits left to
right, how bright and how close it sounds. Mixing is making those choices so the whole song
sounds clear and exciting.

Think of the mix as a stage seen from the audience:

- *Loud or quiet* is how far forward a player stands.
- *Left or right* is where they stand across the stage.
- *Bright and dry* sounds close; *dark and wet* (more reverb) sounds far back.

![The mix as a stage](figures/mix-stage.svg)

### Mixing is solving problems

There is no secret chain of settings. Mixing is asking the same five questions, again and again,
and fixing whatever gets a "no":

| Ask yourself | If the answer is no | Go to |
|---|---|---|
| Can I hear every part? | Turn the loud ones down before you turn the quiet one up | Step 1 |
| Can I hear the kick *through* the bass? | Lower the bass, or carve a little space for the kick | Steps 1 and 3 |
| Does each part have its own spot? | Pan one of them, or cut a little from one with EQ | Steps 2 and 3 |
| Is the master meter staying below the top? | Pull every fader down a little | Step 1 |
| Does it still work when I listen quietly? | Whatever vanished needs more level or more room | Step 1 |

Try the first question now. This mix is bad on purpose. Fix it with the sliders:

:demo-mix-desk:

There is no single right answer. If you can follow all four parts, you have mixed.

### Reference tracks

A **reference track** is a finished song you love, in a similar style. You picked one in module
02. Now it earns its keep. Your ears get used to your own mix in minutes, even when it is far too
dark or boomy. Ten seconds of a finished song resets them.

- *Match the volume first.* Finished songs are louder, and louder always seems better. Turn the
  reference down until both feel equally loud.
- *Compare one thing at a time.* How loud is the kick? How bright are the hats? How deep is the
  bass? Where does the voice or lead sit?
- *Copy the balance, not the song.*

### Levels and the master

A **fader** sets a track's volume in the Mixer. All tracks flow into the **master track**, the
last stop before your speakers and the export.

Volume is measured in decibels (dB). On the master, the top of the meter is 0 dB. Going over
it causes **clipping**: harsh, crackly distortion, as in module 02.

**Headroom** is the space you leave below 0 dB. Keep the master peaking a bit below the top
while you mix. That space lets the drums hit without clipping.

![Peaks with and without headroom](figures/headroom.svg)

### Panning

**Panning** places a sound between the left and right speakers. It gives each part its own
spot on the stage, so parts that would fight in the middle can sit side by side.

A common layout:

| Keep in the middle | Spread out |
|--------------------|------------|
| Kick, snare, bass, lead vocal or main lead | Hi-hats, percussion, pads, backing chops, doubles |

!!! flavor "Width moves"
    - *Wide and lush:* two similar parts, one panned left, one right. A huge stereo chorus.
    - *Solid centre:* kick, bass and snare in the middle give the track a strong spine.
    - *Ear candy:* a shaker slightly left and a tambourine slightly right make the groove
      feel alive.

### Space with EQ

Every sound takes up room somewhere from low to high. When two sounds sit in the same place,
they **mask** each other: both get blurry and neither is clear.

The fix is EQ carving: cut a little from one sound where the other one shines.

![Carving room for the kick inside the bass](figures/eq-carve.svg)

!!! flavor "Carving recipes"
    - *Kick and bass:* pick who owns the deepest boom. Cut a little there on the other one.
    - *Pads under everything:* cut the pad's lows. Pads rarely need them, and the bass
      breathes.
    - *Lead not cutting through:* cut a little of the chords where the lead is brightest
      instead of making the lead louder.
    - *Hats too harsh:* a small cut in the upper middle, not more volume.

### The limiter

A **limiter** is a very strong compressor on the master that stops anything from going over a
ceiling. It catches stray peaks and lets the whole mix get louder without clipping. Bitwig's
is called *Peak Limiter*. Use it last in the chain on the master, and use it gently.

### Exporting

**Exporting** (also called bouncing or rendering) turns your project into an audio file you
can play anywhere.

- **WAV** is full quality and large. Use it for your archive and for anything you will
  upload to a music service.
- **MP3** is smaller and plays everywhere. Use it for sending to friends.

### Sample rate and bit depth

Two words in the Export window, which you were allowed to ignore until now.

A computer cannot store a smooth wave. It measures the wave's height thousands of times a second
and stores the numbers, like the frames of a film.

- The **sample rate** is how many measurements it takes each second. 44.1 kHz (44,100 a second)
  and 48 kHz are the usual choices. Both cover everything you can hear.
- The **bit depth** is how finely each measurement is stored. More bits mean less hiss. 24-bit is
  a good choice for your master copy. 16-bit is CD quality.

Leave **Sample Rate** on *Current* and choose 24-bit for WAVE. Then forget about it again.

## Walkthrough

**What you will build:** a finished, balanced mix of your module 06 song, exported as a WAV
file you can play anywhere. You will work in the order most producers do: levels first, then
panning, then EQ, then depth, then the master, then export.

Mix at a low, comfortable volume. Loud listening tires your ears fast and makes everything
sound exciting, even when it is not balanced.

### 1. Reset and balance

Most of a good mix is just the faders. Starting from silence and adding parts one at a time
forces you to decide how loud each one really needs to be, instead of nudging everything up.

1. Open a finished song from module 06. Click :bw-mixer-panel: in the footer to show the
   Mixer.
2. Pull every fader down to the bottom.
3. Bring up the kick first until the master meter peaks well below the top.
4. Bring in the bass until it feels locked with the kick. Then snare, then the rest, one at a
   time. Each new part should fit around what is already there.

![The Mixer with faders and pan knobs](images/02-mixer.png)

Keep an eye on the master meter while you do this. This one is too close to the top:

![A master meter close to clipping](../02-sound-fundamentals/images/04-master-meter.png)

*Listen for:* each new part should make the mix feel fuller without making you lose track of
the kick. If adding a part makes the kick disappear, that part is too loud or too boomy.

*Leave headroom:* if the master meter hits the top, pull every fader down a little together
rather than turning down the master.

### 2. Pan

Panning spreads parts across the stereo field, so they stop standing on each other's toes.
The heavy parts stay in the middle; the small, busy parts go to the sides.

1. Leave kick, snare, bass and your lead in the centre.
2. Turn the pan knob of the hi-hats a little to one side and the percussion a little to the
   other.
3. If you have two pad or chord parts, pan them left and right.

*Listen for:* on headphones, the mix should feel wider, with a clear gap in the middle where
the kick, bass and lead live.

### 3. Carve with EQ

Two parts that share the same frequencies blur into one. EQ cuts make room, so each part has
its own lane. Here you cut, you do not boost.

1. Solo the kick and bass with :bw-solo: and listen together. If they blur, put EQ-5 on the
   bass and cut a little where the kick booms.
2. Put EQ-5 on every pad and chord track and cut their deepest lows.
3. Un-solo and listen to the whole mix. Is every part still easy to hear?

*Listen for:* after cutting the lows on pads and chords, the bass and kick suddenly sound
tighter and clearer, even though you did not touch them.

*Tip:* always judge EQ in the full mix. A sound can seem thin when soloed and still be
perfect once everything plays.

### 4. Add depth

A mix has a front and a back, like a stage. Dry, loud, bright parts feel close; wetter,
quieter, darker parts feel far away. Using both makes the mix feel three-dimensional.

1. Send pads and background parts to the reverb on FX 1 (module 08). Keep the lead, kick and
   bass mostly dry.
2. Lower the volume of parts that should feel far away, and darken them a little with EQ.

*Listen for:* the lead should feel like it is standing in front of the band, and the pads
like a backdrop behind it.

### 5. Protect the master

A limiter on the master is a safety net. It stops the loudest peaks from clipping and lets you
bring the whole mix up to a healthy volume.

1. Select the master track and show :bw-device-panel:.
2. Add **Peak Limiter** as the last device. It has three knobs: **Input**, **Release** and
   **Ceiling**. Ceiling is the level nothing may pass.
3. Raise **Input** slowly until the mix gets louder and the limiter catches only the biggest
   peaks. If the drums start sounding flat, back off.

![Peak Limiter on the master track, seen in the Mixer](images/03-peak-limiter.png)

![The Peak Limiter device with its Input, Release and Ceiling knobs](images/04-peak-limiter-device.png)

*Listen for:* switch the limiter off and on at the same perceived volume. If the version with
the limiter sounds squashed or the kick has lost its punch, you pushed it too hard.

### 6. Export

Exporting turns your project into one audio file. Listening to it on other speakers is the
real test of the mix, because nobody else will hear it on your setup.

1. Choose **File > Export Audio...** (**Ctrl+Shift+B**).
2. Under the formats, choose **WAVE** and also **MP3** if you want a small copy.
3. Under **Tracks**, keep **Project Master** selected.
4. Under **Time Range**, choose **Arrangement**.
5. Tick **Open target folder when done** and export.
6. Listen to the file on headphones, laptop speakers and your phone.

![The Export Audio dialog](images/01-export-audio.png)

*If the file is silent or too short:* check that the time range is **Arrangement** and that
your tracks play from the Arranger, not the Launcher (module 06).

**Checkpoint:** a WAV file of your song that sounds balanced on at least two different
speakers. Save the project as `Module 09 Mix`, and write down one thing you would change on
the next mix.

!!! play "Play around"
    - **Quiet mix test.** Turn your speakers right down. Can you still hear the kick, bass
      and lead? If one disappears, it needs more level or more space.
    - **Mono check.** Put a **Tool** device last on the master and turn its **Width** knob
      to 0%. The mix is now mono. Panned parts that vanish might need EQ room instead of
      panning room. Set Width back to 100% when you are done.
    - **Reference track.** Import a song you love into a spare track and compare it with
      your mix at the same volume. Brighter? More bass? Wider?
    - **Car test.** Export, then play it in the car or on a cheap speaker. Every mix sounds
      different away from home.
    - **Fresh ears.** Take a break of at least ten minutes before your final listen. Your ears
      adapt fast.

## Common mistakes

- **Mixing too loud.** Loud listening tires your ears and makes everything sound good. Mix
  quietly, check loud now and then.
- **Clipping the master.** Leave headroom. If the meter turns red, pull faders down.
- **Fixing everything with volume.** If a part is hard to hear, try EQ carving before turning
  it up.
- **Over-limiting.** Too much limiter squashes the life out of the drums. Louder is not
  better.
- **Exporting the loop region by mistake.** Check the Time Range before exporting the full
  song.

## Recap

- A mix is a stage: volume sets front and back, panning left and right, brightness and reverb
  near and far.
- Balance with faders, starting from the kick, and leave headroom on the master.
- Pan supporting parts out from a solid centre, and carve room with EQ so parts do not mask
  each other.
- A gentle limiter protects the master, and Export Audio turns the song into a WAV or MP3.
