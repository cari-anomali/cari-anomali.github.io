const {chromium}=require('/opt/node22/lib/node_modules/playwright');(async()=>{const b=await chromium.launch(),D=__dirname;
for(const [k,w,h,o] of [['avatar',800,800,'../brand/avatar.png'],['banner',2048,1152,'../brand/banner.png'],['icon',192,192,'../site/icon.png'],['og',1200,630,'../site/og.png']]){const p=await b.newPage({viewport:{width:w,height:h}});p.on('pageerror',e=>console.log(e.message));await p.goto(`file://${D}/brand.html#${k}`);await p.waitForTimeout(200);await p.screenshot({path:D+'/'+o});await p.close()}
await b.close()})()
