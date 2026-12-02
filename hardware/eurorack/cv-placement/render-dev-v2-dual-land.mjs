// node render-dev-v2-dual-land.mjs REPOSITORY KICAD_MODELS OUTPUT
import { execFileSync } from 'node:child_process';
import { mkdirSync, readFileSync, writeFileSync, existsSync } from 'node:fs';
import { join, resolve, dirname } from 'node:path';

const [repository, stockModels, output] = process.argv.slice(2).map(x => resolve(x));
if (!repository || !stockModels || !output) throw Error('Provide repository, KiCad stock models and output path');
mkdirSync(output, {recursive:true});

const eurorack = join(repository, 'hardware/eurorack');
const overlay = join(repository, 'build/eurorack-cv-fit');
const ioPath = join(eurorack, 'dev-v2/t3k-euro-dev-v2.kicad_pcb');
const corePath = join(eurorack, 'processor/t3k-euro-processor.kicad_pcb');
const ioBoard = readFileSync(ioPath, 'utf8');
const mechanics = readFileSync(join(overlay, 'bases/dev-v2-base.kicad_pcb'),'utf8');
const fullIo = readFileSync(join(overlay, 'dev-v2-io-partition-smt/dev-v2.kicad_pcb'),'utf8');
const fullCore = readFileSync(join(overlay, 'dev-v2-io-partition-smt/processor.kicad_pcb'),'utf8');
const footprint = /^\t\(footprint "([^"]+)"[\s\S]*?^\t\)/gm;
const pad = /^\t\t\(pad "([^"]+)" (thru_hole|smd)[\s\S]*?^\t\t\)/gm;
const model = /^\t\t\(model [\s\S]*?^\t\t\)\n?/gm;
const localPath = '${KIPRJMOD}/';
const catalog = {
    'R_Axial_P7.62mm_or_1206': ['R','R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal','R_1206_3216Metric',[3.81,0],1.55,[1.30,1.75,0.192308],0,true],
    'R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal': ['R',null,'R_1206_3216Metric',[3.81,0],1.55,[1.30,1.75,0.192308],0,false],
    'C_Radial_P2.50mm_or_1206': ['C','C_Disc_D5.0mm_W2.5mm_P2.50mm','C_1206_3216Metric',[1.25,3],1.5625,[1.325,1.8,.188679],0,true],
    'C_Disc_D5.0mm_W2.5mm_P2.50mm': ['C',null,'C_0603_1608Metric',[1.25,0],.8625,[1.075,.95,.25],90,false],
};

const ref = block => block.match(/\(property "Reference" "([^"]+)"/)[1];
const val = block => block.match(/\(property "Value" "([^"]+)"/)[1];
const pos = block => block.match(/\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)/).slice(1).map(x=>Number(x ?? 0));
const net = block => block.match(/\(net ("[^"]+")\)/)?.[1];
const insertFootprint = (block, extra) => block.slice(0,-3) + '\n' + extra + '\n\t)';
const insertBoard = (board, extra) => board.replace(/\n\)\s*$/, '\n'+extra+'\n)\n');
const trim = x => Number(x.toFixed(5));
const global = ([x,y,angle], [u,v]) => {
    const theta=angle*Math.PI/180;
    return [trim(x+u*Math.cos(theta)+v*Math.sin(theta)),trim(y-u*Math.sin(theta)+v*Math.cos(theta))];
};

const footprints = board => new Map([...board.matchAll(footprint)].map(([block])=>[ref(block),block]));
const savedMechanics = footprints(mechanics);
const nativeFootprints = footprints(ioBoard);
const proxyRefs = new Set([
    'RV_CV1','RV_CV2','RV_CV3','RV_CV4','RV_CV5','RV_CV6',
    'J_CV1','J_CV2','J_CV3','J_CV4','J_CV5','J_CV6','J_CV7',
    'D_CV1','D_CV2','DS_CV1',
]);
const proxies = [];
for (const reference of proxyRefs) {
    if (!savedMechanics.has(reference)) throw Error('Missing saved mechanical proxy '+reference);
    if (!nativeFootprints.has(reference)) proxies.push(savedMechanics.get(reference));
}
const fixedId = nativeFootprints.get('R305');
const fixedIdValue = '2.7 kΩ / 1%';
if (!fixedId || val(fixedId) !== fixedIdValue ||
    !fixedId.includes('(net "/FRONTEND_ID_ADC")') || !fixedId.includes('(net "/AGND")') ||
    nativeFootprints.has('JP10') || /\(net "\/Panel ID selector\/ID_/.test(ioBoard)) {
    throw Error(`Dev v2 native source must carry the fixed 0x3 Panel ID with R305 at ${fixedIdValue}`);
}
const mechanicalBase = insertBoard(ioBoard, proxies.join('\n'));
const readSegments = board => [...board.matchAll(/^\t\(segment [^\n]*\)$/gm)].map(([segment])=>segment);
const nativeSegments = readSegments(ioBoard);
const tieKey = (start,end,signal) => JSON.stringify([[start.join(' '),end.join(' ')].sort(),signal]);
const routedTies = new Set(nativeSegments.map(segment=>{
    const readPoint = name => segment.match(new RegExp('\\('+name+' ([-\\d.]+) ([-\\d.]+)\\)')).slice(1).map(Number);
    return tieKey(readPoint('start'),readPoint('end'),net(segment));
}));

// Refresh the saved baseline with current native parts and copper, preserving
// the independent CV candidate placement in its previously reviewed XY locations.
const fullOverlay = footprints(fullIo);
const removedNativeRefs = [...savedMechanics.keys()].filter(reference=>
    !nativeFootprints.has(reference) && !proxyRefs.has(reference));
if (readSegments(fullIo).length) throw Error('The saved CV overlay already contains copper segments');
const currentFullIo = insertBoard(fullIo.replace(footprint,block=>{
    const reference = ref(block);
    if (nativeFootprints.has(reference)) return nativeFootprints.get(reference);
    return removedNativeRefs.includes(reference)?'':block;
}), [...nativeFootprints].filter(([reference])=>!fullOverlay.has(reference))
    .map(([,block])=>block).concat(nativeSegments).join('\n'));
const ioCandidates = [...fullOverlay.keys()].filter(reference=>!savedMechanics.has(reference));
const coreFootprints = footprints(fullCore);
const nativeCoreRefs = footprints(readFileSync(corePath,'utf8'));
const coreCandidates = [...coreFootprints.keys()].filter(reference=>!nativeCoreRefs.has(reference));
if (ioCandidates.length!==189 || coreCandidates.length!==58) throw Error('Unexpected CV candidate inventory');
const sites=[];
const shortTies=[];
const dual = mechanicalBase.replace(footprint,(block,library)=>{
    const type=library.split(':').at(-1);
    const opts=catalog[type];
    if (!opts) return block;
    const [kind,through,chip,center,spacing,dimensions,rotation,existing]=opts;
    const pads=[...block.matchAll(pad)];
    const legs=pads.filter(m=>m[2]==='thru_hole').sort((a,b)=>Number(a[1])-Number(b[1]));
    if (legs.length!==2) throw Error('Unexpected passive pad list on '+ref(block));
    const placement=pos(block);
    const openings=[];
    for (const [index,[lead,pin]] of legs.entries()) {
        const slide=(index===0?-spacing:spacing);
        const target=existing?pos(pads.find(m=>m[1]===pin&&m[2]==='smd')[0]).slice(0,2)
                             :rotation?[center[0],center[1]+slide]:[center[0]+slide,center[1]];
        const signal=net(lead);
        if (!signal) throw Error('Missing native passive net for '+ref(block));
        if (!existing) {
            const [w,h,corner]=dimensions;
            openings.push(`\t\t(pad "${pin}" smd roundrect (at ${target.join(' ')} ${placement[2]+rotation}) (size ${w} ${h})\n\t\t\t(layers "F.Cu" "F.Mask") (roundrect_rratio ${corner}) (net ${signal})\n\t\t)`);
        }
        const start = global(placement,pos(lead));
        const end = global(placement,target);
        if (!routedTies.has(tieKey(start,end,signal))) {
            shortTies.push(`\t(segment (start ${start.join(' ')}) (end ${end.join(' ')})\n\t\t(width 0.20) (layer "F.Cu") (net ${signal}))`);
        }
    }
    sites.push({reference:ref(block),value:val(block),kind,source:library,through:through??type,smt:chip,existing,center,rotation});
    if (existing) return block;
    let next=block;
    if (rotation===90) {
        // The geometry trial uses the 1.40 mm plated land and 3.30 mm depth
        // screened in ADR 0010. The hole dimensions and pitch stay fixed.
        next=next.replace(pad,(original,_n,style)=>style==='thru_hole'?original.replace(/\(size 1\.6 1\.6\)/,'(size 1.4 1.4)'):original);
        next=next.replace(/^\t\t\(fp_rect[\s\S]*?^\t\t\)/gm,item=>item.includes('F.CrtYd')
            ?item.replace('(start -1.5 -1.5)','(start -1.5 -1.65)').replace('(end 4 1.5)','(end 4 1.65)'):item);
    }
    return insertFootprint(next,openings.join('\n'));
});
if (sites.length!==44 || shortTies.length!==86) throw Error('Unexpected passive ledger for fixed-ID Dev v2');
const sameCopper=insertBoard(dual,shortTies.join('\n'));
const byRef = new Map(sites.map(site=>[site.reference,site]));

function partModel(site,smt) {
    const family=site.kind==='R'?'Resistor':'Capacitor';
    const pack=smt?site.smt:site.through;
    const filename=join(stockModels,`${family}_${smt?'SMD':'THT'}.3dshapes`,pack+'.step');
    if (!existsSync(filename)) throw Error('Missing stock model '+filename);
    const [x,y]=smt?site.center:[0,0];
    return `\t\t(model ${JSON.stringify(filename)}\n\t\t\t(offset (xyz ${x} ${-y} 0))\n\t\t\t(scale (xyz 1 1 1))\n\t\t\t(rotate (xyz 0 0 ${smt?site.rotation:0}))\n\t\t)`;
}
function preview(source,nativePath,assembly) {
    const board=source.replaceAll(localPath,dirname(nativePath)+'/');
    if (assembly==='bare') return board.replace(model,'');
    if (!assembly) return board;
    return board.replace(footprint,block=>{
        const site=byRef.get(ref(block));
        return site?insertFootprint(block.replace(model,''),partModel(site,assembly==='smt-passives')):block;
    });
}
function write(name,board,side='top',doRender=true) {
    const native=join(output,name+'.kicad_pcb');
    writeFileSync(native,board);
    if (doRender) execFileSync('kicad-cli', ['pcb','render','--width','1700','--height','1000','--side',side,
        '--zoom','.92','--rotate','-18,0,0','--background','transparent','--output',join(output,name+'.png'),native],{stdio:'inherit'});
}

write('dev-v2-comparison-base',preview(mechanicalBase,ioPath,null),'top',false);
for (const state of ['bare','through-hole','smt-passives']) write(`dev-v2-${state}`,preview(sameCopper,ioPath,state));
write('dev-v2-full-cv-smt',preview(currentFullIo,ioPath,'through-hole'));
write('processor-v2-full-cv-smt',preview(fullCore,corePath,null));
const nativeCore = preview(readFileSync(corePath,'utf8'),corePath,null);
const seedModel = join(repository,'hardware/pcb/3d-models/ES_Daisy_Seed3_Rev5.step');
if (!existsSync(seedModel)) throw Error('Missing official Seed3 STEP model '+seedModel);
let seedSockets=0;
const coreWithSeed = nativeCore.replace(footprint,(block,library)=>{
    if (ref(block)!=='J3' || !library.startsWith('T3K_Processor:Seed3_Socket_')) return block;
    seedSockets+=1;
    return insertFootprint(block,[
        '\t\t(model '+JSON.stringify(seedModel),
        '\t\t\t(offset (xyz 16.65 1.45 10.50))',
        '\t\t\t(scale (xyz 1 1 1))',
        '\t\t\t(rotate (xyz 0 0 -180))',
        '\t\t)',
    ].join('\n'));
});
if (seedSockets!==1) throw Error('Expected one native Seed3 socket');
write('processor-v1-native-with-seed-rack-face',coreWithSeed,'bottom');
const currentIOFootprints = footprints(currentFullIo);
const cvSitesWithPadNets = [
    ...ioCandidates.map(reference=>currentIOFootprints.get(reference)),
    ...coreCandidates.map(reference=>coreFootprints.get(reference)),
].filter(block=>/\(net "/.test(block)).length;
writeFileSync(join(output,'passive-sites.json'),JSON.stringify({
    nativeDesignatorFootprints:nativeFootprints.size,
    mechanicalProxies:proxies.length,
    existingAlternateSites:sites.filter(site=>site.existing).length,
    proposedAlternateSites:sites.filter(site=>!site.existing).length,
    resistors:sites.filter(site=>site.kind==='R').length,
    capacitors:sites.filter(site=>site.kind==='C').length,
    temporaryLocalTies:shortTies.length,
    nativeSegments:nativeSegments.length,
    overlay:{ioCvSites:ioCandidates.length,processorCvSites:coreCandidates.length,cvSitesWithPadNets,removedNativeRefs},
    sites,
},null,2)+'\n');
