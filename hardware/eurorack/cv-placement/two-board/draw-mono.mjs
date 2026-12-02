import fs from 'node:fs';
import path from 'node:path';
const dir=process.argv[2];
if (!dir) throw Error('Usage: node draw-mono.mjs OUTPUT [PLACEMENT_FILE]');
const file=process.argv[3]??'smt-frontier-3face-exact-margin0.2-guard9-109_110.json';
const geometry=JSON.parse(fs.readFileSync(path.join(dir,'geometry.json'),'utf8'));
const all=JSON.parse(fs.readFileSync(path.join(dir,file),'utf8'));
const slot=JSON.parse(fs.readFileSync(path.join(dir,'area.json'),'utf8')).optionalProgSlot;
const faces=['mono:B','processor:F','processor:B'];
const best=all.filter(r=>r.count===247&&!r.nativeMiss)
   .sort((a,b)=>a.tally['processor:B']-b.tally['processor:B'])[0]
   ?? all.sort((a,b)=>+(a.nativeMiss>0)-+(b.nativeMiss>0)||b.count-a.count||a.missArea-b.missArea)[0];
const names={
  'mono:B':['Mono I/O','Processor-facing side'],
  'processor:F':['Processor','I/O-facing side'],
  'processor:B':['Processor','Seed3 / rack side'],
};
const fixed={
  processor:/^(?:J[1-5]$|H[0-9]+$|M[H0-9]|FID|D8[0-3]$|C8[0-3]$|U80$|NT1$|TP)/,
  mono:/^(?:J[0-9_]|H[0-9]+$|M[H0-9]|RV_|SW|DS_|FX_|FID|TP)/,
};
const palette={
  gain:'#79b6e9',thrsh:'#79b6e9',vol:'#79b6e9',low:'#79b6e9',mid:'#79b6e9',high:'#79b6e9',
  shared:'#aa98dc',sel:'#e17951',pot_refs:'#78c0ac',
  wiper_gain_low:'#78c0ac',wiper_thrsh_mid:'#78c0ac',wiper_vol_high:'#78c0ac',native:'#96a4a0',
};
const guarded=new Set(['CVSR01','CVSR02','CVSR03','CVSR04','CVSC01','CVSU01','CVSD01','CVSD02']);
const round=(x)=>+x.toFixed(3);
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
const height=858,width=1140,k=5.2,ox=80,dx=250,y0=160;
const display=(x,y,s,c='body',attrs='')=>`<text x="${x}" y="${y}" class="${c}" ${attrs}>${esc(s)}</text>`;
const figures=[];
const overlaps=(a,b)=> a[0]<b[2]-1e-6&&a[2]>b[0]+1e-6&&a[1]<b[3]-1e-6&&a[3]>b[1]+1e-6;
const partCounts={};
const tableRows={};
for(const [i,face] of faces.entries()){
  const [board,side]=face.split(':');
  const cx=ox+i*dx;
  const g=geometry.boardCases['smt-'+board];
  const [xb,yb,xe,ye]=g.outline;
  const upTo=best.variant.includes('under-seed')?'under-seed':'current';
  const obstacles=g.obstacles[side][upTo].filter(r=>r.reserve||fixed[board].test(r.ref));
  const choices=best.fitted.filter(f=>f.face===face);
  for(const [j,f] of choices.entries()){
    if(f.box[0]<xb-1e-6||f.box[1]<yb-1e-6||f.box[2]>xe+1e-6||f.box[3]>ye+1e-6)throw Error('edge '+f.ref);
    if(choices.slice(j+1).some(v=>overlaps(v.box,f.box)))throw Error('overlap '+f.ref);
    if(obstacles.some(v=>overlaps(v.box,f.box)))throw Error('fixed overlap '+f.ref);
  }
  const bb=(x,y)=>[cx+(x-99.5)*k,y0+(y-28.0)*k];
  const rect=(r,attr)=>{
    const [x,y]=bb(r[0],r[1]);
    return `<rect x="${round(x)}" y="${round(y)}" width="${round((r[2]-r[0])*k)}" height="${round((r[3]-r[1])*k)}" ${attr}/>`;
  };
  const data=[];
  data.push(rect(g.outline,'class="board"'));
  for(let mm=30;mm<=140;mm+=10){
    const [x,y]=bb(xb,mm), [x2]=bb(xe,mm);
    data.push(`<path class="grid" d="M ${round(x)},${round(y)} H ${round(x2)}"/>`);
    if(i===0&&mm%20===0)data.push(display(x-19,y+3,mm,'axis'));
  }
  const placed=choices.filter(f=>!f.isNative);
  const rp=choices.length-placed.length;
  partCounts[face]={candidate:placed.length,existingMoved:rp,candidateByGroup:{},existingRepacked:choices.filter(f=>f.isNative).map(f=>f.ref)};
  for(const fg of placed){
    const p=partCounts[face].candidateByGroup;
    p[fg.group]=(p[fg.group]??0)+1;
  }
  tableRows[face]=`${placed.length} CV · ${rp} existing re-placed`;
  for(const item of obstacles){
    const box=item.box;
    const token=item.reserve?'reserve':'fixed';
    data.push(rect(box,`class="${token}"`));
    if(item.reserve&&/Seed3 body/.test(item.ref)){
      const [x,y]=bb(box[0]+0.8,box[1]+3.4);
      data.push(display(x,y,'Seed3 keepout','axis'));
    }
  }
  for(const f of choices){
    const color=palette[f.group]??'#777';
    const pmos=/212EHAX|212S|SMDIP/.test(f.package);
    const rim=pmos?' stroke="#f4fcfb" stroke-width="1.4"':guarded.has(f.ref)?' stroke="#ffd062" stroke-width="1.1"':' stroke="#0b171b" stroke-width=".48"';
    data.push(rect(f.box,`fill="${color}"${rim}`).replace('/>',`><title>${esc(f.ref+' '+f.package)}</title></rect>`));
    if(pmos){
      const [x,y]=bb(f.box[0]+0.7,(f.box[1]+f.box[3])/2+0.5);
      data.push(display(x,y,f.ref.replace(/^CV/,'').replace(/01$/,''),'relay'));
    }
  }
  figures.push(display(cx,119,names[face][0],'panelTitle'));
  figures.push(display(cx,138,names[face][1],'subhead'));
  figures.push(`<clipPath id="board${i}">${rect(g.outline,'')}</clipPath><g clip-path="url(#board${i})">${data.join('')}</g>`);
  figures.push(display(cx,778,tableRows[face],'stat'));
}
const legend=[
  ['#79b6e9','Ordinary parameter cells'],
  ['#e17951','SEL.CV and D26'],
  ['#aa98dc','Shared rails / supervision'],
  ['#78c0ac','Pot references and buffers'],
  ['#96a4a0','Re-placed baseline electronics'],
  ['#536067','Fixed hardware and pad tails'],
  ['url(#hatch)','Mechanical exclusion'],
];
const art=`<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}" role="img" aria-labelledby="t d">
<title id="t">T3K Mono two-board CV placement trial</title>
<desc id="d">Provisional courtyards on three assembly faces, with a second Processor assembly face. This is a geometry study.</desc>
<defs><pattern id="hatch" patternUnits="userSpaceOnUse" width="7" height="7" patternTransform="rotate(40)"><rect width="7" height="7" fill="#293740"/><path d="M 0 0 V 7" stroke="#657680" stroke-width="2"/></pattern></defs>
<style>
text{font-family:Inter,Arial,sans-serif;fill:#e8eff0}.heading{font-size:25px;font-weight:750}.subhead{font-size:13px;fill:#b7c6cc}.panelTitle{font-size:17px;font-weight:720}.stat{font-size:13px;font-weight:700}.body{font-size:13px}.axis{font-size:9px;fill:#bccbd1}.relay{font-size:8px;fill:#102127;font-weight:780}.grid{stroke:#416068;stroke-width:.42;opacity:.65}.board{fill:#172e35;stroke:#91b0b6;stroke-width:1.05}.reserve{fill:url(#hatch);opacity:.8}.fixed{fill:#536067;stroke:#a1acae;stroke-width:.35}
</style>
<rect width="100%" height="100%" fill="#0b171c"/>
${display(62,45,slot?'6 HP Mono · PROG service sensitivity':'6 HP Mono · two-board CV placement','heading')}
${display(62,70,`${best.count}/247 CV sites + ${55-best.nativeMiss}/55 re-placed base sites · 0.25 mm grid · 0.20 mm courtyard spacing`,'subhead')}
${figures.join('')}
${display(826,132,'What is shown','panelTitle')}
${legend.map(([c,t],i)=>`<rect x="828" y="${156+i*31}" width="15" height="15" fill="${c}" stroke="#c8d7da" stroke-width=".6"/>${display(854,168+i*31,t)}`).join('')}
${display(826,408,'White outline identifies PhotoMOS.','subhead')}
${display(826,430,'Gold outlines identify the clustered SEL input.','subhead')}
${display(826,484,'Fixed inter-board mates and panel centers.','subhead')}
${display(826,506,slot?'Central UF006446 service sweep reserved.':'Seed3 underbody and side PROG reserve.','subhead')}
${display(826,528,'Processor rack-face parts are low-profile only.','subhead')}
${display(826,591,'One selected signal crosses per ordinary CV.','subhead')}
${display(826,613,'Routing and physical clearance remain open.','subhead')}
${display(62,817,'All views use the same top-up panel coordinates. Rectangles are placement courtyards, not part body outlines.','subhead')}
</svg>\n`;
fs.writeFileSync(path.join(dir,'mono-cv-placement.svg'),art);
fs.writeFileSync(path.join(dir,'selected.json'),JSON.stringify({...best,partCounts},null,2)+'\n');
console.log(JSON.stringify({method:best.form,margin:best.margin,grid:best.STEP,placed:best.count,
  missingNative:best.nativeMiss,partCounts},null,2));
