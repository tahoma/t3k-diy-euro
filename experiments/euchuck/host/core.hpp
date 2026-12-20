#pragma once

#include "chuck.h"
#include <string>

static ChucK* ck;
static t_CKINT playing = 1;
static int adaptive = 48;
static bool cooperative = false;
// The VM reads these stable addresses. Only the VM owner writes them between runs.
static t_CKFLOAT param[6];
static Chuck_VM_Code* program[61];

static t_CKBOOL bind_panel(Chuck_DL_Query* q) {
    const char* labels[] = {"a", "b", "c", "d", "e", "f"};
    q->setname(q, "Panel");
    q->begin_class(q, "Panel", "Object");
    for (int i = 0; i < 6; i++)
        q->add_svar(q, "float", labels[i], TRUE, &param[i]);
    q->add_svar(q, "int", "active", TRUE, &playing);
    return q->end_class(q);
}

static bool init_vm(int channels) {
    ck = new ChucK;
    ck->setParam(CHUCK_PARAM_SAMPLE_RATE, 48000);
    ck->setParam(CHUCK_PARAM_INPUT_CHANNELS, channels);
    ck->setParam(CHUCK_PARAM_OUTPUT_CHANNELS, channels);
    ck->setParam(CHUCK_PARAM_VM_ADAPTIVE, adaptive);
    ck->setParam(CHUCK_PARAM_OTF_ENABLE, 0);
    ck->setParam(CHUCK_PARAM_CHUGIN_ENABLE, 0);
    ck->setParam(CHUCK_PARAM_VM_HALT, 0);
    return ck->init() && ck->bind(bind_panel, "Panel") && ck->start();
}

static bool prepare(int id, const char* source) {
    if (!ck->compileCode(source, "", 1))
        return false;
    auto code = ck->compiler()->output();
    if (!code)
        return false;
    // Pin one program per ID for this process. Repeated visits only spork a new shred.
    code->add_ref();
    program[id] = code;
    return true;
}

static bool recall(int id) { return ck->vm()->spork(program[id], NULL, TRUE) != nullptr; }

// The fixtures yield every millisecond. Run one extra frame at that boundary
// to service either cooperative exit or the deferred remove-all request.
static void stop_patch() {
    float in[96] = {}, out[96] = {};
    if (cooperative)
        playing = 0;
    else
        ck->removeAllShreds();
    ck->run(in, out, 1);
    playing = 1;
}
