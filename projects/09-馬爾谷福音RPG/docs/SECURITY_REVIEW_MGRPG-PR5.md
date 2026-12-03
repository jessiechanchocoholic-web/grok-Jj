# 安全審查報告：mark-gospel-rpg PR #5（手機版面＋網頁殼＋字級）

- **任務 ID**：MGRPG-PR5-SEC（專案 09 馬爾谷福音 RPG）
- **審查者**：安全 Bot
- **審查時間**：2026-12-03 07:42–07:47（HKT, UTC+8）
- **審查對象**：https://github.com/jessiechanchocoholic-web/mark-gospel-rpg/pull/5
- **結論**：**有條件通過**
- **風險等級**：**低**
- **高風險**：**無**
- **本審查未做**：merge、部署、force-push、改成品 repo 遠端內容、寫入 grok-Jj、向 Jessie 或專案經理 Bot 發訊。只作獨立核對。
- **其後**：獨立核對後，mark-gospel-rpg PR #5 已於 2026-12-03 08:08 HKT squash-merge 為 `56618a461553815977e87f1478a0eca17e45f30d`（tree `78dd951650797c9aaf316fe3363177831d5223a5` 與審查 head `dd00baac7863a74dcd635eabd73de18b1ba6cfaf` 相同，內容對應；parent 同為審查時 base `c8e99ac7ad4c9122a481c64e12f36358ffc2d9f9`；寫入本報告時遊戲 repo `main` 亦停在此 merge commit）。Jessie 2026-12-03 08:07 HKT 親口批 squash merge、更新試玩網址、寫入報告（2026-12-03 08:02 HKT 專案經理 Bot 向 Jessie 出問題卡「可不可以合入，並更新試玩網址？」，選項為「批，squash merge、更新試玩網址、寫入報告」／「而家唔好上」；專案經理 Bot 稱 Jessie 選了該批次選項，並於 08:08 HKT 確認）。本 SSOT 文件 PR 請專案經理 Bot 合併。安全 Bot 不自行 merge、不部署、不改遊戲成品 repo。08:07 等決定由文件 Bot 另行寫入 DECISIONS／README／GDD，本報告不改 DECISIONS，亦不記錄該決定內容。

條件／剩餘低風險（非阻擋）：已合入的 `main` 上，`LICENSES/ASSET-LIST.csv` 仍把「源檔 SHA-256」誤寫成裁剪後雜湊。應在後續 PR 把源檔欄改回 `864727d210d54f2537bbe23b3a839436c3992af72de9322af5270897246bd44f`；裁剪後欄 `1f26d8fe0784895a097d93051bb12a5ed6152697f90d426519643387865a39c6` 正確。字型檔本身經獨立雜湊與 name table 核對，判定為真正的 Noto Sans TC／OFL 1.1 子集，不是寄錯檔。除此之外，未發現阻擋性安全問題。

---

## 1. 結論摘要

指定 head 與 base 均吻合，審查期間 head 沒有變動。審查當時 PR 狀態為 open、`mergeable: true`、`mergeable_state: clean`（與專案經理 Bot 所稱一致，但為本審查用 GitHub API 獨立核對，不是採信轉述）。審查時 base `main` 確為 PR #4 的 squash-merge `c8e99ac7ad4c9122a481c64e12f36358ffc2d9f9`。其後合入情況見文首「其後」。

網頁殼的自訂部分僅為語系、viewport／safe-area 與加入主畫面用的 meta／CSS；內嵌 JavaScript 與官方 Godot 4.7.2 `godot.html` **完全相同**。匯出後 `GODOT_CONFIG` 沒有 `serviceWorker` 鍵，目錄也沒有 service worker／manifest／offline 檔。全螢幕 API 只由「全螢幕」掣的 `pressed` 手勢觸發，不會在 page load 自動 `requestFullscreen`。可點外連仍只有 `https://bible.storygenerator.work/`（中文確認框、literal `JavaScriptBridge.eval`、`noopener,noreferrer`、精確白名單均仍在）。F1 存檔型別防護與存檔格式未改。字級「標準／大字」只存在記憶體中的 `UiKit.type_mode`，不寫入 `user://mgrpg_save.json`。

本審查自行 Web 匯出後，`tools/scan_export.sh` 通過（exit 0）；gitleaks v8.30.1 在 PR 範圍、工作樹與匯出目錄均零發現（false-key canary 可觸發，確認工具可用）。GUT 18 個腳本、122／122、2520 項断言，exit 0。

低風險項只有一項必記：資產表把上游源檔 SHA-256 誤植為裁剪後檔案的 SHA-256（剩餘低風險，非阻擋）。另有數項剩餘風險／控制局限（見第 11、12 節），不構成阻擋。

---

## 2. 審查範圍與 pinned SHA

以下為審查當下（PR 仍 open）的核對結果；其後合入情況見文首「其後」。

| 項目 | 指定值 | 獨立核對結果 |
|---|---|---|
| PR | #5，狀態 open、未 merge | `state: open`，`merged: false`。建立於 2026-12-03 07:37:22 HKT（`created_at`／`updated_at` 皆為 `2026-12-02T23:37:22Z`）。審查結束前再次讀 PR，`updated_at` 與 head **未變**。 |
| head | `dd00baac7863a74dcd635eabd73de18b1ba6cfaf` | PR、分支 `feat/mgrpg-mobile-layout`、本機 clone `HEAD` 三者一致。 |
| base `main` | `c8e99ac7ad4c9122a481c64e12f36358ffc2d9f9` | 完整 SHA 獲確認；`origin/main` 同值；該 commit 是 head 的唯一 parent。 |
| PR #4 squash-merge | 內容應對應舊 head `4cd31620` | PR #4：`merged: true`，`merged_at` 2026-12-03 03:29:33 HKT（`2026-12-02T19:29:33Z`），`merge_commit_sha` 正是 `c8e99ac7…`。該 commit 的 parent 為舊 main `c3c9c344844dcd00be5f442915ba125a6b86e05f`，標題為 C2／F1／F2 那筆。屬實。 |
| 變更量 | 專案經理 Bot 稱含 shell、export_presets、介面腳本、字型、ASSET-LIST | **41** 個檔（+1001／-94）；1 個 commit。檔案清單見下，與所稱範圍相符，另含 25 張版面截圖、測試與截圖腳本。 |
| 合併狀態 | OPEN、MERGEABLE／CLEAN | 獨立核對：`mergeable: true`，`rebaseable: true`，`mergeable_state: clean`。 |
| CI | — | head 上 **0** 個 check runs、0 個 combined statuses。倉庫仍**沒有** `.github/`（CI 草稿仍只在 `docs/ci/web-ci.yml`，本 PR 未改此檔）。 |

審查期間獨立 clone 分支 `feat/mgrpg-mobile-layout`，並將遠端 push URL 設為停用。只讀取與本地實驗，沒有 push。實驗產物留在 clone 外，不入本公共 repo。

PR 檔案清單（獨立從 GitHub files API 與 `git diff --name-status` 核對，41 項一致）：

- 修改：`LICENSES/ASSET-LIST.csv`、`assets/fonts/mgrpg_ui_tc_subset.ttf`、`export_presets.cfg`、`scripts/levels/explore_level.gd`、`scripts/ui/{about,battle_view,dialogue_box,hub,title,ui_kit}.gd`、`tests/content/test_ui_qa.gd`
- 新增：`html/mgrpg_shell.html`、`tests/content/test_mobile_layout.gd`（及 `.uid`）、`tools/qa/ShotMobile.tscn`、`tools/qa/shot_mobile_runner.gd`、`docs/screenshots/mobile-layout/` 共 25 張 PNG

未改：`scripts/progression/player_progress.gd`、`scripts/app/game_state.gd`、`tools/scan_export.sh`、`tools/scan_urls.py`、`tools/qa/test_scan_urls.py`、`.gitleaks.toml`、`project.godot`、`addons/`、`docs/ci/`。

公開的 PR 是在當時 main 之上的 **1** 個 commit（parent 即 `c8e99ac7…`），未發現對已發布 tip 的 force-push 痕跡。本審查不能排除開 PR 前的私人重寫，但已發布歷史是 fast-forward。

---

## 3. 網頁殼新增 JS：無新外連／追蹤／不當權限；全螢幕只由手勢觸發：**通過**

### 3.1 自訂殼與官方模板的差異

`html/mgrpg_shell.html` 是以 Godot 4.7.2 官方 Web 殼為底。官方模板取自 Godot 4.7.2-stable 非執行緒 Web 套件（`web_nothreads_release.zip` 內的 `godot.html`，SHA-256 `3a5f265e788646513c32494fc0faead64c6b7f92ef005bf475da0c622bd481f4`）。

對兩個檔案的 `<script>` 區塊（含 `src="$GODOT_URL"` 與整段 `GODOT_CONFIG` 啟動邏輯）做字節級比較：**完全相同**。自訂只在：

- `<html lang="zh-Hant">`（官方為 `en`）
- viewport 增加 `maximum-scale=1.0`、`viewport-fit=cover`（官方已有 `user-scalable=no`）
- 新增 meta：`apple-mobile-web-app-capable=yes`、`mobile-web-app-capable=yes`、`apple-mobile-web-app-status-bar-style=black-translucent`、`apple-mobile-web-app-title=$GODOT_PROJECT_NAME`、`theme-color=#2b1e14`
- CSS：`100dvh`、canvas 100% 寬高、`env(safe-area-inset-*)` 作為 body padding

沒有新增 `<script src="https://…">`、iframe、pixel、analytics、外部 CDN、`eval`、`innerHTML`、`document.write`、`postMessage`、`localStorage`／cookie、相機／麥克風／通知／定位／clipboard API。狀態文字用 `createTextNode`，不是 `innerHTML`。`$GODOT_HEAD_INCLUDE` 在 `export_presets.cfg` 仍為空字串。

狀態列 CSS 的 `font-family: 'Noto Sans', 'Droid Sans', Arial, sans-serif` 沿用官方殼，只是系統／預裝字型後備，沒有向 Google Fonts 或 CDN 取字。

### 3.2 `apple-mobile-web-app-capable` 做什麼、有無額外風險

這組 meta **只在使用者把網站「加入主畫面」之後**，讓 iOS（及對應的 `mobile-web-app-capable` 在部分 Android 瀏覽器）以獨立視窗開啟，隱藏瀏覽器網址列與工具列，並用 `apple-mobile-web-app-title` 作為圖示名稱、`black-translucent` 讓狀態列半透明疊在內容上（所以才加 safe-area padding）。

它**不會**因此取得相機、麥克風、通知、定位或剪貼簿權限，也不會自動安裝 service worker 或開啟追蹤。額外風險很低：介面更像 App、少了瀏覽器鉻；若日後再啟用 PWA／service worker 才需要重新評估快取與離線腳本。目前 `progressive_web_app/enabled=false`。

### 3.3 Service worker

殼裡的 `navigator.serviceWorker`／`engine.installServiceWorker()` 是官方模板既有分支，條件為 `GODOT_CONFIG['serviceWorker'] && GODOT_CONFIG['ensureCrossOriginIsolationHeaders']`。本機獨立匯出的 `index.html` 中，實際設定為：

```json
{"args":[],"canvasResizePolicy":2,"emscriptenPoolSize":8,"ensureCrossOriginIsolationHeaders":true,"executable":"index","experimentalVK":false,"fileSizes":{"index.pck":2561032,"index.wasm":39514754},"focusCanvas":true,"gdextensionLibs":[],"godotPoolSize":4}
```

**沒有 `serviceWorker` 鍵**（值為假）。`GODOT_THREADS_ENABLED = false`。匯出目錄沒有 `*.service.worker.js`、`manifest` 或 `offline.html`。因此該分支不會註冊或安裝 service worker。`ensureCrossOriginIsolationHeaders: true` 是 Godot 預設欄位，在未啟用執行緒／PWA 時不會憑空拉外站。

`export_presets.cfg` 本 PR 只改了一行：`html/custom_html_shell="html/mgrpg_shell.html"`。其餘（排除 `addons/gut/*` 等、`progressive_web_app/enabled=false`、不加密 PCK）與當時 main 相同。

### 3.4 遊戲內全螢幕：只由玩家手勢觸發

`scripts/ui/ui_kit.gd` 新增四段寫死的 `JavaScriptBridge.eval` 字面值（另保留原有的 `window.open`）：

1. `can_use_fullscreen_button()`：讀 `navigator.userAgent` 與 `requestFullscreen` 是否存在；iOS（含 iPad 桌面模式）回傳假，因而**不顯示**掣。只讀，不進入全螢幕。
2. `request_fullscreen()`：對 `document.documentElement` 呼叫 `requestFullscreen`／`webkitRequestFullscreen`。
3. `exit_fullscreen()`：`document.exitFullscreen`／`webkitExitFullscreen`。
4. `is_fullscreen_now()`：讀 `fullscreenElement`。只讀。

`request_fullscreen`／`exit_fullscreen` **只**接在 `maybe_fullscreen_button()` 的 `pressed` 回呼。呼叫點：

- `scripts/ui/title.gd`：標題與選單重建時加入掣（若可用）
- `scripts/ui/hub.gd`：章節頁加入掣

沒有在 `_ready`、page load、計時器或殼 JS 裡自動呼叫。網頁殼本身不含 Fullscreen API。符合「只由玩家手勢觸發」。

所有 `JavaScriptBridge.eval` 參數都是單一雙引號字面值，沒有 `%`、`+` 或變數拼接。工作室連結路徑未改：`StudioLink.pressed` → `confirm_open_studio_site`（中文「確認／確定／取消」）→ `open_studio_site()` 內的

`JavaScriptBridge.eval("window.open('https://bible.storygenerator.work/','_blank','noopener,noreferrer')")`

或非 Web 的 `OS.shell_open(STUDIO_URL)`。`STUDIO_URL` 常數仍是該精確網址。

---

## 4. scan_export／F2／gitleaks：可點外連仍只有工作室網址：**通過**

`tools/scan_urls.py`、`tools/scan_export.sh`、`tools/qa/test_scan_urls.py`、`.gitleaks.toml` 相對當時 main **零差異**。C1／C2 規則仍在：

- `CLICKABLE_URLS` 只有 `https://bible.storygenerator.work/`
- `PASSIVE_URLS` 仍是四條引擎／OFL 純文字（`https://godotengine.org`、MDN promises、`https://scripts.sil.org/OFL`、`http://www.adobe.com/`）
- `URL_RE` 使用 `re.IGNORECASE`，並識別 `http(s)`／`ws(s)`／`ftp` 與協定相對 `//host.tld`
- 分類是精確字串匹配（前綴／子路徑／缺尾斜線都會落進 unexpected）
- 輸出用詞仍把可點與「純文字／引擎註解（唔可點，唔算已批外連）」分開，沒有「五個已授權網址」

獨立實跑：

- `python3 tools/qa/test_scan_urls.py`：exit **0**
- 本審查用 Godot 4.7.2-stable 獨立 `--export-release Web` 到本機暫存目錄（**不是**成品 repo、**沒有**部署）。`index.pck` 2,561,032 bytes，`index.wasm` 39,514,754 bytes（與 C2 匯出的 wasm 大小相同）。exit 0。
- `bash tools/scan_export.sh <匯出目錄>`：exit **0**
  - 冇單獨字型檔；`.pck` 內含已裁剪字型資源
  - gitleaks dir（約 2.86 MB）：**no leaks found**
  - 解壓並掃描 **31** 個 `.gdc`（皆在 PCK 內）
  - 可點外連只列出 `https://bible.storygenerator.work/`
  - 其餘四個標為「純文字／引擎註解（唔可點，唔算已批外連；掃描器允許出現）」
  - `.gdc` 中 `window.open`／`JavaScriptBridge`／`shell_open` **各 1 次**（預期 1；見第 11 節關於「識別字計次」的局限）
  - 冇未允許外連、冇密鑰樣式、冇分析／追蹤碼
- 注入測試檔後再掃，exit **1**，明確列出：
  - `HTTPS://evil.example/x → https://evil.example/x`
  - `wss://evil.example/chat`
  - `//evil.example/host`
  - `https://bible.storygenerator.work/evil`
  - `https://godotengine.org/extra`

原始 `index.pck` 位元組中沒有 `ccreadbible`、`catholic-tc`、`data/scripture`、`mark_4_sigao`，也沒有分析域。`scripts.sil.org`／`adobe.com` 因 `include_filter` 含 `assets/fonts/OFL.txt` 而出現，屬預期被動純文字。工作室 URL 與 `requestFullscreen` 在壓縮 `.gdc` 內，原始 `.pck` 搜尋不一定看得到（與 C2 相同）；解壓掃描已列出工作室 URL。

gitleaks v8.30.1：

- false-key canary（`private_key = "-----BEGIN PRIVATE KEY-----…"`）：**leaks found: 1**，RuleID `private-key`，exit 1（工具可用）
- `gitleaks detect --log-opts='c8e99ac7ad4c9122a481c64e12f36358ffc2d9f9..dd00baac7863a74dcd635eabd73de18b1ba6cfaf'`（PR 範圍，1 個 commit）：**no leaks found**，exit 0
- `gitleaks dir .`（工作樹，約 1.22 MB）：**no leaks found**，exit 0
- `.gitleaks.toml` 未改：`useDefault = true`，沒有路徑排除或 allowlist

人手搜 PR 文字 diff（api key／secret／token／password／BEGIN KEY／AKIA 等）：沒有真實密鑰。無新 `package.json`／`requirements.txt` 等相依，`addons/` 無變更。無 `OS.execute`／`OS.create_process`／`HTTPRequest`／`WebSocket`。無新 `.github/workflows`。

---

## 5. 字型補字與 SHA：**檔案本身沒問題；CSV 源檔雜湊寫錯（低風險，非阻擋）**

### 5.1 獨立計算

| 物件 | 大小 | SHA-256 |
|---|---|---|
| HEAD `assets/fonts/mgrpg_ui_tc_subset.ttf` | 421,980 bytes | `1f26d8fe0784895a097d93051bb12a5ed6152697f90d426519643387865a39c6` |
| 審查時 base（C2／當時 main）同一路徑 | 410,448 bytes | `5088a018b779232f76298e7850269f339b4decdd4b9ef90e2e433bd2b19b2325` |
| 本地保存的上游變數字型 `NotoSansTC-wght.ttf` | 11,941,968 bytes | `864727d210d54f2537bbe23b3a839436c3992af72de9322af5270897246bd44f` |

C2 時期 CSV 記載的「源檔 SHA-256」正是 `864727d2…`，「裁剪後」是 `5088a018…`，與上表 base／上游一致。本 PR 的 CSV 卻把**源檔與裁剪後都寫成** `1f26d8fe…`。

結論：**這是欄位寫錯，不是寄錯檔或未 subset。** 裁剪後雜湊與實際 HEAD 檔案相符，是對的；被覆蓋的是上游源檔雜湊。應改回 `864727d210d54f2537bbe23b3a839436c3992af72de9322af5270897246bd44f`（除非日後改用另一個上游檔，屆時需重新計算）。沒有證據顯示他們改用了另一個品牌或另一個上游版本——只是把新子集的雜湊複製到了源檔欄。此項為剩餘低風險，非阻擋。

### 5.2 檔案仍是 Noto Sans TC／OFL 1.1 子集

name table（HEAD 與 base 家族資料相同，只是字數增加）：

- Family／Full name：`MGRPG UI TC Subset`（Regular）
- 仍保留字串 `NotoSansTC`
- Copyright：`(c) 2014-2021 Adobe … Reserved Font Name 'Source'`
- License nameID 13：SIL Open Font License Version 1.1（`https://scripts.sil.org/OFL`）
- Version：`2.004-H2;hotconv 1.0.118;makeotfexe 2.5.65603`（與 C2 子集相同）
- `assets/fonts/OFL.txt` 相對當時 main **未改**

cmap：HEAD **1239**（與新 CSV「cmap 1239」相符）；base 1206。字形數 1604（base 1571）。相對 base **新增 33 個碼位、0 個刪除**，包括「螢」（全螢幕）、「橫」「掣」「屏」「貼」「縮」等本 PR 介面用字。base 子集缺「螢」，HEAD 已補上。檔案從約 410 KB 增至 422 KB，相對上游約 11.9 MB 的變數字型，明顯仍是裁剪本，不是完整 Noto Sans TC。未發現混入其他字型家族。

---

## 6. 存檔格式不可變；字級只存今次瀏覽：**通過**

`scripts/progression/player_progress.gd` 與 `scripts/app/game_state.gd` 相對當時 main **零差異**。因此：

- `SAVE_VERSION` 仍為 **2**
- 路徑仍為 `user://mgrpg_save.json`
- `to_dict` 欄位仍只有：`save_version`、`follow_level`、`miracles_witnessed`、`lessons_witnessed`、`quests_completed`、`cleared_encounter_ids`、`unlocked_skill_ids`、`composure_max`、`focus_max`
- `_safe_int`／`_str_array`／`from_dict`／`from_json_text` 的 F1 型別防護全部仍在（錯型用預設、不回傳 null、不會憑空完成任務）

字級實作為 `UiKit` 的 `static var type_mode := "standard"`（另有測試用 `screen_scale_override`）。`type_size_button()` 只在標準／大字之間切換該靜態變數，然後 `change_scene_to_file` 重建當前場景。註解寫明「只影響今次瀏覽，唔改存檔」。沒有寫入 `ConfigFile`、`user://`、cookie 或 `localStorage`。重新載入頁面會回到預設「標準」。不破壞舊檔兼容，也沒有改 `SAVE_VERSION`。

GUT 仍包含 `tests/progression/test_save_types.gd` 與 `test_save_version.gd`，並全部通過。

---

## 7. 既有 C1／C2 低風險修正仍在：**通過**

| 項目 | 狀態 |
|---|---|
| 精確網址白名單（完全相同才允許） | `scan_urls.py` 未改；注入前綴／子路徑仍被拒 |
| literal `JavaScriptBridge.eval` | 舊的 `window.open` 字面值仍在；新增四段同樣是字面值，無拼接 |
| 工作室連結中文確認框 | `confirm_open_studio_site` 仍是按鈕唯一入口 |
| F1 `_safe_int`／陣列防護 | `player_progress.gd` 未改 |
| F2 掃描器認 `HTTPS://`、`wss://`、`//host` | 掃描器未改；注入測試獨立重現 |

`tests/content/test_ui_qa.gd` 把 `JavaScriptBridge.eval(` 次數從「必須剛好 1」放寬為「至少 1」，並對**含有該識別字的那一行**檢查不可有 ` + ` 或 `%s`。這是為了容許多段全螢幕 eval。實際五段字面值經本審查逐段核對，均無拼接；但測試不會檢查換行後的字串行（見剩餘風險）。

---

## 8. 密鑰、權限、相依：**無新高風險**

見第 4 節。無新第三方授權種類（字型仍為 OFL 1.1 Modified Version）。`project.godot` 未改。本 PR 未改 repo settings、Pages 或 mark-gospel-rpg-web。

---

## 9. 開發 Bot 聲稱的獨立核對

PR 正文／開發 Bot 稱 GUT 122／122、2520 断言，以及 Web 匯出後 `scan_export`／gitleaks 通過、可點外連只有工作室網址、`.gdc` 三種呼叫各 1 次。本審查在 pinned head 上獨立重跑，**結果相符**。所稱「字級不寫入存檔」「全螢幕要玩家手勢」「冇新增可點外連」亦屬實。

「④要批准例外：無」——就外連／gitleaks 允許清單／存檔格式而言，本審查同意沒有新增這類例外。CSV 源檔 SHA 寫錯是文件錯誤，不是已批准例外。

---

## 10. 判定、風險等級、高／低風險項

- **判定**：**有條件通過**
- **風險等級**：**低**
- **高風險項**：**無**
- **低風險項**：
  1. **`LICENSES/ASSET-LIST.csv` 源檔 SHA-256 誤植（剩餘低風險，非阻擋）。** 上游／源檔欄被寫成裁剪後檔案的 `1f26d8fe0784895a097d93051bb12a5ed6152697f90d426519643387865a39c6`，與真正的上游變數字型 SHA-256 `864727d210d54f2537bbe23b3a839436c3992af72de9322af5270897246bd44f` 不符。檔案本身是合法的 Noto Sans TC 子集（cmap 1239，OFL 1.1，已補「螢」等 33 字）。這會誤導日後的來源核對，應把源檔欄改回 `864727d2…`，並保留裁剪後欄為 `1f26d8fe…`。此誤植已隨 PR #5 squash-merge 進入遊戲 repo `main`，應由後續 PR 修正，不構成本次合入的阻擋項。

---

## 11. 驗證（檔案、指令、結果）

環境：Godot 4.7.2-stable；gitleaks v8.30.1；獨立 `XDG_*`，避免改到其他行程的 `user://` 存檔。證據以指令、結果與遊戲 repo 內路徑記錄；本機暫存日誌與匯出目錄不入本公共 repo。

| 驗證 | 結果 |
|---|---|
| GitHub `get_pull_request`／`list_pull_request_files`／commits | head／base／OPEN／CLEAN／41 檔，與指定 SHA 相符；結束前再讀一次，head 未變 |
| `git rev-parse HEAD`、`origin/main`、PR #4 `merge_commit_sha` | 審查時 `dd00baac…`、`c8e99ac7…`（PR #4 squash-merge） |
| 其後 `git rev-parse SHA^{tree}`（審查 head 對 squash-merge） | `dd00baac7863a74dcd635eabd73de18b1ba6cfaf` 與 `56618a461553815977e87f1478a0eca17e45f30d` 的 tree 皆為 `78dd951650797c9aaf316fe3363177831d5223a5` |
| `diff -u` 官方 `godot.html` 與 `html/mgrpg_shell.html` | 僅 meta／CSS／lang；兩段 `<script>` 完全相同 |
| 匯出 `index.html` 的 `GODOT_CONFIG` | 無 `serviceWorker`；執行緒關閉；無外站 script |
| `sha256sum` 字型與上游檔 | 見第 5 節 |
| fontTools name table／cmap 差集 | NotoSansTC／OFL；+33 字、0 刪 |
| `git diff` player_progress／game_state／掃描器 | 空（未改） |
| `python3 tools/qa/test_scan_urls.py` | exit 0 |
| `gitleaks` canary／PR range／工作樹 | canary exit 1（有發現）；其餘 exit 0、零發現 |
| Godot `--export-release Web` | exit 0 |
| `tools/scan_export.sh` 清潔匯出 | exit 0，「匯出掃描通過。」可點外連只一條工作室網址 |
| 注入五條惡意／變體 URL 再掃 | exit 1，五條均列出 |
| GUT `gut_cmdln.gd -gexit` | Scripts 18，Tests 122，Passing 122，Asserts 2520，Time 25.605s，All tests passed，exit 0 |

審查時本機 clone 停在 `dd00baac7863a74dcd635eabd73de18b1ba6cfaf`；push URL 已設為停用。其後 merge SHA 核對見文首「其後」。

---

## 12. 剩餘風險

- **CSV 源檔 SHA 誤植**（低風險，非阻擋，見第 10 節）：不影響執行中的遊戲，但會破壞資產來源可追溯性。此誤植已隨 PR #5 進入 `main`，應由後續 PR 把源檔欄改回 `864727d210d54f2537bbe23b3a839436c3992af72de9322af5270897246bd44f`；裁剪後欄 `1f26d8fe0784895a097d93051bb12a5ed6152697f90d426519643387865a39c6` 正確。檔案本身是合法 Noto Sans TC／OFL 1.1 子集，不是寄錯檔。
- **`.gdc`「JavaScriptBridge：1 次」不能理解成「源碼只有 1 次 eval」。** 源碼有 **5** 次 `JavaScriptBridge.eval(`（1 次既有 `window.open` + 4 次全螢幕）。掃描器對同一 `.gdc` 在各解碼視角取最大值；類名很可能只在識別字表出現一次，故仍報 1。這個控制**擋不住**在同一檔再加更多 eval。本 PR 的新增呼叫已逐段人工核對為寫死字面值，且全螢幕寫入只經手勢。測試亦從「剛好 1 次」放寬為「至少 1 次」，且只檢查含識別字的那一行是否拼接。
- **iOS Safari 幾乎不能真正全螢幕**：程式已隱藏掣，並只用 UA 判斷。UA 嗅探有誤判可能（例如部分 iPad 桌面模式），最壞是顯示一個按了也無效的掣，或相反地該顯示時沒顯示。沒有因此增加外連或權限。
- **`user-scalable=no`／`maximum-scale=1.0`**：官方殼原本已禁止雙指放大；本 PR 再加 `maximum-scale`。這是無障礙／可用性問題，不是新的資料外洩或權限風險。
- 加入主畫面後的獨立視窗體驗、劉海 safe-area、實體機瀏覽器鉻，與模擬截圖可能有出入；不屬本審查安全阻擋項。
- 倉庫沒有 CI check runs；掃描與測試依賴本機／開發流程。
- 審查當時未部署、未推去 mark-gospel-rpg-web。`index.wasm` 仍約 38–39 MB，本 PR 不處理下載體積。

---

## 13. 指定須項的簡短結論

- **pinned SHA**：審查 head `dd00baac7863a74dcd635eabd73de18b1ba6cfaf`、審查時 base `c8e99ac7ad4c9122a481c64e12f36358ffc2d9f9` 全程吻合；後者確為 PR #4 squash-merge。其後 PR #5 已 squash-merge 為 `56618a461553815977e87f1478a0eca17e45f30d`，tree 與審查 head 相同。
- **字型 SHA**：裁剪後檔案 SHA-256 確為 `1f26d8fe0784895a097d93051bb12a5ed6152697f90d426519643387865a39c6`，與 CSV「裁剪後」欄相符，且為合法 Noto Sans TC／OFL 1.1 子集。CSV「源檔」欄誤寫成同一個 `1f26d8fe…`，正確上游源檔仍為 `864727d210d54f2537bbe23b3a839436c3992af72de9322af5270897246bd44f`。此為剩餘低風險，非阻擋。
- **網頁殼 JS**：無新外連、追蹤、不當權限；JS 邏輯與官方殼相同；全螢幕只由玩家手勢觸發；`apple-mobile-web-app-capable` 只影響加入主畫面後的視窗鉻。
- **存檔格式**：未改；F1 仍在；字級只存在今次瀏覽的靜態變數，不寫入存檔 JSON。
- **C1／C2 修正**：精確白名單、literal eval、中文確認框、F1 型別防護、F2 掃描器均仍在。
- **掃描與測試**：`scan_export` 清潔匯出通過；gitleaks 零發現；GUT 122／122。
