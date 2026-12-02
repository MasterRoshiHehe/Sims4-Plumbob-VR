# Sims Forever (experimental, not in the download)

A fun side experiment: a computer in the game plays your real Sims 1 on its screen. It is **not part of the
released mod**, because to do it the mod launches Sims 1, loads a helper DLL into it and captures your keyboard and
mouse while Sims 1 is on screen. Those are legitimate here, but they look exactly like what malware does, so they
are left out of the download. Everything is in this repo (`src/simsforever*`, `src/simsforever/`,
`scriptmod/sims4vr/simsforever.py`) so you can read it first.

Needs: your own copy of Sims 1 that runs on your PC, a Linux/WSL shell or MSYS2 with `mingw-w64` (x86_64 and i686),
`cmake`, and Python 3.7 (see `tools/setup-toolchain.sh`).

1. Clone this repo and run `bash tools/setup-toolchain.sh`.
2. Build a developer build with Sims Forever compiled in: `bash tools/release.sh` (no `--public`). This builds
   `sims4vr.dll` plus `sf_launch.exe` and `sf_hook.dll` (`tools/build_simsforever.sh`).
3. Copy `sims4vr.dll`, `sf_launch.exe` and `sf_hook.dll` from `release/vX.Y.Z/sims4vr/` into your mod folder.
4. In `sims4vr.ini` set `[simsforever] on = 1` and `sims1_path = C:\path\to\Sims.exe`.
5. Windowed mode is required (`sims1_args = -w`).

While Sims 1 is shown, your real mouse and keyboard go to it (Windows-wide keyboard hook). Leaving the computer or
closing the game gives them back. Public builds refuse to combine with this (`-DS4VR_SIMS_FOREVER=ON` plus
`-DS4VR_PUBLIC=ON` stops the build).
