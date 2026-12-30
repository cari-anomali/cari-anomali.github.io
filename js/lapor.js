/* "Report a problem" for TideSum and Cari Anomali. Source: agent-line/games/_report/report.js; do not edit the copies.
   Same Google form as Voice Crown; "game" says which game a row is about. REPORT.open() shows the box, REPORT.ctx says where the player was. */
window.REPORT=(()=>{'use strict';
const ds=document.currentScript.dataset,GAME=ds.game,isID=()=>document.documentElement.lang==='id',URL_='https://docs.google.com/forms/d/e/1FAIpQLScH8vSVKD2ZW07nSqrFCuh44_W0xPkihOg-VAg4yhFqO3Vsjg/formResponse';
const ID_={t:'Lapor masalah',p:'Apa yang terjadi? Jangan tulis nama atau nomor telepon.',c:['Macet atau rusak','Terlalu sulit','Bingung harus apa','Aku punya saran'],s:'Kirim',x:'Tutup',n:'Pilih satu atau tulis sesuatu dulu.',ok:'Terkirim. Terima kasih! Semua laporan kami baca.',no:'Gagal terkirim. Periksa koneksi, lalu coba lagi.'},
EN={t:'Report a problem',p:'What happened? Please do not write your name or phone number.',c:['It froze or broke','Too hard','I am not sure what to do','I have an idea'],s:'Send',x:'Close',n:'Pick one or write something first.',ok:'Sent. Thank you! We read every report.',no:'Could not send. Check your connection and try again.'};
let T=isID()?ID_:EN;
const TAG=['broken','hard','lost','idea'];
const post=o=>{const b=new URLSearchParams({'entry.1671590678':JSON.stringify({game:GAME,...o,t:new Date().toISOString()})});return{beacon(){try{if(navigator.sendBeacon&&navigator.sendBeacon(URL_,b))return}catch(e){}fetch(URL_,{method:'POST',mode:'no-cors',keepalive:true,body:b}).catch(()=>{})},send:()=>fetch(URL_,{method:'POST',mode:'no-cors',body:b})}};
let d=null,ctx=()=>'';
function build(){T=isID()?ID_:EN;const s=document.getElementById('rpt-s')||document.createElement('style');s.id='rpt-s';s.textContent=`#rpt{visibility:visible!important;margin:auto;border:0;border-radius:22px;padding:18px;width:min(440px,calc(100vw - 20px));max-height:calc(100dvh - 16px);overflow:auto;background:${ds.bg||'#fff'};color:${ds.ink||'#12324A'};font:600 16px/1.35 system-ui,sans-serif;box-shadow:0 18px 60px #0009;user-select:text;-webkit-user-select:text}
#rpt::backdrop{background:#050a1ec0}#rpt h2{margin:0 0 12px;font:800 22px/1.15 system-ui,sans-serif}#rpt .c{display:grid;grid-template-columns:1fr 1fr;gap:8px}#rpt button{font:700 16px/1.2 system-ui,sans-serif;color:inherit;min-height:46px;border:2px solid ${ds.line||'#b9c8d2'};border-radius:13px;background:none;padding:6px 10px;cursor:pointer;width:auto;height:auto;touch-action:manipulation}
#rpt .c button[aria-pressed=true]{background:${ds.on||'#12324A'};border-color:${ds.on||'#12324A'};color:${ds.onink||'#fff'}}#rpt textarea{display:block;width:100%;box-sizing:border-box;margin:10px 0;height:92px;resize:none;border:2px solid ${ds.line||'#b9c8d2'};border-radius:13px;background:${ds.field||'#f4f8fa'};color:inherit;font:500 16px/1.35 system-ui,sans-serif;padding:10px 12px;user-select:text;-webkit-user-select:text}#rpt textarea::placeholder{color:inherit;opacity:.72}
#rpt .r{display:flex;gap:8px}#rpt .r button{flex:1}#rpt .go{background:${ds.go||'#FF5A4E'};border-color:transparent;color:${ds.goink||'#fff'}}#rpt .go:disabled{opacity:.5}#rpt button:focus-visible,#rpt textarea:focus-visible{outline:3px solid ${ds.ring||'#5b7be8'};outline-offset:2px}#rpt p{margin:10px 0 0;min-height:22px}#rpt p:empty{display:none}
@media(max-height:430px){#rpt{width:min(640px,calc(100vw - 20px));padding:10px 14px}#rpt h2{font-size:18px;margin-bottom:7px}#rpt .c{grid-template-columns:repeat(4,1fr)}#rpt .c button{font-size:14px;padding:4px 6px}#rpt textarea{height:62px;margin:7px 0}#rpt p{margin-top:6px}}`;document.head.append(s);
 d=document.createElement('dialog');d.id='rpt';d.setAttribute('aria-labelledby','rpt-t');d.innerHTML=`<h2 id="rpt-t">${T.t}</h2><div class="c">${T.c.map((c,i)=>`<button type="button" aria-pressed="false" data-t="${TAG[i]}">${c}</button>`).join('')}</div><textarea maxlength="800" aria-label="${T.p}" placeholder="${T.p}"></textarea><div class="r"><button type="button" class="x">${T.x}</button><button type="button" class="go">${T.s}</button></div><p role="status"></p>`;document.body.append(d);
 const m=d.querySelector('textarea'),st=d.querySelector('p'),go=d.querySelector('.go');
 for(const e of['keydown','keyup','keypress','pointerdown','pointerup','click'])d.addEventListener(e,v=>v.stopPropagation());   // the game must not react to typing
 d.querySelector('.c').onclick=e=>{const b=e.target.closest('button');if(b){b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')!=='true');st.textContent=''}};
 d.querySelector('.x').onclick=()=>d.close();
 go.onclick=async()=>{const tags=[...d.querySelectorAll('[aria-pressed=true]')].map(b=>b.dataset.t),msg=m.value.trim();if(!tags.length&&!msg){st.textContent=T.n;return}
  go.disabled=true;let at='';try{at=ctx()}catch(e){}
  try{await post({kind:'report',lang:document.documentElement.lang,tags,msg,at,size:innerWidth+'x'+innerHeight,ua:navigator.userAgent.slice(0,140)}).send();st.textContent=T.ok;m.value='';d.querySelectorAll('[aria-pressed=true]').forEach(b=>b.setAttribute('aria-pressed','false'))}catch(e){st.textContent=T.no}
  go.disabled=false}}
return{open(){if(d&&d.open)return;if(!d||T!==(isID()?ID_:EN)){if(d)d.remove();build()}d.querySelector('p').textContent='';d.showModal();d.querySelector('.c button').focus({preventScroll:true})},post,get label(){return(isID()?ID_:EN).t},set ctx(f){ctx=f}}})();
/* Cari Anomali: where the report button sits (home, "?" panel, result of a level, and the old version). The game code is not touched. */
(()=>{const $=q=>document.querySelector(q),IC='<svg viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 4h16v12h-9l-5 4v-4H4zM12 7v3.500M12 13h.01"/></svg>';
const mk=(cls,css,txt)=>{const b=document.createElement('button');b.type='button';b.className=cls;b.style.cssText=css||'';b.innerHTML=IC+(txt?' <span></span>':'');if(txt)b.lastChild.textContent=REPORT.label;b.setAttribute('aria-label',REPORT.label);b.addEventListener('click',e=>{e.stopPropagation();REPORT.open()});return b};
const LINK='display:inline-flex;align-items:center;justify-content:center;gap:7px;min-height:44px;padding:0 12px;font-size:14px;font-weight:800;color:#b3bbd6;background:none;box-shadow:none;border:0';
let last='';const old=!!$('#hh');
REPORT.ctx=()=>({at:location.hash||'home',last,done:old?undefined:(()=>{try{return Object.keys(SC).length}catch(e){return}})()});
if(old){const h=mk('pill rph');$('#lg').before(h);document.head.insertAdjacentHTML('beforeend','<style>@media(max-width:379px){.rph{display:none}}</style>');for(const q of['#fb1','#fb2']){const b=mk('',LINK,1);$(q).after(b);new MutationObserver(()=>{b.lastChild.textContent=REPORT.label;last=typeof cur!=='undefined'&&cur?cur.id:''}).observe($(q),{childList:true})}return}
$('#hs').before(mk('pill'));$('#ab [data-a=x]').before(mk('big s','flex:none',1));
/* after a level the result box is written again each time, so the link is added again each time */
const di=$('#di'),put=()=>{if(di.querySelector('.rpl')||!di.querySelector('[data-a=again],[data-ns=again],[data-ns=go],[data-ns=home]')||di.querySelector('[data-a=start],.nn'))return;try{last='l'+cur}catch(e){}di.append(mk('rpl',LINK,1))};
new MutationObserver(put).observe(di,{childList:true})})();
/* "Do not count me": open https://voice-crown.github.io/?nt=1&me=1 once per device. It marks this browser (vc-nt, vb_nt) on Voice Crown,
   Cari Anomali and TideSum in turn, then says so. Counters and first.js already skip a marked browser. Reports still get through. */
(function(){var q=location.search,m=/[?&]me=([1-3])/.exec(q);if(!m||!/[?&]nt=1/.test(q))return;var n=+m[1],ok=(/[?&]ok=([01]{0,2})/.exec(q)||[])[1]||'',h=location.hostname,
U=['https://voice-crown.github.io/','https://cari-anomali.github.io/','https://tidesum.github.io/'];
try{localStorage.setItem('vc-nt','1');if(h.indexOf('voice')===0)localStorage.setItem('vb_nt','1');ok+=localStorage.getItem('vc-nt')==='1'?1:0}catch(e){ok+=0}
if(n<3){location.replace(U[n]+'?nt=1&me='+(n+1)+'&ok='+ok);return}
var show=function(){var d=document.createElement('div'),g=['Voice Crown','Cari Anomali','TideSum'],all=ok==='111';d.id='me';d.setAttribute('role','status');d.style.cssText='position:fixed;inset:0;z-index:2147483647;visibility:visible;background:#0d1b2a;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;padding:20px;text-align:center;font:600 20px/1.5 system-ui,sans-serif';
d.innerHTML='<div style="font-size:26px;font-weight:800">'+(all?'這台裝置設定好了':'有遊戲沒設定成功')+'</div><div>'+g.map(function(x,i){return(ok[i]==='1'?'✓ ':'✗ ')+x}).join('<br>')+'</div><div style="font-size:16px;font-weight:500;max-width:22em">'+(all?'以後用這個瀏覽器玩，三個遊戲都不會把你算進去。':'請關掉無痕模式，再開一次同一個網址。')+'</div>';document.body.append(d)};
if(document.body)show();else addEventListener('DOMContentLoaded',show)})();
