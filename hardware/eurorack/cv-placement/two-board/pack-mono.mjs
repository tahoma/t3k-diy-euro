import fs from 'node:fs';
import path from 'node:path';
const dir=process.argv[2];
if (!dir) throw Error('Usage: node pack-mono.mjs OUTPUT');
const {boardCases,allCases}=JSON.parse(fs.readFileSync(path.join(dir,'geometry.json'),'utf8'));
const margin=+process.env.CV_MARGIN||0;
const STEP=+process.env.CV_STEP||.25;
const PHOTOMOS=process.env.PHOTOMOS??'generic';
const GUARDR=Number(process.env.GUARD_RADIUS??0);
const GUARD_ANCHOR=(process.env.GUARD_ANCHOR??'114,137.6').split(',').map(Number);
const guarded=new Set(['CVSR01','CVSR02','CVSR03','CVSR04','CVSC01','CVSU01','CVSD01','CVSD02']);
const icol={F:'B',B:'F'};
const domain={
  gain:[105,104],thrsh:[114,103],vol:[124,103],low:[106,121],mid:[114,123],high:[124,122],
  wiper_gain_low:[107,70],wiper_thrsh_mid:[114,70],wiper_vol_high:[124,70],
  pot_refs:[114,62],sel:[114,137],shared:[115,91],
};
const fixed={
  processor:/^(?:J[1-5]$|H[0-9]+$|M[H0-9]|FID|D8[0-3]$|C8[0-3]$|U80$|NT1$|TP)/,
  mono:/^(?:J[0-9_]|H[0-9]+$|M[H0-9]|RV_|SW|DS_|FX_|FID|TP)/,
};
const boundsFor=(r)=>[r[0],r[1],r[2],r[3]];
const widths=(r)=>[r[2]-r[0],r[3]-r[1]];
const max=(a,b)=>a>b?a:b;
const min=(a,b)=>a<b?a:b;
const singleMasks=new Map();
function mask(n){
  const got=singleMasks.get(n);
  if (got!=null) return got;
  const v=(1n<<BigInt(n))-1n;
  singleMasks.set(n,v);
  return v;
}
function zero(b){return (b&-b).toString(2).length-1;}
function ones(b){return b.toString(2).length-1;}
function exactStarts(rows,bound,w,y,h){
  if (y<0 || y+h>rows.length || w<1 || h<1) return 0n;
  let bits=bound;
  for(let k=y;k<y+h && bits;k++)bits&=~rows[k];
  if(!bits)return 0n;
  let has=1, next=bits;
  while(has*2<=w){next&=next>>BigInt(has);has*=2;}
  return next & (next>>BigInt(w-has));
}
function fill(plane,x,y,w,h){
  const bits=mask(w)<<BigInt(x);
  for(let ri=y;ri<y+h;ri++)plane.rows[ri]|=bits;
}
function coords(rect,origin){
  const [x0,y0,x1,y1]=rect;
  const [x,y]=origin;
  return [Math.floor((x0-x+1e-6)/STEP),Math.floor((y0-y+1e-6)/STEP),
          Math.ceil((x1-x-1e-6)/STEP),Math.ceil((y1-y-1e-6)/STEP)];
}
function mark(plane,r){
  let [i,j,k,l]=coords(r,plane.b);
  i=max(i,0); j=max(j,0); k=min(k,plane.cols); l=min(l,plane.rows.length);
  if(i<k&&j<l)fill(plane,i,j,k-i,l-j);
}
function photomosEnvelope(part) {
  const match=part.package.match(/SMDIP-(4|8)_W9\.53mm/);
  if (!match || PHOTOMOS==='generic') return part;
  const nominal= PHOTOMOS==='exact'
    ? {'4':[8.9,5.6],'8':[8.9,10.7]}
    : {'4':[8.0,5.0],'8':[8.0,10.2]};
  const [width,height]=nominal[match[1]];
  const partName=(match[1]==='8'?'AQW':'AQY')+'212'+(PHOTOMOS==='exact'?'EHAX':'S');
  return {...part, width, height, area:width*height, court:[-width/2,-height/2,width/2,height/2],
     package:'Panasonic:'+partName+'-courtyard-proxy'};
}
const smtParts=allCases.smt.parts.map(photomosEnvelope);
const geomByPackage=Object.fromEntries(smtParts.map(p=>[p.package.split(':').at(-1),p]));
function nativePart(f,board,variant){
  let geometry=f;
  let substitute=null;
  if(variant.includes('compact')){
    if(/^R\d/.test(f.ref)) substitute='R_0603_1608Metric_Pad0.98x0.95mm_HandSolder';
    if(/^D\d/.test(f.ref)) substitute='D_SOD-123';
    if(/^Q\d/.test(f.ref)) substitute='SOT-23';
    if(/^C\d/.test(f.ref)) substitute=variant.includes('film')?null:'C_1206_3216Metric_Pad1.33x1.80mm_HandSolder';
    if(substitute)geometry=geomByPackage[substitute];
  }
  const [w,h]=widths(geometry.court);
  return {ref:board+':'+f.ref,group:'native',width:w,height:h,area:w*h,value:substitute??f.lib,onlyBoard:board,
    original:FtoB(f.side,board),home:f.center,court:geometry.court,tail:geometry.tail,isNative:true};
}
function FtoB(face,board){return board+':'+face;}
function cases(tech,selected,variant){
  const b={};
  const parts=(tech==='smt'?smtParts:allCases[tech].parts).map(p=>({...p}));
  for(const board of ['processor','mono']){
    const d=boardCases[tech+'-'+board];
    const unlocked=variant.startsWith('repack');
    const obstacles=Object.fromEntries(['F','B'].map(face=>[face,d.obstacles[face][variant.includes('under-seed')?'under-seed':'current']
      .filter(o=>!unlocked||o.reserve||fixed[board].test(o.ref))]));
    if(unlocked)
      for(const f of d.footprints)
        if(!fixed[board].test(f.ref)&&f.court) parts.push(nativePart(f,board,variant));
    b[board]={};
    for(const face of ['F','B']){
      const [w,h]=widths(d.outline);
      const cols=Math.floor((w+1e-6)/STEP),numRows=Math.floor((h+1e-6)/STEP);
      const side={b:d.outline,rows:Array(numRows).fill(0n),cols,face,board,bound:mask(cols),
        selected:selected.includes(FtoB(face,board)),id:FtoB(face,board)};
      obstacles[face].forEach(o=>mark(side,o.box));
      b[board][face]=side;
    }
  }
  return {parts,b};
}
function modelFor(w,h,margin){
  const cW=Math.ceil((w+margin-1e-6)/STEP),cH=Math.ceil((h+margin-1e-6)/STEP);
  return [cW,cH];
}
function shape(p,rotation){
  const [w,h]=modelFor(rotation?p.height:p.width,rotation?p.width:p.height,margin);
  const origin=p.court;
  const tails=p.tail.map(t=>{
    let local=[t[0]-origin[0],t[1]-origin[1],t[2]-origin[0],t[3]-origin[1]];
    if(rotation)local=[local[1],p.width-local[2],local[3],p.width-local[0]];
    return coords(local,[0,0]);
  });
  return [w,h,tails];
}
function fit(board,p,opts) {
  const {plane,opp}=board;
  const choices=[];
  const anchor=p.localBox?GUARD_ANCHOR:p.home??domain[p.group]??[114,97];
  for(const rotation of [0,90]){
    const [w,h,tails]=shape(p,rotation);
    const {rows,bound,b}=plane;
    if(w>plane.cols||h>rows.length) continue;
    let best=null;
    for(let y=0;y+h<=rows.length;y++){
      let spots=exactStarts(rows,bound,w,y,h);
      if(!spots)continue;
      for(const [x0,y0,x1,y1] of tails){
        if(!spots) break;
        const bspots=exactStarts(opp.rows,opp.bound,x1-x0,y+y0,y1-y0);
        spots&=x0>=0?bspots>>BigInt(x0):bspots<<BigInt(-x0);
      }
      if(!spots) continue;
      const ys=b[1]+(y+h/2)*STEP;
      const dy=ys-anchor[1],ax=Math.round((anchor[0]-b[0])/STEP-w/2);
      const left=zero(spots),right=ones(spots);
      let xs=[left,right];
      if(p.localBox||opts.form==='cluster'||opts.form==='merged'||opts.form==='variance'){
        const near=spots & mask(max(ax+1,0));
        const afar=spots & ~mask(max(ax,0));
        if(near) xs.push(ones(near));
        if(afar) xs.push(zero(afar));
      }
      for(const x of new Set(xs)){
        if(tails.some(([x0,_y0,x1])=>x+x0<0||x+x1>plane.cols))continue;
        const xp=b[0]+(x+w/2)*STEP;
        const dx=xp-anchor[0];
        if(p.localBox && Math.hypot(dx,dy)>p.localBox)continue;
        const padmask=mask(w)<<BigInt(x);
        const bitsBefore=y===0?Array(w).fill('1').join(''):(rows[y-1]&padmask).toString(2);
        const bitsAfter=y+h===rows.length?Array(w).fill('1').join(''):(rows[y+h]&padmask).toString(2);
        let contact=(bitsBefore.match(/1/g)?.length??0)+(bitsAfter.match(/1/g)?.length??0);
        if(x===0)contact+=h;
        if(x+w===plane.cols)contact+=h;
        const neighbors=(x?1n<<BigInt(x-1):0n)|(x+w<plane.cols?1n<<BigInt(x+w):0n);
        if(neighbors)for(let ry=y;ry<y+h;ry++)contact+=(rows[ry]&neighbors).toString(2).match(/1/g)?.length??0;
        const preference=p.getPreference(plane.id);
        const contactFraction=(contact)/(2*(w+h));
        const score=opts.form==='cluster' ? Math.hypot(dx,dy)+preference
          : opts.form==='compact' ? -80*contactFraction+.09*ys+preference
          : opts.form==='left' ? .2*xp + ys*.14-30*contactFraction+preference
          : opts.form==='right' ? -.2*xp - ys*.14-30*contactFraction+preference
          : opts.form==='merged' ? .19*Math.hypot(dx,dy)-32*contactFraction+.05*ys+preference
          : .20*Math.hypot(dx,dy)-38*contactFraction+.10*ys+preference+opts.prng()*opts.noise;
        if(!best||score<best.score)best={score,x,y,w,h,rotation,tails,center:[xp,ys],plane:plane.id};
      }
    }
    if(best)choices.push(best);
  }
  return choices.sort((a,b)=>a.score-b.score)[0];
}
function run(name,tech,selected,variant,options){
  const {parts,b}=cases(tech,selected,variant);
  const order=parts.map(p=>{
    const locked=options.grouping==='limited'&& (p.group==='sel'||p.group==='shared');
    let desired=locked?(p.group==='sel'?'mono':'processor'):p.onlyBoard;
    if(options.grouping==='frontier'&&!p.isNative) {
      if (p.group==='sel'||p.group==='pot_refs'||p.group.startsWith('wiper')) desired='mono';
      else if (p.group==='shared') desired='processor';
      else desired=/R0[123]$/.test(p.ref)?'mono':'processor';
    }
    const getPreference=id=>{
      if(p.isNative)return p.original===id?0:2;
      if(options.grouping==='none')return id.startsWith('processor')?.05:0;
      if(p.group==='sel'||p.group==='pot_refs'||p.group.startsWith('wiper'))return id.startsWith('mono')?0:options.penalty;
      if(p.group==='shared')return id.startsWith('processor')?0:options.penalty;
      if(/R0[1234]$/.test(p.ref)) return id.startsWith('mono')?0:options.penalty;
      if(/K01$|U01$|C01$|C02$|R1[0123]$|Q01$/.test(p.ref)) return id.startsWith('processor')?0:options.penalty;
      return 0;
    };
    const allow=id=> (
      (!desired||id.startsWith(desired))
      && (!variant.toLowerCase().includes('lowrear')||id!=='processor:B'||(!p.isNative&&p.area<=22))
    );
    const extent=Math.min(p.width,p.height);
    const capability=options.prng();
    const localBox=GUARDR&&guarded.has(p.ref)?GUARDR:undefined;
    const rank=(localBox?60:0)+(p.isNative?options.nativeFirst:0)+Math.log(p.area)*10+(options.extent?4*Math.log(extent):0)+capability*options.spread;
    return {...p,rank,getPreference,allow,localBox};
  }).sort((a,b)=>b.rank-a.rank);
  const fitted=[],unplaced=[];
  for(const p of order){
    const placements=[];
    for(const [board,planes] of Object.entries(b))
      for(const [face,plane] of Object.entries(planes)){
        if(!plane.selected||!p.allow(plane.id))continue;
        const found=fit({plane,opp:planes[icol[face]]},p,options);
        if(found)placements.push(found);
      }
    const choice=placements.sort((u,v)=>u.score-v.score)[0];
    if(!choice){
      unplaced.push({ref:p.ref,g:p.group,package:p.package??p.value,area:p.area,isNative:!!p.isNative});
      continue;
    }
    const [board,f]=choice.plane.split(':');
    const {x,y,w,h,tails}=choice;
    const plane=b[board][f];
    const opposite=b[board][icol[f]];
    fill(plane,x,y,w,h);
    for(const [x0,y0,x1,y1] of tails) fill(opposite,x+x0,y+y0,x1-x0,y1-y0);
    fitted.push({ref:p.ref,group:p.group,face:choice.plane,package:p.package??p.value,
      box:[plane.b[0]+x*STEP,plane.b[1]+y*STEP,plane.b[0]+(x+w)*STEP,plane.b[1]+(y+h)*STEP],
      rotation:choice.rotation,isNative:!!p.isNative,area:p.area});
  }
  const tally=(array)=>Object.fromEntries(Object.entries(Object.groupBy(array,r=>r.face??(r.isNative?'native':'candidate'))).map(([k,v])=>[k,v.length]));
  const count=fitted.filter(v=>!v.isNative).length;
  const nativeMiss=unplaced.filter(v=>v.isNative).length;
  return {name,tech,STEP,margin,variant,selected,form:options.form,grouping:options.grouping,count,nativeMiss,tally:tally(fitted),
    missing:tally(unplaced),missArea:+unplaced.reduce((s,p)=>s+p.area,0).toFixed(2),fitted,unplaced};
}
const modes=[
  ['tht-two','tht',['processor:F','mono:B'],'fixed','none'],
  ['tht-four','tht',['processor:F','processor:B','mono:F','mono:B'],'fixed','none'],
  ['smt-fixed','smt',['processor:F','mono:B'],'fixed','none'],
  ['smt-fixed-compatible','smt',['processor:F','mono:B'],'fixed','limited'],
  ['smt-fixed-low-rear','smt',['processor:F','processor:B','mono:B'],'fixedLowRear','limited'],
  ['smt-under-seed','smt',['processor:F','processor:B','mono:B'],'fixed-under-seed','limited'],
  ['smt-repack-old-packages','smt',['processor:F','mono:B'],'repack','limited'],
  ['smt-repack-compact-film','smt',['processor:F','mono:B'],'repack-compact-film','limited'],
  ['smt-repack-compact','smt',['processor:F','mono:B'],'repack-compact','limited'],
  ['smt-repack-compact-unrestricted','smt',['processor:F','mono:B'],'repack-compact','none'],
  ['smt-repack-rear','smt',['processor:F','processor:B','mono:B'],'repack-compact','limited'],
  ['smt-repack-rear-low','smt',['processor:F','processor:B','mono:B'],'repack-compact-lowrear','limited'],
  ['smt-repack-rear-low-under-seed','smt',['processor:F','processor:B','mono:B'],'repack-compact-lowrear-under-seed','limited'],
  ['smt-frontier-2face','smt',['processor:F','mono:B'],'repack-compact','frontier'],
  ['smt-frontier-3face','smt',['processor:F','processor:B','mono:B'],'repack-compact-lowrear','frontier'],
  ['smt-frontier-3face-under-seed','smt',['processor:F','processor:B','mono:B'],'repack-compact-lowrear-under-seed','frontier']
];
const tests=[
  ['compact',0,0],
  ['left',1,0],
  ['merged',1,0],
  ['cluster',1,0],
  ['right',2,0],
  ['variance',2,0.3],
  ['variance',0,0.8],
  ['variance',3,1.0],
];
function rng(seed){
  return ()=>{seed=(1103515245*seed+12345)&0x7fffffff;return seed/0x80000000;};
}
for(const [name,tech,selected,variant,grouping] of modes){
  if(process.env.MODE && !name.match(new RegExp(process.env.MODE)))continue;
  const suffix=(PHOTOMOS==='generic'?'':'-'+PHOTOMOS)+(margin?'-margin'+margin:'')+(GUARDR?'-guard'+GUARDR+'-'+GUARD_ANCHOR.join('_'):'');
  const output=path.join(dir,name+suffix+'.json');
  const result=[];
  for (const [idx,[form,spread,noise]] of tests.entries()){
    if(process.env.TRIALS&&idx>=+process.env.TRIALS)break;
    const settings={form,grouping,prng:rng(111+idx*249),extent:!!(idx%3===1),spread,noise,penalty:grouping==='limited'?12:0,nativeFirst:process.env.NATIVE_FIRST?+process.env.NATIVE_FIRST:idx%2?.8:-2};
    const done=run(name,tech,selected,variant,settings);
    console.log(name,form,done.count,done.nativeMiss,done.missArea,JSON.stringify(done.tally));
    result.push(done);
    fs.writeFileSync(output,JSON.stringify(result,null,2)+'\n');
  }
}
