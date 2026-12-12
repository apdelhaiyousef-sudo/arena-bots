# Arena Bots

An audio-only arena shooter for Android. Bots close in on you from all directions and you fight back by ear, using touch gestures on a blank screen. No graphics, no screen reader needed, no network.

The game is written from scratch in NVGT script (AngelScript) for the NonVisual Gaming Toolkit. It is not a port: the bot AI, weapons, rounds, gesture handling and spoken status are all in `Arena Bots.nvgt`.

## Gestures

| Gesture | What it does |
| --- | --- |
| Left half, drag up or down | Walk forward or back |
| Left half, drag left or right | Turn |
| Left half, tap | Speak your status: health, weapon, ammo, nearest bot and where it is |
| Right half, tap | Fire the current weapon |
| Right half, hold | Keep firing while you hold |
| Right half, swipe up or down | Next or previous weapon |
| Two fingers, tap | Reload |
| Two fingers, swipe down | Use a medkit |
| Three fingers, tap | Pause or resume |

Audio is 3D: each bot's shots, footsteps and voice come from its direction, so you can turn toward the sound and fire.

## Weapons

| Weapon | Damage | Range | Rate | Ammo |
| --- | --- | --- | --- | --- |
| Pistol | 20 | 18 | 0.35 s | 12 + 60 reserve |
| Rifle | 14 | 26 | 0.22 s | 30 + 90 reserve |
| Chainsaw | 45 | 3.5 | 1.05 s | 200 |
| Katana | 70 | 3.0 | 1.20 s | melee |

## Bots

| Bot | Health | Speed | Attacks at | Damage |
| --- | --- | --- | --- | --- |
| Rusher | 40 | 3.6 | 1.8 m | 8 |
| Gunner | 55 | 2.1 | 13 m | 9 |
| Heavy | 150 | 1.35 | 2.2 m | 18 |

Round 1 sends rushers. From round 2 the mix includes gunners and heavies. Round N sends 2 + N bots, up to 7 at once. Clearing a round scores 50 and gives a medkit, up to three held. You start with 100 health and two medkits.

## Install

1. Copy `arena-bots-1.0.apk` to the phone and open it. Android will ask to allow installs from that app; allow it and finish the install.
2. Open Arena Bots. It speaks the tutorial the first time and then starts round 1.

Package `com.yousef.arenabots`, version 1.0, minimum Android 9, built for arm64.

## Build from source

You need the NVGT runtime (`nvgt` binary, release `latest` from https://github.com/samtupy/nvgt/releases), Android SDK build-tools 34.0.0, platform android-34 and JDK 17.

```
nvgt -c -p android -q \
  -s build.android_install=0 \
  -s build.product_identifier=com.yousef.arenabots \
  -s build.product_version=1.0 \
  -s build.product_version_code=1 \
  "Arena Bots.nvgt"
```

`BUILD-NOTES.txt` covers the two traps in that path: an aapt2 argument bug in NVGT's Android bundler, and NVGT overwriting the keystore you point it at.

The game also compiles and runs on desktop Linux (`nvgt -c "Arena Bots.nvgt"`), which is how the simulation was tested off-device. `nvgt "Arena Bots.nvgt" -- --selftest` runs a headless check of the fight loop.

## Tested

- Compiles clean for Android and Linux with NVGT 0.90.0 dev.
- Headless simulation (`--selftest`) plays the game logic with no audio device: weapons, reload, heal, round progression, bot damage and death all behave. Ten bots killed across rounds 1 to 3 in one run, ending in a player death, which is the intended difficulty curve.
- The APK is signed with the Elena Voice release key (SHA-256 `9269ec6fc6bb0110bf79c386b006646c7bda5ae0cbb24a1c242cdd896bcca4c0`), verified with `apksigner verify --print-certs`.
- All 14 sound files are inside the APK at `assets/sounds`.

## Not tested

- No Android phone or emulator was available, so touch gestures, on-device audio latency and speech have not been run on a real device. That is the next thing to check.

## Credits

Sound effects come from OpenFPS (MIT) and Zomblind (Apache-2.0), and the runtime is NVGT (zlib licence). See `NOTICE` and `licences/`.
