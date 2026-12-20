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

static std::string chain(const std::string& ch, const std::string& sub) {
    std::string src = "adc" + ch + " => LPF filt" + sub + " => DelayL echo" + sub +
                      " => Gain level" + sub + " => dac" + ch + ";\n";
    src += "32::ms => echo" + sub + ".max;\n";
    src += "(2+(id%11))::ms => echo" + sub + ".delay;\n";
    return src;
}

static std::string control(const std::string& sub) {
    std::string src = "(700+1800*Panel.a+200*Panel.d) => filt" + sub + ".freq;\n";
    src += "(0.9+0.2*Panel.b+0.1*Panel.e) => filt" + sub + ".Q;\n";
    src += "(0.2+0.4*Panel.c+0.1*Panel.f) => level" + sub + ".gain;\n";
    return src;
}

int main(int argc, char** argv) {
    if (argc != 2)
        return 1;
    int n = atoi(argv[1]);
    if (n != 1 && n != 2)
        return 1;
    cooperative = true;
    if (!init_vm(n))
        return 2;
    float in[96] = {}, out[96] = {};
    double peak = 0, leakage = 0;
    int visits = 0, checked = 0;
    for (int pass = 0; pass < 21; pass++) {
        for (int step = 0; step < 61; step++) {
            int id = (step * 43 + pass * 11) % 61;
            if (visits)
                stop_patch();
            if (pass == 0) {
                std::string src = std::to_string(id) + " => int id;\n";
                src += chain(n == 1 ? "" : ".left", "L");
                if (n == 2)
                    src += chain(".right", "R");
                src += "while (Panel.active) {\n" + control("L");
                if (n == 2)
                    src += control("R");
                src += "1::ms => now;\n}\n";
                if (step == 0)
                    printf("%s\n", src.c_str());
                if (!prepare(id, src.c_str()))
                    return 3;
            } else if (!recall(id))
                return 4;
            int channel = visits % n;
            visits++;
            int first = -1;
            for (int b = 0; b < 24; b++) {
                for (int k = 0; k < 6; k++) {
                    double x = ((17 * visits + 13 * b + 7 * k) % 101) / 100.;
                    param[k] = k < 3 ? x : 2 * x - 1;
                }
                in[channel] = b == 0 ? 0.5f : 0.f;
                ck->run(in, out, 48);
                in[channel] = 0;
                for (int i = 0; i < 48 * n; i++) {
                    if (!std::isfinite(out[i]))
                        return 5;
                    double y = std::abs(out[i]);
                    if (i % n != channel)
                        leakage = std::max(leakage, y);
                    else if (y > 1e-7 && first < 0)
                        first = 48 * b + i / n;
                    peak = std::max(peak, y);
                }
                ++checked;
            }
            if (first != (2 + id % 11) * 48 || leakage > 1e-7) {
                printf("mismatch id=%d channel=%d first=%d expected=%d leakage=%g\n", id, channel,
                       first, (2 + id % 11) * 48, leakage);
                return 6;
            }
        }
        printf("pass=%d visits=%d peak=%g leakage=%g heap_in_use=%zu\n", pass, visits, peak,
               leakage, live());
    }
    return visits == 1281 && checked == 30744 ? 0 : 7;
}
