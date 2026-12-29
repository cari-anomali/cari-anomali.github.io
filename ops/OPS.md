# Cari Anomali 營運

## V3（2026-12-21）
- 每次跑排程先照 `ops/EVOLVE.md` 的逼問題目樹回答（數字來自「Cari Anomali 排行榜」試算表的 Scores／Stats／Votes 與 YouTube），一次只改一件事，並在 `ops/adr/` 寫決策紀錄。
- 遊戲已有：陰森音樂、限時倒數、免登入排行榜、事件量測、一鍵難度＋主題投票（後端 ops/leader.gs）。主題票最多的先做新場景。

## V2（2026-12-20 起，使用者確認上線）
- 新題一律用 **Blender 3D**，不再出平面 SVG 題，**不再出抱枕（guling）題**。
  - 工具：`pip install --break-system-packages bpy`（5.3，Cycles CPU，EEVEE 在雲端不能用）。
  - 程式在 repo `ops/b3d/`：lib.py（積木、燈光、相機、答案座標投影）、scenes.py（場景）、run.py、batch2.sh（範例指令）。
  - 找異常：`python3 run.py -- <scene> key1,key2,... "" out.jpg 40` → 720x960 圖＋同名 .json 答案圈。
  - 找 3 個不同：同一場景跑兩次 720x480（`... 32 720x480x52 base` 與不加 base），答案用 base 那張的 json，圈半徑上限 75。
  - 一堆裡找 1 個：`grid:<kind>:<cols>:<rows>:<ox>:<oy>:<seed>`（duck / sandal，可新增 kind）。
  - 每張圖都要自己打開看：答案圈不能跑出畫面（x 0–720、y 0–高度），物件不能浮在牆外。
- data.js 題型：`type:"pic"`（src＋hits，kind room/grid）、`type:"diff"`（a、b、hits 用 720x480 座標）。新題放在陣列最前面，首頁先開第一題。
- 主題方向（使用者 12/20）：要更多**鬼、靈異、驚悚**（pocong、kuntilanak、tuyul、genderuwo、墓地、醫院走廊、鬼宿舍、廢棄學校…）。不做色情或性暗示內容，也不做血腥獵奇。
- 每天：新增 1 題（輪流：找異常／找 3 個不同／找 1 個不同）＋2 支 Shorts＋1 篇 SEO（a/）。node build.js 後上傳 index、track、data.js、sitemap、img/。
- 結尾固定：「Tulis di komentar」＋「Klik foto profil → main lagi」。
- 停損：見 state.json stop_rule。

## V1（2026-12-19）
- 每天：新增 1 題（data.js PUZ）＋2 支 Shorts（short.html 的 C 設定）＋1 篇 SEO（a/）。
- 機制輪替：找 N 個異常 / 一堆中找 1 個 / 三扇門 / 影子不對 / 真假判斷。不可只換顏色。

## V5（2026-12-22）網站規則，以這節為準
- 五大類在 data.js 最下面的 CATS，題目依 type 自動歸類：room 圖與 diff → r3d；grid、cup、run、手繪房間 → flat；door → door；rescue → 第 4 類；breath → 第 5 類。沒有題目的大類自動顯示「SEGERA」。
- **某一類的影片一公開，當天就要讓網站能玩同一個玩法**（先放 1–3 關），不可以只有影片。第 4 類救人、第 5 類憋氣要在 index.html 加新題型引擎（參考 doorTap／cupPlay），關卡用自己做的圖。
- 每一關 30 秒（函式 lim）；追杯子換完後 5 秒。不要改長。
- 影片觀看數寫進 data.js 的 VID（v），>=1000 的關卡自動出現 🔥 觀看數；新影片一定要補一行 {yt,pid,v}。HIDE 裡的題目滿 1000 才會出現。
- 新的房間圖要出兩張：直式 720x960 與橫式（run.py 最後加 960x640x52），橫式填 land:{src,hits}。選門：python3 ops/b3d/doors_game.py <回合> 16，圖放 img/door/。
- 加題後：node ops/thumbs.js <id> 產生 img/t/<id>.jpg → node ops/build.js（在 repo 根目錄跑，讀 ops/track.src.html）→ 改 data.js 或 scene.js 就把 index.html、track.html、ops/track.src.html 的 ?v= 一起加一。
- 驗收：直式 390x844、360x560、橫式 844x390、電腦 1440x900 四種都不能上下捲，每一關點得過。
- 2026-12-23：第 4 類救人上線。data.js `type:"rescue"`（借用選門引擎，圖在 img/rescue/<回合>-c/m/o/g*.jpg，`my` 是 ✓✕ 標記的 y）。產生器 `python3 ops/b3d/rescue.py <1-3> game 18`（遊戲 720x960）、`video`（影片 720x1280，f5/）＋ rescue.html。選門第 2 場景 doors2.py（影片 f6/）、doors2_game.py 11–13（遊戲 out/door/）。


## V6（2026-12-24）新網站：728 關＋登入＋排行榜＋多人對戰，以這節為準（取代 V5 的網站規則與「每天新增 1 題」）
- 首頁 index.html ＝ 26 個地方 × 7 種玩法 × 4 種形態 ＝ 728 關，只有印尼文。程式在 js/（eng、levels、places、kinds 是關卡；net 是登入與排行榜；room 是多人對戰；app 是介面；fb.js 是打包好的 Firebase）。**每天不用再加題，也不要改寫 index.html。**
- 舊遊戲搬到 klasik.html（data.js、scene.js、fig.js、img/ 照舊給它用，不刪）；舊連結 /#019 這種三位數會自動轉到 klasik.html#019。舊題目不再新增，VID、CATS 不用再維護。
- 關卡編號：(地方序號 0–25)×28＋(玩法 0–6)×4＋(形態 0–3)＋1。直達網址：/#l57 關卡、/#k1～#k7 玩法、/#p1～#p26 地方、/#main 多人對戰。影片說明要放「同一玩法、同一地方」那一關的網址，不能放舊題號。
- 資料：Firebase 專案 cari-anomali（bin@，免費 Spark，Realtime Database 新加坡）。規則正本 ops/firebase-rules.json；改規則要先在兩個訪客帳號上試過。u＝總榜、w/<週>＝週榜、lv/<關>＝單關、p＝本人進度、r＝房間。
- 多人對戰：2–8 人、同一關同時開始、最快過關贏；訪客不用登入也能玩，但不上排行榜。免費額度是同時 100 人連線，只有在房間裡才算；接近上限要告訴創辦人。
- 上線規則：改 js/ 任何檔，index.html 的 ?v= 要一起加一。node ops/build.js 只重做 track.html 與 sitemap，不動 index.html；造訪計數片段（siapasalah）每頁都要在。
- 每一關最長 30 秒；直式、橫式、電腦都不能上下捲；遊戲與網站文字只用印尼文。
- 每天照舊：Shorts（RULES.md 第二十九節）＋1 篇 SEO（a/）。文章要能玩時，連到新的關卡網址。
- 舊的 Apps Script 排行榜與 Stats 只剩 klasik.html 在用；EVOLVE.md 的過關率題目改看 Firebase 的 u 與 lv 筆數。
- 選關畫面（2026-12-24 創辦人選定）：#k1～#k7 預設是「Peta」地圖，先點島（js/map.js 的 RGN）再點城市，進 #k<玩法>p<地方>（例 #k1p5）大圖加 4 個大按鈕；右上角可切「Semua」26 張圖，點一張直接玩下一個沒過的形態。玩家的選擇記在瀏覽器。

## Versi Inggris (2026-12-29, disetujui pendiri)
- en.html adalah tambahan bahasa, bukan pengganti. index.html tetap bahasa Indonesia, hanya ada tombol bendera „EN" (id="ln") di bar atas: **jangan dihapus**.
- Tombol „Lapor masalah": satu baris `<script src="js/lapor.js…">` di index.html, en.html dan klasik.html. **Jangan dihapus.** Kalau hilang, `python3 ops/en.py` memasangnya lagi.
- Kalau index.html diubah, jalankan `python3 ops/en.py` di akar repo lalu unggah index.html dan en.html bersama-sama. File khusus Inggris: en.html, privacy-en.html, og-en.jpg, t/en/, js/en.js, js/snd.js, js/plus.js, js/plus.css.
