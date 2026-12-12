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
