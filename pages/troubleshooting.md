# Troubleshooting

Something is not working? You did not break it. Nearly every problem here is one hidden switch.
Work down the list and stop as soon as it is fixed.

Pictures and names are from **Bitwig Studio 5.2.7, 8-Track**. If your version is different, some
things may have moved.

Two habits solve half of all problems:

- **Undo.** Press **Ctrl+Z**, more than once if you need to.
- **Hover.** Point at a button and read the bottom of the window. Bitwig tells you what it does.

## I cannot hear anything

Start by looking at the meters. They tell you *where* the sound stops.

1. **Press Space. Does the vertical line move?** If not, nothing is playing.
2. **Does the track's meter move?** If yes, jump to step 6.
3. **Is there an instrument on the track?** Click the track's name and press **D**. If the Device
   panel is empty, the notes have nothing to play them. Click :bw-add-device: and pick one.
4. **Is the track muted, or is another track soloed?** Look for a lit **M** on this track, or a lit
   **S** on *any* track. Solo silences everything else.
5. **Is the track's volume up?**

    ![A track header: arm, solo, mute, volume and meter](../modules/01-daw-basics/images/14-track-header.png)

6. **Does the Master track's meter move?** If yes, Bitwig is making sound, and your speakers are the
   problem. If not, check the Master track for mute and volume.
7. **Is the right device chosen?** Click the Bitwig logo at the top of the window, then
   **Settings**, then **Audio**. **Device** must show the speakers or headphones you are using.

    ![The Audio page of the Dashboard](../modules/02-sound-fundamentals/images/01-audio-settings.png)

8. **Is your computer's own volume up,** and are the headphones plugged in?

## I drew notes, but I cannot hear them

1. Check steps 3 to 5 above.
2. **Does the playhead cross the notes?** Click :bw-stop: twice to go back to the start, then play.
3. **Is the track following the Clip Launcher?** If the Arranger row looks greyed out, it is. Click
   the **Switch playback to Arranger Timeline** button at the right end of that track's row.
4. **Are the notes far too low or too high?** A bass sound on very low notes can be impossible to
   hear on a laptop. Select the notes and move them up. Try them around C3.

## My computer keyboard does not play notes

1. Press **Caps Lock**. It turns note playing on and off.
2. Click the name of an *instrument* track that has an instrument on it.
3. It starts very low. Press **X** twice to go up two octaves.

*Shortcuts stopped working?* That is the same switch. Press **Caps Lock** again.

## My drum pattern plays the wrong sound

1. In the editor, click the drum pads icon so each row shows a drum's name.

    ![The drum editor, with a named row for each drum](../modules/03-rhythm-and-drums/images/02-detail-editor-drums.png)

2. Check that your notes sit on the row you want. Drag them up or down if not.
3. *Did you change the kit?* Kits do not all put the same drum on the same row. After a swap, look at
   the names again.

## The boxes in the grid keep changing size

The grid is on **Adaptive**, so it changes as you zoom. Click the grid value at the bottom right of
the editor, turn **Adaptive** off and choose **1/16**.

![The grid panel with Adaptive off](../modules/03-rhythm-and-drums/images/07-grid-panel.png)

## The octave numbers look wrong

Bitwig calls the C in the middle of the piano **C3**. Some other programs, videos and websites call
the same note **C4**. Nothing is broken. If a tutorial made for another program sounds an octave too
high, move everything down 12 keys.

## My recording sounds distorted

1. **Was it too loud when you recorded?** If the meter hit the top, the recording is clipped. Turning
   it down now will not fix it. Turn the *input* down on your microphone or interface and record
   again.
2. **Is it only distorted when everything plays?** Then the master is clipping. Pull all the track
   faders down a little.

    ![A master meter too close to the top](../modules/02-sound-fundamentals/images/04-master-meter.png)

## My recording is silent

1. Click the audio track. Is its **input** (near the bottom of the Inspector) the one your microphone
   is plugged into?
2. Is the track armed? The round button in its header must be red.
3. Does the meter move when you make a noise? If not, your computer may be blocking the microphone.
   Look in its privacy settings.

## Everything sounds different after I changed the tempo

Notes simply play faster or slower. *Recordings* have to be stretched to fit, and a big stretch sounds
odd. Click the recording and find **Mode** in the Inspector. On **Stretch**, it follows the tempo.

![The Mode setting for a piece of audio](../modules/07-audio-and-sampling/images/01-event-inspector.png)

Choose your tempo early, before you record. Small changes later are fine.

## I cannot find an instrument or a drum kit

1. **Is the name right?** Clear the search box and type fewer letters.
2. **Is a filter on?** In the browser, make sure the category on the left says **Any Category**.
3. **Is it installed?** Kits and presets come in packages. Open the Dashboard, go to **Packages** and
   install what you need, such as **Classic Drum Machines**.
4. **Does your edition have it?** 8-Track has fewer devices than the full Bitwig Studio. Videos often
   use the full version. Everything in this course works in 8-Track.

## My audio interface is not in the list

1. Unplug it, plug it in again and restart Bitwig.
2. On **Settings > Audio**, open **Driver model** and try another entry. The devices listed under
   **Device** depend on it.
3. Still missing? Install the driver from the maker's website. Check that your computer itself can
   see the interface.

## I cannot add another track

8-Track allows eight instrument and audio tracks in a project. Bitwig shows a *License Required*
message at the ninth. Delete an empty track, or put two parts on one track.

## A panel disappeared

Look at the small icons along the bottom of the window. Each one shows or hides a panel.

![The footer icons](../modules/01-daw-basics/images/07-footer.png)

- :bw-inspector: on the left (or press **I**).
- :bw-device-panel: at the bottom (or press **D**).
- :bw-detail-editor: for editing notes (or press **E**).
- :bw-browser-panel: on the right.

If the middle of the window looks completely different, click **ARRANGE** at the left of the footer.

## I lost my work, or I am hopelessly lost

- Open the Dashboard and look in **Recent Projects**.
- Open the numbered copy from the last module, such as `My Track v03`.
- Every Course track section has a **Catch-up** box that rebuilds the song up to that point.
