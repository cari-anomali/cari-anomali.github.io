# Siapa Salah ID 營運做法
- 概念：每天 1 件虛構糾紛，觀眾判「誰錯」。短片自己要有完整反轉；網站只多給「最後一項證據」＋真實票數。
- 案件資料：`data.js` 的 CASES（id 三碼連號；a＝紅方、b＝藍方；t 標題、s 起因、w 反轉、e 最後證據；印尼文＋英文）。兩邊都要有道理，最好票數接近 50:50。
- 人物：`fig.js`。hair: short/bun/long/hijab；mood: angry/mad/sad/shock/smug/calm；arm: point/cross/hold/shrug/down。
- 更新後跑 `node build.js`（在站台根目錄，track.src.html、build.js 先從 ops 複製到根目錄）：烤案件文字、重做 sitemap、補造訪計數。
- 短片：`short.html#A／#B`＋`go.js`＋`snd.py`，720×1280、30fps。B 的開場和 A 只差一兩處。
- 上傳 Studio：mp4 先傳 repo 的 vid/，等 Pages 部署，再在內建瀏覽器的 Studio 頁 fetch 後塞進 file input（不用 Chrome 切頻道）。
- 票數：後端 `backend.gs`，只回彙總；網址加 ?nt=1 的票不計入正式數字。不捏造票數。
- 紅線：虛構並標 Cerita fiksi；不影射真人真事；無未成年角色；不碰宗教、族群、政治；不色情、不血腥；不教人偷看手機或報復。
