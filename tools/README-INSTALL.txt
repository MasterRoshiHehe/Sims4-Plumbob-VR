Sims4VR - install (no installer, no scripts, nothing to run)

1. In the game: Options > Game Options > Other: turn on "Enable Custom Content and Mods" and "Script Mods Enabled".
2. Unzip this zip into  Documents\Electronic Arts\The Sims 4\Mods\  so you get  Mods\sims4vr\  (script files must be
   at most 5 folders deep; do not unzip into an extra folder).
3. Make your VR runtime the active OpenXR runtime (Virtual Desktop: choose VDXR). Start the game with the headset connected.
4. Game must be DirectX 11 (main menu shows "DX11").

Uninstall: close the game and delete the Mods\sims4vr folder (and Mods\sims4vr_user.ini if you made settings). Nothing else is changed
on your PC: no registry, no files outside Mods and the game's Documents folder.

Update: delete the old Mods\sims4vr folder first, then unzip the new one. Your settings are kept in sims4vr_user.ini.

Verify: compare the zip with SHA256SUMS.txt from the release page:
  PowerShell:  Get-FileHash .\sims4vr-X.Y.Z.zip -Algorithm SHA256
Every file inside is also listed in sims4vr\SHA256SUMS.txt.

Problems: open sims4vr.log in this folder and post it (check it for personal info first) at the GitHub issues page.
What the mod touches and why scanners dislike it: SECURITY.md in the GitHub repository.
