// 「Siapa Salah」投票後端：一裝置一案一票；公開只回彙總；test 不計入
const HEAD=['time','case','choice','uid','test'];
function sh_(){const s=SpreadsheetApp.getActive();let h=s.getSheetByName('votes');if(!h){h=s.insertSheet('votes');h.appendRow(HEAD)}return h}
function out_(o){return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON)}
function sums_(){return JSON.parse(PropertiesService.getScriptProperties().getProperty('sum')||'{}')}
function doGet(){return out_({ok:true,votes:sums_()})}
function doPost(e){
  let b={};try{b=JSON.parse(e.postData.contents)}catch(x){return out_({ok:false})}
  const c=String(b.c||''),v=String(b.v||''),u=String(b.u||'');
  if(!/^\d{3}$/.test(c)||(v!=='a'&&v!=='b')||!/^[\w-]{8,64}$/.test(u)||b.hp)return out_({ok:false});
  const cache=CacheService.getScriptCache(),k=c+u;
  if(cache.get(k))return out_({ok:true,votes:sums_()});
  const lock=LockService.getScriptLock();if(!lock.tryLock(8000))return out_({ok:false,busy:true});
  try{
    const h=sh_(),last=h.getLastRow();
    const dup=last>1&&h.getRange(2,4,last-1,1).createTextFinder(u).matchEntireCell(true).findAll().some(r=>String(h.getRange(r.getRow(),2).getDisplayValue()).padStart(3,'0')===c);
    cache.put(k,'1',21600);
    if(!dup){h.appendRow([new Date(),"'"+c,v,u,b.test?1:'']);if(!b.test){const s=sums_();s[c]=s[c]||{a:0,b:0};s[c][v]++;PropertiesService.getScriptProperties().setProperty('sum',JSON.stringify(s))}}
  }finally{lock.releaseLock()}
  return out_({ok:true,votes:sums_()});
}
// 從試算表重算彙總（刪掉異常列後手動跑一次）
function setup(){const s={};sh_().getDataRange().getDisplayValues().slice(1).forEach(r=>{if(r[4])return;const c=r[1].padStart(3,'0');s[c]=s[c]||{a:0,b:0};s[c][r[2]]++});PropertiesService.getScriptProperties().setProperty('sum',JSON.stringify(s))}
