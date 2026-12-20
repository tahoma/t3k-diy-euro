// Combined link only. The original pedal does not call either function.
#include "chuck.h"
#include "sdram.hpp"

static ChucK* vm;
extern "C" int init_chuck_probe() {
    init_chuck_memory();
    vm = new ChucK();
    vm->setParam(CHUCK_PARAM_SAMPLE_RATE, 48000);
    vm->setParam(CHUCK_PARAM_INPUT_CHANNELS, 1);
    vm->setParam(CHUCK_PARAM_OUTPUT_CHANNELS, 1);
    vm->setParam(CHUCK_PARAM_VM_ADAPTIVE, 48);
    vm->setParam(CHUCK_PARAM_OTF_ENABLE, 0);
    vm->setParam(CHUCK_PARAM_CHUGIN_ENABLE, 0);
    if (!vm->init() || !vm->start())
        return 0;
    return vm->compileCode("adc => LPF f => dac; 1200 => f.freq; while(true) 1::second => now;", "", 1);
}

extern "C" void run_chuck_probe(float* in, float* out) {
    vm->run(in, out, 48);
}
