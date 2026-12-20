#include "core.hpp"
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <malloc/malloc.h>

static size_t live() {
    malloc_statistics_t s;
    malloc_zone_statistics(NULL, &s);
    return s.size_in_use;
}

int main(int argc, char** argv) {
    if (argc != 4)
        return 1;
    int n = atoi(argv[1]);
    adaptive = atoi(argv[2]);
    cooperative = atoi(argv[3]);
    if (n != 1 && n != 2)
        return 1;
    if (!init_vm(n))
        return 2;
    printf("adaptive=%d cooperative=%d\n", adaptive, cooperative);
    printf("channels=%d after-init=%zu\n", n, live());
    float in[96] = {}, out[96] = {};
    double peakError = 0, leakage = 0;
    int visits = 0, good = 0;
    for (int pass = 0; pass < 21; pass++) {
        for (int step = 0; step < 61; step++) {
            int id = (pass == 0) ? step : (step * 43 + 11 * pass) % 61;
            if (visits)
                stop_patch();
            if (pass == 0) {
                std::string src =
                    n == 1 ? "adc => Gain g => dac;"
                           : "adc.left => Gain g => dac.left; adc.right => Gain h => dac.right;";
                src +=
                    "while(Panel.active) { (0.25+0.002*" + std::to_string(id) +
                    "+0.01*(Panel.a+2*Panel.b+3*Panel.c+4*Panel.d+5*Panel.e+6*Panel.f))=>g.gain; ";
                if (n == 2)
                    src += "g.gain() => h.gain; ";
                src += "1::ms => now; }";
                if (!prepare(id, src.c_str()))
                    return 3;
            } else if (!recall(id))
                return 4;
            visits++;
            for (int b = 0; b < 16; b++) {
                // Exercise each field in isolation at full scale, then at signed half scale.
                for (int i = 0; i < 6; i++) {
                    param[i] = 0;
                    if (b == i + 1)
                        param[i] = 1;
                    if (b == i + 8)
                        param[i] = i < 3 ? 0.5 : -0.5;
                }
                double gain = 0.25 + 0.002 * id;
                for (int i = 0; i < 6; i++)
                    gain += 0.01 * (i + 1) * param[i];
                for (int i = 0; i < n * 48; i++)
                    in[i] = (i % n == b % n) ? ((i / n % 2) ? 0.25f : -0.25f) : 0;
                ck->run(in, out, 48);
                for (int i = 0; i < 48 * n; i++) {
                    double err = fabs(out[i] - gain * in[i]);
                    if (!std::isfinite(err) || err > 1e-6) {
                        printf(
                            "Mismatch id=%d visit=%d block=%d frame=%d in=%g actual=%g expect=%g\n",
                            id, visits, b, i, in[i], out[i], gain * in[i]);
                        return 5;
                    }
                    peakError = std::max(peakError, err);
                    if (in[i] == 0)
                        leakage = std::max(leakage, err);
                }
                ++good;
            }
        }
        printf("pass=%d visits=%d checked-blocks=%d MAXabs=%.3g opposite=%.3g heap_in_use=%zu\n",
               pass, visits, good, peakError, leakage, live());
    }
    return visits == 1281 && good == 20496 ? 0 : 6;
}
