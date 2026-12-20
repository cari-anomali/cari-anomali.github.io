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
