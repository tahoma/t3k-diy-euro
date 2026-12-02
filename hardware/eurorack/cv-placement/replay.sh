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
tht_source="$out/tht-source"
smt_source="$out/smt-source"
bases="$out/bases"
mkdir -p "$tht_source" "$smt_source" "$bases"

# Replay historical source snapshots independently of the current product CAD.
tht_commit=e6f03c4e02be8dd4b2e744c62c2a3733a5c576c3
smt_commit=28748bcb697f13d19decd9aeaeb14d66741e8e4b

archive_sources() {
    revision=$1
    destination=$2
    git -C "$repo" cat-file -e "$revision^{commit}" ||
        { echo "Fetch the historical placement source commit $revision." >&2; exit 1; }
    git -C "$repo" archive --output="$destination.tar" "$revision" \
        hardware/eurorack/processor hardware/eurorack/mono-v1-io \
        hardware/eurorack/stereo-v1-io hardware/eurorack/dev-v2 hardware/eurorack/dev-v1 \
        hardware/panel/concept/layout.json hardware/panel/concept/mono-layout.json
    tar -xf "$destination.tar" -C "$destination"
}

archive_sources "$tht_commit" "$tht_source"
archive_sources "$smt_commit" "$smt_source"
cp "$tht_source/hardware/eurorack/processor/t3k-euro-processor.kicad_pcb" "$bases/processor-tht-base.kicad_pcb"
cp "$smt_source/hardware/eurorack/processor/t3k-euro-processor.kicad_pcb" "$bases/processor-smt-base.kicad_pcb"

"$kicad_python" "$study/prepare_frontends.py" "$tht_source" "$bases" mono '' "$footprints"
"$kicad_python" "$study/prepare_frontends.py" "$tht_source" "$bases" stereo '' "$footprints"
"$kicad_python" "$study/prepare_frontends.py" "$smt_source" "$bases" mono -smt "$footprints"
"$kicad_python" "$study/prepare_frontends.py" "$smt_source" "$bases" stereo -smt "$footprints"
"$kicad_python" "$study/prepare_dev_v2.py" \
    "$smt_source/hardware/eurorack/dev-v2/t3k-euro-dev-v2.kicad_pcb" \
    "$tht_source/hardware/eurorack/dev-v1/T3K_Dev_Controls.pretty" \
    "$bases/dev-v2-base.kicad_pcb" --footprint-libraries "$footprints"

tht_core="$bases/processor-tht-base.kicad_pcb"
smt_core="$bases/processor-smt-base.kicad_pcb"

screen() {
    case_name=$1
    technology=$2
    shift 2
    "$kicad_python" "$study/screen.py" "$study/$case_name.json" \
        --technology "$technology" --libraries "$footprints" \
        --out "$out/$case_name-$technology" "$@"
}

screen dev-v1 tht --base "dev-v1=$tht_source/hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pcb"
screen processor tht --base "processor=$tht_core"
screen processor smt --base "processor=$smt_core"
for panel in mono stereo; do
    for partition in core io; do
        case_name="$panel-$partition-partition"
        screen "$case_name" tht --base "$panel=$bases/$panel-base.kicad_pcb" \
            --base "processor=$tht_core"
        screen "$case_name" smt --base "$panel=$bases/$panel-smt-base.kicad_pcb" \
            --base "processor=$smt_core"
    done
done
screen dev-v2-io-partition smt --base "dev-v2=$bases/dev-v2-base.kicad_pcb" \
    --base "processor=$smt_core"
