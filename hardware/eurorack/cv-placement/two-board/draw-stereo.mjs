import fs from 'node:fs';

const [resultPath, geometryPath, output]=process.argv.slice(2);
if (!resultPath || !geometryPath || !output) {
    throw Error('Usage: node draw-stereo.mjs RESULT GEOMETRY OUTPUT_SVG');
}
const result=JSON.parse(fs.readFileSync(resultPath,'utf8'));
const geometry=JSON.parse(fs.readFileSync(geometryPath,'utf8')).boardCases['smt-processor'];
const guard=new Set(['CVSU01','CVSR01','CVSR02','CVSR03','CVSR04','CVSD01','CVSD02','CVSC01']);
const k=5, top=130, left0=38, sharedY=28.475;
const colors={board:'#ebf3ec',fixed:'#6e836f',copper:'#a69a88',dashed:'#84927d',core:'#458e86',ordinary:'#3c7e7b',sel:'#6485a4',guard:'#c5832c',relay:'#a55551',existing:'#7b877a',hazard:'#ae4141'};
const filterFixed=/^(?:J[1-5]$|H[0-9]+$|M[H0-9]|FID|D8[0-3]$|C8[0-3]$|U80$|NT1$|TP)/;
let svg='';
const a=x=>Math.round(x*100)/100;
const escape=(text='')=>String(text).replaceAll('&','&amp;').replaceAll('<','&lt;');
function rect(box,{left,x0},props=''){
    const [x1,y1,x2,y2]=box;
    if(x1>=x2||y1>=y2)return;
    svg+=`<rect x="${a(left+(x1-x0)*k)}" y="${a(top+(y1-sharedY)*k)}" width="${a((x2-x1)*k)}" height="${a((y2-y1)*k)}" ${props}/>\n`;
}
function text(x,y,content,props=''){svg+=`<text x="${x}" y="${y}" ${props}>${escape(content)}</text>\n`;}
function clip(box,area) {
    return [Math.max(box[0],area[0]),Math.max(box[1],area[1]),
        Math.min(box[2],area[2]),Math.min(box[3],area[3])];
}
function groupPlane({title,count,left,bounds,base,placements,stereo=false}) {
    const x0=bounds[0], map={left,x0};
    text(left,97,title,'class="face"');
    text(left,116,count,'class="caption"');
    rect(bounds,map,`fill="${colors.board}" stroke="#8a9f89" stroke-width="1.2" rx="2"`);
    for(const r of base){
        const label=r.ref??'';
        const key=r.reserve||/display|PROG|fanout/i.test(label)?'reserve':label.includes('.')?'tail':'fixed';
        const props=key==='reserve'?'fill="url(#reserve)" stroke="#738771" stroke-width=".40"':
            key==='tail'?`fill="${colors.fixed}" opacity=".40"`:`fill="${colors.fixed}" opacity=".67"`;
        rect(clip(r.box,bounds),map,props);
    }
    for(const part of placements){
        const {ref,group,isNative,box,library}=part;
        const color=isNative?colors.existing:guard.has(ref)?colors.guard:/^CV.*K01$/.test(ref)?colors.relay:
            group==='sel'?colors.sel:group==='shared'?colors.core:colors.ordinary;
        svg+=`<g><title>${escape(ref)} ${escape(library)}</title>`;
        rect(box,map,`fill="${color}" fill-opacity="${isNative?.70:.92}" stroke="#f4fbf3" stroke-width=".35" rx=".6"`);
        svg+='</g>\n';
    }
    if(stereo){
        const [x,y]=[106.73,48.9],cx=left+(x-x0)*k,cy=top+(y-sharedY)*k;
        svg+=`<circle cx="${a(cx)}" cy="${a(cy)}" r="${12*k}" fill="none" stroke="#ab641c" stroke-width="1" stroke-dasharray="4 3"/>
          <circle cx="${a(cx)}" cy="${a(cy)}" r="2.2" fill="#ab641c" stroke="white" stroke-width="1"/>\n`;
        rect([100.235,36.875,114.23,38.95],map,'fill="url(#hazard)" stroke="#ae4141" stroke-width="1.25"');
    }
}
text(38,42,'Stereo CV fit with the shared Processor','class="title"');
text(38,67,'Top-up board projections at a common scale · 0.25 mm grid · 0.20 mm extra per courtyard','class="caption"');
const cvByFace = Object.fromEntries(['F','B'].map(face=>[face,result.sharedCore.fitted.filter(p=>!p.isNative&&p.face==='processor:'+face).length]));
const stereoCV=result.settled.filter(p=>p.kind==='cv').length;
const stereoBaseline=result.settled.filter(p=>p.kind==='base');
const frontTHT=stereoBaseline.filter(p=>p.side==='F').length;
const maxGuardDistance=Math.max(...result.settled.filter(p=>guard.has(p.ref)).map(p=>Math.hypot(p.placement.cx-106.73,p.placement.cy-48.9)));
const stereoSet=result.settled.filter(p=>p.side==='B').map(p=>{
    const {x,y,w,h}=p.placement, [x0,y0]=result.boardBounds;
    return {ref:p.ref,isNative:p.kind==='base',group:p.part.group,library:p.library,
        box:[x0+x*.25,y0+y*.25,x0+(x+w)*.25,y0+(y+h)*.25]};
});
groupPlane({title:'Stereo I/O · B.Cu',count:stereoCV+' CV sites · '+(stereoBaseline.length-frontTHT)+' existing sites shown',left:left0,bounds:result.boardBounds,
    base:result.obstaclesBySide.B,placements:stereoSet,stereo:true});
const boardCore=geometry.outline;
for(const [face,left,title,count] of [
    ['F',320,'Processor · F.Cu',cvByFace.F+' CV sites · faces Stereo I/O'],
    ['B',523,'Processor · B.Cu',cvByFace.B+' CV sites · faces rack'],
]){
    const base=geometry.obstacles[face].current.filter(o=>o.reserve||filterFixed.test(o.ref));
    const placements=result.sharedCore.fitted.filter(p=>p.face===('processor:'+face));
    groupPlane({title,count,left,bounds:boardCore,base,placements});
}
text(725,155,'Placement evidence','class="face"');
const legend=[
    [colors.fixed,'Fixed body, posts or solder tails'],
    ['url(#reserve)','Display, PROG, Seed3 and connector reserves'],
    [colors.existing,'Movable baseline circuit footprints'],
    [colors.ordinary,'Ordinary CV cells and support'],
    [colors.relay,'PhotoMOS footprint envelopes'],
    [colors.sel,'SEL.CV circuit and presence detector'],
    [colors.guard,'Eight sensitive SEL.CV sites near the jack'],
    ['url(#hazard)','Projected J1/display-tail overlap'],
];
for(const [i,[fill,label]] of legend.entries()){
    const y=182+i*28;
    svg+=`<rect x="725" y="${y-10}" width="15" height="11" rx="1" fill="${fill}" stroke="#63796e" stroke-width=".4"/>\n`;
    text(749,y,label,'class="legend"');
}
text(725,434,'All 247 CV footprints have a trial position.','class="call"');
text(725,457,'Stereo uses one SMT face. The shared','class="legend"');
text(725,476,'Processor uses both, with low-profile','class="legend"');
text(725,495,'parts on the rack-facing side.','class="legend"');
text(725,528,'The eight sensitive SEL.CV footprints','class="legend"');
text(725,547,'are within '+maxGuardDistance.toFixed(2)+' mm of the jack center.','class="legend"');
text(725,580,'J1/display-tail projection still overlaps','class="legend"');
text(725,599,'14.00 × 2.08 mm. Verify the gap in Z.','class="legend"');
text(725,624,frontTHT+' through-hole caps are on Stereo F.Cu.','class="caption"');
const scaleX=726,scaleY=647;
svg+=`<path d="M ${scaleX} ${scaleY-4} v 8 M ${scaleX} ${scaleY} h ${10*k} m 0 -4 v 8" stroke="#313e38" stroke-width="1.1" fill="none"/>\n`;
text(784,652,'10 mm','class="caption"');
text(38,736,'Footprint envelopes only. Display-driver integration, the J1/J2 signal allocation and four-layer routing still need review.','class="caption"');
fs.writeFileSync(output,`<svg xmlns="http://www.w3.org/2000/svg" width="1140" height="758" viewBox="0 0 1140 758" role="img" aria-labelledby="name desc">
<title id="name">Stereo CV fit with the shared Processor</title>
<desc id="desc">Three projections show ${stereoCV} candidate CV sites on the rear of Stereo I/O and ${cvByFace.F} on the front and ${cvByFace.B} on the rear of the shared Processor.</desc>
<defs>
  <pattern id="reserve" width="5" height="5" patternUnits="userSpaceOnUse"><path d="M-1 1l2-2m-1 6l5-5m-1 6l2-2" stroke="#80927d" stroke-width=".65" opacity=".57"/></pattern>
  <pattern id="hazard" width="4" height="4" patternUnits="userSpaceOnUse"><path d="M-1 1l2-2m-1 5l4-4m-1 5l2-2" stroke="#ae4141" stroke-width=".8"/></pattern>
</defs>
<style>text{font-family:Arial,sans-serif;fill:#243e35}.title{font-size:26px;font-weight:700}.face{font-size:17px;font-weight:700}.caption{font-size:13px;fill:#4e6258}.legend{font-size:13.5px}.call{font-size:14px;font-weight:700}.note{font-size:11px}</style>
<rect width="1140" height="758" fill="#fafcf9"/>
${svg}</svg>\n`);
