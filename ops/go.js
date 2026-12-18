const {chromium}=require('/opt/node22/lib/node_modules/playwright'),fs=require('fs');(async()=>{const b=await chromium.launch(),D=__dirname;
for(const v of (process.argv[3]||'A,B').split(',')){const p=await b.newPage({viewport:{width:720,height:1280}});p.on('pageerror',e=>console.log(e.message));await p.goto(`file://${D}/short.html#${v}`);await p.waitForTimeout(300);const [dur,ev]=await p.evaluate(()=>[DUR,EV]);
 fs.writeFileSync(D+'/'+v+'.json',JSON.stringify({dur,ev}));if(process.argv[2]&&process.argv[2]!=='full'){for(const t of process.argv[2].split(',')){await p.evaluate(x=>setT(x),+t);await p.screenshot({path:`/tmp/s${v}-${t}.jpg`,type:'jpeg',quality:70})}continue}
 fs.rmSync(D+'/f'+v,{recursive:true,force:true});fs.mkdirSync(D+'/f'+v);for(let i=0;i<dur*30;i++){await p.evaluate(x=>setT(x),i/30);await p.screenshot({path:`${D}/f${v}/${String(i+1).padStart(5,'0')}.jpg`,type:'jpeg',quality:88})}}
await b.close()})()
