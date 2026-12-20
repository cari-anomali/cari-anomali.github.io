// Cari Anomali — leaderboard backend (Apps Script web app, run as me, anyone can access)
const SHEET_ID = '1qr6rOs0okwnKCNFHCpQ-v9ogu0vtHuUJHyclPurLj1I';
const CAP_DAY = 6000;

function setup() {
  const ss = SpreadsheetApp.openById(SHEET_ID);
  ss.rename('Cari Anomali 排行榜');
  ss.setSpreadsheetTimeZone('Asia/Taipei');
  const s = ss.getSheetByName('Scores') || ss.insertSheet('Scores');
  s.getRange(1, 1, 1, 7).setValues([['ts', 'day', 'pid', 'name', 'ms', 'dev', 'lv']]);
  s.setFrozenRows(1);
  ['Stats', 'Votes'].forEach(function (nm) { const t = ss.getSheetByName(nm) || ss.insertSheet(nm); t.getRange(1, 1, 1, 5).setValues([['key', 'day', 'pid', 'what', 'n']]); t.setFrozenRows(1); });
  ss.getSheets().forEach(function (x) { if (['Scores', 'Stats', 'Votes'].indexOf(x.getName()) < 0 && ss.getSheets().length > 1) ss.deleteSheet(x); });
}

function J(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }

function data_() {
  const c = CacheService.getScriptCache(), v = c.get('rows');
  if (v) return JSON.parse(v);
  const s = SpreadsheetApp.openById(SHEET_ID).getSheetByName('Scores');
  const n = s.getLastRow();
  const rows = n < 2 ? [] : s.getRange(2, 3, n - 1, 4).getValues(); // pid,name,ms,dev
  const best = {}; // pid -> dev -> [name,ms]
  const name = {};
  rows.forEach(function (r) {
    const pid = String(r[0]).replace(/^'/, ''), dev = String(r[3]), ms = Number(r[2]);
    name[dev] = String(r[1]);
    best[pid] = best[pid] || {};
    if (!best[pid][dev] || ms < best[pid][dev]) best[pid][dev] = ms;
  });
  const per = {}, tot = {};
  Object.keys(best).forEach(function (pid) {
    const arr = Object.keys(best[pid]).map(function (d) { return [d, best[pid][d]]; }).sort(function (a, b) { return a[1] - b[1]; });
    per[pid] = arr;
    arr.forEach(function (x) { const t = tot[x[0]] || (tot[x[0]] = [0, 0]); t[0]++; t[1] += x[1]; });
  });
  const all = Object.keys(tot).map(function (d) { return [d, tot[d][0], tot[d][1]]; })
    .sort(function (a, b) { return b[1] - a[1] || a[2] - b[2]; });
  const out = { per: per, all: all, name: name };
  const js = JSON.stringify(out);
  if (js.length < 90000) c.put('rows', js, 30);
  return out;
}

function view_(d, pid, dev) {
  const nm = function (x) { return d.name[x] || '?'; };
  const r = { ok: true, players: d.all.length };
  r.all = d.all.slice(0, 20).map(function (x) { return { n: nm(x[0]), c: x[1], ms: x[2], me: x[0] === dev }; });
  if (dev) { const i = d.all.findIndex(function (x) { return x[0] === dev; }); if (i >= 0) r.allme = { rank: i + 1, c: d.all[i][1], ms: d.all[i][2] }; }
  if (pid) {
    const a = d.per[pid] || [];
    r.pid = pid; r.n = a.length;
    r.top = a.slice(0, 10).map(function (x) { return { n: nm(x[0]), ms: x[1], me: x[0] === dev }; });
    if (dev) { const j = a.findIndex(function (x) { return x[0] === dev; }); if (j >= 0) r.me = { rank: j + 1, ms: a[j][1] }; }
  }
  return r;
}

const EVS = ['st', 'ok', 'to', 'gv', 'hn'], DIFF = ['easy', 'ok', 'hard'], THEMES = ['kunti', 'sekolah', 'kos', 'jalan'];
function bump_(sheet, rows) { // rows: [[key, day, pid, what, add]]
  const s = SpreadsheetApp.openById(SHEET_ID).getSheetByName(sheet);
  rows.forEach(function (r) {
    const f = s.getRange('A:A').createTextFinder(r[0]).matchEntireCell(true).findNext();
    if (f) { const c = s.getRange(f.getRow(), 5); c.setValue(Number(c.getValue()) + r[4]); }
    else s.appendRow(r);
  });
}
function themes_() {
  const c = CacheService.getScriptCache(), v = c.get('themes'); if (v) return JSON.parse(v);
  const s = SpreadsheetApp.openById(SHEET_ID).getSheetByName('Votes'), n = s.getLastRow(), out = {};
  THEMES.forEach(function (t) { out[t] = 0; });
  if (n > 1) s.getRange(2, 3, n - 1, 3).getValues().forEach(function (r) { if (r[0] === 'theme' && out[r[1]] !== undefined) out[r[1]] += Number(r[2]); });
  c.put('themes', JSON.stringify(out), 60); return out;
}
function track_(b) {
  const c = CacheService.getScriptCache(), day = Utilities.formatDate(new Date(), 'Asia/Taipei', 'yyyy-MM-dd');
  if (b.t === 'ev') {
    const ev = (b.e || []).slice(0, 20).filter(function (x) { return x && /^\d{3}$/.test(x[0]) && EVS.indexOf(x[1]) >= 0; });
    if (!ev.length) return J({ ok: false, err: 'bad' });
    const k = 'evc-' + b.dev; const used = Number(c.get(k) || 0); if (used > 300) return J({ ok: false, err: 'cap' });
    const agg = {}; ev.forEach(function (x) { const kk = day + '|' + x[0] + '|' + x[1]; agg[kk] = (agg[kk] || 0) + 1; });
    const lock = LockService.getScriptLock(); if (!lock.tryLock(2000)) return J({ ok: false, err: 'busy' });
    try { bump_('Stats', Object.keys(agg).map(function (kk) { const p = kk.split('|'); return [kk, p[0], "'" + p[1], p[2], agg[kk]]; })); c.put(k, String(used + ev.length), 21600); }
    finally { lock.releaseLock(); }
    return J({ ok: true });
  }
  // feedback vote
  const q = b.q, a = b.a, pid = /^\d{3}$/.test(b.pid || '') ? b.pid : '000';
  if (!((q === 'diff' && DIFF.indexOf(a) >= 0) || (q === 'theme' && THEMES.indexOf(a) >= 0))) return J({ ok: false, err: 'bad' });
  const vk = 'v-' + b.dev + '-' + q + '-' + (q === 'theme' ? day : pid); if (c.get(vk)) return J({ ok: true, dup: true, themes: themes_() });
  const lock = LockService.getScriptLock(); if (!lock.tryLock(5000)) return J({ ok: false, err: 'busy' });
  try { const key = q === 'theme' ? 'theme|' + a : day + '|' + pid + '|' + a; bump_('Votes', [[key, day, q === 'theme' ? 'theme' : "'" + pid, a, 1]]); c.put(vk, '1', 21600); c.remove('themes'); }
  finally { lock.releaseLock(); }
  return J({ ok: true, themes: themes_() });
}

function doGet(e) {
  const p = e.parameter || {};
  if (p.a === 'themes') return J({ ok: true, themes: themes_() });
  const pid = /^\d{3}$/.test(p.pid || '') ? p.pid : '';
  const dev = /^[a-z0-9]{8,24}$/.test(p.dev || '') ? p.dev : '';
  return J(view_(data_(), pid, dev));
}

function clean_(s) {
  s = String(s || '').replace(/[<>"'`\\\u0000-\u001f]/g, '').replace(/\s+/g, ' ').trim().slice(0, 14);
  if (/^[=+\-@]/.test(s)) s = "'" + s;
  return s;
}

function doPost(e) {
  let b;
  try { b = JSON.parse(e.postData.contents); } catch (x) { return J({ ok: false, err: 'json' }); }
  if (b.hp) return J({ ok: true });
  if ((b.t === 'ev' || b.t === 'fb') && /^[a-z0-9]{8,24}$/.test(String(b.dev || ''))) return track_(b);
  const pid = String(b.pid || ''), dev = String(b.dev || ''), ms = Math.round(Number(b.ms)), name = clean_(b.name), lv = Number(b.lv) || 0;
  if (!/^\d{3}$/.test(pid) || !/^[a-z0-9]{8,24}$/.test(dev) || !(ms >= 1500 && ms <= 900000) || !name) return J({ ok: false, err: 'bad' });
  if (b.test) return J({ ok: true, test: true });
  const c = CacheService.getScriptCache();
  const day = Utilities.formatDate(new Date(), 'Asia/Taipei', 'yyyy-MM-dd');
  const k = 'cap-' + day, used = Number(c.get(k) || 0);
  if (used >= CAP_DAY) return J({ ok: false, err: 'cap' });
  const rk = 'r-' + dev; if (c.get(rk)) return J({ ok: false, err: 'slow' });
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(8000)) return J({ ok: false, err: 'busy' });
  try {
    SpreadsheetApp.openById(SHEET_ID).getSheetByName('Scores').appendRow([new Date(), day, "'" + pid, name, ms, dev, lv]);
    c.put(k, String(used + 1), 21600); c.put(rk, '1', 3); c.remove('rows');
  } finally { lock.releaseLock(); }
  return J(view_(data_(), pid, dev));
}
