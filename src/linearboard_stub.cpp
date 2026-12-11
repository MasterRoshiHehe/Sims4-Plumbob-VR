// Public builds: the Linear board (author's project-board tool, the only feature that talks to the internet)
// is compiled out, so the shipped DLL imports no WinHTTP or crypt32 and contains no network code.
#include "linearboard.h"

#ifdef S4VR_PUBLIC
namespace s4vr::linearboard {
void set(int, const float[11], const char*, const char*, int, int) {}
bool on() { return false; }
bool screen(float[11]) { return false; }
bool frameSize(int&, int&) { return false; }
ID3D11ShaderResourceView* frameView(ID3D11DeviceContext*) { return nullptr; }
void pointer(float, float, int) {}
bool cork() { return false; }
void boardCrop(float[4]) {}
bool heldCard(float[4], float[2]) { return false; }
bool grab(float, float, float[2]) { return false; }
void hold(float, float, bool) {}
void drop(float, float, bool) {}
}  // namespace s4vr::linearboard
#endif
