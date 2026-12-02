import fs from 'node:fs';
import path from 'node:path';
const repo=process.argv[2];
const monoPack=process.env.MONO_RESULT;
if (!repo || !monoPack) throw Error('Usage: MONO_RESULT=PLACEMENT_FILE node pack-stereo.mjs REPOSITORY');
const build=repo+'/build/eurorack-cv-fit', code=repo+'/hardware/eurorack/cv-placement';
const stock=process.env.KICAD_FOOTPRINTS ??
    '/Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints';
const readJSON=p=>JSON.parse(fs.readFileSync(p,'utf8'));
const expand=(r,m)=>[r[0]-m,r[1]-m,r[2]+m,r[3]+m];
const minmax=points=>[Math.min(...points.map(p=>p[0])),Math.min(...points.map(p=>p[1])),Math.max(...points.map(p=>p[0])),Math.max(...points.map(p=>p[1]))];
const center=b=>[(b[0]+b[2])/2,(b[1]+b[3])/2];
const dims=b=>[b[2]-b[0],b[3]-b[1]].map(x=>Math.round(x*1000)/1000);
const sum=(parts,key)=>parts.reduce((s,p)=>s+key(p),0);
const first=(a,key)=>a?.find(r=>Array.isArray(r)&&r[0]===key);
const many=(a,key)=>a?.filter(r=>Array.isArray(r)&&r[0]===key) ?? [];
const values=r=>r?.slice(1).map(Number) ?? [];
function sx(file) {
    const stack=[[]];
    for(const t of fs.readFileSync(file,'utf8').match(/"(?:[^"\\]|\\.)*"|[^\s()]+|[()]/g)) {
        if(t==='('){const n=[];stack.at(-1).push(n);stack.push(n);}
        else if(t===')')stack.pop();
        else stack.at(-1).push(t[0]==='"'?t.slice(1,-1):t);
    }
    if(stack.length!==1)throw Error('unbalanced '+file);
    return stack[0][0];
}
function boxOn(f, layer) {
    const points=[];
    for(const edge of f.filter(r=>Array.isArray(r)&&r[0].startsWith('fp_')&&first(r,'layer')?.[1]===layer)) {
        if(edge[0]==='fp_circle'){
            const [x,y]=values(first(edge,'center')), [a,b]=values(first(edge,'end'));
            const rad=Math.hypot(x-a,y-b);
            points.push([x-rad,y-rad],[x+rad,y+rad]);
        }else if(edge[0]==='fp_poly') points.push(...many(first(edge,'pts'),'xy').map(values));
        else points.push(...['start','mid','end'].map(k=>values(first(edge,k))).filter(p=>p.length));
    }
    if(!points.length) throw Error('Missing courtyard '+f[1]+' '+layer);
    return minmax(points);
}
const packageDims=new Map();
function stockDims(libID) {
    if (libID==='Panasonic:AQW212EHAX-datasheet-envelope') return [10.70,8.90];
    if (libID==='Panasonic:AQW212S-datasheet-envelope') return [10.20,8.00];
    if (libID==='Panasonic:AQY212S-datasheet-envelope') return [5.00,8.00];
    if (libID==='Panasonic:AQY212EHAX-datasheet-envelope') return [5.60,8.90];
    if(!packageDims.has(libID)){
        const [library,name]=libID.split(':');
        const geometry=sx(path.join(stock,library+'.pretty',name+'.kicad_mod'));
        packageDims.set(libID,dims(boxOn(geometry,'F.CrtYd')));
    }
    return packageDims.get(libID);
}
function nativeMap(p) {
    return new Map(many(sx(p),'footprint').map(f=>[many(f,'property').find(x=>x[1]==='Reference')[2],f]));
}
const ioNativePath=build+'/bases/stereo-smt-base.kicad_pcb';
const ioNative=nativeMap(ioNativePath);
const ioBase=readJSON(build+'/bases/stereo-smt-base.json');
const layout=readJSON(build+'/stereo-io-partition-smt/placement.json');
const config=readJSON(code+'/stereo-io-partition.json').boards;
const outline=layout.find(x=>x.board==='stereo').bounds_mm;
const defaultBounds=expand(outline,-.5);
const refToPart=new Map(readJSON(code+'/candidate-parts.json').groups.flatMap(g=>g.parts.map(p=>[p.ref,{...p,group:g.id}])));
const axRes='Resistor_SMD:R_0603_1608Metric_Pad0.98x0.95mm_HandSolder';
const highRes='Resistor_SMD:R_1206_3216Metric_Pad1.30x1.75mm_HandSolder';
const smallCap='Capacitor_SMD:C_0805_2012Metric_Pad1.18x1.45mm_HandSolder';
const bigCap='Capacitor_SMD:C_1206_3216Metric_Pad1.33x1.80mm_HandSolder';
const relay='Package_DIP:SMDIP-8_W9.53mm';
const oldSelRelay='Package_DIP:SMDIP-4_W9.53mm';
const relayProxy='Package_SO:SOIC-8_3.9x4.9mm_P1.27mm';
const mosfet='Package_TO_SOT_SMD:SOT-23';
const schottky='Diode_SMD:D_SOD-123';
const fixedMechanics=/^(J|RV|SW|DS|FX)/;
const criticalSEL=new Set(['CVSU01','CVSR01','CVSR02','CVSR03','CVSR04','CVSD01','CVSD02','CVSC01']);
const selectorJack=ioBase.panel_centers_mm.cv_preset;
const quietSections={gain:[102,110],thrsh:[113,110],vol:[127,110],low:[101,125],mid:[113,127],high:[128,123],sel:[107,54],pot_refs:[116,72],wiper_gain_low:[104,77],wiper_thrsh_mid:[116,77],wiper_vol_high:[125,77]};
const packStep=.25;
class Grid {
    constructor(bounds, obstacles) {
        this.bounds=bounds;this.x0=bounds[0];this.y0=bounds[1];
        this.w=Math.floor((bounds[2]-bounds[0])/packStep);this.h=Math.floor((bounds[3]-bounds[1])/packStep);
        this.cells=new Uint8Array(this.w*this.h);
        this.integral=new Uint32Array((this.w+1)*(this.h+1));
        for(const {box} of obstacles)this.markBox(box);
    }
    get area() {return this.cells.length*packStep**2;}
    get free() {return (this.cells.length-sum(this.cells,n=>n))*packStep**2;}
    mark(x,y,w,h) {
        for(let row=y;row<y+h;row++)this.cells.fill(1,row*this.w+x,row*this.w+x+w);
    }
    markBox(b) {
        const x1=Math.max(0,Math.floor((b[0]-this.x0)/packStep)),y1=Math.max(0,Math.floor((b[1]-this.y0)/packStep));
        const x2=Math.min(this.w,Math.ceil((b[2]-this.x0)/packStep)),y2=Math.min(this.h,Math.ceil((b[3]-this.y0)/packStep));
        if(x2>x1&&y2>y1)this.mark(x1,y1,x2-x1,y2-y1);
    }
    recalc() {
        const stride=this.w+1,z=this.integral,c=this.cells;
        for(let r=0;r<this.h;r++){
            let sum=0,y=(r+1)*stride;
            for(let x=0;x<this.w;x++){
                sum+=c[r*this.w+x];
                z[y+x+1]=z[y+x+1-stride]+sum;
            }
        }
    }
    count(x,y,w,h) {
        const s=this.w+1,a=y*s+x,b=a+h*s,z=this.integral;
        return z[b+w]-z[b]-z[a+w]+z[a];
    }
    trials(part,weight,contact,variant, canUse) {
        let best=null,total=0;
        for(let spin=0;spin<2;spin++){
            const w=Math.ceil((part.wh[spin]+part.spacing)/packStep),h=Math.ceil((part.wh[1-spin]+part.spacing)/packStep);
            if(spin===1&&w===h)continue;
            const a=part.anchor;
            for(let y=0;y<=this.h-h;y++){
                const cy=this.y0+(y+h/2)*packStep;
                const dy=Math.abs(cy-a[1]);
                for(let x=0;x<=this.w-w;x++){
                    if(this.count(x,y,w,h))continue;
                    total++;
                    const cx=this.x0+(x+w/2)*packStep;
                    const dx=Math.abs(cx-a[0]);
                    if (canUse && !canUse(cx,cy,spin)) continue;
                    // Favor contacting a pre-existing obstruction where sensible.
                    const neighbors=(x===0?h:this.count(x-1,y,1,h))+(x+w===this.w?h:this.count(x+w,y,1,h))+
                                    (y===0?w:this.count(x,y-1,w,1))+(y+h===this.h?w:this.count(x,y+h,w,1));
                    const axis=variant===1?x+y*.1:variant===2?(this.w-x)+y*.1:variant===3?(this.h-y)+x*.1:0;
                    const score=weight*(dx+dy)-contact*neighbors/(w+h)+axis*.03;
                    if(!best||score<best.score)best={x,y,w,h,spin,cx,cy,score};
                }
            }
        }
        return {best,total};
    }
}
const paintedRails=[];
for(const draw of sx(ioNativePath).filter(a=>Array.isArray(a)&&a[0]==='gr_circle')) {
    if(first(draw,'layer')?.[1]!=='Edge.Cuts')continue;
    const [x,y]=values(first(draw,'center')), [x2,y2]=values(first(draw,'end'));
    const r=Math.hypot(x-x2,y-y2)+.15;
    paintedRails.push({ref:'mounting hole',box:[x-r,y-r,x+r,y+r]});
}
function fixed(side,scope,withRoutingReserve=false) {
    const strict=scope==='keep';
    const fixed=ioBase.footprints.filter(f=>f.in_outline&&(strict||fixedMechanics.test(f.reference)));
    const other=side+'.Cu';
    const rects=fixed.flatMap(f=>f.side===other?[{ref:f.reference,box:f.courtyard_mm}]:
       f.opposite_tail_bounds_mm.map((b,i)=>({ref:f.reference+'.'+i,box:expand(b,.15)})));
    for (const [ref,r] of Object.entries(ioBase.extra_reserves)) if(r.side===other)rects.push({ref,box:r.xy_bounds_mm});
    for (const r of config[1].reserves) if(r.side===side)rects.push({ref:r.name,box:r.box});
    if(withRoutingReserve) {
        // Trial only: preserve two short top/bottom connector fan-out corridors,
        // not a blanket claim that the control/ground routing is adequate.
        rects.push({ref:'J1 fanout',box:[100.235,42.405,120.065,43.405]});
        rects.push({ref:'J2 fanout',box:[108.01,117.735,121.49,118.735]});
    }
    return rects.concat(paintedRails);
}
const sameCore = fs.existsSync(monoPack)?readJSON(monoPack).find(t=>t.form===(process.env.MONO_FORM??'merged')&&t.count===247&&t.nativeMiss===0):null;
const sharedProcRefs = new Set(sameCore?.fitted.filter(p=>!p.isNative&&p.face.startsWith('processor:')).map(p=>p.ref) ?? []);
function cvParts(compactRelay,side,widthAdd,useShared) {
    if(useShared&&!sameCore)throw new Error('The screened Mono result must have a complete merged placement');
    const saved=useShared?[...refToPart.values()].filter(p=>!sharedProcRefs.has(p.ref)).map(p=>({...p,package:p.smt})):
        layout.find(b=>b.board==='stereo').candidate_parts;
    if(useShared&&saved.length+sharedProcRefs.size!==247)throw new Error('Unexpected mated CV ledger overlap');
    return saved.map(row=>{
        const p=refToPart.get(row.ref);
        const selRelay=compactRelay?.includes('AQW212S')?'Panasonic:AQY212S-datasheet-envelope':
           compactRelay?.includes('AQW212EHAX')?'Panasonic:AQY212EHAX-datasheet-envelope':oldSelRelay;
        const lib=compactRelay&&row.package===relay?compactRelay:row.package===oldSelRelay?selRelay:row.package;
        const anchor=quietSections[row.group] ?? config[1].anchors[row.group];
        return {ref:row.ref,kind:'cv',part:p,wh:stockDims(lib),library:lib,side,anchor,
            spacing:widthAdd,conversion:lib!==row.package};
    });
}
function filterExisting(side,scope,compact,widthAdd) {
    return ioBase.footprints.filter(f=>scope==='keep'?!f.in_outline:!fixedMechanics.test(f.reference)).map(f=>{
        const natural=dims(f.courtyard_mm);
        const lib=ioNative.get(f.reference)[1];
        let replacement=null;
        if(compact && f.reference[0]==='R') replacement=/MΩ/.test(f.value)?highRes:axRes;
        if(compact && f.reference[0]==='C' && !/^C21[12]$/.test(f.reference)) {
            // Keep actual 1uF audio coupling film construction in this screen.
            // A DC-bias/quiet node 1uF MLCC is allowed only as a footprint proxy.
            if(!['C20','C50'].includes(f.reference)) replacement=/1 µF/.test(f.value)?bigCap:smallCap;
        }
        if(compact && f.reference[0]==='Q') replacement=mosfet;
        if(compact && f.reference[0]==='D') replacement=schottky;
        const isSmd=compact&&replacement || /Package_SO:/.test(lib);
        return {ref:f.reference,kind:'base',part:f,wh:replacement?stockDims(replacement):natural,library:replacement??lib,
            spacing:widthAdd,conversion:!!replacement,throughHole:!isSmd,side:isSmd?side:f.side[0],anchor:f.in_outline?center(f.courtyard_mm):[113,80]};
    });
}
function trial(settings) {
    const {side,scope,compact,smallRelays,widthAdd,lanes,orderMode,weight,contact,corner,useShared,guardDistance}=settings;
    const obstaclesBySide=Object.fromEntries(['F','B'].map(s=>[s,fixed(s,scope,lanes)]));
    const planes=Object.fromEntries(['F','B'].map(s=>[s,new Grid(defaultBounds,obstaclesBySide[s])]));
    const room=Object.fromEntries(['F','B'].map(s=>[s,planes[s].free]));
    const relayPockets={};
    for(const library of [relay,relayProxy,'Panasonic:AQW212EHAX-datasheet-envelope','Panasonic:AQW212S-datasheet-envelope']) {
        for(const s of ['F','B']) {
            planes[s].recalc();
            relayPockets[s+' '+library]=planes[s].trials({wh:stockDims(library),spacing:widthAdd,anchor:[114,80]},weight,contact,corner).total;
        }
    }
    const curr=[...filterExisting(side,scope,compact,widthAdd),...cvParts(smallRelays,side,widthAdd,useShared)];
    const demand=Object.fromEntries(['F','B'].map(s=>[s,sum(curr.filter(p=>p.side===s),p=>(p.wh[0]+p.spacing)*(p.wh[1]+p.spacing))]));
    const sorted=curr.sort((a,b)=>{
        const area=p=>p.wh[0]*p.wh[1],priority=p=>p.kind==='base'?1:0;
        if(guardDistance && criticalSEL.has(a.ref)!==criticalSEL.has(b.ref))return Number(criticalSEL.has(b.ref))-Number(criticalSEL.has(a.ref));
        if (orderMode==='relay-first') {
            const relayRank=p=>p.part.smt===relay?2:p.part.smt===oldSelRelay?1:0;
            return relayRank(b)-relayRank(a)||area(b)-area(a);
        }
        return orderMode==='base-first'?(priority(b)-priority(a)||area(b)-area(a)):area(b)-area(a);
    });
    const settled=[], tray=[];
    for(const p of sorted) {
        const g=planes[p.side];
        g.recalc();
        const ghostSide=planes[p.side==='F'?'B':'F'];
        if(p.throughHole)ghostSide.recalc();
        const tailBoxes=(cx,cy,spin) => {
            const [ox,oy]=center(p.part.courtyard_mm);
            return p.part.opposite_tail_bounds_mm.map(b=>{
                const rel=[b[0]-ox,b[1]-oy,b[2]-ox,b[3]-oy];
                return expand(spin?[cx-rel[3],cy+rel[0],cx-rel[1],cy+rel[2]]:[cx+rel[0],cy+rel[1],cx+rel[2],cy+rel[3]],.15);
            });
        };
        const clear=box=>{
            const [x0,y0,x1,y1]=[Math.floor((box[0]-ghostSide.x0)/packStep),Math.floor((box[1]-ghostSide.y0)/packStep),
                Math.ceil((box[2]-ghostSide.x0)/packStep),Math.ceil((box[3]-ghostSide.y0)/packStep)];
            return x0>=0 && y0>=0 && x1<=ghostSide.w && y1<=ghostSide.h && ghostSide.count(x0,y0,x1-x0,y1-y0)===0;
        };
        const enforceGuard=guardDistance && criticalSEL.has(p.ref);
        const nearJack=(cx,cy)=>Math.hypot(cx-selectorJack[0],cy-selectorJack[1])<=guardDistance;
        const constraint=p.throughHole?(cx,cy,spin)=>tailBoxes(cx,cy,spin).every(clear):enforceGuard?nearJack:null;
        const {best}=g.trials(enforceGuard?{...p,anchor:selectorJack}:p,enforceGuard?.5:weight,enforceGuard?.25:contact,corner,constraint);
        if(!best){tray.push(p);continue;}
        const {x,y,w,h,spin,cx,cy}=best;
        g.mark(x,y,w,h);
        const tails=p.throughHole?tailBoxes(cx,cy,spin):[];
        for(const box of tails)ghostSide.markBox(box);
        settled.push({...p,placement:best,tails});
    }
    const freeAfter=Object.fromEntries(['F','B'].map(s=>[s,planes[s].free]));
    return {settings, room,demand, relayPockets, freeAfter,settled,tray,obstaclesBySide, boardBounds:defaultBounds};
}

const trials=[
 ...[8,12,16].map(guardDistance=>({name:'stereo with Mono shared core guard '+guardDistance,side:'B',scope:'repack',compact:true,smallRelays:'Panasonic:AQW212EHAX-datasheet-envelope',widthAdd:.20,lanes:true,useShared:true,guardDistance})),
 {name:'stereo with Mono shared core',side:'B',scope:'repack',compact:true,smallRelays:'Panasonic:AQW212EHAX-datasheet-envelope',widthAdd:.20,lanes:false,useShared:true},
 {name:'stereo with Mono shared core plus fanout',side:'B',scope:'repack',compact:true,smallRelays:'Panasonic:AQW212EHAX-datasheet-envelope',widthAdd:.20,lanes:true,useShared:true},
 {name:'retain current',side:'B',scope:'keep',compact:false,smallRelays:false,widthAdd:0,lanes:false},
 {name:'repack present packages',side:'B',scope:'repack',compact:false,smallRelays:false,widthAdd:0,lanes:false},
 {name:'compact rear',side:'B',scope:'repack',compact:true,smallRelays:false,widthAdd:0,lanes:false},
 {name:'compact front',side:'F',scope:'repack',compact:true,smallRelays:false,widthAdd:0,lanes:false},
 {name:'compact rear / reserve fanout',side:'B',scope:'repack',compact:true,smallRelays:false,widthAdd:.10,lanes:true},
 {name:'compact rear / hypothetical smaller relay',side:'B',scope:'repack',compact:true,smallRelays:relayProxy,widthAdd:0,lanes:false},
 {name:'compact rear / exact AQW212EHAX',side:'B',scope:'repack',compact:true,smallRelays:'Panasonic:AQW212EHAX-datasheet-envelope',widthAdd:0,lanes:false},
 {name:'compact rear / exact AQW212S',side:'B',scope:'repack',compact:true,smallRelays:'Panasonic:AQW212S-datasheet-envelope',widthAdd:0,lanes:false},
 {name:'compact rear / exact AQW212S plus fanout',side:'B',scope:'repack',compact:true,smallRelays:'Panasonic:AQW212S-datasheet-envelope',widthAdd:.10,lanes:true},
];
const scoring=[
 {orderMode:'largest',weight:.006,contact:8,corner:1},
 {orderMode:'largest',weight:.03,contact:12,corner:2},
 {orderMode:'relay-first',weight:.006,contact:10,corner:2},
 {orderMode:'base-first',weight:.012,contact:8,corner:1},
 {orderMode:'relay-first',weight:.11,contact:2,corner:2},
 {orderMode:'relay-first',weight:.035,contact:3,corner:1},
 {orderMode:'relay-first',weight:.02,contact:1.5,corner:3},
 {orderMode:'base-first',weight:.15,contact:1,corner:1},
 {orderMode:'base-first',weight:.05,contact:1,corner:2},
 {orderMode:'largest',weight:.04,contact:1.5,corner:1},
 {orderMode:'largest',weight:.07,contact:.5,corner:2},
 {orderMode:'largest',weight:.03,contact:1.5,corner:3},
];
const compactStatus=[];
for(const config of trials.filter(x=>x.name.includes(process.env.SELECT_TRIALS ?? 'stereo with Mono'))){
    let best;
    for(const order of scoring){
        const row=trial({...config,...order});
        const penalty=sum(row.tray,p=>p.kind==='base'?8:criticalSEL.has(p.ref)?200:p.part.smt===relay?100:p.part.smt===oldSelRelay?30:1);
        if(!best||penalty<best.penalty)best={...row,penalty};
    }
    const n=rows=>rows.length;
    const ns=(rows,k)=>rows.filter(p=>p.kind===k).length;
    const rel=rs=>rs.filter(r=>r.library===relay||(r.kind==='cv'&&r.part.smt===relay)).length;
    const v={name:config.name, room:best.room, demand:best.demand,relayPockets:best.relayPockets,placedBase:ns(best.settled,'base'),placedCV:ns(best.settled,'cv'),parkedBase:ns(best.tray,'base'),parkedCV:ns(best.tray,'cv'),relaysPlaced:rel(best.settled),relaysParked:rel(best.tray),freeAfter:best.freeAfter,sharedProcCV:config.useShared?sharedProcRefs.size:0, maxCriticalSELDistance: Math.max(...best.settled.filter(p=>criticalSEL.has(p.ref)).map(p=>Math.hypot(p.placement.cx-selectorJack[0],p.placement.cy-selectorJack[1])))};
    console.log(JSON.stringify(v));
    compactStatus.push(v);
    if(config.useShared) best.sharedCore = {path:monoPack,fitted:sameCore.fitted.filter(p=>p.face.startsWith('processor:')),tally:sameCore.tally};
    fs.writeFileSync('result-'+config.name.toLowerCase().replaceAll(/[^a-z\d]+/g,'-')+'.json',JSON.stringify(best,null,2)+'\n');
}
fs.writeFileSync('result-summary.json',JSON.stringify(compactStatus,null,2)+'\n');
console.log(Object.fromEntries(packageDims.entries()));
