// node build.js：案件文字烤進 track.html、重做 sitemap、插造訪計數
const fs=require('fs');global.window=global;global.self=global;global.location={search:''};global.localStorage={getItem(){return null},setItem(){}};eval(fs.readFileSync('data.js','utf8'));
const st=CASES.map(c=>`<p id="t${c.id}"><b>#${c.id} ${c.t.id}.</b> ${c.s.id} ${c.w.id} ${c.a.id} atau ${c.b.id}, siapa salah? <a href="./#${c.id}">Pilih</a></p>`).join('');
fs.writeFileSync('track.html',fs.readFileSync('track.src.html','utf8').replace('<!--CASES-->',st));
const SN=`<script>(function(){try{var S='siapasalah',q=location.search;if(/[?&]nt=1/.test(q))localStorage.setItem('vc-nt','1');if(localStorage.getItem('vc-nt'))return;var d=new Date().toLocaleDateString('sv-SE',{timeZone:'Asia/Taipei'}),k='vc-'+S+'-'+d;if(localStorage.getItem(k))return;localStorage.setItem(k,'1');fetch('https://script.google.com/macros/s/AKfycbwaaGDeiywcLvpfQLHhl3dVi9zabM7cCq-796dW2G9WqoSPL6oQMo26179zSe8xPeps/exec',{method:'POST',mode:'no-cors',keepalive:true,body:JSON.stringify({s:S})});}catch(e){}})();</script>`;
const arts=fs.readdirSync('a').filter(f=>f.endsWith('.html')).map(f=>'a/'+f);
for(const f of ['index.html','track.html','privacy.html',...arts]){let s=fs.readFileSync(f,'utf8');if(!s.includes("S='siapasalah'"))fs.writeFileSync(f,s.replace('</body>',SN+'</body>'))}
const d=new Date().toLocaleDateString('sv-SE',{timeZone:'Asia/Taipei'});
fs.writeFileSync('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+['','track.html',...arts,'privacy.html'].map(u=>`<url><loc>https://siapa-salah.github.io/${u}</loc><lastmod>${d}</lastmod></url>`).join('\n')+'\n</urlset>\n');
