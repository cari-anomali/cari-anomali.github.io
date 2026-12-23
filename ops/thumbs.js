// node ops/thumbs.js [id ...] : make img/t/<id>.jpg (150px round-node pictures for the map). Run from the repo root after adding a puzzle.
const {chromium}=require("/opt/node22/lib/node_modules/playwright"),fs=require('fs'),path=require('path');(async()=>{const root=process.cwd(),b=await chromium.launch(),p=await b.newPage({viewport:{width:150,height:150}});
fs.mkdirSync('img/t',{recursive:true});await p.goto('file://'+root+'/privacy.html');
await p.evaluate(()=>{document.head.innerHTML='<base href="file://'+location.pathname.replace(/[^/]*$/,'')+'">';document.body.innerHTML='<div id="q"></div>'});
for(const f of ['scene.js','data.js'])await p.addScriptTag({path:f});
const ids=process.argv.slice(2);for(const id of ids.length?ids:await p.evaluate(()=>PUZ.map(x=>x.id))){
await p.evaluate(async id=>{let z=PUZ.find(x=>x.id===id),v,k,ox=.5,oy=.5;if(z.type==='run'){z=z.stages[1]}v=SCENE.view(z,z.type==='pic'&&z.land?1:0);
 const diff=z.type==='diff',grid=z.type==='grid'||z.kind==='grid'||/lilin/.test(z.src||''),w=diff?720:v.w,h=diff?480:(z.type==='door'||z.type==='rescue')?960:v.h;k=150/Math.min(w,h)*(grid?2.4:z.type==='cup'?1.25:1.15);oy=z.type==='cup'?.56:.5;
 document.body.style.cssText='margin:0;background:#000;overflow:hidden';q.style.cssText=`position:absolute;width:${v.w*k}px;height:${v.h*k}px;left:${75-w*k*ox}px;top:${75-h*k*oy}px`;q.innerHTML=v.svg(z.type==='cup'?undefined:0);await Promise.all(v.imgs.map(u=>{const i=new Image();i.src=u;return i.decode()}))},id);
await p.waitForTimeout(60);await p.screenshot({path:'img/t/'+id+'.jpg',type:'jpeg',quality:78})}
await b.close()})()
