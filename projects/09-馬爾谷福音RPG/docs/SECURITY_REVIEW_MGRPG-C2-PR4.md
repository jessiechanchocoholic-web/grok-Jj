# 安全審查報告：mark-gospel-rpg PR #4（MGRPG-C2／F1／F2）

- **任務 ID**：MGRPG-C2-SEC（專案 09 馬爾谷福音 RPG）
- **審查者**：安全 Bot
- **審查時間**：2026-12-02 23:51–23:58（HKT, UTC+8）
- **審查對象**：https://github.com/jessiechanchocoholic-web/mark-gospel-rpg/pull/4
- **結論**：**通過**
- **風險等級**：**低**
- **高風險**：**無**
- **本審查未做**：merge、部署、force-push、改成品 repo 遠端內容、寫入 grok-Jj、向 Jessie 或專案經理 Bot 發訊。只作獨立核對。
- **其後**：獨立核對後，mark-gospel-rpg PR #4 已於 2026-12-03 03:29 HKT squash-merge 為 `c8e99ac7ad4c9122a481c64e12f36358ffc2d9f9`（tree `036970d97779fa7481637b58d83165ec52baa3c6` 與審查 head `4cd316208550238b2668159b34e0e04c2a5d2ad4` 相同，內容對應；parent 同為 `c3c9c344844dcd00be5f442915ba125a6b86e05f`；寫入本報告時 `main` 亦停在此 merge commit）。Jessie 2026-12-03 03:28 HKT 親口批寫入本報告（2026-12-03 00:20 HKT 專案經理 Bot 向 Jessie 出問題卡「PR #4 而家可以點做？」，選項為「批，squash merge #4、更新試玩網址、寫入報告同 3:28-30 決定」／「而家唔 merge」；專案經理 Bot 稱 Jessie 選了該批次選項，回答時間為 03:28 HKT）。本 SSOT 文件 PR 請專案經理 Bot 合併。安全 Bot 不自行 merge、不部署、不改遊戲成品 repo。谷 3:28-30 教義／內容決定由文件 Bot 另行寫入 DECISIONS，本報告不記錄該決定內容。

---

## 1. 結論摘要

指定 head 與 base 均吻合，審查期間 head 沒有變動。F1 存檔型別防護、F2 掃描器（含大寫 `HTTPS://`、`wss://`、`//host` 與精確白名單）、用詞修正、以及 C1 已合入的三項低風險修正，均經獨立讀碼與實跑核實。gitleaks 在 PR 範圍、工作樹與本機 Web 匯出目錄均零發現。開發 Bot 所稱「冇新增例外、冇 force-push、Web 匯出後 scan_export 同 gitleaks 通過」——獨立核對後**屬實**（「例外」指安全／外連／gitleaks 允許清單，不是 PR ④ 所列內容取捨）。剩餘事項均為低風險備註，不構成阻擋。

---

## 2. 審查範圍與 pinned SHA

以下為審查當下（PR 仍 open）的核對結果；其後合入情況見文首「其後」。

| 項目 | 指定值 | 獨立核對結果 |
|---|---|---|
| PR | #4，狀態 open、未 merge | 2026-12-02 23:47:10 HKT 開出；審查結束時 `updated_at` 仍相同；當時 `merged: false` |
| head | `4cd316208550238b2668159b34e0e04c2a5d2ad4` | PR、分支 `feat/mgrpg-c2-f1-f2`、本機 clone `HEAD` 三者一致。審查結束前再次讀 PR，head **未變**。 |
| base `main` | `c3c9c344`（完整應為 `c3c9c344844dcd00be5f442915ba125a6b86e05f`） | 完整 SHA 獲確認；`origin/main` 同值；該 commit 是 head 的唯一 parent。 |
| 變更量 | — | 1 個 commit，86 個檔（+2187／-54）；17 修改、69 新增。 |
| CI | — | head 上 **0** 個 check runs。倉庫仍**沒有** `.github/`（CI 草稿仍只在 `docs/ci/web-ci.yml`，本 PR 未改此檔）。 |

審查期間獨立 clone 分支 `feat/mgrpg-c2-f1-f2`，並將遠端 push URL 設為停用。只讀取與本地實驗，沒有 push。實驗產物留在 clone 外，不入本公共 repo。

---

## 3. F1 存檔 `int()`／型別防護：**通過**

C1 時期 `PlayerProgress.from_dict` 對 `save_version`、`follow_level`、`composure_max`、`focus_max` 直接 `int()`，錯型可令腳本錯誤，進而令 `GameState.progress` 變 null。本 PR 已改為型別安全路徑。

### 3.1 程式證據

`scripts/progression/player_progress.gd`：

- `_safe_int(v, def)`（約 L49–57）：只接受 `int`／`float`／`is_valid_int()` 或 `is_valid_float()` 的字串，否則回傳預設。註解明確列出 null、陣列、物件、布林會走預設，避免 `int()` script error。
- `_str_array(v)`（約 L59–66）：只接受陣列裡的**非空 String**；非陣列當空；非字串元素忽略。相對 main，刪除了舊的 `out.append(str(x))`（該寫法可把數字／物件字串化，有機會「發明」任務 id）。
- `from_dict`（約 L68–83）：永不回傳 null；壞型別用預設；`follow_level` 夾在 0–10、`composure_max` 1–200、`focus_max` 1–20。`save_version` 缺欄或壞型別當 1；若 `< 1` 亦升為 1。
- `from_json_text`（約 L85–94）：空字串、不以 `{` 開頭或不以 `}` 結尾、或 `JSON.parse_string` 結果不是 Dictionary，一律 `PlayerProgress.new()`（失敗關閉到安全預設，不發明已完成任務）。

`scripts/app/game_state.gd`：

- 存檔路徑仍固定 `user://mgrpg_save.json`（L5）。
- `load_game`（L73–79）改為 `progress = PlayerProgress.from_json_text(...)`，並保留 `progress == null` 時重建的防衛寫法（`from_json_text` 實際上不會回傳 null）。
- 仍只用 `JSON.parse_string`／`JSON.stringify`，沒有 `str_to_var`／`bytes_to_var`。

### 3.2 GUT（獨立實跑）

環境：Godot 4.7.2-stable；先 `--import`，再

```
godot --headless --path <獨立 clone> -s addons/gut/gut_cmdln.gd -gexit
```

以獨立 `XDG_*` 目錄隔離，避免改到其他行程的 `user://` 存檔。

結果（2026-12-02 23:56:48–23:57:17 HKT）：

- **Scripts 17／Tests 113／Passing Tests 113／Asserts 2460**，約 27.751 秒，**All tests passed**，exit 0。
- 新增 `tests/progression/test_save_types.gd` **10／10 通過**，覆蓋：
  - null／`[]`／`{}` 錯型不會令 `from_dict` 回傳 null；
  - 壞整數欄用預設，同時保留合法任務字串；
  - 非陣列的 `quests_completed`／`miracles_witnessed` **不會**憑空完成；
  - 陣列中非字串元素被忽略；
  - 垃圾／截斷 JSON（`""`、`"{"`、`"{not json"`、`"null"`、`"[]"`、`"4"` 等）失敗關閉；
  - 過大／過小數被夾緊（99→10、9999→200、0→1 等）；
  - `GameState.load_game()` 讀截斷檔或部份錯型時，`progress` 不為 null。

與開發 Bot 聲稱的 113／113、2460 項断言一致，且為本審查獨立跑出，不是照抄。

---

## 4. F2：`scan_export` 認大寫 HTTPS、`wss://`、`//host`，且白名單為精確匹配：**通過**

規則已抽到 `tools/scan_urls.py`，由 `tools/scan_export.sh` 匯入。

- `CLICKABLE_URLS` **只有** `https://bible.storygenerator.work/`
- `PASSIVE_URLS` 仍是原先四條：`https://godotengine.org`、`https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises`、`https://scripts.sil.org/OFL`、`http://www.adobe.com/`
- `ALLOWED_URLS = CLICKABLE_URLS | PASSIVE_URLS`（集合沒有新增網址）
- `classify()` 用 `normalized in SET`，是**整段精確匹配**，不是前綴或通配符。只把協定大小寫正規化（主機與路徑保持原樣）。
- `URL_RE` 設 `re.IGNORECASE`，涵蓋 `http(s)`／`ws(s)`／`ftp`，以及協定相對 `//host.tld`。

### 4.1 單元測試

- 官方 `python3 tools/qa/test_scan_urls.py`：**通過**（`scan_urls self-test passed`）。
- 本審查另寫獨立用例（不入庫）：**全部通過**。證實：
  - `HTTPS://evil.example/path`、`wss://evil.example/chat`、`//evil.example/host` **會被捕捉**，並判為 `unexpected`；
  - `https://bible.storygenerator.work/evil`、`https://godotengine.org/extra`（以及缺尾斜線、子網域、加路徑、`wss://`／`//` 形式的白名單變體、`ftp://godotengine.org` 等）**被拒**；
  - 五條完全相同的白名單字串組成的清潔文本**沒有** `unexpected`；大寫協定正規化後，工作室 URL 仍為 clickable、Godot／Adobe 仍為 passive。

### 4.2 本機 Web 匯出後實跑 `tools/scan_export.sh`

本審查用同一 Godot 4.7.2、preset `Web`（單執行緒 release）獨立匯出到本機臨時目錄（**不是**成品 repo、**沒有**部署）。`index.pck` 2,542,088 bytes，`index.wasm` 39,514,754 bytes。匯出 exit 0。

對該目錄跑 `bash tools/scan_export.sh`（gitleaks v8.30.1），exit **0**：

- 單獨字型檔 0；字型內嵌於 `.pck`
- gitleaks dir（約 2.84 MB）：**no leaks found**
- 解壓並掃描 **31** 個 `.gdc`（皆在 PCK 內）
- 可點外連只列出 `https://bible.storygenerator.work/`
- 其餘四個標為「純文字／引擎註解（唔可點，唔算已批外連；掃描器允許出現）」
- `.gdc` 中 `window.open`／`JavaScriptBridge`／`shell_open` **各 1 次**（預期 1）
- 冇未允許外連、冇密鑰樣式、冇分析／追蹤碼
- 輸出「匯出掃描通過。」

另把同一匯出複製後注入測試檔，再跑掃描，exit **1**，明確列出：

```
injected-scan-test.txt: HTTPS://evil.example/x → https://evil.example/x
injected-scan-test.txt: wss://evil.example/chat
injected-scan-test.txt: //evil.example/host
injected-scan-test.txt: https://bible.storygenerator.work/evil
injected-scan-test.txt: https://godotengine.org/extra
```

亦即掃描器在真實匯出流程中也會拒絕這三種形式與前綴變體。

匯出過濾：`export_presets.cfg` 的 `exclude_filter` 含 `data/scripture/*`。本機 `index.pck` 原始位元組中**沒有** `ccreadbible`、`catholic-tc`、`data/scripture`、`mark_4_sigao`。OFL 相關的 `scripts.sil.org`／`adobe.com` 有在 `.pck`（因為 `include_filter` 含 `assets/fonts/OFL.txt`），屬預期被動純文字。工作室 URL 因在壓縮 `.gdc` 內，原始 `.pck` 位元組搜尋不一定看得到，但解壓掃描有列出。

---

## 5. 用詞：**通過**（有一則文件殘留，非禁用句）

要求：可點外連只有 `https://bible.storygenerator.work/`（中文確認框；取消／關閉不打開）；其餘四個是純文字；不再稱「五個已授權網址」。

- PR 說明、`tools/scan_urls.py`、`tools/scan_export.sh` 註解與掃描輸出，均把可點與被動分開，並明確寫「唔可以叫做／當成『五個已授權網址』」。
- `README.md` L38 只在說明「改正『五個已授權網址』講法」，同時寫明全遊戲只有 1 個已批可點外連。不是把五個 URL 叫成已授權網址。
- 全庫搜尋「五個已授權網址／已授權網址」：沒有把四條被動 URL 稱為「已授權網址」的殘留用法。
- **殘留（低，不阻擋）**：`docs/ci/EXPORT-SCAN.md` 本 PR **未改**（仍是 M3 紀錄）。標題用「已允許嘅網址」列出四條被動 URL，並另段寫「已批外連例外」指工作室網站。此句不是禁用的「五個已授權網址」，但文件已過時，建議日後更新掃描紀錄時一併對齊用詞。

確認框見第 6 節（靜態核實；未做互動點擊測試）。

---

## 6. C1 已合入的低風險修正仍然在：**通過**

`scripts/ui/ui_kit.gd` 相對 main `c3c9c344844dcd00be5f442915ba125a6b86e05f` 的 diff 為 **0 行**（本 PR 未改此檔）。抽查內容：

- `const STUDIO_URL := "https://bible.storygenerator.work/"`（L180）
- `JavaScriptBridge.eval("window.open('https://bible.storygenerator.work/','_blank','noopener,noreferrer')")`（L192）：**字面量 URL**，無 `%`、`+` 或變數串接；保留 `noopener,noreferrer`
- 非 Web 走 `OS.shell_open(STUDIO_URL)`（常數，非 `str(...)`）
- `confirm_open_studio_site`（L197–213）：中文標題「確認」、正文「即將開啟聖經故事插圖動畫工作室嘅網站。確定嗎？」、按鈕「確定／取消」。`confirmed` 才呼叫 `open_studio_site()`；`canceled` 與 `close_requested` **只** `queue_free`，不會開啟。
- `grok_credit_line` 的 `StudioLink` 接到 `confirm_open_studio_site`，不是直接 `open_studio_site`。
- `open_studio_site()` 的呼用者：定義自身，以及 `confirm_open_studio_site` 的確定回呼。測試檔只做字串斷言。遊戲代碼中**沒有**其他呼用者。

精確白名單：見第 4 節（由「單一 `ALLOWED_URLS` 集合成員比對」改為 clickable／passive 分類，比對方式仍是精確 `in`）。

`tests/content/test_ui_qa.gd`／`test_m3_art.gd` 仍斷言 literal `eval`、`noopener,noreferrer`、確認函式，以及除 `ui_kit.gd` 外沒有 `shell_open`／`meta_clicked`／`[url]`／`window.open`／`JavaScriptBridge`。GUT 已全部通過。

---

## 7. 密鑰、權限、gitleaks：**通過**

- 工具：gitleaks **v8.30.1**，與上次 C1 相同。
- `.gitleaks.toml` 本 PR **未改**：`useDefault = true`，**沒有**路徑排除或 allowlist。註解仍寫「冇路徑排除」。
- **Canary（工具可用）**：
  - 官方文件示例 `AKIAIOSFODNN7EXAMPLE` **不會**命中（屬規則對已知示例的過濾，不代表工具失效）。
  - 改用 `AKIAIOSFODNN7ABCDEFG`、Slack bot token、以及 `BEGIN RSA PRIVATE KEY` 假密鑰後，分別命中 `aws-access-token`、`slack-bot-token`、`private-key`，exit 非 0。工具有效。
- **PR range**（`--log-opts=c3c9c344844dcd00be5f442915ba125a6b86e05f..4cd316208550238b2668159b34e0e04c2a5d2ad4`）：1 個 commit，**no leaks found**，exit 0。
- **工作樹 `gitleaks dir .`**（約 1.19 MB）：**no leaks found**，exit 0。
- **Web 匯出目錄**（經 `scan_export.sh`）：**no leaks found**。
- 人手搜 PR 文字 diff（api key／secret／token／password／BEGIN KEY／AKIA／ghp_／github_pat 等）：只有掃描器自己的偵測正規式，沒有真實密鑰。
- 權限：本 PR 未改 repo settings、未新增 `.github/workflows`、分支無 protection 變化。`export_presets.cfg` 未加密 PCK。沒有 `OS.execute`／`OS.create_process`／`HTTPRequest`／`WebSocket`。

---

## 8. 相依套件與許可證：**無新風險**

- 無 `package.json`／`requirements.txt` 等新語言相依。`addons/` 無變更（仍為既有 GUT 9.7.1，Web 匯出排除 `addons/gut/*`）。
- `project.godot` 只改描述與版本字串 `0.3.0-c1` → `0.4.0-c2`。
- `LICENSES/ASSET-LIST.csv`：字型子集擴充（1205 字元；SHA-256 `5088a018…`，本審查未重算雜湊）及 C2 新美術列帳；新圖標為 AI 生成（Grok Imagine），授權類型與既有 C1／M3 資產一致。無新第三方授權種類。
- 無分析／追蹤碼（清潔匯出掃描已確認）。經文出處 URL 只在被排除的 `data/scripture/*` 與文件中。

---

## 9. 新外連／`eval`／`shell_open`：**無新增**

遊戲腳本中，`JavaScriptBridge.eval`／`window.open`／`OS.shell_open` 仍只在 `ui_kit.gd` 各出現一次，目標仍是已批工作室 URL。新關卡腳本（level7 修改及 level8–11）搜尋上述 API 與 `https?://`：**無命中**。匯出後 `.gdc` 計次與預期相符。

---

## 10. 開發 Bot 聲稱：獨立核對結果

開發 Bot（經專案經理 Bot 轉述，並已更正錯字）稱：「**冇新增例外、冇 force-push**」，以及「Web 匯出後 scan_export 同 gitleaks 通過」。

### 10.1 冇 force-push：**屬實**

- 分支活動 API：`refs/heads/feat/mgrpg-c2-f1-f2` 只有一筆，`activity_type` = **`branch_creation`**（不是 `force_push` 或後續 `push`）。
  - `before` = `0000000000000000000000000000000000000000`（新建分支）
  - `after` = `4cd316208550238b2668159b34e0e04c2a5d2ad4`
  - 時間 2026-12-02 23:47:08 HKT；PR 於 23:47:10 HKT 開出。
- PR timeline 只有一次 `committed`，**沒有** `head_ref_force_pushed`／synchronize。
- `created_at` == `updated_at`；commits = 1；該 commit 的 parent 即為 main。
- 本審查**沒有**對任何遠端做 force-push。

說明：GitHub 傳統 `/events` 沒有列出 PushEvent（只見 PR 事件），故以 repo activity API、PR timeline、commit 族譜交叉驗證。在可見紀錄內，沒有 force-push。

### 10.2 冇新增（安全／外連／掃描）例外：**屬實**

相對 main，白名單仍是原來那五條字串，只是拆成「1 個可點 + 4 個被動」。沒有新 clickable URL、沒有新 gitleaks allowlist／路徑排除、沒有新的 `eval`／`shell_open` 例外。已批准的畫面英文例外（OFL 全文、字母「AI」、署名「Created with Grok by 聖經故事插圖動畫工作室」）沒有在本審查中發現被擴大。

PR ④「要批准例外／需記錄嘅取捨」列的是內容與設計取捨（跟隨程度上限、谷 3:28-30 節錄、關卡解鎖順序等），**不是**新的安全允許清單項目。本報告不替這些內容取捨做教義或 QA 批准。

### 10.3 Web 匯出後 scan_export 同 gitleaks 通過：**屬實，且已獨立重現**

見第 4.2 與第 7 節。不是採信開發 Bot 的匯出目錄，而是本審查對 pinned head 自行匯出後再掃。結果與其所稱一致（可點只一條、四條標為純文字／引擎註解、三種呼叫各 1、gitleaks 無發現）。

---

## 11. 剩餘低風險或建議

1. `docs/ci/EXPORT-SCAN.md` 仍是 M3 舊紀錄，用「已允許嘅網址」作標題。建議下次更新掃描紀錄時對齊 F2／F3 用詞，並記下 C2 匯出結果。
2. 存檔仍是本機／IndexedDB 未經簽署的 JSON。型別防護已阻止錯型令進度變 null 或把非字串「發明」成任務；但**格式正確**的字串陣列仍可寫入任意任務 id。這是單機遊戲既有模型，不是本 PR 引入的新洞，只需知悉。
3. `normalize_url` 只小寫協定、不正規化主機大小寫。非標準大小寫的白名單變體會被當成 `unexpected`（失敗關閉，偏安全）。
4. `_safe_int` 的 GUT 已覆蓋 null／陣列／物件／垃圾 JSON／範圍；布林與數字字串路徑在程式裡有處理，但測試未單獨列舉（低，不影響結論）。
5. 仍無正式 GitHub Actions（`.github/` 不存在）。與 C1 相同，屬流程缺口而非本 PR 迴歸。

---

## 12. 未做的測試

- 沒有在執行中的遊戲或瀏覽器裡實際點擊工作室連結，確認「取消／關閉」不開頁（僅靜態讀碼與既有 GUT 字串斷言）。
- 沒有重算字型子集 SHA-256，也沒有人工審查 C2 截圖或十字架美術（超出本次安全須項）。
- 沒有把匯出上傳或部署到 `mark-gospel-rpg-web`／Pages。
- 沒有跑尚未合入的 CI 草稿 `docs/ci/web-ci.yml`。
- 確認框的互動行為、以及不同瀏覽器對 `window.open` 的彈窗攔截，未實機驗證。

---

## 13. 驗證方法與結果

證據以指令、結果與遊戲 repo 內路徑記錄；本機暫存日誌與匯出目錄不入本公共 repo。

| 項目 | 指令／範圍 | 結果 |
|---|---|---|
| GUT | Godot 4.7.2-stable：`--import` 後 `godot --headless --path <獨立 clone> -s addons/gut/gut_cmdln.gd -gexit`（獨立 `XDG_*`） | Scripts 17／Tests 113／Passing 113／Asserts 2460，exit 0；`tests/progression/test_save_types.gd` 10／10 |
| 官方掃描器自測 | `python3 tools/qa/test_scan_urls.py` | `scan_urls self-test passed` |
| 獨立 URL 用例 | 另寫用例（不入庫），覆蓋大寫 `HTTPS://`、`wss://`、`//host` 與白名單前綴／變體 | 全部通過：惡意與前綴變體為 `unexpected`；精確白名單字串分類正確 |
| 清潔匯出掃描 | 由 pinned head 獨立 `--export-release "Web"` 後 `bash tools/scan_export.sh <匯出目錄>`（gitleaks v8.30.1） | exit 0；可點外連只一條；四條標為純文字／引擎註解；`.gdc` 中 `window.open`／`JavaScriptBridge`／`shell_open` 各 1；gitleaks no leaks found |
| 注入惡意 URL 後掃描 | 同一匯出複製後注入測試檔，再跑 `scan_export.sh` | exit 1；列出 `HTTPS://evil.example/x`、`wss://evil.example/chat`、`//evil.example/host`、工作室／Godot 前綴變體 |
| gitleaks canary | 臨時檔放非官方示例之假密鑰 | 命中 `aws-access-token`、`slack-bot-token`、`private-key`，證明工具有效 |
| gitleaks PR 範圍 | `gitleaks git --redact --verbose --log-opts="c3c9c344844dcd00be5f442915ba125a6b86e05f..4cd316208550238b2668159b34e0e04c2a5d2ad4"` | 1 commit，no leaks found，exit 0 |
| gitleaks 工作樹 | `gitleaks dir --redact .` | no leaks found，exit 0 |

審查時本機 clone 停在 `4cd316208550238b2668159b34e0e04c2a5d2ad4`；push URL 已設為停用。其後 merge SHA 核對見文首「其後」。
