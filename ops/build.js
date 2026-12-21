// node build.js：題目文字烤進 track.html、重做 sitemap、插造訪計數
const fs=require('fs');global.window=global;global.localStorage={getItem(){return null},setItem(){}};eval(fs.readFileSync('scene.js','utf8'));eval(fs.readFileSync('data.js','utf8'));
const st='<ol>'+PUZ.map(p=>`<li id="p${p.id}"><a href="./#${p.id}">#${p.id} ${p.t.id}</a> — Level ${p.lv}, ${SCENE.hits(p).length} keanehan.</li>`).join('')+'</ol>';
fs.writeFileSync('track.html',fs.readFileSync('track.src.html','utf8').replace('<!--LIST-->',st));
const SN=`<script>(function(){try{var S='siapasalah',q=location.search;if(/[?&]nt=1/.test(q))localStorage.setItem('vc-nt','1');if(localStorage.getItem('vc-nt'))return;var d=new Date().toLocaleDateString('sv-SE',{timeZone:'Asia/Taipei'}),k='vc-'+S+'-'+d;if(localStorage.getItem(k))return;localStorage.setItem(k,'1');fetch('https://script.google.com/macros/s/AKfycbwaaGDeiywcLvpfQLHhl3dVi9zabM7cCq-796dW2G9WqoSPL6oQMo26179zSe8xPeps/exec',{method:'POST',mode:'no-cors',keepalive:true,body:JSON.stringify({s:S})});}catch(e){}})();</script>`;
const arts=fs.readdirSync('a').filter(f=>f.endsWith('.html')&&f!=='checklist-pinjam-uang-teman.html').map(f=>'a/'+f);
for(const f of ['index.html','track.html','privacy.html',...arts]){let s=fs.readFileSync(f,'utf8');if(!s.includes("S='siapasalah'"))fs.writeFileSync(f,s.replace('</body>',SN+'</body>'))}
const d=new Date().toLocaleDateString('sv-SE',{timeZone:'Asia/Taipei'});
fs.writeFileSync('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+['','track.html',...arts,'privacy.html'].map(u=>`<url><loc>https://cari-anomali.github.io/${u}</loc><lastmod>${d}</lastmod></url>`).join('\n')+'\n</urlset>\n');
