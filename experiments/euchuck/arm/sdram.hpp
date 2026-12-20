#pragma once

#include <cstdint>
#include <cstring>

namespace spotykach {
void chuck_heap_arm() noexcept;
}

extern "C" {
extern unsigned char __ck_sym_start[], __ck_sym_end[];
}

// Only after DaisySeed::Init. Startup does not clear NOLOAD external memory.
static void init_chuck_memory() {
#ifndef UNRELOCATED
    std::memset(__ck_sym_start, 0, reinterpret_cast<uintptr_t>(__ck_sym_end)
                                    - reinterpret_cast<uintptr_t>(__ck_sym_start));
#endif
    spotykach::chuck_heap_arm();
}
