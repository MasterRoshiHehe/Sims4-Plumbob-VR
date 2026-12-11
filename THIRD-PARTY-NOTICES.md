# Third-party notices

Sims4VR's own code is MIT (see LICENSE). It includes or builds against the following. Each is used under its own licence.

| Component | Licence | Use |
|---|---|---|
| [MinHook](https://github.com/TsudaKageyu/minhook) (pinned commit, see CMakeLists.txt) | BSD-2-Clause | Function hooks, compiled into `sims4vr.dll` |
| [Dear ImGui](https://github.com/ocornut/imgui) v1.91.9 | MIT | In-headset debug menu |
| [OpenXR SDK / loader](https://github.com/KhronosGroup/OpenXR-SDK) 1.1.63 | Apache-2.0 | `openxr_loader.dll`, shipped unmodified |
| AMD FidelityFX FSR1 headers (`src/ffx/`) | MIT | Upscaling |
| "Footprint" icon by Lorc, [game-icons.net](https://game-icons.net) | CC BY 3.0 | Footstep trail (`src/trail_art.h`); credit required |
| Steam Audio (Extended Sound Control only) | Apache-2.0 | Spatial audio, separate mod |
| Jolt Physics v5.3.0 (Integrated Body Physics only) | MIT | Physics, separate mod |

Licence texts: see each project's repository linked above.

Not affiliated with or endorsed by Electronic Arts. The Sims is a trademark of Electronic Arts Inc. This mod contains no
game files; origin of `art/` pictures and sounds is still being audited before release (board issue GLA-182).
