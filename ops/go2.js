// node go2.js <page.html> <variant> [full|t1,t2,...]  -> frames in f<variant>/ or /tmp/s<variant>-t.jpg ; writes <variant>.json {dur,ev}
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch(),D=__dirname,[pg,v,m]=process.argv.slice(2);
const p=await b.newPage({viewport:{width:720,height:1280}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto(`file://${D}/${pg}#${v}`);await p.waitForTimeout(500);
const [dur,ev,ans]=await p.evaluate(()=>[DUR,EV,window.ANS||null]);fs.writeFileSync(D+'/'+v+'.json',JSON.stringify({dur,ev,ans}));console.log('DUR',dur,'ANS',ans);
if(m&&m!=='full'){for(const t of m.split(',')){await p.evaluate(x=>setT(x),+t);await p.waitForTimeout(150);await p.screenshot({path:`/tmp/s${v}-${t}.jpg`,type:'jpeg',quality:70})}}
else{fs.rmSync(D+'/f'+v,{recursive:true,force:true});fs.mkdirSync(D+'/f'+v);for(let i=0;i<Math.round(dur*30);i++){await p.evaluate(x=>setT(x),i/30);if(i==0)await p.waitForTimeout(400);await p.screenshot({path:`${D}/f${v}/${String(i+1).padStart(5,'0')}.jpg`,type:'jpeg',quality:88})}}
await b.close()})()
