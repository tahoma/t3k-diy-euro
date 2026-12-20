#include "../host/core.hpp"
#include "sdram.hpp"

extern "C" bool init_engine(int channels, int slot, const char* patch) {
    init_chuck_memory();
    cooperative = true;
    return init_vm(channels) && prepare(slot, patch);
}

// Retained by the linker only. Requires a quiesced VM and cooperative patch.
extern "C" bool warm_recall(int id) {
    if (id < 0 || id > 60 || !program[id])
        return false;
    stop_patch();
    return recall(id);
}

extern "C" void render48(float* in, float* out, float* controls) {
    for (int i = 0; i < 6; i++)
        param[i] = controls[i];
    ck->run(in, out, 48);
}
