import fs from 'fs'; import {feature} from './node_modules/topojson-client/src/index.js';
const w=JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-10m.json')), out={};
const S=560, k=Math.cos(4*Math.PI/180); // px per degree set in viewBox units
const P=([x,y])=>[((x-99.3)*k*170).toFixed(1),((7.1-y)*170).toFixed(1)];
for(const f of feature(w,w.objects.countries).features){const n=f.properties.name; if(!['Malaysia','Thailand','Indonesia','Singapore'].includes(n))continue; let d='';
 for(const poly of (f.geometry.type=='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates)){const r=poly[0]; if(!r.some(([x,y])=>x>99&&x<105.2&&y>.9&&y<7.4))continue; if(n=='Malaysia'&&r[0][0]>106)continue; d+='M'+r.map(p=>P(p).join(' ')).join('L')+'Z'}
 out[n]=d}
out.KL=P([101.686,3.134]); out.FBR=P([103.7254,1.7545]); fs.writeFileSync('map.json',JSON.stringify(out)); console.log(out.KL,out.FBR,Object.keys(out).map(a=>out[a].length))
