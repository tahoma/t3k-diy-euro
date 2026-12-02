#!/bin/sh
set -eu

if [ "$#" -ne 3 ]; then
    echo "Usage: sh replay.sh KICAD_PYTHON FOOTPRINT_LIBRARIES OUTPUT_DIRECTORY" >&2
    exit 2
fi

kicad_python=$1
footprints=$2
mkdir -p "$3"
out=$(CDPATH= cd -- "$3" && pwd)
study=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
repo=$(git -C "$study" rev-parse --show-toplevel)
smt_source="$out/smt-source"
bases="$out/bases"
mkdir -p "$smt_source" "$bases"

# Reuse the reviewed SOIC package geometry from PR #143 in isolated copies.
# The live product project files continue to carry the v1 through-hole design.
smt_commit=28748bcb697f13d19decd9aeaeb14d66741e8e4b
git -C "$repo" cat-file -e "$smt_commit^{commit}" ||
    { echo "Fetch the head of PR #143 to obtain the pinned package trial." >&2; exit 1; }
git -C "$repo" archive --output="$out/smt-source.tar" "$smt_commit" \
    hardware/eurorack/processor hardware/eurorack/mono-v1-io \
    hardware/eurorack/stereo-v1-io hardware/eurorack/dev-v2 \
    hardware/eurorack/dev-v1/T3K_Dev_Controls.pretty \
    hardware/panel/concept/layout.json hardware/panel/concept/mono-layout.json
tar -xf "$out/smt-source.tar" -C "$smt_source"

"$kicad_python" "$study/prepare_frontends.py" "$repo" "$bases" mono '' "$footprints"
"$kicad_python" "$study/prepare_frontends.py" "$repo" "$bases" stereo '' "$footprints"
"$kicad_python" "$study/prepare_frontends.py" "$smt_source" "$bases" mono -smt "$footprints"
"$kicad_python" "$study/prepare_frontends.py" "$smt_source" "$bases" stereo -smt "$footprints"
"$kicad_python" "$study/prepare_dev_v2.py" \
    "$smt_source/hardware/eurorack/dev-v2/t3k-euro-dev-v2.kicad_pcb" \
    "$repo/hardware/eurorack/dev-v1/T3K_Dev_Controls.pretty" \
    "$bases/dev-v2-base.kicad_pcb" --footprint-libraries "$footprints"

core="$smt_source/hardware/eurorack/processor/t3k-euro-processor.kicad_pcb"

screen() {
    case_name=$1
    technology=$2
    shift 2
    "$kicad_python" "$study/screen.py" "$study/$case_name.json" \
        --technology "$technology" --libraries "$footprints" \
        --out "$out/$case_name-$technology" "$@"
}

screen dev-v1 tht
screen processor tht
screen processor smt --base "processor=$core"
for panel in mono stereo; do
    for partition in core io; do
        case_name="$panel-$partition-partition"
        screen "$case_name" tht --base "$panel=$bases/$panel-base.kicad_pcb"
        screen "$case_name" smt --base "$panel=$bases/$panel-smt-base.kicad_pcb" \
            --base "processor=$core"
    done
done
screen dev-v2-io-partition smt --base "dev-v2=$bases/dev-v2-base.kicad_pcb" \
    --base "processor=$core"
