# Security

This mod hooks a closed-source game, so the code does things that antivirus tools are suspicious of. This page says what
and why. Everything is open source and 100% AI-written (by Claude); read it before you trust it.

## What the public download does
- Loads `sims4vr.dll` into The Sims 4 (the `.ts4script` loads it; there is no fake `d3d11.dll` or other system DLL).
- Hooks the game's own functions (MinHook) and Direct3D 11 to draw to your headset, reads and patches **The Sims 4's own
  memory only**. It never opens, reads or writes another process.
- Writes files only to its own mod folder and its settings/log files, plus a small marker in `%TEMP%` while Discord is muted.
- Network: none by default. No telemetry, no auto-update, no downloads.
- No registry writes, no administrator rights, no running of downloaded code.

## What is NOT in the public download
- **Developer probe** (runs a script file and can write game memory): compiled out (`S4VR_PUBLIC`), off in the ini.
- **Sims Forever** (launches Sims 1, loads a DLL into it, global keyboard/mouse hook): see `SIMS-FOREVER.md`.
- **Linear board** (talks to api.linear.app with your personal key): the author's project-board tool, the only code that
  uses the internet. Compiled out of public builds (the DLL has no network or WinHTTP code).

## Verify a download
Each release has `SHA256SUMS.txt` and a build attestation tying the zip to this repository's tag:
`gh attestation verify sims4vr-X.Y.Z.zip --repo MasterRoshiHehe/Sims4-Plumbob-VR`
The DLL is not code-signed, so Windows SmartScreen / Defender may warn; a first VirusTotal upload commonly shows a few
generic detections for hooking mods. Each release page links its VirusTotal report.

## Report a problem
Open an issue on this repository.
