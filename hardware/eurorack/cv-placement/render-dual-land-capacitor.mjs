// Usage: node render-dual-land-capacitor.mjs OUTPUT_DIRECTORY KICAD_3D_MODEL_DIRECTORY
import { execFileSync } from 'node:child_process';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join, resolve } from 'node:path';

const [output, modelDirectory] = process.argv.slice(2);
if (!output || !modelDirectory) {
    throw new Error('Supply the output directory and the KiCad 3D model directory.');
}
mkdirSync(output, { recursive: true });
const bare = readFileSync(new URL('dual-land-capacitor-study.kicad_pcb', import.meta.url), 'utf8');
const variants = [
    { id: 'bare', title: 'Unpopulated', caption: 'Separate openings on all four pads' },
    {
        id: 'radial', title: 'Radial through-hole', caption: 'Leads pass through the plated holes',
        model: 'Capacitor_THT.3dshapes/C_Disc_D5.0mm_W2.5mm_P2.50mm.step',
        x: 0, rotation: 0,
    },
    {
        id: 'smt', title: '0603 surface mount', caption: 'The plated holes stay open',
        model: 'Capacitor_SMD.3dshapes/C_0603_1608Metric.step',
        x: 1.25, rotation: 90,
    },
];

const footprintEnd = bare.lastIndexOf(')', bare.indexOf('\n  (segment '));
if (footprintEnd < 0) throw new Error('Missing sample footprint.');
for (const variant of variants) {
    let board = bare;
    if (variant.model) {
        const modelPath = resolve(modelDirectory, variant.model);
        readFileSync(modelPath);
        const model = `
    (model ${JSON.stringify(modelPath)}
      (offset (xyz ${variant.x} 0 0))
      (scale (xyz 1 1 1))
      (rotate (xyz 0 0 ${variant.rotation})))`;
        board = bare.slice(0, footprintEnd) + model + bare.slice(footprintEnd);
    }
    const input = join(output, `compact-capacitor-${variant.id}.kicad_pcb`);
    writeFileSync(input, board);
    execFileSync('kicad-cli', [
        'pcb', 'render', '--width', '680', '--height', '560', '--side', 'top',
        '--zoom', '0.82', '--rotate', '-24,0,12', '--background', 'transparent',
        '--output', join(output, `${variant.id}.png`), input,
    ]);
}

const panels = variants.map(({ id, title, caption }, index) => {
    const x = 23 + 466 * index;
    const image = readFileSync(join(output, `${id}.png`)).toString('base64');
    return `<g transform="translate(${x},0)">
  <text y="91" font-size="22">${title}</text>
  <text y="116" font-size="17" fill="#47606a">${caption}</text>
  <image x="3" y="129" width="425" height="348" href="data:image/png;base64,${image}"/>
</g>`;
});
const preview = `<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="532" viewBox="0 0 1400 532">
<rect width="1400" height="532" fill="#edf2f2"/>
<g fill="#1e2d34" font-family="Arial, sans-serif">
<text x="23" y="41" font-size="29">Compact capacitor footprint in three assembly states</text>
<path d="M 466,72 V 478 M 932,72 V 478" fill="none" stroke="#c4d0d3"/>
${panels.join('\n')}
<text x="23" y="508" font-size="17" fill="#47606a">Same copper, drills and solder mask · 2.50 mm radial lead pitch · 0603 rotated 90°</text>
</g>
</svg>
`;
const svgPath = join(output, 'compact-capacitor-assembly.svg');
writeFileSync(svgPath, preview);
execFileSync('rsvg-convert', [svgPath, '--output', join(output, 'compact-capacitor-assembly.png')]);
