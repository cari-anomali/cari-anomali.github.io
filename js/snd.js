/* Sound for en.html. Replaces the plain drone in eng.js. Everything is generated live, no audio files.
   Three layers: the place (rain, water, crickets, rails…), a slow gamelan-style score, and effects.
   In FIND and SCAN a whisper comes from the side where something is still wrong. */
const SND=(()=>{
const SCALE=[0,1.2,2.7,5.4,6.8,7.9,10.1];              // a pelog-like scale, in semitones
const deg=(i,root)=>root*Math.pow(2,(SCALE[((i%7)+7)%7]+12*Math.floor(i/7))/12);
let N1=null,VERB,AMB,MUS,FX,timers=[],amb=[],on=false,nextT=0,beat=0,song=null,wAt=0;
const now=()=>AC.currentTime;
const gain=(v,to)=>{const g=AC.createGain();g.gain.value=v;g.connect(to);return g};
const filt=(type,f,q,to)=>{const b=AC.createBiquadFilter();b.type=type;b.frequency.value=f;b.Q.value=q;b.connect(to);return b};
const pan=(x,to)=>{if(!AC.createStereoPanner)return to;const p=AC.createStereoPanner();p.pan.value=cl(x,-1,1);p.connect(to);return p};
function build(){
  const sr=AC.sampleRate;N1=AC.createBuffer(1,sr*2,sr);const a=N1.getChannelData(0);for(let i=0;i<a.length;i++)a[i]=Math.random()*2-1;
  const comp=AC.createDynamicsCompressor();comp.threshold.value=-16;comp.ratio.value=5;comp.attack.value=.004;comp.release.value=.2;MG.disconnect();MG.connect(comp);comp.connect(AC.destination);
  const ir=AC.createBuffer(2,sr*2.4|0,sr);for(let c=0;c<2;c++){const d=ir.getChannelData(c);for(let i=0;i<d.length;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/d.length,3.2)}
  const cv=AC.createConvolver();cv.buffer=ir;cv.connect(gain(.55,MG));VERB=gain(1,cv);
  AMB=gain(0,MG);MUS=gain(2,MG);MUS.connect(gain(.5,VERB));FX=gain(1,MG);FX.connect(gain(.22,VERB));
}
function nz(to,t,d,v,o){o=o||{};const s=AC.createBufferSource(),g=AC.createGain();s.buffer=N1;s.loop=true;g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(v,t+(o.a||.005));g.gain.exponentialRampToValueAtTime(.0001,t+d);const f=filt(o.type||'bandpass',o.f||900,o.q||.7,g);if(o.f2)f.frequency.setValueAtTime(o.f||900,t),f.frequency.exponentialRampToValueAtTime(o.f2,t+d);s.connect(f);g.connect(to);s.start(t,Math.random()*1.5);s.stop(t+d+.05)}
function osc(to,t,f,d,v,o){o=o||{};const s=AC.createOscillator(),g=AC.createGain();s.type=o.type||'sine';s.frequency.setValueAtTime(f,t);if(o.f2)s.frequency.exponentialRampToValueAtTime(o.f2,t+d);g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(v,t+(o.a||.004));g.gain.exponentialRampToValueAtTime(.0001,t+d);s.connect(g);g.connect(to);s.start(t);s.stop(t+d+.05)}
/* metal bar, gong, bamboo flute */
const bar=(to,t,f,v)=>{osc(to,t,f,1.5,v);osc(to,t,f*1.007,1.3,v*.6);osc(to,t,f*2.76,.5,v*.35);osc(to,t,f*5.4,.16,v*.22)};
const gong=(to,t,f,v)=>{osc(to,t,f,4.5,v,{a:.02});osc(to,t,f*1.013,4.2,v*.8,{a:.02});osc(to,t,f*2.02,2.4,v*.35);osc(to,t,f*2.73,1.6,v*.2);nz(to,t,.12,v*.3,{f:300})};
const flute=(to,t,f,d,v)=>{osc(to,t,f*.985,d,v,{type:'triangle',f2:f,a:.18});nz(to,t,d,v*.35,{f:f*2,q:6,a:.18})};
/* ---- place ---- */
function loop(v,type,f,q,lfo,depth){for(const x of[-.75,.75])side(x,v*.75,type,f,q,lfo&&lfo*(x>0?1.23:1),depth)}
function side(x,v,type,f,q,lfo,depth){const s=AC.createBufferSource(),p=pan(x,AMB),g=gain(v,p),b=filt(type,f,q,g);s.buffer=N1;s.loop=true;s.connect(b);s.start(0,Math.random()*1.9);const o=[s];if(lfo){const l=AC.createOscillator(),lg=AC.createGain();l.frequency.value=lfo;lg.gain.value=v*depth;l.connect(lg);lg.connect(g.gain);l.start();o.push(l)}amb.push(()=>{o.forEach(x=>{try{x.stop()}catch(e){}});g.disconnect();if(p!==AMB)p.disconnect()})}
const every=(lo,hi,f)=>{const o={t:now()+R(.2,hi),lo,hi,f};timers.push(o)};
function setPlace(P){
  amb.forEach(f=>f());amb=[];timers=[];const w=P.w,night=lum(P.sky[0])<.2,out=!['tile','gloss'].includes(P.g),water=P.r==='boat'||P.r==='canoe'||P.g==='plank';
  if(w==='bubble'){loop(.5,'lowpass',240,1,.09,.5);every(.3,1.6,t=>{const f=R(260,700),p=pan(R(-.8,.8),AMB);for(let i=0;i<3;i++)osc(p,t+i*.07,f*(1+i*.12),.09,.12,{f2:f*1.8})});return}
  loop(.3,'lowpass',w==='fog'?620:380,.8,.06,.7);loop(.08,'bandpass',760,5,.11,.95);
  if(w==='rain'){loop(.13,'highpass',2600,.4,.13,.2);every(.04,.22,t=>nz(pan(R(-1,1),AMB),t,.05,.12,{f:R(1800,5200),q:4}));every(7,16,t=>nz(AMB,t,2.6,.5,{type:'lowpass',f:220,f2:60,a:.3}))}
  if(water){loop(.1,'bandpass',420,.9,.21,.9);every(1.2,3.6,t=>nz(pan(R(-.7,.7),AMB),t,.5,.16,{f:R(300,520),f2:R(700,1100),q:3,a:.12}))}
  if(w==='fire'||w==='ash'||w==='spark')every(.05,.4,t=>nz(pan(R(-.6,.6),AMB),t,.03,R(.05,.3),{f:R(1200,4000),q:1.5}));
  if(P.r==='train'||P.r==='coaster')every(2.2,5,t=>{for(const d of[0,.12,.62,.74])nz(AMB,t+d,.08,.22,{f:180,q:2})});
  if(night&&out&&w!=='rain'){for(const q of[-.7,.6]){const p=pan(q,AMB),f=R(3900,4700);every(.7,1.5,t=>{for(let i=0;i<4;i++)osc(p,t+i*.045,f,.035,.035)})}every(6,15,t=>{const f=R(330,430),p=pan(R(-.8,.8),AMB);osc(p,t,f,.35,.07,{a:.08});osc(p,t+.5,f*.92,.7,.07,{a:.1})})}
  if(!night&&out&&w!=='rain')every(1.5,5,t=>{const f=R(2200,3200),p=pan(R(-.9,.9),AMB);for(let i=0;i<RI(3)+2;i++)osc(p,t+i*.13,f,.08,.04,{f2:f*R(.8,1.3)})});
  if(!out){loop(.05,'bandpass',120,14,0,0);every(5,13,t=>osc(pan(R(-.8,.8),AMB),t,R(900,1500),.5,.03,{f2:R(300,700)}))}
}
/* ---- score ---- */
const PAT=[[0,2,4,2,5,4,2,1],[4,4,1,4,5,4,1,0],[0,4,0,5,0,4,0,2],[2,-1,4,-1,2,-1,0,-1],[0,-1,-1,4,-1,-1,2,-1],[0,-1,-1,-1,1,-1,-1,-1],[4,2,1,0,4,2,1,-1]];
function setSong(p,k){song={root:98*Math.pow(2,[0,2,-2,3,5,-3,1][p%7]/12),pat:PAT[k],k,s:p*7+k}}
const heat=()=>ph==='play'?cl((el+pen)/30,0,1):0;
function sched(){
  if(!on||!AC||AC.state==='suspended')return;const t0=now(),pl=document.body.dataset.s==='play',h=heat(),quiet=ph==='lost'||jump;
  timers.forEach(o=>{let n=0;while(o.t<t0+.3&&n++<12){o.f(Math.max(t0,o.t));o.t=Math.max(o.t,t0)+R(o.lo,o.hi)}});
  if(nextT<t0)nextT=t0+.05;
  while(nextT<t0+.3){const S=song,st=(pl&&ph==='play'?.44-.17*h:.62),b=beat%8,v=(quiet?0:pl&&ph!=='play'?.6:1);
    if(v){if(!b)gong(MUS,nextT,S.root*(beat%16?.7492:1),.085*v);const n=S.pat[b];if(n>=0&&(st<.5||b%2===0||(S.s*7+beat*5)%3===0))bar(pan(b%2?.6:-.6,MUS),nextT,deg(n+7,S.root),(b%2?.08:.125)*v);
      if(h>.4&&b%2)bar(pan(-.5,MUS),nextT+st/2,deg(S.pat[(b+3)%8]+14,S.root)||440,.055*v*h);
      if(h>.7)osc(MUS,nextT,S.root/2,.18,.16*h,{f2:S.root/3});
      if(b===4&&(beat>>3)%3===1&&h<.5)flute(pan(.2,MUS),nextT,deg([4,5,2,1][(beat>>3)%4]+7,S.root),st*3.4,.07*v)}
    nextT+=st;beat++}
  if(ph==='play'&&lv&&lv.k<2&&t0>wAt){const q=lv.bot&&lv.bot();if(q&&q.isVector3){if(wAt)whisper(cl(px(q).x/CW*2-1,-1,1),.5+h*.5);wAt=t0+R(3.4,4.6)}}
}
function whisper(x,v){const t=now()+.02,p=pan(x*1.15,FX);let u=t;for(let i=0;i<4;i++){const d=R(.12,.26);nz(p,u,d,.16*v,{f:R(1500,2100),q:7,a:.05});nz(p,u,d,.1*v,{f:R(3000,4200),q:5,a:.05});if(i%2)nz(p,u+d*.7,.12,.09*v,{f:6200,q:2,a:.03});u+=d*1.05}}
const T=()=>now()+.005;
Object.assign(SF,{
  ok(){if(!AC)return;const n=Math.min(7,(g.pg||0)),r=song?song.root:98,t=T();bar(FX,t,deg(7+n,r)*2,.2);bar(FX,t+.09,deg(9+n,r)*2,.2)},
  no(){if(!AC)return;const t=T();osc(FX,t,150,.28,.4,{f2:62});osc(FX,t,158,.25,.12,{type:'square',f2:70});nz(FX,t,.1,.25,{f:500})},
  win(){if(!AC)return;const r=song?song.root:98,t=T();[0,2,4,7,9,11].forEach((n,i)=>bar(pan((i%2?.4:-.4),FX),t+i*.085,deg(n+7,r)*2,.17));gong(FX,t+.52,r,.4)},
  heart(){if(!AC)return;const t=T();osc(FX,t,64,.16,.6,{f2:40});osc(FX,t+.19,56,.2,.45,{f2:36});osc(FX,t,190,.05,.16,{f2:90});osc(FX,t+.19,170,.05,.12,{f2:80})},
  scream(){if(!AC)return;const t=T();osc(FX,t,95,1.1,.8,{f2:28});nz(FX,t,1,.6,{f:1700,f2:700,q:1.2});for(const f of[830,881,1244,1319])osc(pan(R(-.8,.8),FX),t,f,.95,.12,{type:'sawtooth',f2:f*.42,a:.02});for(let i=0;i<9;i++)nz(FX,t+i*.055,.05,.3,{f:R(700,3000),q:3})},
  step(){if(AC)nz(FX,T(),.09,.4,{f:190,q:1.4})},
  stat(){if(!AC)return;const t=T();nz(FX,t,.7,.3,{f:3000,q:.4});osc(FX,t,59,.7,.12,{type:'sawtooth'})},
  whoosh(){if(AC)nz(FX,T(),.45,.45,{f:350,f2:1500,q:1.1,a:.12})},
  tick(l){if(!AC)return;const r=song?song.root:98;bar(FX,T(),deg(l?14:7,r),l?.3:.2)}
});
au=function(){if(AC){if(AC.state!=='running'&&AC.resume)AC.resume();return}try{AC=new(window.AudioContext||webkitAudioContext)()}catch(e){return}
  MG=AC.createGain();MG.gain.value=MUTE?0:.8;build();if(!song)setSong(0,5);on=true;api.sync();setInterval(sched,70)};
mute=function(){MUTE=!MUTE;LS.set('mute',MUTE?'1':null);if(MG)MG.gain.setTargetAtTime(MUTE?0:.8,now(),.02)};
MUTE=LS.get('mute')==='1';
document.addEventListener('visibilitychange',()=>{if(AC)document.hidden?AC.suspend():AC.resume()});
const api={sync(){if(!AC||!on)return;const p=document.body.dataset.s==='play'&&cur,P=PC[p?pOf(cur):0];AMB.gain.cancelScheduledValues(now());AMB.gain.setTargetAtTime(p?.75:.3,now(),.5);setPlace(P);setSong(p?pOf(cur):0,p?kOf(cur):5);wAt=0},whisper};
return api})();
