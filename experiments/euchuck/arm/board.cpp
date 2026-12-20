// Static sizing fixture only. The input readings are uncalibrated. No product bypass,
// preset selection, display, persistence or recovery. Do not flash this image.
#include "daisy_seed.h"

using namespace daisy;
extern "C" bool init_engine(int, int, const char*);
extern "C" void render48(float*, float*, float*);

static DaisySeed hw;
static volatile bool dfu = false;
static bool ready = false;
static constexpr int chans = CHANNELS;
static_assert(chans == 1 || chans == 2);
static float inbuf[48 * chans], outbuf[48 * chans];

static void usb(uint8_t* data, uint32_t* len) {
    if (*len == 1 && *data == 'D')
        dfu = true;
}

static void audio(AudioHandle::InterleavingInputBuffer in,
                  AudioHandle::InterleavingOutputBuffer out, size_t samples) {
    if (!ready || samples != 96) {
        for (size_t i = 0; i < samples; i++)
            out[i] = in[i];
        return;
    }
    float p[6];
    const int order[] = {0, 5, 1, 2, 3, 4};
    for (int k = 0; k < 6; k++) {
        float x = hw.adc.GetFloat(order[k]);
        p[k] = k < 3 ? x : 2 * x - 1;
    }
    for (int f = 0; f < 48; f++)
        for (int i = 0; i < chans; i++)
            inbuf[f * chans + i] = in[2 * f + i];
    render48(inbuf, outbuf, p);
    // Only the Mono fixture mirrors to the second codec output.
    for (int f = 0; f < 48; f++)
        for (int i = 0; i < 2; i++)
            out[2 * f + i] = outbuf[f * chans + i % chans];
}

int main() {
    hw.Init(true);
    hw.StartLog(false);
    hw.usb_handle.SetReceiveCallback(usb, UsbHandle::FS_INTERNAL);
    hw.SetAudioBlockSize(48);
    const Pin pins[] = {seed::A0, seed::A1, seed::A2, seed::A3, seed::A4, seed::A5, seed::A6, seed::A7};
    AdcChannelConfig cfg[8];
    for (int i = 0; i < 8; i++)
        cfg[i].InitSingle(pins[i]);
    hw.adc.Init(cfg, 8);
    hw.adc.Start();

    const char* patch = chans == 1
        ? "adc => Gain g => dac; while(Panel.active){"
          "(0.3+0.04*(Panel.a+Panel.b+Panel.c+Panel.d+Panel.e+Panel.f))=>g.gain;1::ms=>now;}"
        : "adc.left => Gain g => dac.left;adc.right => Gain h => dac.right;while(Panel.active){"
          "(0.3+0.04*(Panel.a+Panel.b+Panel.c+Panel.d+Panel.e+Panel.f))=>g.gain=>h.gain;1::ms=>now;}";
    ready = init_engine(chans, 0, patch);
    if (ready) {
        float p[6] = {};
        render48(inbuf, outbuf, p);
    }
    hw.StartAudio(audio);
    while (true) {
        if (dfu)
            System::ResetToBootloader(System::BootloaderMode::DAISY_INFINITE_TIMEOUT);
        System::Delay(1);
    }
}
