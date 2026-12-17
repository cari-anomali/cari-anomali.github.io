// 幾何漫畫人物：fig({hair,skin,shirt,mood,arm,hold}) → SVG 字串，臉朝右；flip 由外層 CSS 處理
window.fig=function(o){
const K='#111',sk=o.skin||'#C98A5E',sh=o.shirt||'#fff',hc=o.hairc||'#1b1413',L='stroke="'+K+'" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"',m=o.mood||'calm';
let b='',f='',a='';
if(o.hair==='hijab')b+=`<path d="M84 92C84 30 126 14 156 14c34 0 74 22 72 86 0 46 18 74 22 108-30 26-152 28-186 0 8-30 20-64 20-116Z" fill="${hc}" ${L}/>`;
if(o.hair==='long')b+=`<path d="M86 96C84 36 124 18 154 18c36 0 72 24 70 80l10 108H76Z" fill="${hc}" ${L}/>`;
const torso=`<path d="M34 434c0-112 22-196 72-212 28 18 70 18 96 0 46 14 66 100 66 212Z" fill="${sh}" ${L}/>`;
const neck=o.hair==='hijab'?'':`<path d="M128 178v44c12 16 40 16 52 0v-44Z" fill="${sk}" ${L}/>`;
const head=`<path d="M98 100c0-46 26-66 58-66s60 22 58 70c-2 54-28 88-58 88s-58-40-58-92Z" fill="${sk}" ${L}/>`;
let h='';
if(o.hair==='short')h=`<path d="M94 112C80 44 118 14 160 16c44 0 70 32 58 84-10-22-18-34-28-40-22 12-58 14-76 8-8 12-12 24-20 44Z" fill="${hc}" ${L}/>`;
if(o.hair==='bun')h=`<circle cx="112" cy="26" r="26" fill="${hc}" ${L}/><path d="M94 112C82 48 118 22 158 22c42 0 70 28 60 80-14-30-46-42-70-42-22 4-42 20-54 52Z" fill="${hc}" ${L}/>`;
if(o.hair==='long')h=`<path d="M92 124C82 48 118 20 156 20c42 0 70 30 64 90-18-18-28-34-34-52-20 24-58 42-94 66Z" fill="${hc}" ${L}/>`;
if(o.hair==='hijab')h=`<path d="M98 104c0-44 26-62 58-62s58 18 58 62c0 52-26 84-58 84s-58-32-58-84Z" fill="${sk}" ${L}/><path d="M84 100C82 34 122 14 156 14s74 20 72 88c0 40 4 70 14 96-46 28-112 28-160 0 10-26 14-58 14-92 2 50 24 90 60 90s60-42 58-92c-2-38-24-56-58-56s-58 18-60 52Z" fill="${hc}" ${L}/>`;
const eye=(x,y)=>m==='shock'?`<circle cx="${x}" cy="${y}" r="13" fill="#fff" ${L}/><circle cx="${x+1}" cy="${y}" r="4" fill="${K}"/>`:m==='sad'?`<path d="M${x-11} ${y+2}q11 10 22 0" fill="none" ${L}/>`:`<ellipse cx="${x}" cy="${y}" rx="7" ry="9" fill="${K}"/>`;
f+=eye(146,106)+eye(192,106);
const br={mad:['M128 78l30 14','M208 78l-28 14'],angry:['M128 78l30 14','M208 78l-28 14'],sad:['M128 88l28-12','M208 88l-26-12'],shock:['M130 74q14-12 28-2','M180 72q14-10 28 2'],smug:['M128 86h28','M180 80q14-12 28 0'],calm:['M130 84h26','M182 84h24']}[m];
f+=`<path d="${br[0]}" fill="none" ${L}/><path d="${br[1]}" fill="none" ${L}/>`;
f+=`<path d="M172 112l8 20h-12" fill="none" stroke="${K}" stroke-width="5" stroke-linejoin="round"/>`;
f+={angry:`<path d="M146 158c4-18 44-18 48 0 0 14-48 14-48 0Z" fill="#7a1020" ${L}/><path d="M152 151h36" stroke="#fff" stroke-width="7"/>`,sad:`<path d="M152 162q18-16 36 0" fill="none" ${L}/><path d="M142 124q-8 16 0 20 8-4 0-20Z" fill="#8fd3ff" stroke="${K}" stroke-width="4"/>`,shock:`<ellipse cx="170" cy="158" rx="12" ry="15" fill="#7a1020" ${L}/>`,smug:`<path d="M150 154q20 14 40-6" fill="none" ${L}/>`,mad:`<path d="M152 160q18-10 36 0" fill="none" ${L}/>`,calm:`<path d="M152 156h34" fill="none" ${L}/>`}[m];
const sl=(d)=>`<path d="${d}" fill="none" stroke="${K}" stroke-width="58" stroke-linecap="round" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="${sh}" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/>`;
const hand=(x,y)=>`<circle cx="${x}" cy="${y}" r="25" fill="${sk}" ${L}/>`;
if(o.arm==='point')a=sl('M218 268L300 250')+`<path d="M318 226h54a11 11 0 0 1 0 22h-24c8 24-2 44-28 44-20 0-30-12-30-32 0-20 10-34 28-34Z" fill="${sk}" ${L}/>`;
if(o.arm==='cross')a=sl('M62 300L96 366L196 336')+sl('M242 300L212 372L112 344')+hand(206,328)+hand(102,340);
if(o.arm==='hold')a=sl('M224 280L246 366L190 340')+hand(184,334);
if(o.arm==='shrug')a=sl('M222 274L262 336L306 278')+`<path d="M286 262q-2-28 18-30l30 2q16 4 6 18l-18 22q-18 10-36-12Z" fill="${sk}" ${L}/>`;
if(o.arm==='down')a=`<path d="M82 320v114M224 320v114" ${L} fill="none"/>`;
return `<svg viewBox="0 0 390 434" aria-hidden="true">${b}${torso}${neck}${o.hair==='hijab'?'':head}${h}${f}${a}</svg>`};
