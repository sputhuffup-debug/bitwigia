---
id: 05-synthesis-basics
title: Synthesis Basics
duration_minutes: 135
prerequisites: [02-sound-fundamentals, 04-notes-scales-chords]
objectives:
  - Choose an oscillator shape in Polymer to set the basic colour of a sound
  - Use a low-pass filter's cutoff and resonance to make a sound brighter, darker or squelchier
  - Shape how a note starts and ends with an ADSR envelope
  - Add movement with an LFO modulator, detune and glide
  - Build a bass, a pad, a pluck and a lead from Polymer's default sound
  - Choose presets that fit a part's job, by browsing with Live Preview while the loop plays
bitwig_version: "5.2.7"
edition: 8-Track
---

<!-- Checked in Bitwig Studio 8-Track 5.2.7: Polymer's sections (oscillator with Shape and
     Sync, Sub with octave 0/-1/-2, Noise, filter with Drive, Key Tracking Amount, Cutoff
     Modulation Amount, cutoff and Resonance, FEG, amp ADSR, Pitch, Glide, Out), its
     oscillator menu (Sine, Triangle, Pulse, Sawtooth, Union, Phase-1, Swarm, Bite), filter
     menu (Low-pass LD, Sallen-Key, SVF, Comb, Low-pass MG, XP, Vowels, Fizz), the default
     Vibrato modulator, and adding an LFO modulator with the + slot and mapping it by
     clicking its arrow and dragging a knob (status "LFO Mapped to Cutoff Frequency").
     Also checked: the Pop-up Browser's Category list for Polymer (Bell, Lead, Pad and so on,
     about 200 presets in all), the info panel with description and tags, the Live Preview
     tick box (on by default: clicking a preset loads it at once, Down arrow steps to the
     next one, Cancel puts the old sound back), clicking the preset name in a device's
     header to reopen the browser, and the eight preset knobs under "Perform". -->

## Why this matters

Presets are great, but the moment you can tweak them yourself, every sound becomes yours.
Almost every synth in the world uses the same four building blocks. Learn them once in
Polymer and you can find your way around any synth.

## Concepts

### What a synth does

A **synthesizer** (synth for short) makes sound from scratch. Instead of playing back a
recording, it builds a wave, shapes it and plays it whenever you press a key.

Bitwig 8-Track's main synth is Polymer. It is laid out like a recipe, left to right:
make a wave, filter it, shape its volume over time, send it out.

![Polymer's sections, left to right](images/01-polymer-sections.png)

Here is a tiny synth with the same parts, so you can try each idea the moment you read it. Keep it
playing while you go through the next four sections.

:demo-synth:

Try these six challenges on it. Move the slider, listen, then put it back. You will do the same
moves in Polymer in the walkthrough.

| Challenge | The move | What you are learning |
|---|---|---|
| Make it brighter | Cutoff up | The filter lets more highs through |
| Make it darker | Cutoff down | The filter takes the highs away |
| Make it plucky | Sustain to 0, short Decay | The envelope makes each note die away |
| Make it hold | Sustain up | The envelope keeps the note going |
| Make it wobble | LFO amount up, then change LFO speed | A modulator moves the filter for you |
| Make it slide | Glide up | The pitch travels between notes |

### The oscillator: the raw colour

The **oscillator** makes the raw wave. Its shape is the colour of the sound, before anything
else happens.

![Four basic shapes](figures/osc-shapes.svg)

- A **sine wave** is smooth and pure. Great for deep sub bass and soft whistles.
- A **triangle wave** is soft and hollow, like a flute or a gentle bass.
- A **square wave** sounds hollow and woody, and very "video game". Its cousin, the pulse,
  gets thinner and nasal as the shape narrows.
- A **saw wave** is buzzy, bright and bold. It is the classic sound for leads, pads and big
  basses, because it is packed with harmonics for a filter to carve.

Polymer starts on an oscillator called *Union*, which blends saw, pulse and triangle with a
little analog-style drift. You can switch to a plain Sine, Triangle, Pulse or Sawtooth, or
to the fancier Phase-1, Swarm and Bite.

Next to the oscillator are two helpers:

- The **sub oscillator** adds a simple wave one or two octaves lower. It adds weight under
  the main sound.
- **Noise** adds a hiss. A little gives breath and air; a lot gives you wind, risers and
  snare-like crunch.

!!! flavor "Pick your raw colour"
    - Want *warm and round*? Start with triangle or sine.
    - Want *bright and cutting*? Saw.
    - Want *retro and hollow*? Square.
    - Want *fat and wide*? Swarm, which stacks several detuned saws at once.

### The filter: the tone knob

A **filter** removes part of the sound. The most useful one is the **low-pass filter**: it
lets the lows pass and cuts the highs. Polymer starts on *Low-pass MG*, a warm, classic
style low-pass.

The big knob is the **cutoff**: where the filter starts cutting.

- Turn the cutoff *down* and the sound gets darker, softer and further away.
- Turn it *up* and the sound gets brighter, buzzier and closer.

![A low-pass filter sanding off the edges](figures/filter.svg)

**Resonance** boosts the sound right at the cutoff point. A little adds a vocal, singing
edge. A lot adds a whistling squelch, the sound of acid bass.

!!! flavor "Filter moves you will hear everywhere"
    - *The build-up:* slowly open the cutoff over eight bars. Instant tension.
    - *The underwater drop:* close the cutoff right down for a bar, then snap it open.
    - *The acid squelch:* high resonance, cutoff moving up and down. Wet and rubbery.
    - *Drive* (the small knob in the filter) adds grit and warmth as you push it.

### The envelope: how a note starts and ends

An **envelope** shapes how something changes over the life of a note. Polymer's main
envelope controls volume and has four stages, called **ADSR**:

- **Attack**: how fast the sound fades in after you press the key. Short = punchy click,
  long = slow swell.
- **Decay**: how fast it falls after the first peak.
- **Sustain**: the level it holds at while you keep holding the key.
- **Release**: how long it takes to fade out after you let go.

![ADSR and two example shapes](figures/adsr.svg)

Polymer also has a second envelope next to the filter, the **FEG** (filter envelope). It
opens and closes the filter on every note. Its *Cutoff Modulation Amount* knob sets how far.
A quick filter envelope on a bass gives it a "wow" or "bow" on every note.

!!! flavor "Envelope recipes"
    - *Pluck:* attack 0, short decay, sustain 0, short release. Snappy and percussive.
    - *Pad:* slow attack, high sustain, long release. A soft cloud.
    - *Punchy bass:* attack 0, medium decay, medium sustain, short release. Tight and
      bouncy.
    - *Swell:* very slow attack. The note sneaks in like a breath.

### Movement: modulators, detune and glide

A sound that never changes gets boring. Synths add movement in three main ways.

A **modulator** is an invisible hand that turns a knob for you. The most common one is the
**LFO** (low-frequency oscillator): a slow wave that moves a knob up and down, over and over.

![An LFO moving the volume](figures/lfo.svg)

- LFO on the *cutoff*: a wah-wah, wobble or slow sweep.
- LFO on the *volume*: a pulsing tremolo.
- LFO on the *pitch*: a gentle vibrato. Polymer already has a Vibrato modulator for this,
  in the slot on its left.

**Detune** plays copies of the sound slightly out of tune with each other. They shimmer and
beat against each other, which makes the sound wider and fatter.

![One voice vs three detuned voices](figures/unison.svg)

**Glide** (also called portamento) makes the pitch slide from one note to the next instead
of jumping. It is the secret of rubbery 80s and acid basslines.

### Choosing sounds

A **preset** is a saved sound: every knob in a device, set by someone and given a name.
Polymer alone comes with about 200 of them. That is a lot of choice, so you need a way to
pick quickly.

Start with the part's job. Every sound in a track has a **sound role**: it lives at the
bottom, in the middle or on top.

![Three lanes: bottom, middle and top](figures/sound-roles.svg)

- *Bottom:* bass and kick. Their job is weight and groove.
- *Middle:* chords, pads, keys and the snare. Their job is harmony and colour.
- *Top:* leads, plucks, bells and hats. Their job is sparkle and the hook people hum.

That is why a bass, a pad, a pluck and a lead are built so differently:

- A *bass* carries weight, so it is low, dark and tight. Nothing fancy gets in the kick's way.
- A **pad** fills the background, so it fades in slowly, holds on and stays soft.
- A *pluck* adds rhythm, so it starts at once and disappears, leaving gaps.
- A **lead** must be noticed, so it is bright, high and often slides between notes.

Hear all four: they are the ready-made shapes under the little synth above.

Then ask three quick questions about each sound:

- *How low or high does it play?* A bass preset played high sounds thin. A pad played
  low turns to mud.
- *Short or long?* Short sounds (plucks, stabs) leave gaps and feel bouncy. Long sounds
  (pads, drones) fill space and feel smooth.
- *Bright or dark?* Bright sounds step forward. Dark sounds sit back.

The secret is contrast. If your chords are a long, soft pad, make the lead short and
bright. Two sounds that are both long, bright and in the middle will fight.

Always choose with the loop playing. A preset that sounds huge on its own can swamp
everything else. A preset that sounds plain alone often sits perfectly in the mix.

!!! flavor "Same notes, different mood"
    Keep your chord clip and swap only the preset:

    - *Electric Piano:* warm and laid back. Lo-fi, soul, late night.
    - *Pad:* dreamy and wide. Ambient, synthwave, film.
    - *Plucks:* bouncy and bright. House, pop, tropical.
    - *Bell:* sparkly and cold. Trap melodies, music-box moods.
    - *Organ:* churchy or groovy. Gospel chords, old-school house.

## Walkthrough

**What you will build:** a sound of your own from Polymer's plain default patch, then a pluck
and a bass for the loop you wrote in module 04. Along the way you will turn every main knob
in the order the sound flows through the synth: wave, then filter, then envelope, then
movement.

Keep one long note playing the whole time. Synth sound design is about hearing a change the
moment you make it, so never tweak in silence.

### 1. Start from scratch

Presets are someone else's finished recipe. Starting from the plain default lets you hear
what each ingredient adds, one at a time.

1. Create a new project. Rename the instrument track `Synth`.
2. Show :bw-device-panel:, click :bw-add-device:, type `Polymer`, select **Polymer** itself (not
   a preset) and press **Enter**.
3. Make a one-bar clip with a few long notes around C3, or play the :bw-keyboard:, and loop
   it while you work.

*You should hear:* a fairly plain, slightly dark synth tone. That is your blank canvas.

### 2. Change the oscillator

The oscillator is the raw material. Everything after it can only shape what is already
there, so choosing a bright wave or a soft wave is the biggest decision you make.

1. Click the name at the top of the oscillator section (it says **Union**). A menu of
   oscillators opens.
2. Choose **Sawtooth**. Listen: buzzy and bright.
3. Try **Sine**, **Triangle** and **Pulse**. Then go back to Sawtooth.
4. Turn the **Shape** knob slowly. The sound changes colour without changing pitch.

*Listen for:* the same colours you heard on the Test Tone in module 02. Sine is pure,
triangle soft, pulse hollow, saw buzzy. Saw has the most harmonics, which gives the filter in
the next step the most to work with.

### 3. Filter it

The filter is the tone knob that makes synths sound alive. Most of the movement you hear in
electronic music, the build-ups and the squelches, is someone turning this one knob.

1. Turn the big cutoff knob in the filter section all the way down, then slowly up. Hear the
   sound go from muffled to bright.
2. Set it about halfway. Turn up the **Resonance** knob next to it. Then sweep the cutoff
   again. Hear the squelch.
3. Turn resonance back down a little so it is not piercing.

*Listen for:* closed, the sound is like music through a wall. Open, it is right in your face.
With resonance up, the sweep starts to "talk", almost like a voice saying "wow".

*Careful:* high resonance can whistle loudly at some cutoff positions. Keep your volume
moderate while you explore.

### 4. Shape the envelope

The envelope decides how each note is *played*: struck, bowed, plucked or swelled. The same
saw wave becomes a pad, a pluck or a stab just from these four knobs.

1. In the amp **ADSR** section on the right, turn **A** (attack) up. The notes now fade in.
2. Turn it back to zero, then turn **S** (sustain) all the way down and **D** (decay) to
   about a quarter. You have a pluck.
3. Turn **R** (release) up. Each note now leaves a tail when you let go.

*Listen for:* with a slow attack, notes arrive late and soft, which suits pads but feels
sluggish on rhythm parts. With sustain at zero, each note dies away even while you hold the
key: that is the "pling" of a pluck.

### 5. Add an LFO

An LFO is an invisible hand turning a knob for you, over and over. It is how a static sound
starts to breathe or wobble without you touching anything.

1. Click the **+** in the empty modulator slot on Polymer's left edge. The Modulators browser
   opens. Choose **LFO** and click **OK**.
2. Click the small arrow at the bottom of the new LFO slot. It lights up: you are now
   mapping.
3. Drag the filter's cutoff knob up a little. A coloured ring appears around it: that is how
   far the LFO will move it.
4. Click the arrow again to finish. Play a long note: the cutoff now sweeps by itself.
5. Click the LFO slot to see its controls. Turn its rate up for a fast wobble, down for a
   slow sweep.

*Listen for:* a slow LFO feels like breathing; a fast one feels like a wobble or a growl.
A small ring gives a gentle movement, a big ring a dramatic one.

*If nothing moves:* check that the cutoff is not already fully open. The LFO cannot push it
higher than the top, so start with the cutoff around the middle.

### 6. Make four classic sounds

Now put it all together. Each recipe below is just a different choice at each of the steps
you have already taken. Use the default Polymer each time (add a fresh one, or undo your
changes).

| Sound | Oscillator | Filter | Amp envelope | Extra |
|-------|-----------|--------|--------------|-------|
| **Deep bass** | Sine or Triangle, Sub up | Cutoff low | A 0, S high, R short | Play around C1 to C2 |
| **Acid bass** | Sawtooth | Cutoff low, Resonance high | A 0, D short, S low | Glide up, FEG amount up |
| **Soft pad** | Union or Swarm | Cutoff halfway | A slow, S high, R long | LFO slowly on cutoff |
| **Pluck** | Sawtooth or Pulse | Cutoff mid, FEG amount up | A 0, D short, S 0 | Add Reverb after it |

Work through one recipe in order, listening after each change:

1. *Oscillator:* pick the wave. Does the raw sound already have the right colour?
2. *Filter:* set the cutoff. Darker sounds sit further back; brighter ones step forward.
3. *Envelope:* set A, D, S and R. Play a short note and a long note to check both.
4. *Extras:* add glide, an LFO or the filter envelope only at the end, once the basic sound
   works.

**Checkpoint:** open your `Module 04 Loop` and replace the bass preset with your own deep or
acid bass, and the keys with your own pluck or pad. Save it as `Module 05 Loop`. The loop now
uses sounds you built yourself.

!!! play "Play around"
    - **The filter sweep.** On a long saw chord, record yourself turning the cutoff from
      closed to open over four bars.
    - **Sub check.** Turn the Sub knob up on a bass and listen on headphones. Feel the weight
      appear.
    - **Noise breath.** Add a touch of Noise to a pad. It suddenly sounds more like air and
      less like a machine.
    - **Glide line.** Turn Glide up and draw overlapping notes in a bass clip. The pitch
      slides between them.
    - **Wobble speed.** Map an LFO to cutoff and try very slow (one sweep per bar) and fast
      (a buzzy wobble). Same sound, totally different mood.
    - **Swarm it.** Switch the oscillator to Swarm on a chord. Instant trance pad.

### 7. Choose sounds for your loop

You do not have to build every sound from scratch. Pros start from presets all the time.
The skill is picking one fast and making it fit. In this step you choose a pad and a lead
for your loop, using the browser while the music plays.

1. Open your `Module 05 Loop` and press **Play**. Leave it looping for this whole step.
2. Add an instrument track for the part you are choosing. Name it `Pad`.
3. Show :bw-device-panel: and click :bw-add-device:. The Pop-up Browser opens.
4. Type `Polymer`. In the categories on the left, click **Pad**.
5. Click a preset name. Check that **Live Preview** at the bottom right is ticked: the
   preset loads at once, so you can hear it in the next loop round.
6. Press the **Down** arrow key to step to the next preset. Each one loads as you go. Read
   the short description on the right: it often tells you what the sound is for.
7. When one fits, click **OK**. To give up and keep what you had, click **Cancel**.

![The Pop-up Browser with Live Preview on: the selected preset is already in the device below](images/02-live-preview.png)

*Listen for:* does the pad fill the gap between bass and melody, or does it bury them?
A pad that hides your chords' rhythm is too loud or too long. Try one with a softer attack
or a darker tone.

Now tweak instead of browsing forever:

1. Look at the left of the loaded preset. Under **Perform** there are eight big knobs.
   The sound designer picked these as the most useful moves for this sound, such as
   *Cutoff*, *Attack* and *Release* on Glass Pad.
2. Turn each one slowly while the loop plays. Keep the moves that help.
3. Changed your mind later? Click the preset's name at the top left of the device. The
   browser opens again on the same list, ready to swap.

Repeat for the lead: a new track named `Lead`, category **Lead**. Pick something that
contrasts with the pad: if the pad is long and soft, choose a short, bright lead.

*If a preset is silent or odd:* some presets react to the mod wheel or to how hard you
play. Try another one, or play a long note in the middle of the keyboard.

**Checkpoint:** your loop has a bass, chords, a pad and a lead, and each one sits in its
own lane: bottom, middle or top. You chose each preset in three tries or fewer. Save it.

## Course track

So far your song borrows all its sounds. Now you make two of them yourself, give a third a
twist, and add a new part: a **pad**, a long, soft sound that fills the background.

The notes stay exactly as they are. *Reminder:* notes are only instructions, so you can swap
the sound and keep the tune.

Hear the plan first. This is a browser version of the song, so your Bitwig sounds will differ a
little:

:demo-track-sounds:

### Build your own bass

This bass has one job: a short, round push between the kicks.

1. Open `My Track v04`. Choose **Save as...** straight away and name the copy `My Track v05`.
2. Click the `Bass` header and show :bw-device-panel:. Click the preset's device and press
   **Delete**. The notes stay on the track.
3. Click :bw-add-device:, type `Polymer`, select **Polymer** itself (not a preset) and press
   **Enter**.
4. Press **Space** and let the loop play while you set these, one at a time:

    | Section | Setting | What it does to the sound |
    |---|---|---|
    | Oscillator | **Sawtooth** (click the name **Union** to change it) | Gives the filter plenty to carve |
    | Sub | Up to about halfway | Adds weight underneath |
    | Filter cutoff | About a quarter of the way up | Rounds it off and keeps it dark |
    | Amp ADSR | **A** 0, **D** short, **S** about half, **R** short | Starts at once and gets out of the way |

![Polymer's sections, left to right: work through them in this order](images/01-polymer-sections.png)

*Exact values, if you want them:* hold **Ctrl** and click a knob to type a value. The envelope
times are in seconds, so type the unit: `150 ms`, not `150`. Typing a bare `150` asks for 150
seconds and the knob jumps to its maximum. For this bass, try cutoff `200 Hz`, D `150 ms`, S
`50 %` and R `60 ms`.

*Listen for:* "boom, *bup*, boom, *bup*". The bass should stop before the next kick arrives. If
the notes smear together, turn **R** down.

*If you cannot hear it on small speakers:* open the cutoff a little. The brighter part of the
sound is what small speakers can play.

### Build your own pluck

The melody needs a sound that steps forward, then leaves a gap. That is a pluck.

1. On the `Melody` track, delete the preset's device and add a plain **Polymer**, as you did
   for the bass.
2. Set the oscillator to **Sawtooth** and the cutoff to about halfway.
3. In the amp **ADSR**, set **A** to 0, **D** short, **S** to 0 and **R** short.
4. Turn up the filter envelope's *Cutoff Modulation Amount* a little. It is the lowest of the
   three small knobs left of the big cutoff knob, and it already starts a little way up. Each note now starts
   bright and closes quickly, like a plucked string.

*Listen for:* the long notes at the end of each phrase now fade by themselves. That is fine. The
gap is where echoes will go in module 08.

### Tweak the chords

Not every sound needs building. Keep **Cosy Sofa Keys** and make it yours with two moves.

1. Click the `Chords` header. Find the eight **Perform** knobs on the left of the preset.
2. Turn each one slowly while the loop plays. Leave two of them somewhere new.
3. Aim for *darker*. The melody is the star now, so the chords should sit behind it.

### Add the pad

The pad plays the same chords as the keys, one octave higher and much softer. You copy the
notes, so there is nothing to draw.

1. Press **Ctrl+T** to add an instrument track, then **Ctrl+R** to rename it `Pad`. Drag it
   below `Melody` if it lands somewhere else.
2. Add **Polymer** from the category **Pad**. Try the preset **Glass Pad**.
3. Click the Chords clip in the Arranger and press **Ctrl+C**.
4. Click the Pad track's empty lane at bar 1 and press **Ctrl+V**.
5. Double-click the new clip to open it. Press **Ctrl+A**, then **Up** 12 times. That is one
   octave.
6. Lower the Pad's volume slider until you only *just* notice it.

![The pad's notes: the same four chords, one octave higher](../10-genre-tracks/images/30-synthwave-pad.png)

*Check:* the first chord is now A3, C4 and E4. Click a note and read **Key** in the Inspector.

*Listen for:* mute the Pad with **M**, then bring it back. The song should feel bigger with it,
as if the walls moved outward. If the melody gets harder to follow, the pad is too loud or too
bright.

![Your course track after module 05: five parts, with your own bass and pluck](images/03-course-track-pad.png)

!!! flavor "Why five sounds do not fight"
    The bass is *low and short*. The chords are *middle and soft*. The pluck is *high and
    short*. The pad is *high and long*, but dark and quiet. Every pair differs in at least one
    way, so your ear can tell them apart.

### Save a version

You named this copy `My Track v05` at the start, so press **Ctrl+S**.

??? note "Catch-up: start the course track here"
    Follow the catch-up box in module 04. Then:

    - *Bass:* replace the preset with a plain Polymer. Sawtooth, Sub at half, cutoff at a
      quarter, A 0, D short, S half, R short.
    - *Melody:* replace the preset with a plain Polymer. Sawtooth, cutoff at half, A 0, D short,
      S 0, R short, a little filter envelope.
    - *Pad:* a new instrument track with Polymer's Glass Pad. Copy the chords clip to bar 1 and
      move every note up 12 semitones.

    In a hurry? Keep the module 04 presets and add only the pad. Every later module still works.
    Choose **Save as...** and name it `My Track v05`.

## Common mistakes

- **Huge resonance at high volume.** Resonance can whistle loudly. Turn it up slowly and keep
  your speakers sensible.
- **Everything bright.** If every synth has the cutoff wide open, the mix gets harsh. Darken
  the parts that are not the star.
- **Release too long on bass.** Long tails on bass notes blur into each other and muddy the
  low end. Keep bass release short.
- **Slow attack on rhythmic parts.** A slow attack makes plucks and basses lag behind the
  beat. Keep attack near zero for anything that needs to hit on time.
- **Changing ten things at once.** Move one knob, listen, then move the next.
- **Browsing forever.** Scrolling through 200 presets is not making music. Give each part
  three tries, pick the best, then tweak its eight Perform knobs.
- **Choosing sounds in silence.** A preset that wows you alone may not fit the loop. Always
  choose with the music playing.

## Recap

- The oscillator sets the raw colour: sine is pure, triangle soft, square hollow, saw buzzy.
- A low-pass filter's cutoff makes the sound darker or brighter; resonance adds squelch.
- The ADSR envelope decides how a note starts, holds and fades: plucks, pads and punchy
  basses are just different envelope shapes.
- Modulators such as an LFO, plus detune and glide, add movement and width.
- Choose presets by their job (bottom, middle or top) with the loop playing, and make
  neighbouring sounds contrast.
