// Generate editable same-scale PCB mockups from the wider #35 placement witness.
// Usage: node docs/eurorack/figures/render-wide-product-pcb-faces.mjs [output directory]
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';

const here = dirname(fileURLToPath(import.meta.url));
const repo = resolve(here, '../../..');
const output = resolve(process.argv[2] ?? here);
const read = file => JSON.parse(readFileSync(join(repo, file), 'utf8'));
const fit = read('hardware/eurorack/cv-placement/two-board/wide-placement.json');
const panels = read('hardware/panel/concept/wide-placement/layout-centers.json');
const scale = 4.45;
const faceY = 196;
const cardWidth = 526;
const xGap = 20;
const svgWidth = 3 * cardWidth + 2 * xGap + 48;
const svgHeight = 881;
const bronze = '#c79d63';
const cream = '#f2f4df';
const smt = '#303936';
const size = box => [box[2] - box[0], box[3] - box[1]];
const center = box => [(box[0] + box[2]) / 2, (box[1] + box[3]) / 2];
const round = value => Math.round(value * 1000) / 1000;
const range = count => Array.from({length: count}, (_, i) => i);
const esc = str => String(str).replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"','&quot;');
const rect = (x, y, w, h, attrs='') => '<rect x="' + round(x) + '" y="' + round(y) + '" width="' + round(w) + '" height="' + round(h) + '" ' + attrs + '/>';
const circ = (x, y, r, attrs='') => '<circle cx="' + round(x) + '" cy="' + round(y) + '" r="' + round(r) + '" ' + attrs + '/>';
const label = (x,y,str,attrs='') => `<text x="${round(x)}" y="${round(y)}" ${attrs}>${esc(str)}</text>`;
const mark = (x,y,str,px=1.65) => label(x,y,str,`class="silk" font-size="${px}" text-anchor="middle"`);
const body = (w,h,fill,rx=.24) => rect(-w/2,-h/2,w,h,`fill="${fill}" stroke="#172827" stroke-width=".12" rx="${rx}"`);
const pad = (x,y,w,h) => rect(x-w/2,y-h/2,w,h,`fill="${bronze}" stroke="#9e7545" stroke-width=".09" rx=".09"`);

function dip(w, h, pins, colour) {
    const leadPitch = Math.min(1.27,(h-.4)/Math.max(1,pins/2-1));
    const pinsY = range(pins/2).map(i => (i-(pins/2-1)/2)*leadPitch);
    return pinsY.map(y => pad(-w/2,y,1.4,.48)+pad(w/2,y,1.4,.48)).join('') + body(w,h,colour) + circ(-w*.34,-h*.35,.24,'fill="#829588"');
}

function passive(site, w, h) {
    const match = /(?:R_|C_)(0603|0805|1206|1210)/.exec(site.package ?? '');
    const standard = { '0603':[1.6,.8], '0805':[2,1.25], '1206':[3.2,1.6], '1210':[3.2,2.5] };
    const [bw,bh] = match ? standard[match[1]] : [Math.min(w*.62,2.75),Math.min(h*.66,1.25)];
    const isCap = /Capacitor|^C_/.test(site.package ?? '') || /C\d+$/.test(site.ref);
    const color = isCap ? '#baa27a' : '#2d3634';
    return pad(-bw*.64,0,bw*.43,bh*1.03)+pad(bw*.64,0,bw*.43,bh*1.03)+body(bw,bh,color,.13)+rect(-bw*.32,-bh*.38,bw*.64,.11,'fill="#ece1ba" opacity=".3"');
}

function component(site) {
    const {ref, package: name='', rotation=0, box} = site;
    const [x,y] = center(box);
    let [w,h] = size(box);
    if (rotation % 180) [w,h] = [h,w];
    let art;
    if (/SOIC|SMDIP|AQ[WY]/.test(name)) {
        const pins = Number(/SOIC-(\d+)|SMDIP-(\d+)/.exec(name)?.slice(1).find(Boolean) ?? (/AQY/.test(name) ? 4 : 8));
        art = dip(Math.max(2.9,w*.62),Math.max(3,h*.82),pins,smt);
    } else if (/SOT-23|SOT23/.test(name)) {
        const lead = Math.min(1.02,h*.27);
        const rightPins = /SOT-23-5/.test(name) ? [-lead, 0, lead] : [0];
        art = pad(-w*.24,-lead,.65,.53)+pad(-w*.24,lead,.65,.53)+rightPins.map(y=>pad(w*.24,y,.78,.53)).join('')+body(Math.min(w*.45,1.5),Math.min(h*.8,2.8),smt,.14);
    } else if (/TestPoint|TP_/.test(name)) {
        art = circ(0,0,Math.min(w,h)*.28,`fill="${bronze}"`)+circ(0,0,.28,'fill="#f1e0b5"');
    } else if (/THT|Film/.test(name)) {
        art = body(w*.67,h*.75,/Resistor/.test(name) ? '#7c7466' : '#ae7045');
        art += pad(-w*.38,0,.65,.65)+pad(w*.38,0,.65,.65);
    } else if (/Diode|SOD|SMA|SMB/.test(name)) {
        art = pad(-w*.31,0,.85,h*.57)+pad(w*.31,0,.85,h*.57)+body(w*.62,h*.62,'#222c2d',.16)+rect(w*.15,-h*.27,w*.075,h*.54,'fill="#b6b7ab"');
    } else {
        art = passive(site,w,h);
    }
    return `<g class="packed" data-ref="${esc(ref)}" transform="translate(${round(x)} ${round(y)}) rotate(${rotation})"><title>${esc(ref)} · ${esc(name)}${site.group ? ' · '+esc(site.group) : ''}</title>${art}</g>`;
}

function via(x,y,r=.55) {
    return circ(x,y,r,`fill="${bronze}" stroke="#e1b687" stroke-width=".09"`) + circ(x,y,r*.48,'fill="#122121"');
}

function platedTail(box) {
    const [x,y] = center(box);
    const [w,h] = size(box);
    // A wire/lead enters the opposing face at the center of its retained pad reserve.
    return via(x,y,Math.min(.84,w*.32,h*.32));
}

function header(w,h,columns,pitch) {
    const sites = range(columns).map(i => (i-(columns-1)/2)*pitch);
    const slots = sites.flatMap(x => [-h*.22,h*.22].map(y => rect(x-.26,y-.26,.52,.52,'fill="#121c1e" stroke="#a99779" stroke-width=".14" rx=".075"'))).join('');
    return body(w,h,'#29383b',.36) + rect(-w*.46,-h*.40,w*.92,.19,'fill="#7d9898" opacity=".55"') + slots;
}

function fixedPart(site, control) {
    const {ref, package: name='', box} = site;
    // For shafts and sockets, use the front panel axis. A KiCad footprint's anchor
    // can instead lie at pin 1. Opposite-face plated tails retain their own centers.
    const [x,y] = control?.position ?? center(box);
    const [w,h] = size(box);
    let drawing;
    let id;
    if (/^J[12]$/.test(ref)) {
        drawing = header(w-.6,h-.45,ref==='J1'?15:10,1.27);
        id = [x,y-h*.62,ref];
    } else if (/^J5$/.test(ref) && /IDC|PinHeader|Connector/.test(name)) {
        drawing = header(w*.82,h*.75,5,2.54);
        id = [x,y+h*.28,'POWER',1.03];
    } else if (/Seed3/.test(name) || ref==='J3') {
        // The separately drawn module and plated tails expose this daughterboard socket.
        drawing = '';
    } else if (ref==='J4' && /JST/.test(name)) {
        drawing = rect(-1.7,-1.3,3.4,2.6,'fill="none" stroke="#78938a" stroke-width=".13" stroke-dasharray=".3 .25"')
            + [-1,0,1].map(offset=>pad(.8,offset,.86,.48)).join('');
        id = [x,y+2.45,'J4 DNP',1.05];
    } else if (/NetTie/.test(name)) {
        drawing = pad(0,0,w*.72,h*.58);
    } else if (/TestPoint/.test(name)) {
        drawing = circ(0,0,.75,`fill="${bronze}" stroke="#e1b687" stroke-width=".08"`);
    } else if (/Qingpu|Audio/.test(name)) {
        drawing = body(9,9.1,'#283639',.47) + circ(0,0,3.85,'fill="#acb9b0" stroke="#4c605a" stroke-width=".3"')+circ(0,0,2.72,'fill="#4b6160"')+circ(0,0,1.68,'fill="#10201d"');
    } else if (/Potentiometer|Encoder/.test(name)) {
        const isSelector = /Encoder/.test(name);
        drawing = body(isSelector?11.5:9.5,isSelector?11.5:11.0,'#42514e',.48) + circ(0,0,isSelector?4.2:3.9,'fill="#8d9a95" stroke="#cad6c8" stroke-width=".27"')+circ(0,0,3,'fill="#425458" stroke="#b3bab4" stroke-width=".20"')+rect(-2.5,-.46,5,.92,'fill="#1e3334" rx=".16"');
    } else if (/E-Switch|Toggle/.test(name)) {
        drawing = body(7.1,8.2,'#9aa9a0',.42) + circ(0,0,2.73,'fill="#65776f" stroke="#e4eee3" stroke-width=".32"') + rect(-.82,-3,1.64,4.7,'fill="#283e3b" rx=".7"');
    } else if (/^DS/.test(ref) || /Houkem/.test(name)) {
        drawing = body(12,7.2,'#142520',.4) + rect(-5.3,-2.9,10.6,5.8,'fill="#071f19" stroke="#477162" stroke-width=".24" rx=".35"');
        id = [x,y+1.75,'42',4.5];
    } else if (/^FX|LED/.test(ref+name)) {
        drawing = circ(0,0,1.63,'fill="#264735" stroke="#94bcaa" stroke-width=".18"') + circ(0,0,1.25,'fill="#61c2a1"');
    } else if (/^U80$/.test(ref)) {
        drawing = body(w*.85,h*.69,'#253c3a',.40);
        id = [x,y+.62,'5 V'];
    } else if (/^H/.test(ref)) {
        drawing = via(0,0,Math.min(w,h)*.31);
    } else if (/DO-41/.test(name)) {
        drawing = `<g transform="rotate(${h>w?90:0})">${rect(-Math.max(w,h)*.36,-.17,Math.max(w,h)*.72,.34,'fill="#a1b2a9"')}${body(5,2.22,'#2c3837')}${rect(-1.98,-.93,.34,1.86,'fill="#c7d1c4"')}</g>`;
    } else {
        drawing = (/^C8/.test(ref) ? circ(0,0,Math.min(w,h)*.41,'fill="#546a62" stroke="#c6ccc2" stroke-width=".26"') : body(w*.68,h*.74,'#343b33'));
    }
    return { svg: `<g class="fixed" data-ref="${esc(ref)}" transform="translate(${round(x)} ${round(y)})"><title>${esc(ref)} · ${esc(name)}</title>${drawing}</g>`, id };
}

function frontControls(id) {
    if (id==='processor') return {};
    const spec = panels[id];
    const [datumX,datumY] = fit.panelDatum;
    const layout = {
        RV_M1:['pot_drive','GAIN'], RV_M2:['pot_noise_gate','THRSH'], RV_M3:['pot_level','VOL'],
        RV_M4:['pot_bass','LOW'], RV_M5:['pot_mid','MID'], RV_M6:['pot_treble','HIGH'],
        J_M1:['cv_drive','GAIN.CV'], J_M2:['cv_noise_gate','THRSH.CV'], J_M3:['cv_level','VOL.CV'],
        J_M4:['cv_bass','LOW.CV'], J_M5:['cv_mid','MID.CV'], J_M6:['cv_treble','HIGH.CV'],
        SW31:['pot_preset','SEL'], [id==='mono'?'J_M8':'J_M7']:['cv_preset','SEL.CV'],
        J201:['audio_in_l',id==='mono'?'IN':'IN.L'], J202:['audio_out_l',id==='mono'?'OUT':'OUT.L'],
        J211:['audio_in_r','IN.R'], J212:['audio_out_r','OUT.R'],
        FX_L_MECH:['led_l'], FX_R_MECH:['led_r'], SW1:['toggle_l'], SW2:['toggle_r'], J21:['gate_l'], J27:['gate_r'], DS_MECH:['display'],
    };
    return Object.fromEntries(Object.entries(layout)
        .filter(([, [key]])=>spec.centers[key])
        .map(([ref, [key, text]])=>{
            const [u,v] = spec.centers[key];
            const position = [datumX + u - spec.width_mm/2, datumY + v];
            const label = text && [position[0],position[1]+(key.startsWith('pot')?7.2:5.6),text,1.29];
            return [ref,{position,label}];
        }));
}

function seedOverlay() {
    const {box, socketPads, portCenter:[portX,portY]} = fit.seed;
    const [x,y] = center(box), [w,h] = size(box);
    const sockets = socketPads.map(platedTail).join('');
    const rectangles = rect(box[0],box[1],w,h,'fill="url(#daughter)" stroke="#81a77a" stroke-width=".3" rx=".72"')
        + rect(x-5.65,y-5.8,11.3,11.6,'fill="#293431" stroke="#101916" stroke-width=".3" rx=".32"')
        + rect(x-3.9,y+9.6,7.8,8.1,'fill="#273730" stroke="#152822" stroke-width=".25" rx=".30"')
        + rect(portX-4.65,portY-.23,9.30,6.0,'fill="#b4bcb1" stroke="#e3e8da" stroke-width=".25" rx=".4"')
        + rect(portX-3.75,portY-.14,7.50,1.23,'fill="#344844" rx=".35"');
    return { svg:`<g class="seed" data-component="Seed3"><title>Removable Seed3 and socket positions</title>${rectangles}${sockets}</g>`, id:[x,y-8,'SEED3',2.3] };
}

function boardPath(board) {
    const b = board.outline;
    const perimeter = board.perimeter;
    if (perimeter) {
        return `<polygon points="${perimeter.map(p=>p.map(round).join(',')).join(' ')}"`;
    }
    const [w,h] = size(b);
    return `<rect x="${b[0]}" y="${b[1]}" width="${w}" height="${h}" rx=".62"`;
}

function renderBoard(id, board, face, vertical, horizontal) {
    const [x0,y0,x1] = board.outline;
    const reverse = face==='B';
    const signedScale = reverse ? -scale : scale;
    const originX = horizontal - (x0+x1)/2*signedScale;
    const originY = vertical-y0*scale;
    const projectX = x => originX+signedScale*x;
    const projectY = y => originY+scale*y;
    const kind = `${id}-${face}`;
    const outline = boardPath(board);
    const allReserves = board.reserves.filter(p=>p.face===face);
    const reserve = allReserves.filter(p=>/prog|sweep|boot|slot|notch|relief/i.test(p.ref) && !/original/i.test(p.ref));
    const paint = [outline+` id="board-${kind}" fill="url(#mask)" stroke="#6c806b" stroke-width=".31"/>`];
    const reserveInk = [];
    for (const span of reserve) {
        const [w,h]=size(span.box);
        const [x,y]=span.box;
        reserveInk.push(`<g class="reserve"><title>${esc(span.ref)}</title>${rect(x,y,w,h,'fill="url(#cable-hatch)" stroke="#d8a05f" stroke-width=".29" stroke-dasharray="1.1 .65" rx=".20"')}</g>`);
    }
    if (reserveInk.length) {
        const clip = `laminate-${kind}`;
        paint.push(`<defs><clipPath id="${clip}">${outline}/></clipPath></defs><g clip-path="url(#${clip})">${reserveInk.join('')}</g>`);
    }
    for (const placed of [...board.fixed, ...board.packed].filter(p => p.face !== face)) {
        if (!/Seed3/.test(placed.package ?? '')) paint.push(...(placed.tails ?? []).map(platedTail));
    }
    for (const packed of board.packed.filter(p=>p.face===face)) paint.push(component(packed));
    const controls = face==='F' ? frontControls(id) : {};
    const fixed = board.fixed.filter(p=>p.face===face).map(site=>fixedPart(site,controls[site.ref]));
    if (face==='F') {
        const refs = new Set(board.fixed.filter(p=>p.face===face).map(p=>p.ref));
        for (const ref of Object.keys(controls)) assert(refs.has(ref),`${id} control ${ref}`);
    }
    if(id==='processor'&&face==='B') fixed.push(seedOverlay());
    const labels = fixed.filter(p=>p.id).map(p=>p.id);
    labels.push(...Object.values(controls).flatMap(p=>p.label?[p.label]:[]));
    if (id === 'processor' && face === 'F') {
        const audioAmplifier = board.packed.find(site => site.ref === 'U20');
        if (audioAmplifier) {
            const [x, y] = center(audioAmplifier.box);
            labels.push([x, y + .4, 'U20', 1.1]);
        }
    }
    paint.push(...fixed.map(p=>p.svg));
    const silk = labels.map(([x,y,text,pixels])=>mark(projectX(x),projectY(y),text,(pixels??1.55)*scale)).join('');
    const description = `${id === 'processor' ? 'Shared Processing' : panels[id].panel_mark.name + ' I/O'} ${face === 'F' ? 'front' : 'back'} face`;
    return `<g class="pcb-face" data-board="${id}" data-face="${face}" aria-label="${description}"><title>${description}</title><g transform="translate(${round(originX)} ${round(originY)}) scale(${signedScale} ${scale})">${paint.join('')}</g>${silk}</g>`;
}

const boards = [
    {id:'mono',title:panels.mono.panel_mark.name,detail:'8 HP Mono I/O',faces:['Panel side','Processing side'],filled:'B'},
    {id:'processor',title:'Shared Processing',detail:'39 × 113 mm',faces:['I/O side','Rack side'],filled:'F'},
    {id:'stereo',title:panels.stereo.panel_mark.name,detail:'10 HP Stereo I/O',faces:['Panel side','Processing side'],filled:'B'},
];

const pictures = boards.map((spec,i) => {
    const board = fit.boards[spec.id];
    assert(board?.packed.length > 0,spec.id);
    assert.equal(new Set(board.packed.map(p=>p.ref)).size,board.packed.length,`${spec.id} reference duplication`);
    const left = 24 + i*(cardWidth+xGap);
    const frame = rect(left,106,cardWidth,662,'fill="#fcfdfb" stroke="#cbdad1" stroke-width="1.2" rx="16"');
    const names = label(left+20,140,spec.title,'class="board-title"')+label(left+cardWidth-20,140,spec.detail,'class="board-detail" text-anchor="end"');
    const views = ['F','B'].map((face,n)=>{
        const x = left+cardWidth*(n===0?.25:.75);
        const assembly = face===spec.filled ? ' · SMT' : '';
        const number = board.packed.filter(p=>p.face===face).length;
        const subtitle = face===spec.filled ? `${number} trial placement sites` : spec.id==='processor'?'Seed3, power and solder tails':'Through-hole controls';
        return label(x,174,`${spec.faces[n]}${assembly}`,'class="face-title" text-anchor="middle"')+renderBoard(spec.id,board,face,faceY,x)+label(x,743,subtitle,'class="face-caption" text-anchor="middle"');
    });
    return `<g id="${spec.id}-pair">${frame}${names}${views.join('')}</g>`;
});
const iconY=805;
const key = [
    [31,rect(31,iconY-11,24,13,'fill="#263537" stroke="#ba9861" stroke-width="2" rx="2"'),'Component outline'],
    [282,circ(289,iconY-5,5,`fill="${bronze}"`)+circ(289,iconY-5,2.5,'fill="#132320"'),'Plated pad or solder tail'],
    [584,rect(584,iconY-12,24,14,'fill="url(#cable-hatch)" stroke="#d69148" stroke-width="1.3" stroke-dasharray="3 2" rx="2"'),'PROG component clearance'],
    [1393,`<path d="M1393 ${iconY-13}v8h${10*scale}v-8" fill="none" stroke="#486059" stroke-width="1.4"/>`,'10 mm'],
];
const legend = key.map(([x,svg,title])=>svg+label(x+(title==='10 mm'?58:35),iconY,title,'class="body-text"')).join('');

mkdirSync(output,{recursive:true});
const artwork = join(output,'wide-product-pcb-faces.svg');
writeFileSync(artwork,`<svg xmlns="http://www.w3.org/2000/svg" width="${svgWidth}" height="${svgHeight}" viewBox="0 0 ${svgWidth} ${svgHeight}" role="img" aria-labelledby="title desc">
<title id="title">Wider Eurorack PCB mockups</title>
<desc id="desc">Both sides of the centered 8 HP Mono and 10 HP Stereo I/O boards and their shared 39 millimeter Processing board. The one-sided SMT assembly trial uses the Processing-facing back of each I/O board and the front of the Processing board.</desc>
<defs>
  <linearGradient id="mask" x2="1" y2="1"><stop stop-color="#20554e"/><stop offset=".53" stop-color="#1c4440"/><stop offset="1" stop-color="#0e3c35"/></linearGradient>
  <linearGradient id="daughter" x2=".8" y2="1"><stop stop-color="#426c44"/><stop offset="1" stop-color="#2d5238"/></linearGradient>
  <pattern id="cable-hatch" patternUnits="userSpaceOnUse" width="2.2" height="2.2" patternTransform="rotate(28)"><rect width="2.2" height="2.2" fill="#bf7835" opacity=".24"/><path d="M 0 0 V 2.2" stroke="#e3b063" stroke-width=".54" opacity=".64"/></pattern>
</defs>
<style>
text{font-family:Arial,Helvetica,sans-serif;fill:#233c37}.headline{font-weight:700;font-size:35px;letter-spacing:-.7px}.body-text,.board-detail{font-size:16px;fill:#486059}.board-title{font-size:23px;font-weight:700}.face-title{font-size:17px;font-weight:700}.face-caption{font-size:15px;fill:#41594f}.silk{fill:${cream};font-weight:700;paint-order:stroke;stroke:#142d28;stroke-width:1.4px;stroke-linejoin:round}.silk:empty{display:none}
</style>
<rect width="100%" height="100%" fill="#ecf1ed"/>
${label(28,49,'Wider Eurorack PCB mockups','class="headline"')}
${label(28,78,'Same scale · Single-sided SMT placement trial · 8 HP Mono and 10 HP Stereo','class="body-text"')}
${pictures.join('\n')}
${legend}
${label(31,847,'PCB silhouettes show the trial PROG cutouts. Routing, cable motion, and assembled clearances remain open.','class="body-text"')}
</svg>\n`);
execFileSync('rsvg-convert',['--zoom','1.6',artwork,'-o',join(output,'wide-product-pcb-faces.png')]);
