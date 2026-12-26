# Capy

**A first real instrument for a child of five to seven, on the M-VAVE FM-1.**

Capy replaces the FM-1's firmware with a small keyboard instrument made for a young child:

- **Nine instruments with their real names:** piano, organ, bells, guitar, bass, strings, brass, flute and a drum
  kit. The screen names every note and chord played, so what a child learns here is true at any piano.
- **Twelve animals on the keys:** a frog, a duck, a cow, an owl, a cat and more, each with its call, its picture
  and its name.
- **A band the child leads.** It starts with its drums alone. One low key picks the chord, and the bass and the
  chords follow.
- **Ten games that don't run out.** They make their questions up, get a little harder after five right answers
  and remember their level. A wrong answer takes nothing away, and in DUET there are no wrong notes at all.
- **A recorder that loops,** in layers, with any instrument.
- **A pond of capybaras** as the home screen. It grows with what the child has learned: babies, a yuzu tree,
  fireflies and snow.

<p>
<img src="docs/screen-hello.png" width="160" alt="The pond: a wren sings on the capybara's back, two babies and a yuzu tree on the grass, three in the water">
<img src="docs/screen-chord.png" width="160" alt="Playing: C, E and G held; the screen says C MAJOR, the keys carry their letters, the knobs read ECHO LENGTH WOBBLE TONE">
<img src="docs/screen-band.png" width="160" alt="The band: POP on the chord C; the keys that lead it are marked orange, the keys that fit blue">
<img src="docs/screen-drums.png" width="160" alt="DRUMS: the key G is the HIGH TOM">
<img src="docs/screen-animals.png" width="160" alt="ANIMALS: the key D is the DUCK">
<img src="docs/screen-find.png" width="160" alt="FIND IT: find the note E">
<img src="docs/screen-chords.png" width="160" alt="CHORDS: hold the three notes of G MAJOR">
<img src="docs/screen-tap.png" width="160" alt="TAP IT: a rhythm as eight boxes">
<img src="docs/screen-join.png" width="160" alt="JOIN IN: your turn, the next key is green">
<img src="docs/screen-guess.png" width="160" alt="GUESS IT: which key was it, C or G?">
<img src="docs/screen-drumit.png" width="160" alt="DRUM IT: a beat of two kicks and a snare">
<img src="docs/screen-duet.png" width="160" alt="DUET: your turn, any keys you like, no wrong notes here">
<img src="docs/screen-night.png" width="160" alt="The pond at night, with a moon and fireflies">
<img src="docs/screen-snow.png" width="160" alt="The pond in the snow, with snow on the yuzu tree">
<img src="docs/pond.gif" width="160" alt="The pond and its scenes">
</p>

A capybara and her baby sit beside the instrument's name. The capybara sings when notes sound, nods to the band,
blinks, and gets a yuzu on her head for a chord or a right answer. A right answer also makes the lights under the
keys glow once. HOME (and switching on) shows their pond, which stays until the child plays or picks something. The pond also
comes back, with the capybara asleep, when nothing has been touched for two minutes.
Little scenes play there one after the other (a baby jumps into the water, rides on her mother's back, a wren
lands and sings, the mother dozes off, yuzus drop in for a bath), and OCT- and OCT+ step through them.

The pond grows with the levels gained in the games. Every three levels another baby moves in, up to five. With
every level the yuzu tree beside them gets a little bigger. After 6 levels there are nights with fireflies, and after 12 it snows.

## Install

Installing firmware is at your own risk. So far this has been done on very few FM-1s: from Windows over another
community firmware, and from the browser, probably over M-VAVE's own.

**From the browser:** open **[trapperl.github.io/capy-fm1](https://trapperl.github.io/capy-fm1/)** in Chrome or Edge on a computer, connect
the FM-1 with a USB **data** cable, switch it on, and press Install. Allow MIDI when the browser asks. Don't unplug
the FM-1 while it writes. After a minute or two it restarts and shows Capy's pond. Updating to a newer version is
the same again.

**Without the browser,** with Python:

1. Download this repository as a [ZIP file](https://github.com/trapperl/capy-fm1/archive/refs/heads/main.zip) and
   unpack it. You get a folder `capy-fm1-main` with the firmware, `capy.fwsc`, and its installer inside.
2. Install [Python 3](https://www.python.org/downloads/). On Windows, tick "Add python.exe to PATH" in its
   installer.
3. Open a terminal in the `capy-fm1-main` folder. On Windows: open the folder in Explorer, type `cmd` in the
   address bar and press Enter.
4. Type this and press Enter. It installs the two Python packages the installer needs:

   ```
   pip install mido python-rtmidi
   ```

5. Connect the FM-1 to the computer with a USB **data** cable and switch it on.
6. Type this and press Enter:

   ```
   python tools/fm1_install.py capy.fwsc
   ```

   It shows which FM-1 it found and asks "Install?". Type `y` and press Enter. Don't unplug the FM-1 while it
   writes. After a minute or two the FM-1 restarts and shows Capy's pond.

If it says "FM-1 not found", check that the cable carries data and that no other program is using the FM-1. The
[manual](docs/MANUAL.md) covers what else can [go wrong](docs/MANUAL.md#if-it-goes-wrong), how to go back to
M-VAVE's firmware, and what to set before handing the FM-1 to a child.

## Playing

![The FM-1 with a line from every control to what it does in Capy; the table below says the same](docs/controls.svg)

| Control | What it does |
| --- | --- |
| Keys | Play notes, up to twelve at once. The screen names what is held: a note's letter, several letters, or the chord ("C MAJOR", "A MINOR", "G7"). |
| **PRESETS** | Picks the instrument: PIANO, ORGAN, BELLS, GUITAR, BASS, STRINGS, BRASS, FLUTE, DRUMS or ANIMALS. DRUMS puts a drum kit on the keys (C kick, D snare, E clap, F and G toms, A hat, B cymbal, the black keys sticks), and the screen names each drum as it is hit. ANIMALS puts an animal on every key (C frog, D duck, E bird, F cow, G owl, A cat, B capybara; on the black keys a cricket, a bee, a dog, a sheep and a chick), and the screen shows its picture and its name. |
| **OCT-**, **OCT+** | An octave lower or higher. |
| **KNOB 1**, **FX** | ECHO. The knob sets how much; FX switches it on and off. |
| **KNOB 2**, **ENV** | LENGTH: how long notes ring. The knob sets how much; ENV switches it on and off. |
| **KNOB 3**, **LFO** | WOBBLE: vibrato. The knob sets how much; LFO switches it on and off. |
| **KNOB 4** | TONE: dark to bright. |
| **GLO** | Switches between the note letters (on the screen's keyboard, and for the keys held) and a picture of the sound's wave. |
| **ARP** | Plays the held keys one after the other, in time. |
| **SEQ** | Each press moves on: CLICK (a metronome), then four bands (POP, BLUES, WALTZ, LULLABY), then off. A band starts with its drums alone. One of the seven lowest white keys (marked orange on the screen) picks a chord, and the bass and the chords play it until another is picked. The screen names the chord, and the keys that fit it glow. |
| **ALGORITHM** | The speed of the click, the band, the arp and the recording (60 to 180 beats a minute). |
| **SELECT** | Picks the band, as SEQ does, forwards or back. In the games it picks the game. |
| **REC** | Records what is played. Press it again and the recording loops. REC while it plays adds a layer, with any instrument. There is one recording, and it is gone after switching off. |
| **PLAY** | Starts and stops the recording. |
| **EDIT** | Tap: remove the last layer. Hold for a second: erase the recording. |
| **SAVE** | Gives the capybara a yuzu. (There is nothing to save: the games remember their levels by themselves.) |
| **SEL** | Opens the games. |
| **HOME** | Back to the start: piano, everything switched off, and the pond. The recording is kept. |
| **MASTER** | Volume. |
| **EDIT held 5 s,** in the games | For grown-ups: clears the progress, so every game starts at level 1 again and one baby is left at the pond. The screen counts down; let go before the end and nothing changes. It can't be undone. |
| **HOME held 3 s** | For grown-ups: QUIET halves the loudness, and stays on after switching off. |

## The games

**SEL** opens the games, **SELECT** picks one, **SEL** again asks for another question, **SEQ** switches a
metronome click on and off, and **HOME** leaves. The instruments, the knobs and the keys work as always.

| Game | How it is played | How it grows |
| --- | --- | --- |
| **TUNES** | The next key of a tune lights green and waits, and the screen says its letter. With each right note a band plays along, at the child's own pace. After the last note Capy plays the whole tune back, with the band, as it goes. | Thirty well-known tunes, one after the other, from Twinkle Twinkle to Pachelbel's Canon. |
| **FIND IT** | The screen shows a letter; the child finds that key. A wrong key is named ("THAT WAS C"), and after two tries the right keys light up. | C D E, then up to G, then all white keys, then the black keys. |
| **COPY ME** | It plays a few notes, to be played back. Each time that goes right, it adds a note. | From 2 notes up to 12, on more keys. |
| **HIGH LOW** | It plays two notes: was the second higher or lower? The answer is OCT+ or OCT-. | From an octave apart down to neighbouring keys. |
| **CHORDS** | The screen names a chord; the child holds its three notes. After a while without them, the keys light up. | C, F and G, then the minor chords, then any key. |
| **JOIN IN** | Drums play. For one bar it plays a short tune over them while the keys light; the next bar is the child's turn, with each key lit as its turn comes. If the tune isn't finished by the end of the bar, it comes round again. | From three notes on the beats to seven on any eighth note. |
| **TAP IT** | A drum plays a rhythm, shown as boxes on the screen, to be tapped back on any key. | From three slow hits to six quick ones. |
| **GUESS IT** | It plays one note without lighting its key. The keys it could be are green; the child plays the one it was. After two wrong keys only the right one stays lit. | Two keys to choose from (C and G), then three, five, seven, and the eight from C to C. |
| **DRUM IT** | The keys become the drum kit. It plays a beat on the kick (C) and the snare (D), shown as boxes on the screen, to be played back on those keys. After two tries each drum's key lights as its turn comes. | From three slow hits on two drums to six quick ones on three, with the clap (E). |
| **DUET** | Capy and the child take turns over a pop band. Capy plays two bars, then the child has four, on any keys. Capy picks its chords to fit what is played, and uses some of the child's notes in its next turn. | It doesn't: there are no wrong notes and no levels. |

## Dino: the same instrument with dinosaurs

`dino.fwsc`, beside `capy.fwsc`, is the same firmware with dinosaurs. The instruments, the band, the recorder and
the ten games are the same. What differs is what is drawn and what the twelve calls are:

- A diplodocus and her baby sit beside the instrument's name, and get a berry for a chord or a right answer.
- DINOS takes the place of ANIMALS: C T rex, D triceratops, E stegosaurus, F ankylosaur, G iguanodon, A a baby in
  its egg, B diplodocus; on the black keys a raptor, a pteranodon, a spinosaurus, a gallimimus and a troodon.
  Nobody has heard a dinosaur, so each call is made up.
- The home screen is their pond, with a volcano behind it. A small pterosaur lands where the wren does.

<p>
<img src="docs/dino-hello.png" width="160" alt="Dino's pond: a small pterosaur sings on the diplodocus's back, a volcano smokes behind">
<img src="docs/dino-trex.png" width="160" alt="DINOS: the key C is the T REX">
<img src="docs/dino-iguanodon.png" width="160" alt="DINOS: the key G is the IGUANODON">
<img src="docs/dino-find.png" width="160" alt="FIND IT, with the diplodocus beside the name">
</p>

Install it the same way: pick Dino on the web page, or use `dino.fwsc` in place of `capy.fwsc`. Capy, Dino and Robo
share what they save, so the games' levels are kept when one is installed over another.

## Robo: the same instrument with robots

`robo.fwsc` is the same again, with robots:

- A robot on four legs and her little one sit beside the instrument's name, and get a battery for a chord or a right
  answer. Her eyes and her mouth are lights.
- ROBOTS takes the place of ANIMALS: C drill bot, D clock bot, E rover, F steam bot, G dance bot, A spring bot,
  B Robo herself; on the black keys a zap bot, a drone, a siren bot, a vacuum bot and a toy bot.
- The home screen is a pool of coolant in front of a city. A radio tower grows there in place of the yuzu tree, a
  small drone lands where the wren does, and the levels bring shooting stars in place of the fireflies, and a rain
  of sparks in place of the snow.

<p>
<img src="docs/robo-hello.png" width="160" alt="Robo's home screen: a drone sings on the robot's back, little robots float in the pool, a radio tower and a city behind">
<img src="docs/robo-stars.png" width="160" alt="The same at night: a satellite and a shooting star">
<img src="docs/robo-sparks.png" width="160" alt="The same in a rain of coloured sparks">
<img src="docs/robo-clock.png" width="160" alt="ROBOTS: the key D is the CLOCK BOT">
</p>

Install it the same way: pick Robo on the web page, or use `robo.fwsc`.

## Changing Capy

Capy is open source. The whole instrument is one C file, [firmware/src/capy.c](firmware/src/capy.c), built on
[Dinghy](https://github.com/zvenson/dinghy) and [Felucca](https://github.com/hugelton/Felucca). How to build the
firmware yourself is in [docs/DEVELOPING.md](docs/DEVELOPING.md).

## Licence

GPL-3.0-only, as Dinghy and Felucca. Credits and third-party parts: [LICENSING.md](LICENSING.md).

M-VAVE and FM-1 are trademarks of their owners. Capy is independent of M-VAVE, Hügelton Instruments and Dinghy.
