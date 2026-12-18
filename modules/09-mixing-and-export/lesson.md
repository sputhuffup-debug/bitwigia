---
id: 09-mixing-and-export
title: Mixing and Export
duration_minutes: 75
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

## Walkthrough

### 1. Reset and balance

1. Open a finished song from module 06. Click :bw-mixer-panel: in the footer to show the
   Mixer.
2. Pull every fader down to the bottom.
3. Bring up the kick first until the master meter peaks well below the top.
4. Bring in the bass until it feels locked with the kick. Then snare, then the rest, one at a
   time. Each new part should fit around what is already there.

![The Mixer with faders and pan knobs](images/02-mixer.png)

### 2. Pan

1. Leave kick, snare, bass and your lead in the centre.
2. Turn the pan knob of the hi-hats a little to one side and the percussion a little to the
   other.
3. If you have two pad or chord parts, pan them left and right.

### 3. Carve with EQ

1. Solo the kick and bass with :bw-solo: and listen together. If they blur, put EQ-5 on the
   bass and cut a little where the kick booms.
2. Put EQ-5 on every pad and chord track and cut their deepest lows.
3. Un-solo and listen to the whole mix. Is every part still easy to hear?

### 4. Add depth

1. Send pads and background parts to the reverb on FX 1 (module 08). Keep the lead, kick and
   bass mostly dry.
2. Lower the volume of parts that should feel far away, and darken them a little with EQ.

### 5. Protect the master

1. Select the master track and show :bw-device-panel:.
2. Add **Peak Limiter** as the last device. It has three knobs: **Input**, **Release** and
   **Ceiling**. Ceiling is the level nothing may pass.
3. Raise **Input** slowly until the mix gets louder and the limiter catches only the biggest
   peaks. If the drums start sounding flat, back off.

### 6. Export

1. Choose **File > Export Audio...** (**Ctrl+Shift+B**).
2. Under the formats, choose **WAVE** and also **MP3** if you want a small copy.
3. Under **Tracks**, keep **Project Master** selected.
4. Under **Time Range**, choose **Arrangement**.
5. Tick **Open target folder when done** and export.
6. Listen to the file on headphones, laptop speakers and your phone.

![The Export Audio dialog](images/01-export-audio.png)

!!! play "Play around"
    - **Quiet mix test.** Turn your speakers right down. Can you still hear the kick, bass
      and lead? If one disappears, it needs more level or more space.
    - **Mono check.** Collapse the mix to mono (one speaker) and listen. Panned parts that
      vanish might need EQ room instead of panning room.
      <!-- VERIFY: a way to listen in mono in 8-Track 5.2.7 -->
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
