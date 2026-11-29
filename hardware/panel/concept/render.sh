#!/bin/sh
set -eu

concept_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
for panel_variant in 4hp-overflow 6hp-packing 8hp-compact current-layouts; do
  rsvg-convert --zoom 3 "$concept_dir/$panel_variant.svg" \
    -o "$concept_dir/$panel_variant.png"
done

for panel_variant in 4hp-mono 6hp-mono; do
  rsvg-convert --zoom 3 "$concept_dir/mono/$panel_variant.svg" \
    -o "$concept_dir/mono/$panel_variant.png"
done
