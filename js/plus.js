/* en.html only: Night Shift, clearer results, keyboard play and small feedback. Loaded after app.js and snd.js. */
(()=>{
const KN=['FIND','SCAN','TRACK','PICK','HIDE','HOLD','RECALL'],fine=matchMedia('(pointer:fine)').matches,tr=CA_EN.tr;
/* ---- why you lost, and what to do about it ---- */
const UP=['Check the edges and the ceiling. With sound on, whispers come from the side you have not found yet.','Do not read every face. Look for the one that breaks the pattern.','Keep your eyes on one figure and ignore the rest.','You can choose as soon as the doors are in view.','Run while the light is moving away from you.','','Say the objects in your head, left to right.'];
const TIP={
 [W.wrong]:()=>lv.k===6?'Watch only the cart with the ghost. The rest are decoys.':'Do not blink during a swap. Follow the feet, not the face.',
 [W.wrongT]:'Compare the three signs and lights first. The safe tunnel has nothing extra in it.',
 [W.wrongD]:'Two of the three have something extra: eyes, hands, hair, spikes, or a sign that reads backwards.',
 [W.seen]:'Wait until the red light has passed the next hiding spot, then run.',
 [W.caught]:'Look two rows ahead and move early. There is always one open lane.',
 [W.noair]:'Let go as soon as the lights come back. Your air refills only then.',
 [W.heard]:'Press when you see HOLD! and do not let go until the lights are back on.',
 [W.wrongM]:'Pick two or three objects and remember where they stand. Trying to remember all of them is harder.'};
const why=m=>{m=m||W.up;if(m.startsWith(W.wrongN))return 'Count only the white ones with long hair.';const t=TIP[m];return (typeof t==='function'?t():t)||UP[lv.k]};
const HOW=[
 ()=>'Listen: whispers come from the side where something is wrong. A wrong tap costs 2 seconds.',
 ()=>lv.kv===1?'Count the white ones with long hair as you pass them.':'Three rounds. A wrong tap costs 2 seconds.',
 ()=>'Two rounds. The second one is faster.',
 ()=>fine?'Three rounds. Click, or press <kbd>1</kbd> <kbd>2</kbd> <kbd>3</kbd>':'Three rounds. Tap the one you trust.',
 ()=>lv.kv===1?(fine?'Click a lane, or use <kbd>←</kbd> <kbd>→</kbd>':'Tap left, middle or right.'):(fine?'Click or press <kbd>Space</kbd> to run to the yellow ring.':'Tap to run to the yellow ring.'),
 ()=>fine?'Hold the mouse button or <kbd>Space</kbd>. Watch your air.':'Press and hold anywhere. Watch your air.',
 ()=>'Three rounds. You get a few seconds to look.'];

/* ---- feedback ---- */
const st=$('st'),kick=(c,ms)=>{st.classList.remove('hit','bad','boo');void st.offsetWidth;st.classList.add(c);setTimeout(()=>st.classList.remove(c),ms)};
for(const[n,c,ms]of[['ok','hit',420],['no','bad',300],['scream','boo',850]]){const f=SF[n];SF[n]=()=>{f();kick(c,ms)}}

/* ---- fair stars: some levels make you wait (a shuffle, a memory look), so a perfect run could never reach 3 stars.
   Stars here are judged on the time left after that wait. The saved time and the shared leaderboard keep the real seconds. ---- */
const DEAD=[[0,0,0,0],[0,15.3,0,0],[14.1,14.1,15.6,14.7],[3,15.5,13,0],[0,0,0,0],[0,0,0,0],[19.3,14.8,19.3,19.3]];
const fair=(n,s)=>{if(!s)return 0;const k=kOf(n),d=DEAD[k][vOf(n)];return stars(Math.max(.1,(s-d)/(30-d)*30),k)},fairTot=()=>Object.keys(SC).reduce((a,n)=>a+fair(+n,SC[n]),0);
const restar=box=>box.querySelectorAll('[data-a=lv][data-n]').forEach(b=>{const n=+b.dataset.n,q=fair(n,best(n));if(!q)return;const w=document.createTreeWalker(b,4);while(w.nextNode())if(/^★+$/.test(w.currentNode.nodeValue)){w.currentNode.nodeValue='★'.repeat(q);break}});

/* ---- PLAY order: a new place every level, instead of 28 levels in the same station. Still all 728, each once. ---- */
const SH_=(k,v)=>9*k+5*v,nextE=n=>{const k=kOf(n),v=vOf(n);let i=((((pOf(n)-SH_(k,v))%26+26)%26)*4+v)*7+k;i=(i+1)%728;const k2=i%7,r2=i/7|0,v2=r2%4;return NO(((r2>>2)+SH_(k2,v2))%26,k2,v2)};
const newE=()=>{let n=DB.get('last',0)||1;for(let i=0;i<728;i++){if(!best(n))return n;n=nextE(n)}return 1};
document.addEventListener('click',e=>{const b=e.target.closest('[data-a=nx],[data-a=next]');if(!b||ROOM.race)return;e.stopPropagation();b.dataset.a==='nx'?to('l'+nextE(cur),1):to('l'+newE())},true);

/* ---- Night Shift: 7 hours, 7 places, 7 ways to play. Five nights, each harder. Same for everyone on the same date. ---- */
/* l candles, sp speed of everything that moves, f share of the thinking time you keep, bk the lights fail */
const NIGHT=[{l:3,sp:1,f:1,t:'Three candles. Learn the job.'},{l:3,sp:1.1,f:.85,t:'Everything moves faster.'},{l:3,sp:1.1,f:.8,bk:1,t:'The power is failing. The lights cut out.'},{l:2,sp:1.18,f:.7,t:'Only two candles. Faster again.'},{l:1,sp:1.25,f:.6,bk:1,t:'One candle. No light. No second chance.'}];
const open5=()=>cl(DB.get('nn',0)+1,1,5),nkey=(d,n)=>n>1?d+'#'+n:d,rule=()=>NIGHT[NS.n-1];
const HRS=['11 PM','12 AM','1 AM','2 AM','3 AM','4 AM','5 AM','6 AM'];
let NS=null,streak=0,off=0;
const day=()=>new Date().toLocaleDateString('sv-SE'),dayName=()=>new Date().toLocaleDateString('en-US',{month:'short',day:'numeric'});
function plan(d,n){const q=seedR(+d.replace(/-/g,'')+(n-1)*7919),mix=a=>{for(let i=a.length-1;i>0;i--){const j=q()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
  const ks=[0,...mix([1,2,3,6]),...mix([4,5])],vs=[0,...mix([0,1,2,3]),...mix([1,2])],p=mix([...Array(26).keys()]);return ks.map((k,i)=>NO(p[i],k,vs[i]))}
const candles=n=>`<span class="cn" role="img" aria-label="${n} of ${rule().l} candles left">${[0,1,2].slice(0,rule().l).map(i=>`<svg viewBox="0 0 10 20" class="${i<n?'':'out'}"><path class="f" d="M5 0c3 3 3 6 0 7C2 6 2 3 5 0z"/><rect class="w" x="2" y="8" width="6" height="12" rx="1.500"/></svg>`).join('')}</span>`;
const hours=n=>`<div class="hr" role="img" aria-label="${n} of 7 hours survived">${HRS.slice(0,7).map((_,i)=>`<u class="${i<n?'f':''}"></u>`).join('')}</div>`;
const card=n=>{const k=kOf(n),q=K[k];return `<div class="nx" style="--k:${q.c}">${I(q.ic)}<div><b>${KN[k]} · ${PC[pOf(n)].n}</b><span>${tr(ASK[k][vOf(n)])}</span></div></div>`};
const btn=(a,t,s)=>`<button class="big${s?' s':''}" data-ns="${a}">${t}</button>`;
const dlg=(h,c)=>{$('di').innerHTML=h;$('dl').className='dlg on '+(c||'')};
const hud=()=>{$('nh').innerHTML=NS?`<span>${HRS[NS.i]}</span>${candles(NS.l)}`:''};
function brief(n){n=n||open5();NS={n,d:nkey(day(),n),i:0,l:NIGHT[n-1].l,t:0,L:plan(day(),n)};document.body.classList.add('ns');open_(NS.L[0],1);hud();
  const b=DB.get('ns',{})[NS.d],o=DB.get('nn',0);
  dlg(`<h2 style="color:#b79bff">NIGHT SHIFT</h2><div class="nn">${NIGHT.map((_,i)=>`<button data-ns="n${i+1}" class="${i+1===n?'on':''}${i<o?' ok':''}" ${i+1>open5()?'disabled':''} aria-label="Night ${i+1}${i<o?', survived':i+1>open5()?', locked':''}">${i+1}</button>`).join('')}</div><p>Night ${n}. ${rule().t}</p><p class="tip">Stay until 6 AM: seven hours, seven places. Get caught and a candle goes out.<br>Everyone gets the same nights on ${dayName()}.${b?`<br><b>Your best: ${b.i>6?'dawn, '+b.t.toFixed(1)+' s':HRS[b.i]}</b>`:''}</p>${card(NS.L[0])}${btn('go',I(PLAYI)+'START NIGHT '+n)}`)}
function saveNight(){if(NS.i>6&&NS.n>DB.get('nn',0))DB.set('nn',NS.n);const all=DB.get('ns',{}),b=all[NS.d];if(!b||NS.i>b.i||(NS.i===b.i&&(NS.l>b.l||(NS.l===b.l&&NS.t<b.t))))all[NS.d]={i:NS.i,l:NS.l,t:+NS.t.toFixed(1)};for(const k of Object.keys(all).sort().slice(0,-70))delete all[k];DB.set('ns',all)}
function nightEnd(w,m){const s=el+pen;
  if(w){NS.i++;NS.t+=s;hud();
    if(NS.i>6){saveNight();$('nh').innerHTML=`<span>6 AM</span>${candles(NS.l)}`;const N=NS.n,all=NS.l===rule().l;dlg(`<h2>${N>4?'FIVE NIGHTS SURVIVED':'DAWN'}</h2><p>${N>4?'The shift is over. You can go home.':'You made it through night '+N+'.'}</p>${hours(7)}<p>${candles(NS.l)} &nbsp;${NS.t.toFixed(1)} seconds</p><p class="tip">${all?'Not one candle out. A perfect shift.':'Keep every candle for a perfect shift.'}${N>4?' New nights start tomorrow.':'<br><b>Night '+(N+1)+': '+NIGHT[N].t+'</b>'}</p>${N>4?btn('copy','Copy my result'):btn('n'+(N+1),I(PLAYI)+'NIGHT '+(N+1))}<div class="row">${N>4?btn('again','Play it again',1):btn('copy','Copy my result',1)}${btn('home','Home',1)}</div>`,'dawn');return}
    dlg(`<h2 style="color:var(--y)">${HRS[NS.i]}</h2>${hours(NS.i)}<p>${s.toFixed(1)} seconds. ${NS.i===6?'One hour left.':'The next one is waiting.'}</p>${card(NS.L[NS.i])}${btn('go',I(PLAYI)+'KEEP GOING')}`);return}
  NS.l--;hud();
  if(NS.l<1){saveNight();dlg(`<h2 style="color:var(--r)">THE NIGHT WON</h2><p>${tr(m||W.up)}. Your last candle went out at ${HRS[NS.i]}.</p>${hours(NS.i)}<p class="tip">${why(m)}</p>${btn('again',I(PLAYI)+'START OVER')}<div class="row">${btn('copy','Copy my result',1)}${btn('home','Home',1)}</div>`);return}
  dlg(`<h2 style="color:var(--r)">CAUGHT</h2><p>${tr(m||W.up)}</p><p>${candles(NS.l)}</p><p class="tip">${why(m)}</p>${btn('go','TRY THIS HOUR AGAIN')}`)}
const result=()=>`Cari Anomali, Night Shift ${NS.n} of 5, ${dayName()}\n${NS.i>6?'Made it to dawn':'Lasted until '+HRS[NS.i]} · ${NS.l} of ${rule().l} candles · ${NS.t.toFixed(1)} s\n${location.protocol==='https:'&&/github\.io$/.test(location.hostname)?location.origin+location.pathname+'#night':'https://cari-anomali.github.io/en.html#night'}`;
document.addEventListener('click',async e=>{const b=e.target.closest('[data-ns]');if(!b)return;const a=b.dataset.ns;
  if(a==='open')to('night');else if(a==='home')to('',1);else if(!NS)return;
  else if(a==='go'){if(cur!==NS.L[NS.i]||ph!=='idle')open_(NS.L[NS.i],1);start()}
  else if(a==='again'){au();brief(NS.n)}
  else if(a[0]==='n'&&+a[1]){au();brief(+a[1])}
  else if(a==='copy'){try{await navigator.clipboard.writeText(result());b.textContent='Copied'}catch(x){b.textContent='Copying is blocked here'}}});
addEventListener('hashchange',()=>{if(location.hash!=='#night'){NS=null;document.body.classList.remove('ns')}},true);
addEventListener('hashchange',()=>{if(location.hash==='#night')brief()});

/* ---- wrap the engine ---- */
const nh=document.createElement('span');nh.id='nh';$('nm').after(nh);
const gl=document.createElement('div');gl.id='gl';$('tm').after(gl);            // the goal stays on screen while you play
const tg=document.createElement('div');tg.id='tg';tg.textContent='Something in every room is wrong. Find it in 30 seconds.';$('home').querySelector('.logo').after(tg);
/* HIDE: keep your own figure in the picture, and point at it when the level starts */
const you=()=>{const d=document.createElement('div');d.className='you';d.textContent='YOU';const a=px(V(-4.4,cur===19?1.7:1.6,5.2));d.style.left=cl(a.x,26,CW-26)+'px';d.style.top=a.y+'px';$('ov').appendChild(d);setTimeout(()=>d.remove(),2600)};
/* PICK: the three paths face down, so they were lit from below and looked black. Turn their light the right way (also for a level opened by its own link, before this file) */
const lanes=()=>{if(lv&&lv.k===3)(lv.sub||[]).concat(lv.s).forEach(S=>S.traverse(o=>{const q=o.geometry,m=o.material,N=q&&q.attributes.normal;
  if(!N||!m||m.side!==T3.DoubleSide||q.index||N.count!==480||N.getY(0)!==1)return;for(let i=0;i<N.count;i++)N.setY(i,-1);N.needsUpdate=true}))};lanes();
const o_=open_;open_=function(n,a){$('dl').classList.remove('dawn');o_(n,a);gl.textContent=tr(ASK[lv.k][lv.kv]);if(lv.k===4&&lv.kv!==1){lv.view={...lv.view,w:lv.view.w*1.17};fit()}SND.sync();
  lanes();
  off=0;st.classList.remove('bk');if(!NS||ROOM.race||NS.L[NS.i]!==n)return;                    // the rules of tonight
  const q=rule(),L=lv,s0=L.start,u0=L.up,d=DEAD[L.k][L.kv];if([0,1,3,6].includes(L.k))off=Math.round((30-d)*(1-q.f));
  L.start=()=>{s0.call(L);pen=off;st.classList.toggle('bk',!!q.bk&&L.k!==5)};if(q.sp>1)L.up=(t,dt)=>u0.call(L,t,dt*q.sp);time(30-off)};
const i_=intro;intro=function(){i_();const b=best(cur),q=b&&[...$('di').querySelectorAll('.meta span')].find(x=>/★/.test(x.textContent));if(q)q.textContent=ST5(fair(cur,b));const p=document.createElement('p');p.className='tip';p.innerHTML=HOW[lv.k]();$('di').querySelector('.meta').before(p)};
const e_=end;end=function(w,m){
  const old=best(cur),t=el+pen;
  st.classList.remove('bk');
  if(NS&&!ROOM.race){pen-=off;const last=DB.get('last',0);if(NS.n<2)e_(w,m);else st.classList.remove('lo');DB.set('last',last);nightEnd(w,m);return}   // later nights run faster, so their times are not level records
  e_(w,m);if(ROOM.race)return;if(w){DB.set('last',nextE(cur));const q=[...$('di').children].find(x=>/^[★☆]{3}$/.test(x.textContent));if(q)q.textContent=ST5(fair(cur,t))}
  $('dl').className='dlg on';const d=$('di'),row=d.querySelector('.row'),add=(h,c)=>{const p=document.createElement('p');p.className=c;p.innerHTML=h;row.before(p)};
  if(w){streak++;const x=[];if(old&&t<old)x.push(`<span class="new">New best. It was ${old.toFixed(1)} s.</span>`);else if(old)x.push(`Your best: ${old.toFixed(1)} s`);if(streak>1)x.push(`<b>${streak} escapes in a row</b>`);const n=nextE(cur);x.push(`Next: ${KN[kOf(n)]} · ${PC[pOf(n)].n}`);add(x.join('<br>'),'tip')}
  else{streak=0;const all=$('ds').children.length;if(all&&g.pg)add(`${lv.k===0?'You found':'You cleared'} ${g.pg} of ${all}`,'');add(why(m),'tip');const[a,b]=row.children;a.className='big';b.className='big s'}};
const h_=home;home=function(){h_();SND.sync();$('hs').querySelector('span').textContent='★ '+fairTot();const z=newE();$('go').innerHTML=I(PLAYI)+`PLAY <span style="font-size:.75em;opacity:.75">${done()?'#'+z+' · '+PC[pOf(z)].n:'Start here'}</span>`;const o=DB.get('nn',0);$('nt').innerHTML=I('<path d="M20 14.500A8.500 8.500 0 119.500 4a7 7 0 0010.500 10.500z"/>')+`NIGHT SHIFT <small>${o>4?'five nights survived':o?'night '+(o+1)+' of 5':'until 6 AM'}</small>`};
const nt=document.createElement('button');nt.id='nt';nt.className='big';nt.dataset.ns='open';$('bg').after(nt);

const kp_=kpv,pl_=place;kpv=function(...a){kp_(...a);restar($('mx'))};place=function(...a){pl_(...a);restar($('g28'))};
const me_=me;me=function(...a){me_(...a);const x=$('mex').querySelector('.meta span');if(x)x.textContent=`★ ${fairTot()} / 2184`};

/* ---- keyboard ---- */
let lane=1;const l_=start;start=function(){lane=1;$('dl').classList.remove('dawn');l_();if(lv.k===4&&lv.kv!==1){step(0);you()}};
addEventListener('keydown',e=>{if(e.target.matches('input')||e.repeat||e.ctrlKey||e.metaKey||e.altKey||document.body.dataset.s!=='play'||document.querySelector('#lb.on,#me.on,#ab.on'))return;
  if($('dl').classList.contains('on')){if(e.key==='Enter'||e.code==='Space'){const b=$('di').querySelector('.big:not(.s):not(:disabled)');if(b){e.preventDefault();b.click()}}return}
  if(ph!=='play'||!lv)return;const n='123'.indexOf(e.key),ar={ArrowLeft:-1,ArrowRight:1}[e.key];
  if(n>=0&&$('ch').classList.contains('on')){$('ch').children[n].click();return}
  const at=v=>{const a=px(v);lv.tap({px:a.x,py:a.y})};
  if(lv.k===3&&n>=0)at(lv.kv===3?V([-1.13,1.13,0][n],[2.72,2.72,1.12][n],.06):V([-5,0,5][n],lv.kv===2?.5:2.2,lv.kv===2?-2.3:0));
  else if(lv.k===4&&lv.kv===1&&(ar||n>=0)){lane=n>=0?n:cl(lane+ar,0,2);at(V([-2.5,0,2.5][lane],1,1.6))}});
st.addEventListener('pointerdown',e=>{if(lv&&lv.k===4&&lv.kv===1){const r=st.getBoundingClientRect(),q=e.clientX-r.left;lane=[-2.5,0,2.5].map(x=>Math.abs(px(V(x,1,1.6)).x-q)).reduce((a,d,i,A)=>d<A[a]?i:a,0)}},true);

if(location.hash==='#night')brief();else if(document.body.dataset.s==='home')home();else if(cur){head();if($('dl').classList.contains('on'))intro()}
window.CA_NS=()=>NS;
})();
