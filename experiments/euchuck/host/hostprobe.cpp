#include "chuck.h"
#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdio>
#include <cstdlib>

int main(int argc, char** argv) {
    if (argc != 3)
        return 2;
    const int adaptive = atoi(argv[1]);
    ChucK* vm = new ChucK();
    vm->setParam(CHUCK_PARAM_SAMPLE_RATE, 48000);
    vm->setParam(CHUCK_PARAM_INPUT_CHANNELS, 1);
    vm->setParam(CHUCK_PARAM_OUTPUT_CHANNELS, 1);
    vm->setParam(CHUCK_PARAM_VM_ADAPTIVE, adaptive);
    vm->setParam(CHUCK_PARAM_OTF_ENABLE, 0);
    vm->setParam(CHUCK_PARAM_CHUGIN_ENABLE, 0);
    if (!vm->init() || !vm->start() || !vm->compileCode(argv[2], "", 1))
        return 3;
    float in[48], out[48];
    for (int i = 0; i < 48; ++i)
        in[i] = 0.2 * sin(6.283185307 * i / 48);
    for (int i = 0; i < 500; ++i)
        vm->run(in, out, 48);
    double times[9];
    double s = 0.;
    for (double& t : times) {
        auto start = std::chrono::steady_clock::now();
        for (int k = 0; k < 10000; ++k) {
            vm->run(in, out, 48);
            s += out[k % 48];
        }
        t = std::chrono::duration<double, std::nano>(std::chrono::steady_clock::now() - start)
                .count() /
            10000;
    }
    std::sort(times, times + 9);
    double rms = 0;
    for (float x : out)
        rms += x * x;
    printf("Adaptive %2d  median %.1f ns/block  rms %.7g sum %.8f\n", adaptive, times[4],
           sqrt(rms / 48), s);
    return rms > 0 && std::isfinite(rms) && std::isfinite(s) ? 0 : 4;
}
