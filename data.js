window.CFG={site:"https://cari-anomali.github.io/",yt:"https://www.youtube.com/@carianomaliid"};
window.PUZ=[
{id:"001",type:"room",lv:1,t:{id:"Kamar jam 3 pagi",en:"The 3 AM bedroom"},items:[
 {k:"rug",x:360,y:880},{k:"window",x:520,y:230,a:1},{k:"clock",x:150,y:130,a:1},{k:"picture",x:320,y:150},{k:"calendar",x:662,y:96},
 {k:"shelf",x:200,y:420,a:1},{k:"bed",x:360,y:700,s:.85,a:1},{k:"lamp",x:632,y:740,s:.9,a:1},{k:"plant",x:70,y:840,s:.85}]},
{id:"002",type:"grid",lv:1,t:{id:"Satu pocong di antara guling",en:"One pocong among bolsters"},cols:5,rows:7,odd:[3,4],seed:11,base:"guling",oddk:"pocong"},
{id:"003",type:"room",lv:2,t:{id:"Rumah kos kosong",en:"The empty boarding room"},items:[
 {k:"rug",x:380,y:890},{k:"door",x:130,y:470,a:1},{k:"mirror",x:420,y:250,a:1},{k:"clock",x:630,y:130},{k:"calendar",x:250,y:110},
 {k:"steps",x:620,y:380},{k:"chair",x:320,y:770,s:.9},{k:"plant",x:530,y:830,s:.9,a:1}]},
{id:"004",type:"grid",lv:2,t:{id:"Satu mata di antara telur",en:"One eye among eggs"},cols:6,rows:8,odd:[1,6],seed:5,base:"egg",oddk:"eye"},
{id:"005",type:"room",lv:3,t:{id:"Kamar nenek",en:"Grandma's room"},items:[
 {k:"rug",x:330,y:890},{k:"window",x:170,y:240},{k:"picture",x:450,y:170,a:1},{k:"calendar",x:630,y:140,a:1},
 {k:"steps",x:430,y:420,a:1},{k:"bed",x:270,y:720,s:.78},{k:"chair",x:590,y:790,s:.85,a:1}]},
{id:"006",type:"grid",lv:3,t:{id:"Pocong yang paling pintar sembunyi",en:"The best hiding pocong"},cols:6,rows:8,odd:[4,1],seed:29,base:"guling",oddk:"pocong"},
{id:"007",type:"grid",lv:2,t:{id:"Guling dengan 3 tali",en:"The bolster with 3 ties"},cols:6,rows:8,odd:[2,5],seed:41,base:"guling",oddk:"guling3"},
{id:"008",type:"grid",lv:3,t:{id:"Telur yang retak",en:"The cracked egg"},cols:7,rows:9,odd:[5,2],seed:13,base:"egg",oddk:"eggcrack"},
{id:"009",type:"grid",lv:3,t:{id:"1 pocong di antara 63 guling",en:"1 pocong among 63 bolsters"},cols:8,rows:8,odd:[6,6],seed:77,base:"guling",oddk:"pocong"},
{id:"010",type:"grid",lv:4,t:{id:"Hanya 1% bisa: guling 3 tali",en:"Only 1%: the 3-tie bolster"},cols:9,rows:12,odd:[1,8],seed:91,base:"guling",oddk:"guling3"}
];
window.TX={
id:{find:"Cari",found:"Ketemu",time:"Waktu",hint:"Petunjuk",next:"Berikutnya",again:"Ulang",share:"Bagikan",all:"Semua tantangan",done:"Semua ketemu!",sec:"detik",tap:"Ketuk yang aneh",give:"Lihat jawaban",lv:"Level",best:"Rekor",copied:"Link disalin",privacy:"Privasi",solved:"Selesai",open:"Main"},
en:{find:"Find",found:"Found",time:"Time",hint:"Hint",next:"Next",again:"Retry",share:"Share",all:"All challenges",done:"All found!",sec:"sec",tap:"Tap what's wrong",give:"Show answer",lv:"Level",best:"Best",copied:"Link copied",privacy:"Privacy",solved:"Solved",open:"Play"}};
window.ST={get(k){try{return JSON.parse(localStorage.getItem('ca-'+k))}catch(e){return null}},set(k,v){try{localStorage.setItem('ca-'+k,JSON.stringify(v))}catch(e){}}};
