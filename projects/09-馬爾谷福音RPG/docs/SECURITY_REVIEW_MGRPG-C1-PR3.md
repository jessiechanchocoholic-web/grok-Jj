# MGRPG-C1 安全審查：私人 repo `mark-gospel-rpg` PR #3（C1，谷 1:35–3:6 四關＋三項低風險安全修正）

- **任務 ID**：MGRPG-C1-SEC（專案 09 馬爾谷福音 RPG）
- **審查者**：安全 Bot ｜ **日期**：2026-12-02（HKT，約 22:55–23:10）｜ **狀態**：審查完成（只讀：冇 merge、冇 approve、冇改設定、冇 push main、冇改寫歷史、冇 force push）
- **對象**：https://github.com/jessiechanchocoholic-web/mark-gospel-rpg/pull/3（分支 `feat/mgrpg-c1-mark-1-35-3-6`，OPEN，可合併，冇 CI／冇 review）
- **審查 head SHA**：`a73f0bb7286879bbd06f96fb1ca1ac0d64c8dfe7`（`gh pr view` 同本機 `git rev-parse` 一致，單一 commit）。之後如有新 commit，本審查失效，要重審。
- **base**：`main`＝`0623ca0ba3efe9a9484cdeb048bf168f14bd32db`（M3 squash，`merge-base` 一致）。PR #2 已 merge。
- **提問渠道**：所有問題、批准同報告只經專案經理 Bot。**唔係法律意見。**
- **其後**：Jessie 2026-12-02 23:16 HKT 親口批。已 squash merge mark-gospel-rpg PR #3（merge `c3c9c344844dcd00be5f442915ba125a6b86e05f`，內容 head `a73f0bb7`）。本 SSOT PR #29 隨批准合併。

---

## 0. 總結論：**有條件通過**

| 等級 | 數量 |
|---|---|
| 高 | 0 |
| 中 | 0 |
| 低 | 3（F1 存檔型別、F2 掃描器盲點、F3「五個已授權網址」講法） |
| 資訊 | 其餘 |

- 三項低風險修正**全部有效**（逐項獨立重現，見 §2）。
- **全 repo 只有 1 個可點外連**：`https://bible.storygenerator.work/`（`scripts/ui/ui_kit.gd`，按「工作室」名稱，先彈確認框）。其餘四個網址只係掃描器允許清單入面嘅**純文字／引擎註解**，**唔可點**（見 §1）。允許清單已改精確匹配，冇前綴、冇 domain wildcard。
- gitleaks（PR 範圍、全歷史 11 個 commit、工作樹、匯出目錄）零發現；canary 測試有效。Web 匯出＋`scan_export.sh` exit 0；GUT 96／96 通過。
- 冇 `.github/`、冇 workflow 改動、冇新相依套件、冇新字型授權問題、冇收集個人資料、冇 analytics。

**條件（前兩項為合併前提，其餘為公開前建議）**：
1. 合併只可由 Jessie 以自己嘅話批准（Bot 唔 merge），並用 **squash**（保持與 PR #2 一致）。
2. 開發 Bot 把 PR 描述「五個已授權網址」改正為「1 個可點（工作室）＋4 個純文字／引擎註解」（F3），避免日後被當成有五個已批外連。
3. 公開上線前修 F1（存檔型別防護）；F2 為建議。

---

## 1. 五個網址逐個分類（重點）

PR 描述同 `tools/scan_export.sh` 嘅「五個已授權網址」即係 `ALLOWED_URLS`（`tools/scan_export.sh` 第 63–69 行）。逐個用 `git grep`（全 repo，不含 GUT）同 Web 匯出（`index.pck`／`.js`）核對出現位置：

| # | 網址 | 分類 | 出現位置（head `a73f0bb`） | 可點？ |
|---|---|---|---|---|
| 1 | `https://bible.storygenerator.work/` | **唯一已批可點外連**（Jessie 2026-12-02 22:18 HKT，經專案經理 Bot 轉達） | `scripts/ui/ui_kit.gd:180`（`STUDIO_URL` 常數）、`:192`（`JavaScriptBridge.eval` 字面量）、`:194`（`OS.shell_open(STUDIO_URL)`）；入口只有 `grok_credit_line()`（`:216–238`，被 `explore_level.gd:345` 片尾同 `about.gd:48` 呼叫）。其餘出現只係測試／文件。 | **可**（按「聖經故事插圖動畫工作室」，先確認） |
| 2 | `https://godotengine.org` | 引擎註解 | 匯出 `index.audio.worklet.js:6`、`index.audio.position.worklet.js:6`（官方 Godot 檔頭 `/* … */` 註解）。repo 原始碼冇。 | 否 |
| 3 | `https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises` | 引擎註解 | 匯出 `index.js:629`（官方 Godot 註解 `of \`Promises <…>\`__`）。repo 原始碼冇。 | 否 |
| 4 | `https://scripts.sil.org/OFL` | 授權文字內嘅純文字 | `assets/fonts/OFL.txt:5`（OFL 全文）；以 `Label`（唔係 RichTextLabel）顯示喺「關於本遊戲」（`scripts/ui/about.gd:54–55`），匯出 `index.pck` 內嵌 `OFL.txt`。 | 否 |
| 5 | `http://www.adobe.com/` | 授權文字內嘅純文字 | `assets/fonts/OFL.txt:1`（版權行）、`scripts/ui/about.gd:8`（`FONT_CREDIT` 字串，`Label` 顯示）。 | 否 |

**核實「冇其他可點」**（`git grep`，全 repo）：

- `shell_open`：只有 `ui_kit.gd:194`（連同註解／測試字串）。
- `JavaScriptBridge`／`window.open`：只有 `ui_kit.gd:189,192`。
- `[url`、`meta_clicked`、`meta_hover`、`push_meta`：遊戲碼 **0**（只喺測試入面作「唔應出現」斷言）。
- `RichTextLabel`／`bbcode`：場景同腳本 **0** 個實例（只有 `game_state.gd:50` 主題顏色設定）；GUT 測試 `_count_rich` 斷言關於畫面冇 RichTextLabel。
- `LinkButton`：0。`HTTPRequest`／`HTTPClient`／`WebSocket`／`OS.execute`／`OS.create_process`：0。
- 其餘 `http` 命中：`README.md`／`docs/`／`LICENSES/`／`.pre-commit-config.yaml` 內嘅文件連結；`data/scripture/*.json` 的 `source_url`（`ccreadbible.org`、`catholic-tc.org.tw`，**純資料、`export_presets.cfg` 已排除 `data/scripture/*`**，實測 `index.pck` 內 `ccreadbible` 命中 0）；`tools/qa/shot_m3.mjs` 的 `http://127.0.0.1:8060`（開發工具，已排除）；`docs/ci/web-ci.yml` 內 gitleaks／godot 下載網址（草稿，未啟用）。
- 字型檔 `mgrpg_ui_tc_subset.ttf` 嘅 name 表（UTF-16）仍帶 `http://www.adobe.com/`、`http://www.adobe.com/type/`、`http://scripts.sil.org/OFL` 授權元資料，唔可點，屬 OFL 要求嘅內嵌聲明（掃描器睇唔到 UTF-16，見 F2）。

**允許清單過唔過闊？** 冇：`ALLOWED_URLS` 係 `set`，判斷 `url in ALLOWED_URLS`（`scan_export.sh:296`），要**整段 URL 完全相同**。冇前綴、冇 `startswith`、冇 wildcard。已刪除 `http://godotengine.org`、`https://www.adobe.com/`、`https://developer.mozilla.org/` 前綴。實測見 §2.1。

---

## 2. 三項低風險修正逐項核實

### 2.1 掃描器白名單改精確匹配 — **已修復（通過）**

- 修改：`tools/scan_export.sh`（`ALLOWED_PREFIXES` → `ALLOWED_URLS` 集合；`any(url.startswith…)` → `url in ALLOWED_URLS`）。
- 獨立實測：由 head 匯出 Web，再對匯出目錄複製 `index.audio.worklet.js` 並加入一行註解 `/* <測試網址> */`，分別用 **head 版**同 **`main`（0623ca0）版** `scan_export.sh` 掃：

| 測試網址 | head 版 | main 版 |
|---|---|---|
| `https://godotengine.org/extra` | **擋（rc=1）** | 過（rc=0）＝舊漏洞 |
| `https://bible.storygenerator.work/evil` | **擋** | 過＝舊漏洞 |
| `https://scripts.sil.org/OFL/extra` | **擋** | 過 |
| `https://developer.mozilla.org/evil` | **擋** | 過 |
| `https://www.adobe.com/x` | **擋** | 過 |
| `http://godotengine.org` | **擋** | 過 |
| `https://godotengine.org?x=1` | **擋** | 過 |
| `https://bible.storygenerator.work.evil.example/` | **擋** | 擋 |
| 原本匯出（無加料） | 過（rc=0） | 過 |

- 殘餘（F2，低）：見下。

### 2.2 `JavaScriptBridge.eval` 改字面量 — **已修復（通過）**

- `scripts/ui/ui_kit.gd:192`：`JavaScriptBridge.eval("window.open('https://bible.storygenerator.work/','_blank','noopener,noreferrer')")`，**冇 `%`、`+`、變數、`format`**。`git grep "JavaScriptBridge"` 只此一處。
- 原生版 `OS.shell_open(STUDIO_URL)`（`:194`）用同一個 const；`STUDIO_URL` 同字面量重複，由 GUT 測試（`test_ui_qa.gd:80–88`）斷言兩者一致。
- 新 `window.open` 仍帶 `noopener,noreferrer`，`_blank`。

### 2.3 離開確認框 — **已修復（通過；非家長閘）**

- `ui_kit.gd:197–213` `confirm_open_studio_site(host)`：`ConfirmationDialog`，標題「確認」、內文「即將開啟聖經故事插圖動畫工作室嘅網站。確定嗎？」、按鈕「確定／取消」（全中文）；`canceled`、`close_requested` 都會 `queue_free`，只有 `confirmed` 先呼叫 `open_studio_site()`。
- 唯一 caller：`grok_credit_line()` 嘅 `link.pressed.connect(func(): confirm_open_studio_site(link))`（`:236`）。`open_studio_site()` 冇其他 caller（`git grep` 核實），冇繞過確認嘅路徑。
- GUT `test_studio_link_asks_before_opening` 實際按掣並確認對話彈出（`find_child("StudioLinkConfirm")`），已通過。
- 備註（F3b，資訊）：確認框只講「工作室嘅網站」，唔顯示網域；亦只係單次確認，**唔係家長閘**（細路可自行撳「確定」）。以 Jessie 批准嘅範圍（一個固定連結＋確認）來講足夠；若日後上架兒童平台或加更多外連，建議改用家長閘（例如簡單算術或長按）並顯示網域。

---

## 3. 發現一覽

| # | 範疇 | 等級 | 一句講晒 |
|---|---|---|---|
| F1 | 存檔升級 | **低** | `PlayerProgress.from_dict` 對 `int(...)` 唔檢查型別：存檔欄位係 `null`／陣列／物件時會 script error，令 `GameState.progress = null`。新增嘅 `save_version` 一行（`player_progress.gd:55`）加多一個觸發點。只影響本機自改／損毀存檔，冇代碼執行。 |
| F2 | 掃描器盲點 | **低** | `URL_RE` 只認小寫 `https?://`：`HTTPS://`、`wss://`、`//host/x`（協定相對）、字串拼接、UTF-16 字型元資料都唔會被 `scan_export.sh` 掃到；允許清單亦唔分「位置」（工作室網址喺任何檔都過）。屬舊有限制，PR 冇令佢變差。 |
| F3 | 描述同註解用詞 | **低** | PR 描述「五個已授權網址」易令人以為有五個已批外連；實際只有 1 個可點（Jessie 只批 1 個）。允許清單與「可點外連」應分開命名。 |
| S1 | gitleaks | 資訊（通過） | 全部 0 發現（§5）。 |
| S2 | 存檔其他處理 | 資訊（通過） | JSON.parse_string 只出基本型別；冇 `str_to_var`／`bytes_to_var`／`var_to_str`／`Expression`；路徑固定 `user://mgrpg_save.json`。 |
| S3 | save_version 未用 | 資訊 | `_ver` 讀入後冇用；`save_version` 999／負數照樣載入並寫回 2；冇降級拒絕。V1 無欄位存檔相容（實測）。 |
| S4 | 欄位冇上下限 | 資訊 | `composure_max`／`focus_max` 冇 clamp（`99999999999`、`-3` 都收）；純單機自我作弊，無外部影響。`follow_level` 有 clamp 0–10。 |
| S5 | 壞檔處理 | 資訊 | 空檔／截斷／垃圾／頂層唔係物件：回傳預設新進度，唔會 crash，但下次存檔會覆蓋舊檔（冇備份）。 |
| L1 | 懶載入／載入路徑 | 資訊（通過） | 所有 `load`／`change_scene_to_file` 路徑來自寫死常數：`GameState.SCENES`（字典）、`UiKit.tex(key)` 前綴 `res://assets/art/`＋字面 key、`DataLoader` 只用字面 ID。存檔內容（任務／技能 ID）只用於 `has_*` 比較，**唔組路徑**。冇 load 網絡資源、冇 `load_threaded_*`、冇 `ResourceLoader` 讀 `user://`。 |
| N1 | 新腳本 | 資訊（通過） | `chapter_registry.gd`、`level4–7_*.gd`、`explore_level.gd` 新增 `change_map`／`clear_world`、`ui_kit.set_actor_modulate`、`hub.gd`、`game_state.gd`：冇 OS／網絡／檔案／eval API；`call()` 只用於 `cb.call()`（程式內 Callable）。工具 `build_c1_art.py`、`scan_cross.py`：只用 PIL／numpy 讀寫本機檔，冇網絡／subprocess／eval。`shot_c1_runner.gd`：只寫硬編碼 `/workspace/...` 截圖路徑（開發機專用，`tools/*` 已排除出匯出）。 |
| C1 | CI／workflow | 資訊（通過） | 冇 `.github/`；`.gitleaks.toml`、`export_presets.cfg`、`docs/ci/web-ci.yml`、`.pre-commit-config.yaml` 相對 `main` 無改。因此冇 action pin／permissions／persist-credentials 可審；CI 草稿仍待移入 `.github/workflows/`，屆時要再審。 |
| D1 | 相依／授權 | 資訊（通過） | 冇新相依套件（無 `package.json`／`requirements.txt`／addons 改動）。字型 `mgrpg_ui_tc_subset.ttf` 只重新裁剪（308,300→363,788 bytes）：family 仍為「MGRPG UI TC Subset」，版權行、OFL 條文、授權網址保留，OFL.txt 隨包。`LICENSES/ASSET-LIST.csv` 新增 20 張 C1 圖逐張列出（Grok Imagine、`build_c1_art.py`、SHA-256 前 16 位）。 |
| D2 | 圖片 metadata | 資訊（通過） | 29 張新／改 PNG：只有標準塊，冇 tEXt／iTXt／zTXt／eXIf／C2PA；內容搜 `c2pa|jumbf|Grok|xAI` 0 命中。HEAD 同 `main` 歷史都冇 JPEG／WebP 原圖。 |
| P1 | 兒童私隱 | 資訊（通過） | 冇收集個人資料、冇 analytics／追蹤碼（`scan_export.sh` 追蹤樣式 0；`git grep` `navigator`／`localStorage`／`cookie`／`user_agent`／`get_unique_id`／`get_locale` 於 scripts 0）。唯一本機儲存係 `user://mgrpg_save.json`（進度數字同任務 ID）。 |
| H1 | 舊分支殘留 | 資訊 | 遠端分支 `feat/mgrpg-m3-art` 仍含 M3 時期 14 張 AI 原圖（C2PA）。`main` 同 PR #3 head 乾淨。只喺公開 repo／mirror 歷史前要處理；刪分支屬改動，未做。 |

---

## 4. 詳細

### 4.1 F1 存檔升級（`scripts/progression/player_progress.gd`、`scripts/app/game_state.gd`）

**做法**：`SAVE_VERSION := 2`；`to_dict()` 加 `"save_version": 2`；`from_dict()` 缺欄當 1（V1 相容）；`load_game()` 用 `JSON.parse_string`（唔係 `str_to_var`），結果唔係 `Dictionary` 就用新進度。

**我嘅實測**（Godot 4.7.2 headless，26 個案例，直接對 head 腳本跑 `JSON.parse_string` → `from_dict`）：

- V1 舊檔（冇 `save_version`）：`follow_level=3`、任務保留，寫出 `save_version=2`。✔
- 新檔 v2：正常。✔
- 頂層係陣列／字串／`null`／空檔／截斷／垃圾字元：`parse_string` 回傳非 Dictionary → 新進度，不 crash。✔
- 惡意樣式：`{"__type":"Object","class":"Node"}`、`"Object(Node,...)"` 字串：只當純字串／被忽略，冇生成物件。✔（`JSON` 解析器唔會產生 Object。）
- 陣列元素混入物件／陣列／null／布林：以 `str()` 轉成字串。✔
- `follow_level`：`"7"`→7、`-50`→0、`1e999`→0（clamp／溢出安全）。✔
- **`int()` 型別錯誤（F1）**：`save_version`、`follow_level`、`composure_max`、`focus_max` 任何一個係 `null`／陣列／物件時，Godot 報 `Invalid call. Nonexistent 'int' constructor.`（`player_progress.gd:55／56／62`），`from_dict` 回傳 `null`，`GameState.progress` 變 `null`，其後 `progress.xxx` 會連鎖出錯／卡死，直到清除瀏覽器網站資料。舊碼已有 `follow_level` 等問題；本 PR 新增 `save_version` 一行令觸發點多一個。
  - **風險評估**：只可由玩家自己改 IndexedDB／檔案或儲存損毀觸發；冇權限提升、冇遠端輸入、冇代碼執行。**低。**
  - **建議修正**：寫一個 `static func _int(v: Variant, def: int) -> int`，只喺 `v is int or v is float or v is String` 時 `int(v)`，否則回 `def`；`from_dict` 全部欄位改用，並加 GUT 案例（`null`／`[]`／`{}`）。可順手 clamp `composure_max`／`focus_max`，並對 `save_version > SAVE_VERSION` 採取明確策略（例如照讀但唔降級）。

### 4.2 F2 掃描器（`tools/scan_export.sh`）

- 精確匹配有效（§2.1）。
- 盲點（舊有，屬 Low）：`URL_RE = https?://[^\s"'<>)\\`]+` 區分大小寫，只認 `http(s)://`。實測往匯出加 `HTTPS://EVIL.EXAMPLE/x`、`wss://evil.example/x`、`//evil.example/x`：head 版同 main 版都**照樣通過**（rc=0）。另外：
  - 允許清單只按「URL 字串」，唔按「出現位置」。理論上有人喺任何 `.gd` 加 `[url]https://bible.storygenerator.work/[/url]` 或第二個 `window.open`（同一網址）掃描器都過。
  - GUT 測試 `test_game_scripts_have_no_shell_open`（`test_ui_qa.gd:74–77`、`:112–130`）只搜 `shell_open`／`meta_clicked`／`[url`，**冇**搜 `window.open`／`JavaScriptBridge`／`LinkButton`／`OS.execute`。
  - URL 拆字串拼接（`"https://" + host`）掃描器睇唔到。
- **建議（低）**：① `URL_RE` 加 `(?i)`、`wss?://`、`ftp://`、`//[a-z0-9.-]+\.[a-z]{2,}/`；② 允許清單分 `CLICKABLE_URLS`（只一個）同 `PASSIVE_URLS`（四個）；③ 掃描 `.gdc` 時對 `window.open`／`JavaScriptBridge`／`shell_open` 字樣計次，限制喺預期次數；④ GUT 補 `window.open`／`JavaScriptBridge` 全 `scripts/` 計次斷言（只許 `ui_kit.gd`）。

### 4.3 F3 PR 描述用詞

PR 描述寫「允許清單以精確匹配列出五個已授權網址（包括工作室網址）」。Jessie 只批 1 個可點外連（22:18 HKT）。其餘四個係引擎註解（2 個）同 OFL 授權純文字（2 個），本身冇被「批准為外連」，只係被掃描器容許出現。建議描述改為「掃描器允許 5 個字串：1 個已批可點外連＋4 個不可點純文字」，並於 `docs/ci/EXPORT-SCAN.md`、`scan_export.sh` 註解同步（`EXPORT-SCAN.md:26–31` 已大致分類清楚，只欠明確用詞）。

### 4.4 匯出、掃描同測試

- 官方 Godot 4.7.2 Web release 由 head 匯出（`--export-release "Web"`）：`index.pck` 2,021,876 bytes；`index.wasm` 39,514,754 bytes（官方引擎，與 M3 相同）。
- `bash tools/scan_export.sh <匯出目錄>`：exit 0；單獨字型 0；`.pck` 內含已裁剪字型；gitleaks（dir）0 發現；解壓 27 個 `.gdc`（PCK 內 27）；允許網址列出上述 5 個；未允許外連 0；密鑰樣式 0；追蹤碼 0。
- GUT：15 個腳本、96／96 測試、1874 斷言全通過（與 PR 描述一致）。
- `export_presets.cfg` `exclude_filter` 仍為 `addons/gut/*, tests/*, tools/*, export/*, docs/*, data/scripture/*`（無改）。

---

## 5. gitleaks（v8.30.1，`.gitleaks.toml` useDefault）

| 範圍 | 指令 | 結果 |
|---|---|---|
| PR commit 範圍 | `gitleaks git --redact --verbose --log-opts="origin/main..HEAD"` | 1 commit，no leaks found |
| 全歷史 | `gitleaks git --redact .` | 11 commits，no leaks found |
| 工作樹 | `gitleaks dir --redact .` | no leaks found |
| Web 匯出目錄 | `scan_export.sh` 內 `gitleaks dir` | no leaks found |
| Canary | 臨時檔放假 `AKIA…`／`ghp_…` | 偵測到 2 個，證明工具有效 |

---

## 6. 必改項／建議

**合併前（條件）**
1. 合併只可由 Jessie 親口批；用 **squash**。Bot 唔 merge。
2. （低）PR 描述改正「五個已授權網址」講法（F3）。

**公開／上架前**
1. （低）F1：`from_dict` 加型別防護＋GUT 案例；`save_version` 未來版本策略。
2. （低，建議）F2：掃描器補協定大小寫／`wss`／協定相對、分開可點同純文字清單；測試補 `window.open`／`JavaScriptBridge`。
3. （資訊）若日後加第二個外連，或面向兒童平台：需 Jessie 重新批准（PR 描述已寫「唔新增外連或新例外」），並改用家長閘＋顯示網域。
4. （資訊）CI 草稿移入 `.github/workflows/` 時再審 action pin SHA、`permissions: contents: read`、`persist-credentials: false`、timeout。
5. （資訊）公開 repo／mirror 歷史前處理 `feat/mgrpg-m3-art` 舊分支（H1）；改寫歷史／刪分支要 Jessie 親口批。

---

## 7. 範圍同方法

- 檢視：`origin/main...HEAD` 全部 93 個檔（程式、場景、資料、工具、測試、文件）；PNG 另做 metadata 同授權對照；字型用 fontTools 讀 name 表。
- 工具：`gh`（已登入）、git、gitleaks 8.30.1、Godot 4.7.2、GUT 9.7.1、Python（fontTools）。測試目錄：`/workspace/mgrpg-c1-sec/`（唔入 repo）。
- 唔做：真機／iPad／瀏覽器實際彈窗測試（未實測 Web 版 `window.open` 喺彈窗阻擋下嘅行為）；美術鐵規（十字架、卡通）人手驗收屬 QA／美術；經文逐字核對；法律意見。
