#!/bin/sh
set -eu

concept_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
for panel_variant in 4hp-overflow 6hp-packing 8hp-compact; do
  rsvg-convert --zoom 3 "$concept_dir/$panel_variant.svg" \
    -o "$concept_dir/$panel_variant.png"
done
