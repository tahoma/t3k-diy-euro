// Generate the same routed demonstration PCB with three different model sets.
// Usage: node dual-land-surface.mjs OUTPUT_DIRECTORY KICAD_3D_MODEL_DIRECTORY [--render]
import { execFileSync } from 'node:child_process';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join, resolve } from 'node:path';

const [output, modelDirectory] = process.argv.slice(2);
if (!output || !modelDirectory) {
    throw new Error('Supply the output directory and the KiCad 3D model directory.');
}
mkdirSync(output, { recursive: true });
const tuningLibrary = new URL('../dev-v1-io/T3K_Dev_Tuning.pretty/', import.meta.url);
const variants = ['bare', 'through-hole', 'smt'];
const sites = [
    {
        ref: 'R1', library: 'R_Axial_P7.62mm_or_1206',
        x: 108.19, y: 105, pitch: 7.62,
        smt: [[2.26, 0], [5.36, 0]],
        throughModel: 'Resistor_THT.3dshapes/R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal.step',
        smtModel: 'Resistor_SMD.3dshapes/R_1206_3216Metric.step',
    },
    {
        ref: 'R2', library: 'R_Axial_P5.08mm_or_0805_demo',
        x: 109.46, y: 115, pitch: 5.08,
        smt: [[1.54, 0], [3.54, 0]],
        throughModel: 'Resistor_THT.3dshapes/R_Axial_DIN0204_L3.6mm_D1.6mm_P5.08mm_Horizontal.step',
        smtModel: 'Resistor_SMD.3dshapes/R_0805_2012Metric.step',
    },
    {
        ref: 'C1', library: 'C_Radial_P2.50mm_or_1206',
        x: 110.75, y: 124, pitch: 2.50,
        smt: [[-0.3125, 3], [2.8125, 3]],
        throughModel: 'Capacitor_THT.3dshapes/C_Disc_D5.0mm_W2.5mm_P2.50mm.step',
        smtModel: 'Capacitor_SMD.3dshapes/C_1206_3216Metric.step',
    },
];

function point(x, y) {
    return [Number(x.toFixed(4)), Number(y.toFixed(4))];
}

function netName(site, index) {
    return `${site.ref}.${index + 1}`;
}

function compactFootprint(site) {
    const leads = [0, site.pitch].map((x, index) =>
        `(pad "${index + 1}" thru_hole circle (at ${x} 0)
          (size 1.4 1.4) (drill 0.7) (layers "*.Cu" "*.Mask"))`);
    const lands = site.smt.map(([x, y], index) =>
        `(pad "${index + 1}" smd roundrect (at ${x} ${y})
          (size 1.2 1.4) (layers "F.Cu" "F.Mask") (roundrect_rratio 0.208333))`);
    return `(footprint "${site.library}"
      (layer "F.Cu")
      (property "Reference" "REF**" (at 2.54 -2.1) (layer "F.SilkS")
        (effects (font (size 1 1) (thickness 0.15))))
      (property "Value" "0805 / DIN0204" (at 2.54 2.3) (layer "F.Fab")
        (effects (font (size 1 1) (thickness 0.15))))
      (attr through_hole)
      (duplicate_pad_numbers_are_jumpers no)
      (fp_line (start 0.60 -1.03) (end 4.48 -1.03)
        (stroke (width 0.12) (type solid)) (layer "F.SilkS"))
      (fp_line (start 0.60 1.03) (end 4.48 1.03)
        (stroke (width 0.12) (type solid)) (layer "F.SilkS"))
      (fp_rect (start -0.95 -1.2) (end 6.03 1.2)
        (stroke (width 0.05) (type solid)) (layer "F.CrtYd"))
      ${leads.join('\n      ')}
      ${lands.join('\n      ')}
    )`;
}

function footprint(site, variant) {
    const geometry = site.ref === 'R2'
        ? compactFootprint(site)
        : readFileSync(new URL(`${site.library}.kicad_mod`, tuningLibrary), 'utf8');
    let pcb = geometry
        .replace(/^\s*\((version|generator) [^\n]*\)\s*$/gm, '')
        .replace(/^\(footprint "[^"]+"/, `(footprint "Dual_Land_Demo:${site.library}"`)
        .replace('(layer "F.Cu")', `(layer "F.Cu") (at ${site.x} ${site.y})`)
        .replace('"REF**"', `"${site.ref}"`)
        .replace(/\(pad "([12])" [\s\S]*?(?=\n\s*\((?:pad|embedded_fonts) |\n\s*\)\s*$)/g,
            (pad, pin) => pad.trimEnd().slice(0, -1) + ` (net "${netName(site, Number(pin) - 1)}"))\n`)
        .trimEnd();
    if (variant === 'bare') return pcb;

    const smt = variant === 'smt';
    // KiCad model Y increases upward, opposite to board Y.
    const offset = smt ? point((site.smt[0][0] + site.smt[1][0]) / 2, -site.smt[0][1]) : [0, 0];
    const model = resolve(modelDirectory, smt ? site.smtModel : site.throughModel);
    readFileSync(model); // Fail early if the render would omit a missing model.
    return pcb.slice(0, -1) + `
      (model ${JSON.stringify(model)}
        (offset (xyz ${offset.join(' ')} 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0)))
    )`;
}

function segment(a, b, net) {
    return `(segment (start ${a.join(' ')}) (end ${b.join(' ')})
      (width 0.30) (layer "F.Cu") (net "${net}"))`;
}

function terminal(x, y, net) {
    return `(footprint "Dual_Land_Demo:Terminal"
      (layer "F.Cu") (at ${x} ${y})
      (attr smd board_only exclude_from_pos_files exclude_from_bom)
      (pad "1" smd circle (at 0 0) (size 1.8 1.8)
        (layers "F.Cu" "F.Mask") (net "${net}")))`;
}

const traces = [];
const terminals = [];
for (const site of sites) {
    for (const index of [0, 1]) {
        const net = netName(site, index);
        const plated = point(site.x + index * site.pitch, site.y);
        const land = point(site.x + site.smt[index][0], site.y + site.smt[index][1]);
        const probe = point(index === 0 ? 101 : 123, site.y);
        const bend = point(index === 0 ? 104 : 120, site.y);
        traces.push(segment(probe, bend, net), segment(bend, plated, net), segment(plated, land, net));
        terminals.push(terminal(...probe, net));
    }
}

const header = `(kicad_pcb
  (version 20260206)
  (generator "dual_land_surface_demo")
  (general (thickness 1.6))
  (paper "USLetter")
  (layers
    (0 "F.Cu" signal) (4 "In1.Cu" signal) (6 "In2.Cu" signal) (2 "B.Cu" signal)
    (5 "F.SilkS" user "F.Silkscreen") (7 "B.SilkS" user "B.Silkscreen")
    (1 "F.Mask" user) (3 "B.Mask" user)
    (25 "Edge.Cuts" user) (31 "F.CrtYd" user "F.Courtyard") (35 "F.Fab" user))
  (setup (pad_to_mask_clearance 0))
  (gr_rect (start 97 99) (end 127 134)
    (stroke (width 0.05) (type solid)) (fill none) (layer "Edge.Cuts"))
`;

for (const variant of variants) {
    const board = header + sites.map(site => footprint(site, variant)).concat(terminals, traces).join('\n') + '\n)\n';
    writeFileSync(join(output, `dual-land-${variant}.kicad_pcb`), board);
}

if (process.argv.includes('--render')) {
    for (const variant of variants) {
        execFileSync('kicad-cli', [
            'pcb', 'render', '--width', '850', '--height', '900', '--zoom', '0.90',
            '--side', 'top', '--rotate', '-24,0,13', '--background', 'transparent',
            '--output', join(output, `${variant}.png`), join(output, `dual-land-${variant}.kicad_pcb`),
        ]);
    }

    const captions = [
        ['Bare board', 'Routed traces under the solder mask'],
        ['Through-hole', 'Axial resistors and a radial capacitor'],
        ['SMT', '1206, 0805, and 1206'],
    ];
    const panels = variants.map((variant, index) => {
        const x = 26 + 510 * index;
        const [title, caption] = captions[index];
        const image = readFileSync(join(output, `${variant}.png`)).toString('base64');
        return `<g transform="translate(${x},0)">
  <text y="118" font-size="23">${title}</text>
  <text y="145" font-size="17" fill="#4a5a61">${caption}</text>
  <image x="13" y="162" width="453" height="464" href="data:image/png;base64,${image}"/>
</g>`;
    });
    const sheet = `<svg xmlns="http://www.w3.org/2000/svg" width="1536" height="704" viewBox="0 0 1536 704">
<rect width="1536" height="704" fill="#edf2f2"/>
<g fill="#1e2d34" font-family="Arial, sans-serif">
<text x="26" y="42" font-size="29">One dual-land PCB, three assembly states</text>
<text x="26" y="73" font-size="19" fill="#4a5a61">R1: 7.62 mm axial or 1206  ·  R2: 5.08 mm axial or 0805  ·  C1: 2.50 mm radial or 1206</text>
<path d="M 512,102 V 631 M 1022,102 V 631" fill="none" stroke="#c3cfd2"/>
${panels.join('\n')}
<text x="26" y="669" font-size="17" fill="#4a5a61">The resistor lands sit between the holes. The radial capacitor uses an offset pair.</text>
<text x="1510" y="669" text-anchor="end" font-size="17" fill="#4a5a61">30 × 35 mm demonstration PCB · same copper and drills in all three views</text>
</g>
</svg>
`;
    const svgPath = join(output, 'dual-land-surface.svg');
    writeFileSync(svgPath, sheet);
    execFileSync('rsvg-convert', [svgPath, '--output', join(output, 'dual-land-surface.png')]);
}
