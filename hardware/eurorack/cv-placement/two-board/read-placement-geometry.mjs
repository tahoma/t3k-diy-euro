import fs from 'node:fs';
import path from 'node:path';
const repo=process.argv[2];
const out=process.argv[3];
if (!repo || !out) throw Error('Usage: node study.mjs REPOSITORY OUTPUT');
fs.mkdirSync(out,{recursive:true});
const fits=path.join(repo,'build/eurorack-cv-fit');
const hw=path.join(repo,'hardware/eurorack');
const configs=path.join(hw,'cv-placement');
const slot=process.env.PROG_SLOT;
const kicad=process.env.KICAD_FOOTPRINTS ??
  '/Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints';
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
const grow=(r,n)=>[r[0]-n,r[1]-n,r[2]+n,r[3]+n];
const cr=(a,b)=>[a,[a[0],b[1]],[b[0],a[1]],b];
const bb=p=>[Math.min(...p.map(v=>v[0])),Math.min(...p.map(v=>v[1])),Math.max(...p.map(v=>v[0])),Math.max(...p.map(v=>v[1]))];
function sx(file) {
  const tokens=fs.readFileSync(file,'utf8').match(/"(?:[^"\\]|\\.)*"|[^\s()]+|[()]/g);
  const stack=[[]];
  for(const t of tokens) {
    if(t==='('){const n=[];stack.at(-1).push(n);stack.push(n);}
    else if(t===')')stack.pop();
    else stack.at(-1).push(t[0]==='"'?t.slice(1,-1):t);
  }
  if (stack.length!==1) throw Error(`Unbalanced: ${file}`);
  return stack[0][0];
}
const first=(a,key)=>a.find(x=>Array.isArray(x)&&x[0]===key);
const many=(a,key)=>a.filter(x=>Array.isArray(x)&&x[0]===key);
const values=(a)=>a?.slice(1).map(Number)??[];
const val=(a,k)=>first(a,k)?.[1];
const move=(p,angle,x,y)=>{
  const c=Math.cos(angle*Math.PI/180),s=Math.sin(angle*Math.PI/180);
  return [x+p[0]*c+p[1]*s,y-p[0]*s+p[1]*c];
};
function shapePoints(shape) {
  if(shape[0]==='fp_rect') return cr(values(first(shape,'start')),values(first(shape,'end')));
  if(shape[0]==='fp_circle'){
    const [cx,cy]=values(first(shape,'center'));const [ex,ey]=values(first(shape,'end'));
    const r=Math.hypot(ex-cx,ey-cy);
    return cr([cx-r,cy-r],[cx+r,cy+r]);
  }
  if(shape[0]==='fp_poly') return many(first(shape,'pts'),'xy').map(values);
  if(shape[0]==='fp_line'||shape[0]==='fp_arc') return ['start','mid','end'].map(k=>values(first(shape,k))).filter(q=>q.length);
  return [];
}
function fpInfo(f, defaultRef) {
  const ref=many(f,'property').find(x=>x[1]==='Reference')?.[2]??defaultRef;
  const [x=0,y=0,angle=0]=values(first(f,'at'));
  const side=val(f,'layer')[0];
  const tail=[];
  const padBoxes=[];
  for(const p of many(f,'pad')){
    const [px,py,pa=0]=values(first(p,'at'));
    const [w,h]=values(first(p,'size'));
    const [cx,cy]=move([px,py],angle,x,y);
    const box=bb(cr([-w/2,-h/2],[w/2,h/2]).map(q=>move(q,pa,cx,cy)));
    padBoxes.push(box);
    if(p[2].includes('thru_hole'))tail.push(grow(box,.15));
  }
  let points=f.filter(g=>Array.isArray(g)&&g[0].startsWith('fp_')&&val(g,'layer')===side+'.CrtYd').flatMap(shapePoints);
  if(!points.length) points=f.filter(g=>Array.isArray(g)&&g[0].startsWith('fp_')&&val(g,'layer')===side+'.Fab').flatMap(shapePoints);
  const court=points.length?bb(points.map(p=>move(p,angle,x,y))):padBoxes.length?bb(padBoxes.flatMap(r=>[[r[0],r[1]],[r[2],r[3]]])):null;
  return {ref,side,lib:f[1],center:[x,y],court,tail};
}
const boards={
  tht:{processor:path.join(hw,'processor/t3k-euro-processor.kicad_pcb'),mono:path.join(fits,'bases/mono-base.kicad_pcb')},
  smt:{processor:path.join(fits,'bases/processor-smt-base.kicad_pcb'),mono:path.join(fits,'bases/mono-smt-base.kicad_pcb')},
};
const bounds={processor:[100,30,128,143],mono:read(path.join(fits,'bases/mono-smt-base.json')).outline_mm};
const repoReserves=read(path.join(configs,'mono-io-partition.json')).boards;
const keepParts={
  processor:/^(?:J[1234]$|H[0-9]+$|M[H0-9]|FID)/,
  mono:/^(?:J[0-9_]|H[0-9]+$|M[H0-9]|RV_|SW|DS_|FX_|FID)/
};
const allCases={};
const boardCases={};
for(const [tech,files] of Object.entries(boards)){
  const candidate=read(path.join(configs,'candidate-parts.json')).groups.flatMap(g=>g.parts.map(p=>({...p,group:g.id})));
  const fpCache=new Map();
  const parts=candidate.map(p=>{
    if(!fpCache.has(p[tech])){
      const [family,model]=p[tech].split(':');
      const loc=path.join(kicad,family+'.pretty',model+'.kicad_mod');
      fpCache.set(p[tech],fpInfo(sx(loc),p[tech]));
    }
    const geom=fpCache.get(p[tech]);
    const {court,tail}=geom;
    const width=court[2]-court[0],height=court[3]-court[1];
    return {...p,package:p[tech],court,tail,width,height,area:width*height};
  });
  allCases[tech]={
    parts,
    totalArea:parts.reduce((acc,p)=>acc+p.area,0),
    perGroup:Object.groupBy(parts,p=>p.group),
  };
  for(const [bn,file] of Object.entries(files)){
    const data=sx(file);
    const fp=many(data,'footprint').map(f=>fpInfo(f));
    const rails=many(data,'segment').map(s=>{
      const p=values(first(s,'start')),q=values(first(s,'end'));
      return {ref:'Trace',side:val(s,'layer')[0],box:grow(bb([p,q]),.5*Number(val(s,'width'))+.15)};
    });
    const obs={};
    const proj=repoReserves.find(b=>b.id===bn).reserves.map(r=>({ref:r.name,box:r.box,side:r.side,reserve:true}));
    if (bn==='mono'){
      const extra=read(path.join(fits,'bases/mono-smt-base.json')).extra_reserves;
      for(const [ref,r] of Object.entries(extra))proj.push({ref,box:r.xy_bounds_mm,side:r.side[0],reserve:true});
    }
    if (slot && bn==='processor') {
      const splitY=slot==='tapered'?58:80.2;
      for (const side of ['F','B']) {
        proj.push({ref:'UF006446 plug/service slot',box:[104.91,43,116.09,splitY],side,reserve:true});
        if (slot==='tapered') {
          proj.push({ref:'UF006446 narrow cable relief',box:[107.3,58,113.7,80.2],side,reserve:true});
        }
        proj.push({ref:'Seed3 alternate downward revision keepout',box:[100.5,118,121.5,121.5],side:'B',reserve:true});
      }
    }
    for(const face of ['F','B']){
      obs[face]={};
      for(const level of ['current','under-seed','mechanics-only','mechanics-under-seed']){
        const flexible=level.startsWith('mechanics');
        const underSeed=level.includes('under-seed');
        const geometry=fp.filter(p=>!flexible||keepParts[bn].test(p.ref))
          .flatMap(p=>p.side===face?(p.court?[{ref:p.ref,box:p.court}]:[]):p.tail.map(box=>({ref:p.ref,box})));
        const reserves=proj.filter(r=>r.side===face&&!(underSeed&&r.ref.includes('Seed3 body')));
        obs[face][level]=geometry.concat(reserves,flexible?[]:rails.filter(r=>r.side===face));
      }
    }
    boardCases[tech+'-'+bn]={board:bn,outline:grow(bounds[bn],-.5),obstacles:obs,footprints:fp};
  }
}
function trim(rect,outline){
  const r=[Math.max(rect[0],outline[0]),Math.max(rect[1],outline[1]),Math.min(rect[2],outline[2]),Math.min(rect[3],outline[3])];
  return r[0]<r[2]&&r[1]<r[3]?r:null;
}
function usedArea(b,obstacles){
  const rects=obstacles.map(o=>trim(o.box,b)).filter(Boolean);
  const xs=[...new Set(rects.flatMap(r=>[r[0],r[2]]))].sort((a,b)=>a-b);
  let used=0;
  for(let i=1;i<xs.length;i++){
    const x=(xs[i-1]+xs[i])/2;
    const ranges=rects.filter(a=>a[0]<x&&x<a[2]).map(a=>[a[1],a[3]]).sort((a,b)=>a[0]-b[0]);
    let lastLow=0,lastHigh=0,y=0;
    for(const [lo,hi] of ranges) {
      if(lo>lastHigh){y+=lastHigh-lastLow;lastLow=lo;}
      lastHigh=Math.max(lastHigh,hi);
    }
    used+=(xs[i]-xs[i-1])*(y+lastHigh-lastLow);
  }
  return used;
}
const areas={};
for(const [key,{outline:b,obstacles}] of Object.entries(boardCases)){
  const total=(b[2]-b[0])*(b[3]-b[1]);
  areas[key]=Object.fromEntries(Object.entries(obstacles).map(([f,l])=>[f,Object.fromEntries(Object.entries(l).map(([k,o])=>[k,+((total-usedArea(b,o)).toFixed(2))]))]));
}
const report={
  faces:areas,
  courtyard:Object.fromEntries(Object.entries(allCases).map(([tech,c])=>[tech,{total:+c.totalArea.toFixed(2),
    groups:Object.fromEntries(Object.entries(c.perGroup).map(([g,p])=>[g,+p.reduce((s,r)=>s+r.area,0).toFixed(2)]))}])),
  inputs:boards,
  optionalProgSlot:slot??null,
};
fs.writeFileSync(path.join(out,'area.json'),JSON.stringify(report,null,2)+'\n');
fs.writeFileSync(path.join(out,'geometry.json'),JSON.stringify({boardCases,allCases},null,2)+'\n');
console.log(JSON.stringify(report,null,2));
