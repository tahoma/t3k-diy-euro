#!/usr/bin/env bash
# Rebuild ChucK core and run the native macOS probes in an external directory.
set -euo pipefail
if [[ $# != 2 ]]; then
    echo "usage: bash $0 CHUCK_DIR BUILD_DIR" >&2
    exit 2
fi
here=$(cd "$(dirname "$0")" && pwd -P)
core=$(cd "$1/src/core" && pwd -P)
if ! grep -Eq '^#define CHUCK_VERSION_STRING +"1\.5\.5\.8 ' "$core/chuck_def.h"; then
    echo "Expected ChucK 1.5.5.8" >&2
    exit 2
fi
mkdir "$2"
cd "$2"
case "$(pwd -P)/" in
    "$(cd "$here/../../.." && pwd -P)/"*) echo "Use a build directory outside the repo" >&2; exit 2 ;;
esac
mkdir objects
pkg-config --exists --print-errors sndfile
read -ra includes <<< "$(pkg-config --cflags sndfile)"
read -ra libs <<< "$(pkg-config --libs sndfile)"
flags=(-Os -I"$core" "${includes[@]}" -D__PLATFORM_MACOSX__ -D__USE_CHUCK_YACC__
    -D__DISABLE_WATCHDOG__ -D__DISABLE_MIDI__ -D__DISABLE_NETWORK__ -D__DISABLE_OTF_SERVER__
    -D__ALTER_HID__ -D__DISABLE_HID__ -D__DISABLE_SERIAL__ -D__DISABLE_ASYNCH_IO__
    -D__DISABLE_THREADS__ -D__DISABLE_KBHIT__ -D__DISABLE_PROMPTER__ -D__DISABLE_SHELL__
    -D__OLDSCHOOL_RANDOM__)
cpp=(chuck chuck_absyn chuck_carrier chuck_compile chuck_dl chuck_emit chuck_errmsg chuck_frame
    chuck_globals chuck_instr chuck_io chuck_lang chuck_oo chuck_parse chuck_scan chuck_stats
    chuck_symbol chuck_table chuck_type chuck_ugen chuck_vm uana_extract uana_xform ugen_filter
    ugen_osc ugen_stk ugen_xxx ulib_ai ulib_doc ulib_machine ulib_math ulib_std util_buffers
    util_math util_platforms util_string)
c=(util_raw util_xforms chuck_yacc)
printf '%s\n' "${cpp[@]}" | xargs -P 6 -I{} clang++ "${flags[@]}" -std=c++17 \
    -c "$core/{}.cpp" -o 'objects/{}.o'
for src in "${c[@]}"; do
    clang "${flags[@]}" -c "$core/$src.c" -o "objects/$src.o"
done
objects=()
for src in "${cpp[@]}" "${c[@]}"; do
    objects+=("objects/$src.o")
done
for probe in hostprobe host effect; do
    clang++ "${flags[@]}" -std=c++17 "$here/$probe.cpp" "${objects[@]}" "${libs[@]}" -o "$probe"
done

patches=(
    'adc => dac; while(true) 1::second => now;'
    'adc => LPF f => dac; 1200 => f.freq; while(true) 1::second => now;'
    'adc => DelayL d => dac; 20::ms => d.delay; while(true) 1::second => now;'
    'adc => JCRev r => dac; 0.25 => r.mix; while(true) 1::second => now;'
    'adc => LPF f => dac; while(true) { 1200 => f.freq; 1::ms => now; }'
    'adc => LPF f => dac; while(true) { 1200 => f.freq; 1::samp => now; }'
)
for patch in "${patches[@]}"; do
    echo "$patch"
    for adaptive in 0 48; do
        ./hostprobe "$adaptive" "$patch"
    done
done > hostruns.log
[[ $(grep -c '^Adaptive ' hostruns.log) == 12 ]]
cat hostruns.log

runs=0
for channels in 1 2; do
    for adaptive in 0 48; do
        for cooperative in 0 1; do
            log="ch$channels-ad$adaptive-co$cooperative.log"
            echo "$log"
            ./host "$channels" "$adaptive" "$cooperative" > "$log"
            grep '^pass=20 visits=1281 checked-blocks=20496 ' "$log"
            ((++runs))
        done
    done
    log="fx$channels.log"
    echo "$log"
    ./effect "$channels" > "$log"
    sed '/^$/,$d' "$log" | diff -u "$here/example$channels.ck" -
    grep '^pass=20 visits=1281 ' "$log"
    ((++runs))
done
[[ $runs == 10 ]]
echo "Passed 12 timing runs, 8 gain banks and 2 filtered-delay banks."
