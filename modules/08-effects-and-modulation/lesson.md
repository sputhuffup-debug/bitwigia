---
id: 08-effects-and-modulation
title: Effects and Modulation
duration_minutes: 130
prerequisites: [02-sound-fundamentals, 05-synthesis-basics, 07-audio-and-sampling]
objectives:
  - Add effects to a track and change their order
  - Use EQ to boost or cut the boom, body, bite and air of a sound
  - Use compression to make a sound punchier and more even
  - Add space with reverb and delay, on the track or through an FX track
  - Add grit with distortion, and movement with modulators and sidechain ducking
bitwig_version: "5.2.7"
edition: 8-Track
---

<!-- Checked in Bitwig Studio 8-Track 5.2.7: double-clicking an effect in the Browser adds
     it after the selected device; EQ-5 (five bands, Global Amount, Shift, Output);
     Compressor (Input, Thresh, Ratio, Attack, Release, Output, Makeup); Distortion (Drive,
     Symm., DC, Slew, Width, Wet Gain, Mix); Delay+ (Beats of delay grid, Blur amount,
     Ducking, Width, Mix); Reverb (Room/Hall, Size, Pre-delay, Reverb time, Late Mix,
     Width, Mix); the FX 1 track and the Sends knob in an audio track's Inspector; the
     Modulators browser list (ADSR, Audio Sidechain, Button, Expressions, HW CV In, LFO,
     Macro, Random, Steps, Vibrato); mapping an LFO by clicking its arrow and dragging a
     knob. -->

## Why this matters

Effects are where a sound gets its personality. The same synth can be a warm, distant pad or
an in-your-face lead depending on what you put after it. This module gives you the five
effects you will use on nearly every track, and the ears to hear what each one does.

## Concepts

### Effects and the device chain

An **audio effect** changes a sound that is already there. Effects sit in a track's
**device chain** in the Device panel, after the instrument. Sound flows left to right, so
order matters: distortion before reverb sounds very different from reverb before distortion.

![A chain of EQ-5, Compressor, Distortion, Delay+ and Reverb](images/01-effects-chain.png)

Most effects have a **dry/wet** control, called *Mix* on many Bitwig devices. Dry is the
original sound, wet is the effect. Turn Mix down for a subtle touch.

### Hear them first

Here are six effects on short loops. Pick one, press Play, then switch the effect on and off. Try
to say what changed *before* you read the rest of the lesson.

:demo-effects:

### What problem does it solve?

Never add an effect because it is there. Start with something that bothers you, then pick the
tool for it. Effects fall into four families, by *what* they change:

| You are thinking... | Reach for | What it changes |
|---|---|---|
| "It is muddy", "it is harsh", "it is dull" | EQ | Tone |
| "It is too clean and thin" | Distortion | Tone |
| "Some hits are too loud, others vanish" | Compressor | Dynamics (loud against quiet) |
| "The kick gets lost under the bass" | Sidechain | Dynamics |
| "It sounds glued to my face" | Reverb | Space |
| "There are empty gaps after each phrase" | Delay | Space and timing |

If nothing bothers you, you do not need an effect.

### EQ: the tone sculptor

An **EQ** (equalizer) turns up or down parts of the sound, from low to high. Each part it
controls is a **band**. Bitwig's *EQ-5* has five.

Forget the numbers at first. Think in feelings:

![The EQ map](figures/eq-map.svg)

!!! flavor "Where the feelings live"
    - *More boom:* boost the low end of a kick or bass.
    - *Less mud:* cut a little in the low middle. Boxy, cardboard sounds clear right up.
    - *More body:* boost the middle of vocals, keys or snares for warmth.
    - *More snap and bite:* boost the upper middle of a snare, a kick's click or a lead.
    - *More air:* boost the very top for sparkle and shimmer.
    - *Calm harshness:* cut a little where a sound pokes your ears.

Rule of thumb: cut more than you boost. Taking away what is wrong usually sounds better than
piling on what is missing.

### Compression: the glue and the punch

A **compressor** turns down the loud moments of a sound, so the loud and quiet parts sit
closer together. Then you can turn the whole thing back up. The result is denser, more even
and often punchier.

![A drum loop before and after compression](figures/compression.svg)

Its main controls:

- **Threshold**: how loud a sound must get before the compressor acts. Lower = more
  squashing.
- **Ratio**: how hard it pushes down. 2:1 is gentle, 8:1 is strong.
- The attack control sets how quickly it grabs the sound, and the release control how quickly
  it lets go.
- Makeup or Output turns the result back up.

!!! flavor "Compression moves"
    - *More punch on drums:* slower attack (lets the front of each hit through), fast
      release. The snap jumps out.
    - *Smoother vocals or bass:* fast attack, medium ratio. Everything sits steady.
    - *Glue a group:* gentle ratio, just a few dB of squash on the whole mix. It sounds more
      "together".
    - *Too much:* everything sounds flat and lifeless. Back the threshold off.

### Space: reverb and delay

**Reverb** is the sound of a room. It adds a soft tail of reflections after a sound, from a
small room to a huge hall. **Delay** repeats the sound as echoes, each one quieter.

![Dry, reverb and delay](figures/reverb-delay.svg)

!!! flavor "Space recipes"
    - *Further away:* more reverb, less dry. The sound steps back in the mix.
    - *Closer, upfront:* little or no reverb.
    - *Big snare:* a short, bright reverb on the snare: 80s arena.
    - *Dub throws:* a delay on the last word or chop of a phrase only, with lots of
      feedback. Echo, echo, echo.
    - *Rhythmic glue:* a delay timed to the beat (1/8 or dotted 1/8) on plucks and
      arpeggios.

### Send effects and FX tracks

You can put a reverb on every track, or share one. An **FX track** is a track that holds an
effect such as a reverb. Each track has a **send** knob that sends some of its sound to the
FX track. One reverb, many tracks, all sounding like they are in the same room. Your new
projects already have one, called FX 1.

### Distortion and grit

**Distortion** squashes the shape of the wave, adding new harmonics. A little sounds warm and
thick; a lot sounds fuzzy and aggressive. **Bit crushing** (Bitwig's *Bit-8*) lowers the
digital quality on purpose for lo-fi, retro grit.

![Four flavours of dirt](figures/distortion.svg)

!!! flavor "Dirt to taste"
    - *Warmth on bass:* a touch of distortion with the Mix down. The bass suddenly cuts
      through on small speakers.
    - *Aggro lead:* drive high, then EQ off the harsh top.
    - *Lo-fi drums:* Bit-8 on the drum track, mixed in gently.

### Modulation and sidechain

From module 05 you know modulators: invisible hands that move knobs. Any device can have
them, not just synths. An LFO on a Filter effect gives a wah. An LFO on a Delay's mix makes
echoes come and go.

8-Track includes these modulators: ADSR, Audio Sidechain, Button, Expressions, HW CV In, LFO,
Macro, Random, Steps and Vibrato.

**Sidechain** means one sound controls an effect on another. The classic use: every time the
kick hits, the bass (or the pads) duck down for a moment, then swell back. It clears room for
the kick and creates the famous dance-music "pump".

![Sidechain pump](figures/sidechain.svg)

## Walkthrough

**What you will build:** a loop where every part has its own place: a pad with depth and
echoes, drums with punch, a bass with grit that ducks out of the kick's way, and a sound that
moves by itself. You will add effects one at a time and compare each one on and off.

The golden rule for this module: **switch every effect off and on again** after you set it.
If you cannot hear what it adds, turn it up until you can, then back off to taste.

### 1. Build a chain

Effects run in order, left to right, like pedals on a guitar. The order changes the sound,
so it is worth knowing how to add and move them before you start tweaking.

1. Open a project with a drum loop, a bass and a pad (from earlier modules), or make one.
2. Select the pad track and show :bw-device-panel:.
3. In :bw-browser-panel:, double-click **EQ-5**. It is added after the selected device. Then
   double-click **Compressor**, **Delay+** and **Reverb**.
4. Drag a device by its name to move it to a new place in the chain.

*You should see:* the chain reads left to right: instrument, EQ, compressor, delay, reverb.
A common order is "fix, then shape, then add space", which is exactly that.

### 2. EQ by ear

EQ is how you give each part its own slice of the frequency range. The fastest way to learn
it is to boost a band hard, hunt for the bad spot, then cut it.

1. On the EQ-5, drag a band's point up high and sweep it left and right. Listen for the
   boom, the mud, the bite and the air.
2. When you find something ugly, drag the point down to cut it instead.
3. Drag the point back to the middle line to reset that band.

![EQ-5: five numbered points, from low on the left to high on the right](images/06-eq5.png)

*Listen for:* far left is the boom (felt more than heard), lower middle is the mud (boxy,
cardboard), upper middle is the bite (nasal, honky), far right is the air (sparkle, hiss).

*Tip:* cut more than you boost. Taking away mud makes a sound clearer without making it
louder, so nothing else has to fight it.

### 3. Compress the drums

A compressor turns the loud parts down so you can turn the whole thing up. Set well, it makes
drums sound tighter and punchier; set too hard, it squashes the life out of them.

1. On the drum track, add **Compressor**.
2. Lower **Thresh** until the meter shows it pushing the loudest hits down.
3. Raise **Ratio** to about 4:1. Turn the **Attack** knob up a little so the front of each
   hit gets through.
4. Click **Makeup** (or raise **Output**) to bring the level back. Switch the compressor off
   and on to compare.

![Compressor: Thresh, Ratio, Attack and Release along the bottom, Makeup at the top](images/07-compressor.png)

*Listen for:* with a slow attack, the click of each kick and snare pokes through before the
compressor grabs it: more snap. With a very fast attack, the hits go soft and flat.

*If you cannot hear a difference:* the threshold is too high. Lower it until the meter shows
a few decibels of reduction on every hit.

### 4. Add space

Reverb and delay place a sound in a room. Dry sounds feel close and in your face; wet sounds
feel far away. A mix needs both, so the near parts stand out against the far ones.

1. On the pad, set Reverb to **Hall**, raise **Size** and the **Reverb time** knob. Lower the
   device's **Mix** until it sits behind the dry sound.
2. On Delay+, click a value in the **Beats of delay** grid to choose how far apart the echoes
   are. Lower its **Mix**.
3. Now try a shared reverb: put a Reverb on the **FX 1** track at full Mix. On the drum
   track, open :bw-inspector: and turn up its **Sends** knob for FX 1 (the track may now be
   called `Reverb`, after its device). The drums join the same room.

![Reverb: Room and Hall at the top left, reverb time on the big knob, Mix at the bottom right](images/10-reverb.png)

![Delay+: the numbers at the top left set the time between echoes](images/09-delay.png)

![The Sends knob for FX 1, at the bottom of the Inspector](images/11-send-knob.png)

*Listen for:* turn the reverb Mix up until it is obviously too much, then back until you only
notice it when you switch it off. That is usually the sweet spot.

*Why a shared reverb:* when every part goes into the same room, the whole track sounds like
one band playing together instead of separate sounds in separate boxes.

### 5. Add grit

Distortion adds harmonics, the extra overtones that make a sound feel warm, gritty or
aggressive. It also helps a bass be heard on small speakers, which cannot play the deepest
notes.

1. On the bass, add **Distortion**. Raise **Drive** until it growls, then pull **Mix** down
   until it is just warm.
2. On the drums, try **Bit-8** and listen to the lo-fi crunch.

![Distortion: Drive at the bottom left, Mix at the bottom right](images/08-distortion.png)

*Listen for:* a touch of drive makes a bass feel thicker and brings it forward. Too much
makes it fizzy and smaller, because the grit hides the low end. Use Mix to find the middle.

### 6. Move it with modulators

A static sound gets boring quickly. Modulators move knobs for you, so a sound can breathe,
swell or wobble while you keep your hands free.

1. On the pad's Polymer (or any device), click the **+** in a modulator slot and add an
   **LFO**.
2. Click the LFO's arrow and drag the knob you want it to move. Click the arrow again.

    ![The LFO mapped to Polymer's filter cutoff](images/05-lfo-mapping.png)

3. Try mapping it to the Reverb's Mix or the Delay's Mix instead.

![The Modulators browser in 8-Track](images/04-modulator-browser.png)

*Listen for:* on the filter, the LFO makes the pad open and close. On the reverb Mix, the pad
drifts near and far. Same LFO, two very different feelings.

### 7. Sidechain pump

The kick and the bass both live in the low end, so they fight. Sidechain ducking turns the
bass down for a moment every time the kick hits, so both are heard clearly. Push it harder
and you get the famous pumping sound of house and EDM.

1. On the bass track, add a **Tool** device. Its knobs are **Volume**, **Gain**, **Pan** and
   **Width**. Click the modulator toggle at the bottom of Tool's left edge, then the **+** in
   a slot, and add an **Audio Sidechain** modulator.
2. Click the menu at the top of the modulator (it says **Device Input**). Under **TRACKS**,
   point at the drum track and pick **Drums (POST)** from the small menu that opens, so the
   kick drives it.
3. Map the modulator to Tool's **Gain** with a negative amount, so the kick turns the bass
   down. Click the arrow at the bottom of the modulator, then drag the **Gain** knob
   *downwards*: dragging down gives a negative amount. Click the arrow again to finish. The
   Inspector lists the mapping with a number such as `-20.9`, and you can type a new one there.
4. Play: the bass ducks on every kick and swells back. Adjust the amount to taste.

![Tool on the bass track, with an Audio Sidechain modulator listening to the drums](images/12-sidechain.png)

*Listen for:* the bass should dip on each kick and swell back before the next one. Turn up
the modulator's **Fall** knob for a slower, more obvious swell; turn it down for a tight duck
you feel more than hear.

**Checkpoint:** solo the pad, the drums and the bass in turn and switch each effect off and
on. You should be able to say what every effect adds. Save the project as `Module 08 FX`.

!!! play "Play around"
    - **Order swap.** Put Distortion after Reverb instead of before. Huge, messy, sometimes
      amazing.
    - **Reverb freeze-out.** Turn the reverb on a pad all the way up for the last bar before a
      drop, then back down. A wash of space, then punch.
    - **Delay feedback.** Turn up the delay feedback until the echoes nearly go on forever.
      Then drop it. (Watch your volume.)
    - **LFO on everything.** Map one slow LFO to the filter, the reverb mix and the delay mix
      at once. The whole sound breathes.
    - **Random sparkle.** Add a Random modulator to a pluck's pan or filter for a sound that
      changes on every note.
    - **EQ extremes.** Cut everything except the mids on a drum loop. Instant telephone or
      radio effect, great for intros.

## Course track

Your song is complete, but it is dry: every part sounds as if it is right in front of your nose.
Now each part gets *one* effect with *one* job.

:demo-track-fx:

| Track | Effect | Job |
|---|---|---|
| Drums | Compressor | Snap |
| Bass | Distortion | Warmth, and easier to hear on a phone |
| Melody | Delay+ | Echoes in the gaps |
| Pad | Tool with Audio Sidechain | Pumps with the kick |
| Pad and Vocal Chop | Shared Reverb on FX 1 | Moves them to the back of the room |

The chords stay as they are. Not everything needs an effect.

### Set up

1. Open `My Track v07`. Choose **Save as...** and name the copy `My Track v08`.
2. Work on the drop, where everything plays. Start each listen from bar 33.
3. Add each effect *after* the instrument, on the right.

After every step, switch the effect off and on again. *If you cannot say what it adds, take it
out.*

### Snap for the drums

1. On `Drums`, add **Compressor** after the Drum Machine.
2. Set **Ratio** to about 4:1 and turn **Attack** up a little. *Typing it?* Hold **Ctrl**, click
   the knob and type `4.00:1`. A bare `4` sets the ratio to infinity.
3. Lower **Thresh** until the meter dips by a few decibels on each kick.
4. Turn on **Makeup** and compare it off and on.

![Compressor: Thresh, Ratio, Attack and Release along the bottom, Makeup at the top](images/07-compressor.png)

*Listen for:* the kick and clap hold together as one tight thing. If the beat goes flat, raise
**Thresh**.

### Warmth for the bass

1. On `Bass`, add **Distortion**.
2. Raise **Drive** until the bass growls. Then turn **Mix** down until the growl is only a hint.

![Distortion: Drive at the bottom left, Mix at the bottom right](images/08-distortion.png)

*Listen for:* the bass is not louder, but you can follow it more easily at low volume.

### Echoes for the melody

Your pluck dies away quickly and leaves gaps. An echo fits in them perfectly.

1. On `Melody`, add **Delay+**. Turn **Mix** all the way down.
2. In the **Beats of delay** grid, choose `3`, as in the picture. The echoes land *between* the
   beats, so they do not sit on top of the kick.
3. Raise **Mix** until you hear the echoes in the gaps, but the tune is still clear.

![Delay+: the numbers at the top left set the time between echoes](images/09-delay.png)

*Listen for:* the last note of each phrase now answers itself. The breakdown at bar 49 is the best
place to hear it.

### One room for the pad and the voice

Instead of two reverbs, use one and send both parts to it. They will sound as if they are in the
same place.

1. On the **FX 1** track, add **Reverb**. Choose **Hall** and turn its **Mix** all the way up.
   The FX track now takes the device's name, so it is called `Reverb` from here on.
2. Click the `Pad` header. In :bw-inspector:, turn up its **Sends** knob for the reverb track to
   about halfway.
3. Do the same on `Vocal Chop`, but a little less.
4. Leave the drums and bass dry, so they stay close and strong.

![The Sends knob for FX 1, at the bottom of the Inspector](images/11-send-knob.png)

### Make the pad pump

In step 7 of the walkthrough the *bass* ducked under the kick. In this song the bass already plays
between the kicks, so it does not need to. The pad does: it is one long sound that never makes room
for anybody.

1. On `Pad`, add **Tool**. Add an **Audio Sidechain** modulator to it.
2. Set its source to the `Drums` track.
3. Map it to Tool's **Gain** with a negative amount, exactly as in step 7.
4. Play from bar 33 and turn up **Fall** until the pad swells back in time for the next kick.

![A sidechain pump: each kick pushes the pad down, then it swells back](figures/sidechain.svg)

*Listen for:* the pad seems to breathe in time with the kick. In the intro and the breakdown there are
no drums, so the pad floats freely. You get that contrast for nothing.

### Make it move

One slow change keeps a repeated tune fresh.

1. On `Melody`, add an **LFO** modulator to your Polymer, as in step 6.
2. Map it to the filter cutoff with a *small* ring.
3. Turn its rate down until one sweep takes several bars.

![The LFO mapped to Polymer's filter cutoff](images/05-lfo-mapping.png)

*Listen for:* the pluck gets a shade brighter, then a shade darker. If you notice it at once, make the
ring smaller.

![Your course track after module 08: effects on five tracks](images/13-course-track-fx.png)

!!! flavor "Front, middle, back"
    Dry drums and bass stand at the *front*. The melody and chords are in the *middle*. The pad and
    the voice float at the *back*. You have already started mixing.

### Save a version

You named this copy `My Track v08` at the start, so press **Ctrl+S**.

??? note "Catch-up: start the course track here"
    Follow the catch-up box in module 07. Then add these after each instrument:

    - *Drums:* Compressor, ratio about 4:1, a few decibels of reduction, Makeup on.
    - *Bass:* Distortion with a low Mix.
    - *Melody:* Delay+ with a low Mix, and a slow, small LFO on Polymer's cutoff.
    - *FX 1:* Reverb on Hall with Mix at full. Send the Pad and Vocal Chop tracks to it.
    - *Pad:* Tool with an Audio Sidechain modulator that listens to Drums and lowers **Gain**.

    Choose **Save as...** and name it `My Track v08`.

## Common mistakes

- **Reverb on everything.** The mix turns into soup. Keep bass and kick mostly dry.
- **Over-compressing.** If the sound loses its life and punch, raise the threshold or lower the
  ratio.
- **Boosting everything.** If every EQ is boosting, nothing stands out. Cut first.
- **Louder sounds better.** Effects often make things louder, which tricks your ears. Match
  the volume when you switch an effect on and off to compare fairly.
- **Too much distortion on bass.** It can eat the low end. Keep Mix low, or EQ the lows back.

## Recap

- Effects sit in the device chain after the instrument, and their order changes the sound.
- EQ shapes the boom, mud, body, bite and air; cut more than you boost.
- Compression evens out the loud and quiet parts for punch and glue.
- Reverb and delay add space, alone or through a shared FX track with sends; distortion and
  bit crushing add grit.
- Modulators move effect knobs for you, and sidechain ducking makes room for the kick and
  creates the pump.
