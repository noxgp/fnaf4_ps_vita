# FNaF 4 for PS Vita

An unofficial PS Vita port of **Five Nights at Freddy's 4** (Android version 2.0.4).

This is not an emulator. It is a Clickteam Fusion runtime written from scratch in C++ (the same engine as the [FNaF 3 Vita port](https://github.com/noxgp/fnaf3_ps_vita)), loading the original game data from the Android APK. Rendering uses SDL2 on the Vita GPU, audio a custom mixer.

**This repository contains no game files.** You need your own legally obtained copy of the FNaF 4 Android APK.

## Features

- Nights, Fredbear minigames, Plushtrap, Extras and Options
- Physical buttons for everything, touch still works
- **Vita Options** page (Options → Vita Options): minigame joystick on/off, night touch hints on/off, right-stick cursor, CRT filter, menu sounds, port credit, loading icon
- Pause menu (START during a night or a minigame)
- Saves to `ux0:data/fnaf4/`

## Controls (night)

| Button | Action |
|---|---|
| D-pad left / right, L / R | look left / right, turn to a door |
| ✕ / up | run to the door or closet in front of you |
| ✕ / down (at a door, closet or bed) | go back |
| down (in the middle of the room) | turn to the bed |
| □ (hold) | flashlight |
| ○ (hold) | hold the door / closet shut |
| START | pause |

Plushtrap: ✕ or □ = flashlight. Fredbear talking: ✕ / ○ to go on.

## Install

> **No computer?** You can do everything with an Android phone: see [PHONE-INSTALL.md](PHONE-INSTALL.md).

1. Download `FNaF4_Vita_vX.X_release.vpk` and `fnaf4_data_tool.zip` from [Releases](https://github.com/noxgp/fnaf4_ps_vita/releases).
2. Install the VPK with VitaShell.
3. Make the game data from your own APK (below) and copy the `fnaf4_data/game` folder to `ux0:data/fnaf4/game/`.
4. Start the game from the LiveArea.

Saves go to `ux0:data/fnaf4/`. Updating the port only needs the new VPK; the data folder stays.

## Making the game data (Windows / Mac / Linux / Android)

The data tool (`tools/`, or `fnaf4_data_tool.zip` from the release) turns your own FNaF 4 Android APK (version 2.0.4) into the files the port loads. Needs Python 3.8+.

**Windows / Mac / Linux**
```
pip install numpy Pillow soundfile          # Windows: py -m pip install ...
python3 build_data.py Five_Nights_At_Freddy_S_4_2_0_4.apk     # Windows: py build_data.py ...
```

**Android (Termux, from F-Droid)**
```
pkg install python python-numpy python-pillow ffmpeg
termux-setup-storage
cd ~/storage/downloads/fnaf4_data_tool
python build_data.py ~/storage/downloads/Five_Nights_At_Freddy_S_4_2_0_4.apk
```
(soundfile has no Termux build; ffmpeg encodes the sounds instead.)

**iPhone / iPad** – not supported (no reliable Python with numpy + Pillow + an Ogg encoder); use a computer or an Android phone.

Then copy the resulting `fnaf4_data/game` folder to `ux0:data/fnaf4/game/` on the Vita (VitaShell FTP / USB) and start the game.

## Changelog

**v1.0.2 (Update 3)**
- Minigames: the blue grid floors (and other tiled backgrounds) are drawn again, they were black
- CRT filter retuned: plain scanlines and soft tube edges, no vertical grille
- Pause menu in the FNaF 4 style (serif type, the title screen's red >> marker)
- Fewer stutters the first times you close a door or turn around in a night: doors, hallways, closet and bed are loaded first

**v1.0.1 (Update 2)**
- Minigames: the CRT filter (Options → Vita Options) now only covers the minigames themselves (it used to show up on the loading screens instead) and is much stronger: denser scanlines, aperture grille, darker tube edges
- Minigames: the talk text is written out letter by letter
- Fonts closer to the original: Times New Roman text uses Liberation Serif, the "LCD Solid" captions use a pixel font (VT323); both are under the SIL Open Font License
- Version shown on the title screen: V 1.0.1

**v1.0.0 (Update 1)**
- First release

## Building

Needs VitaSDK (hardfp) and SDL2 for Vita with `patches/sdl2-vita-rgba4444.patch`.

```
python3 tools/build_data.py <FNaF4.apk> fnaf4_data      # extract the game data from your APK
make -f Makefile.vita                                   # engine-only VPK
make -f Makefile.vita DATA=fnaf4_data/game              # personal VPK with your data (never share it)
```

Desktop debug build: `make fnaf4`.

## Credits

Ported to PS Vita by Nox. Five Nights at Freddy's 4 © Scott Cawthon. Not affiliated with or endorsed by Scott Cawthon or Clickteam.
