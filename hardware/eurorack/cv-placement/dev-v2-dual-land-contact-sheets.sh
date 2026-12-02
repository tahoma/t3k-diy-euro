#!/bin/zsh
set -eu
out=${1:?Pass the render directory}
font='/System/Library/Fonts/Supplemental/Arial.ttf'
bold='/System/Library/Fonts/Supplemental/Arial Bold.ttf'

magick -size 1512x548 canvas:'#fbfcfc' \
  -fill '#173c38' -font "$bold" -pointsize 32 -annotate '+33+45' 'Dev v2 passive assembly options' \
  -fill '#45615d' -font "$font" -pointsize 18 -annotate '+33+76' 'The same pads, drills and copper appear in all three views.' \
  -font "$bold" -pointsize 23 -annotate '+35+120' 'Bare PCB' -annotate '+521+120' 'Through-hole passives' -annotate '+1007+120' 'SMT passives' \
  \( "$out/dev-v2-bare.png" -crop 889x683+395+151 +repage -resize 466x \) -geometry +35+136 -composite \
  \( "$out/dev-v2-through-hole.png" -crop 889x683+395+151 +repage -resize 466x \) -geometry +521+136 -composite \
  \( "$out/dev-v2-smt-passives.png" -crop 889x683+395+151 +repage -resize 466x \) -geometry +1007+136 -composite \
  -fill '#45615d' -font "$font" -pointsize 17 -annotate '+35+524' '34 resistors · 10 capacitors · fixed 0x3 ID · install one part per site' \
  "$out/dev-v2-passive-assembly-comparison.png"

magick -size 1512x672 canvas:'#fbfcfc' \
  -fill '#173c38' -font "$bold" -pointsize 32 -annotate '+33+45' 'Dev v2 and Processor v2 CV placement' \
  -fill '#45615d' -font "$font" -pointsize 18 -annotate '+33+76' '247 candidate placements shown before schematic and routing integration.' \
  -font "$bold" -pointsize 23 -annotate '+35+120' 'Dev v2 I/O · 189 candidate sites' -annotate '+720+120' 'Processor v2 · 58 candidates' -annotate '+1097+120' 'Processor v1 rack face' \
  \( "$out/dev-v2-full-cv-smt.png" -crop 889x683+395+151 +repage -resize 625x \) -geometry +35+136 -composite \
  \( "$out/processor-v2-full-cv-smt.png" -crop 223x866+728+68 +repage -resize x480 \) -geometry +797+136 -composite \
  \( "$out/processor-v1-native-with-seed-rack-face.png" -crop 223x866+728+68 +repage -resize x480 \) -geometry +1168+136 -composite \
  -fill '#45615d' -font "$font" -pointsize 17 \
  -annotate '+35+644' 'CV candidate positions have no pad nets. Boards are enlarged independently.' \
  -annotate '+1097+644' 'Native board with installed Seed3' \
  "$out/dev-v2-processor-full-cv-placement.png"
