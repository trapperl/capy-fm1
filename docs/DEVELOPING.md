# Developing Capy

For people who want to change the firmware. To install Capy as it is, see the [README](../README.md#install).

Capy is built on [Dinghy](https://github.com/zvenson/dinghy), which carries
[Felucca](https://github.com/hugelton/Felucca)'s platform: the updater, the USB rescue, USB-MIDI and USB audio.
The instrument itself is one file, [firmware/src/capy.c](../firmware/src/capy.c). The platform's calls are in
[API.md](API.md), the chip's rules in [RULES.md](RULES.md).

## Build the firmware

This needs Linux on x86-64 (WSL on Windows works), Python 3, JieLi's toolchain and its AC79 SDK. In a terminal:

```sh
git clone https://github.com/trapperl/capy-fm1.git
cd capy-fm1
pip3 install Pillow mido python-rtmidi
tools/get_toolchain.sh
git clone --depth 1 --branch AC79NN_SDK_V1.2.1_2023-12-13 \
    https://gitee.com/Jieli-Tech/fw-AC79_AIoT_SDK.git ~/fw-AC79_AIoT_SDK
./build.sh
```

`./build.sh --theme dino` builds the dinosaurs instead, as `build/dino.fwsc`: the same `capy.c` compiled with
`-DDINO=1`, which swaps the pictures and the twelve calls and nothing else. `--theme robo` does the same with robots
(`-DROBO=1`, `build/robo.fwsc`). `THEME=dino` or `THEME=robo` in front of the two test tools below runs them on that build.

The result is `build/capy.fwsc`. Install it as the README describes, with `build/capy.fwsc` in place of
`capy.fwsc`. The `capy.fwsc` at the top of the repository is the package built from the code beside it.

The [web installer](https://trapperl.github.io/capy-fm1/) can install it too: "Install a file from this computer".

## The web installer

[web/](../web) is the page, [tools/make_site.py](../tools/make_site.py) puts it together with the three packages at the
top of the repository, and [pages.yml](../.github/workflows/pages.yml) publishes it on GitHub Pages. To give everyone
a new version, build it with the next number, put all three packages at the top of the repository, and push to `main`:

```sh
./build.sh --release 0.8 && cp build/capy-0.8.fwsc capy.fwsc
./build.sh --theme dino --release 0.8 && cp build/dino-0.8.fwsc dino.fwsc
./build.sh --theme robo --release 0.8 && cp build/robo-0.8.fwsc robo.fwsc
```

If a control does something else now, change its words in
[tools/make_controls.py](../tools/make_controls.py) and run it: it draws the picture of the controls.

The FM-1 shows the number when it starts, and the page reads it from the package. To try the page here:

```sh
python3 tools/make_site.py
python3 -m http.server -d build/site
```

Then open <http://localhost:8000> in Chrome or Edge. `node tests/web_test.mjs` runs its updater against a simulated
FM-1.

## Test a change without an FM-1

There is no way to play Capy on a computer. There is a test tool: it compiles `capy.c` for the computer, feeds it a
script of key and button presses, and saves the sound and pictures of the screen, so a change can be checked
before it goes onto an FM-1.

```sh
tests/run_host.sh tests/scripts/tour.txt
```

This needs a C compiler and Python 3 with Pillow. The files appear in `build/host/`: `capy.wav` is the sound, and
each `capy-<milliseconds>.png` is the screen at a moment the script asked for one.

A script is plain text with one event on a line: the time in milliseconds, then what happens. For example
`900 keys 0x80` holds middle C from 900 ms on, `1200 keys 0` lets go, and `1500 shot` saves the screen. The
scripts are in [tests/scripts](../tests/scripts); `tour.txt` begins with the numbers of the buttons and knobs.

A second tool checks the games themselves:

```sh
tests/run_bot.sh
```

It plays every game with a player that knows the answers ([tests/bot.c](../tests/bot.c)) and fails if a game does
not reach its top level or stops asking. Then it runs eight sessions of random keys, buttons and knobs
([tests/stress.py](../tests/stress.py)) and fails if one crashes. Run it after changing a game.
