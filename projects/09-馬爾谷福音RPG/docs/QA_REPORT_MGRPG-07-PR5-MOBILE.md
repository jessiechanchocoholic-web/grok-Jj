# QA 報告：mark-gospel-rpg PR #5（手機最大畫面＋加大字級）——審 head `dd00baac`

- 任務：獨立審核「手機要開到最大畫面，並且字要夠大、睇得清楚，方便青少年用手機玩」
- **判定：PASS（有條件）——冇阻擋問題。** 條件同需記錄事項見下方「非阻擋」。
- PR：https://github.com/jessiechanchocoholic-web/mark-gospel-rpg/pull/5 （審查時 **OPEN**、`mergeable=true`、`mergeable_state=clean`。獨立核對後已於 2026-12-03 **08:08 HKT** squash-merge 為 `56618a461553815977e87f1478a0eca17e45f30d`；tree 與已審 head `dd00baac` 完全相同。判定同實測數字不變。）
- 審查 head：`dd00baac7863a74dcd635eabd73de18b1ba6cfaf`（單一 commit，2026-12-02 23:37:18Z ＝ **2026-12-03 07:37 HKT**，「feat(MGRPG): 手機版面貼邊並放大字級，方便直向／橫向遊玩」）
- 對照 base：`origin/main` `c8e99ac7ad4c9122a481c64e12f36358ffc2d9f9`（`c8e99ac7` 係 `dd00baac` 嘅祖先）
- PR 規模（獨立用 GitHub API 核對，唔單信轉達）：1 commit、**41 files**、+1001／−94
- 審查時間：2026-12-03 **07:41–07:58 HKT**（UTC+8）
- 審查者：QA Bot（只讀；冇 merge、冇部署、冇改試玩站、冇 push、冇開 grok-Jj PR、冇發 PR review 評論、冇問 Jessie、冇扣 Credits、無關動畫）
- **驗證環境：只用咗 headless Chromium 視口模擬，冇真機（冇真 iPhone／Android／iPad Safari）。** 開發提供嘅 `docs/screenshots/mobile-layout/` 同樣係視口模擬（Godot 視窗改尺寸），唔係真機，亦唔係 Web 殼。

## 總結

| # | 驗收項 | 結果 |
|---|--------|------|
| S1 | 直向／橫向盡量填滿瀏覽器可見範圍（頂欄貼頂、對話貼底）；唔靠 pinch 放大 | **PASS**（見實測；餘下風險見 N6） |
| S2 | 正文至少約 18–20 CSS 像素；對話／經文可再大；按鈕至少約 44×44 邏輯點；「標準／大字」用得，預設「標準」已夠清楚 | **PASS（有條件）**（正文達標；部份直向「字級」掣實測約 40–41 CSS px，略低於 44，見 N3） |
| S3 | 標題頁直向提示「手機建議橫向，畫面會更大」唔阻擋開始 | **PASS** |
| S4 | iPad Safari UA 同桌面鍵盤（方向鍵／空白／確定）、輕觸移動同輕觸互動保持用得 | **PASS（有條件）**（觸控移動／互動、方向鍵選單同空白繼續已實機核對；WASD 見 N5，屬舊帳、非本 PR 引入） |
| S5 | 經文仍須逐字思高；苦像／卡通不似真人鐵規 | **PASS**（本 PR 冇改關卡劇情／經文檔；抽查畫面為像素卡通，冇空十字架、唔似真人） |
| S6 | 獨立 `git diff --stat`／檔名範圍 | **PASS**（改動限於介面、網頁殼、字型補字、測試同截圖，另加共用探索 HUD 錨點；冇關卡腳本／經文資料） |
| S7 | Godot 4.7.2 headless GUT、Web 匯出、`scan_export.sh`（獨立重跑） | **PASS**（18 scripts，122／122，2520 asserts；export 0；scan 0） |

---

## 獨立確認嘅 PR 狀態

- 狀態：**OPEN**、非 draft。
- `mergeable=true`，`mergeStateStatus=CLEAN`。
- Head／base SHA 同任務書完全一致。
- 1 個 commit，41 個檔，+1001／−94。
- 本審 checkout 喺 `/workspace/mgrpg-pr5-qa/repo`，`git rev-parse HEAD` = `dd00baac7863a74dcd635eabd73de18b1ba6cfaf`。

## Diff 範圍（獨立 `git diff --stat`／檔名，唔單信開發或 PM）

41 個檔全部屬於以下類型：

- 網頁殼：新增 `html/mgrpg_shell.html`；`export_presets.cfg` 改為使用呢個 custom shell
- 字型補字：`assets/fonts/mgrpg_ui_tc_subset.ttf`（SHA-256 `1f26d8fe0784895a097d93051bb12a5ed6152697f90d426519643387865a39c6`，同 ASSET-LIST「裁剪後」欄一致）；`LICENSES/ASSET-LIST.csv` 同步（見 N7）
- 介面：`scripts/ui/ui_kit.gd`、`title.gd`、`hub.gd`、`about.gd`、`dialogue_box.gd`、`battle_view.gd`
- 共用探索基底（唔係某一關劇情）：`scripts/levels/explore_level.gd`（HUD 改錨點貼頂、對話貼底、背景 COVER、可走範圍跟設計地圖、服事進度條改錨點）。**冇**改 `scripts/levels/level*.gd`、`scenes/levels/*` 或任何經文／資料檔
- 測試：新增 `tests/content/test_mobile_layout.gd`（9 項，GUT 全過）；`tests/content/test_ui_qa.gd` 放寬 `JavaScriptBridge.eval` 次數（全螢幕檢查）
- 開發截圖同 runner：`docs/screenshots/mobile-layout/*`（25 張）、`tools/qa/shot_mobile_runner.gd`、`ShotMobile.tscn`

結論：改動範圍同「介面、網頁殼、字型補字、測試同截圖」相符；唯一關卡相關檔係共用 `explore_level.gd` 嘅版面／行走範圍，抽查 diff 冇改任務文字或經文。

---

## 驗證方法（明確：冇真機）

1. `gh` 以 `jessiechanchocoholic-web` 讀 PR metadata／commits／mergeability。
2. 由現有 clone worktree checkout 指定 head；`git diff c8e99ac7..HEAD`。
3. Godot **4.7.2.stable.official.ed1daf0bf** headless：`--import`、`addons/gut/gut_cmdln.gd -gexit`、`--export-release "Web"`、`bash tools/scan_export.sh`。日誌：`/workspace/mgrpg-pr5-qa/logs/`。
4. 本機 `python3 -m http.server` 開匯出目錄；Playwright headless Chromium（SwiftShader，WebGL 2.0）。視口（deviceScaleFactor=1）：
   - iPhone 直向 390×844、橫向 844×390（iPhone Safari 18 UA，`hasTouch`）
   - Android 直向 412×915、橫向 915×412（Pixel 7 Chrome UA，`hasTouch`）
   - iPad 1024×768（iPad Safari 18 UA，`hasTouch`）
   - 桌面 1280×800（鍵盤＋滑鼠）
5. 量 viewport meta、`user-scalable=no`、`maximum-scale=1.0`、`viewport-fit=cover`、`touch-action: none`、canvas 是否填滿 `innerWidth`／`innerHeight`、ctrl+滾輪同雙指 pinch 之後 `visualViewport.scale` 有冇變。
6. 目視開發截圖同本審自己嘅截圖（`/workspace/mgrpg-pr5-qa/shots/`），用像素量按鈕金邊高度（1 CSS px＝1 截圖像素，因 dpr=1）。
7. 標題頁切換「標準／大字」、直向提示、進入章節／序章／關 1，輕觸移動／互動，方向鍵同空白鍵。
8. **盒上冇 adb／真機。本報告所有「實測」都係視口模擬，唔係真 Safari／Chrome 真機，亦冇量過瀏覽器網址列或劉海 safe-area 真實佔位。**

---

## 指定驗收

### 1）填滿可見範圍；頂欄貼頂、對話貼底；唔靠 pinch — PASS

網頁殼 `html/mgrpg_shell.html`（已寫入匯出 `index.html`）：

- `<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">`
- `apple-mobile-web-app-capable`／`mobile-web-app-capable`、`theme-color="#2b1e14"`
- `html, body { height: 100%; height: 100dvh; overflow: hidden; touch-action: none; padding: env(safe-area-inset-*); }`
- `#canvas { width: 100%; height: 100%; display: block; }`
- `project.godot`：`window/stretch/mode="canvas_items"`、`aspect="expand"`（1280×800 設計）

六個視口全部：`canvas` 嘅 `getBoundingClientRect` 同 `innerWidth`×`innerHeight` 一致（例如 iPhone 直向 390×844，leftover 0）、`fills=true`。ctrl+滾輪同雙指 pinch 之後 `visualViewport.scale` 維持 1，頁面冇被放大。

實機畫面（本審截圖，唔單信開發圖）：

- 標題頁背景 `STRETCH_KEEP_ASPECT_COVERED`，直向／橫向都舖滿，冇大塊黑邊。
- 探索：頂欄（關卡名、目標、跟隨程度、章節）錨喺頂；對話框錨喺底、左右貼邊。見 `iphone-landscape-31-after-dismiss.png`、`iphone-portrait-32-after-space.png`、`desktop-31-hub.png`（檔名雖寫 hub，實際係序章探索畫面）。
- 戰鬥（開發圖，本審亦對過 `battle_view.gd` 錨點）：頂資訊貼頂、指令列貼底。

「全螢幕」掣：程式寫明 Android／桌面先顯示、iOS 隱藏。本審喺同一個 Chromium 頁面執行與遊戲相同嘅偵測式，**Android／桌面 `shouldShow=true`（`requestFullscreen` 存在）**，但 Web 匯出標題頁 **實際冇出現「全螢幕」掣**（見 N4）。即使冇呢個掣，畫布已經填滿瀏覽器可見區；真機網址列遮擋唔能喺本審環境覆核。

### 2）字級同按鈕；「標準／大字」；預設已清楚 — PASS（有條件）

`UiKit.type_mode` 預設 `"standard"`，`target_body_css()` 為 20（大字 24）。`ui_scale()` 令細螢幕放大，桌面唔細過設計 24。`type_size_button()` 標籤顯示當前模式（「字級：標準」／「字級：大字」），切換後 `change_scene_to_file` 重建畫面，**唔寫入存檔**。

**預設「標準」實測（Web，dpr=1，本審截圖金邊高度）：**

| 視口 | 正文（設計目標／觀察） | 「輕觸開始」掣（CSS px） | 「字級：標準」掣（CSS px） |
|------|------------------------|--------------------------|----------------------------|
| iPhone 直向 390×844 | 目標約 20；字墨高度約 21，目視清楚 | **45×377** | **41×372**（略低於 44） |
| iPhone 橫向 844×390 | 目標約 20–20.5；目視清楚，標題句唔使斷「福音」 | **58×634** | **44×634** |
| Android 直向 412×915 | 同直向 iPhone 級，目視清楚 | 約 **45** | 約 **40**（略低於 44） |
| Android 橫向 915×412 | 目視清楚 | **57×633** | **44×633** |
| iPad 1024×768 | 目標約 20；目視清楚 | **55×624** | **44×624** |
| 桌面 1280×800 | 設計維持 24／28 CSS；目視大於手機標準 | **66×748** | **53–54×748** |

對話／經文用字級 28（`dialogue_box.gd`），理論上手機約 23–24 CSS px，大於正文；本審橫向關 1／序章對話目視清晰，字墨約 22 px，符合「可再大」。

**「標準／大字」用得：** iPhone 直向、Android 直向、iPhone 橫向、桌面切換後標籤變「字級：大字」，手機上標題／正文目視明顯變大（例如 iPhone／Android 橫向／直向標題字墨約 46→56）。桌面大字**標籤會改，但視覺字級唔變**（`ui_scale` 喺 screen_scale≈1 時封頂 1，正文已係 24 CSS，符合開發「桌面保持原本 24／28」）。見 N8。

預設「標準」喺各測試視口已可閱讀，符合「已要夠清楚」。直向大字時標題面板更擠，斷行更頻（見 N2），但仍然可讀，而且唔阻擋「輕觸開始」。

### 3）直向提示唔阻擋開始 — PASS

- 文案精確為「手機建議橫向，畫面會更大」；`PortraitHint` 嘅 `mouse_filter = MOUSE_FILTER_IGNORE`；只喺直向顯示。
- iPhone／Android 直向標題頂部見到提示，**冇蓋住**「輕觸開始」。
- 本審 iPhone 直向 390×844：喺提示仍然顯示嘅情況下，用 Enter 啟動已聚焦嘅「輕觸開始」，成功進入選單（`iphone-portrait-31-after-enter.png`：可見「由序章開始」「關於本遊戲」「字級：標準」，提示仍喺頂）。之後可進入序章（`iphone-portrait-32-after-space.png`）。
- iPhone 橫向、iPad、桌面：提示正確隱藏；「輕觸開始」可進入選單（繼續／由序章／關於）。

### 4）iPad UA、桌面鍵盤、輕觸移動／互動 — PASS（有條件）

- iPad 1024×768 Safari UA：標題「輕觸開始」可用，完整選單四個掣都見得到（`ipad-21-menu.png`）。冇顯示「全螢幕」（符合 iOS 隱藏邏輯）。
- 輕觸移動：iPhone 橫向進入關 1、關閉開場對話後，輕觸地圖，主角由會堂門外行入門口（`iphone-landscape-31-after-dismiss.png` → `32-after-touch-move.png`）。
- 輕觸互動：再輕觸「會堂老人」附近，主角行返去對象旁邊（`33-after-interact.png`）。章節選單輕觸「關 1」亦可進入關卡。
- 桌面鍵盤：方向鍵可喺標題選單移動焦點（「關於本遊戲」會高亮）；空白鍵可確認（打開「關於本遊戲」；喺探索對話可推進到下一句「鍵盤可用方向鍵同確定鍵。」）。點擊地面移動嘅程式路徑同先前版本一樣（`explore_level.gd` 嘅 `_on_map_input` 本 PR 只改行走夾限，冇拆掉）。
- WASD：見 N5。本 PR 冇改 `project.godot` 輸入映射，亦冇改 `Input.get_vector("ui_left", …)` 呢行。

對話開住時（`busy`）角色唔會行，呢個係舊行為；量度移動前要先關對話。

### 5）思高經文同苦像鐵規 — PASS

- `git diff --name-only`：冇 `level*.gd`、冇章節資料、冇經文檔。本 PR 唔應該、亦冇改過逐字思高文本。
- 抽查本審畫面用嘅開場旁白同關 1 導入句（「你扮演嘅係虛構嘅跟隨者…」「你跟一行人來到葛法翁。今日係安息日。」）屬既有原創／旁白，唔係新掛出處嘅經文改動。
- 美術：本 PR 冇新角色／地圖 PNG。目視開發戰鬥圖同本審探索／標題／關於畫面：像素卡通，耶穌（開發戰鬥橫向圖）同村民唔似真人寫實或 AI 寫實臉；**未見到十字架或空十字架**。

---

## 獨立測試數字

- GUT（Godot 4.7.2，`gut_exit=0`）：**18 scripts**（PR #4 當時 17；新增 `test_mobile_layout.gd` 9／9）、**122／122** 通過、**2520** asserts、約 25.9 秒。日誌：`/workspace/mgrpg-pr5-qa/logs/gut.log`。
- `--export-release Web`：`export_exit=0`；`index.wasm` 約 38 MB，`index.pck` 約 2.5 MB。匯出 `index.html` 已含上述 viewport meta。
- `tools/scan_export.sh`：`scan_exit=0`。可點外連仍只有已批 `https://bible.storygenerator.work/`；gitleaks 冇密鑰。掃描器報告 `JavaScriptBridge` 出現 1 次（預期 1）；源碼 `ui_kit.gd` 實際有 5 處 `JavaScriptBridge.eval`（1 個 window.open + 4 個全螢幕偵測／請求，全部係寫死字面值、冇字串拼接）。掃描通過，但計數方式可能只按編譯單位統計，見剩餘風險。
- 本審六個視口啟動皆：console 有 `Godot Engine v4.7.2` 同 `OpenGL ES 3.0 (WebGL 2.0)`，**冇 `pageerror`、冇 console error**。

---

## 非阻擋觀察

- **N1 橫向名牌被對話切到（開發已報，本審獨立確認）。** iPhone 橫向關 1 開場對話仍然打開時，「會堂老人」名牌被底欄切去下半（本審 `iphone-landscape-25-after-touch-interact.png`，同開發 `02-iphone-landscape-explore-dialogue.png`）。關對話之後名牌完整（`31-after-dismiss.png`）。可玩，但橫向對話期間認人稍難。唔阻擋。
- **N2 直向可能喺詞中間斷行（開發已報，本審獨立確認）。** 例：iPhone 直向標題「並非馬爾谷福／音所載人物」「禁用網站資／料會令存檔失效」；章節選單開發圖「（已完／成）」；序章直向目標同對話亦有「搬／魚」、「並非馬／爾谷福音」。原因係 `AUTOWRAP_WORD_SMART` 對無空格中文唔穩。大字直向更擠。可讀，唔阻擋。
- **N3 部份直向按鈕實測略低於 44 CSS px。** 「輕觸開始」同橫向／桌面掣達標（45–66）。iPhone／Android 直向「字級：標準」金邊高度約 40–41 CSS px，略低於「約 44」；關 1 橫向對話「繼續」約 43。標「約」同可點範圍仍然夠用，當條件記錄，唔當阻擋。
- **N4 Web 版「全螢幕」掣喺 Android／桌面未出現。** 偵測 JS 喺本審 Chromium 回傳應該顯示，但標題頁只有「輕觸開始」同「字級」。懷疑 `JavaScriptBridge.eval` 回傳值未當成 `true`（`can_use_fullscreen_button` 要求 `raw == true or str(raw) == "true"`）。畫布已填滿可見區；真機隱藏瀏覽器 chrome 嘅途徑因而缺咗。屬功能缺口，但以「可見範圍填滿」計唔阻擋。開發 Godot 截圖因為唔係 Web 特徵，連「iPhone」視口都畫咗全螢幕掣，唔代表 Web 實況。
- **N5 WASD。** `project.godot` 冇自訂 `[input]`；探索只用預設 `ui_left/right/up/down`（一般係方向鍵）。遊戲內提示只寫「鍵盤可用方向鍵同確定鍵。」，冇提 WASD。源碼註解（早於本 PR 已存在）寫「方向鍵／WASD」。本審確認方向鍵（選單焦點）同空白／確定（推進對話、開關於）可用；**冇喺已關閉對話嘅探索畫面觀察到 WASD 令角色移動。** 呢個係舊帳，唔係 PR #5 引入，亦唔推翻「方向鍵／輕觸冇回退」。
- **N6 真機未測。** iOS Safari 有時會忽略 `user-scalable=no`；劉海／Home 指示條、真實網址列高度、橫向瀏覽器 chrome，本審無法覆核。殼已預留 `viewport-fit=cover` 同 `safe-area-inset`。
- **N7 ASSET-LIST 源檔 SHA 欄疑似筆誤。** 裁剪後檔案 SHA-256 同實際 `mgrpg_ui_tc_subset.ttf` 一致（`1f26d8fe…`）；但「源檔 SHA-256」而家寫成同一個值（舊版源檔係 `864727d2…`）。cmap 1239，同表一致；必要中文（標準、大字、橫向、全螢幕等）都喺字型入面。文件問題，唔阻擋。
- **N8 桌面「大字」唔放大。** 標籤會變，字級維持 24／28。合理，但玩家可能以為掣壞咗。
- **N9 直向大字／橫向大字嘅擠迫。** iPhone 橫向大字時，「字級：大字」掣靠近或略被面板底切（`iphone-landscape-03-after-type-toggle.png`）。直向序章頂欄目標換行後同「跟隨程度」視覺重疊（`iphone-portrait-32-after-space.png`）。唔阻擋開始同閱讀主對話。
- **N10 網頁殼後備英文。** `Your browser does not support the canvas tag.`／`JavaScript` 同失敗提示沿用 Godot 殼英文，遊戲進行中唔會見到。唔算新介面英文回退。

開發自報嘅三項剩餘（名牌被切、直向斷行、截圖非真機）全部屬實，本審獨立核過；均列為非阻擋。

---

## 剩餘風險

- 真機 Safari／Chrome 嘅 pinch、網址列、safe-area、加入主畫面，未測。
- Web「全螢幕」掣可能喺真 Android／桌面一樣唔出現（N4）。
- 直向頂欄擠迫同橫向對話切名牌，青少年用直向／橫向玩時體驗未盡完美，但主文字同主要掣仍然清楚。
- 掃描器對新增 `JavaScriptBridge.eval` 次數可能唔敏感；呢啲呼叫都係字面值，本審已讀源碼。

---

## 未測／範圍外

- 冇真 iPhone、Android、iPad Safari。
- 冇完整重跑 C2 全關劇情（本 PR 唔改關卡腳本）；只抽探索、標題、關於、戰鬥版面同控制。
- 冇部署、冇改試玩網址、冇 merge、冇 PR 評論。
- 唔建議喺呢份報告入面做 merge 或部署決定。

## 證據位置

- 本審截圖：`/workspace/mgrpg-pr5-qa/shots/`（六視口標題標準、大字切換、選單、序章／關 1、觸控移動前後等）
- 開發截圖（視口模擬）：`docs/screenshots/mobile-layout/`（iPhone 390×844／844×390、Android 直向 412×915、iPad 1024×768、桌面 1280×800；**冇** Android 橫向圖，本審已自補）
- 日誌：`/workspace/mgrpg-pr5-qa/logs/gut.log`、`export.log`、`scan.log`、`title-pass.json`、`interact.json`


## SSOT 提交說明（判定不變）

審查時 PR #5 為 OPEN。其後獨立用 gh／git 核對：已 squash-merge 為 `56618a461553815977e87f1478a0eca17e45f30d`（單一 parent `c8e99ac7`；tree `78dd951650797c9aaf316fe3363177831d5223a5` 與已審 head `dd00baac7863a74dcd635eabd73de18b1ba6cfaf` 完全相同）。**QA 判定維持 PASS（有條件），冇阻擋問題；實測數字同 N1–N10 不變。** 驗證方法仍然係只用視口模擬、冇真機。本檔寫入 grok-Jj 分支 `docs/MGRPG-07-qa-pr5-mobile-20261203`；**唔改** `docs/ssot/DECISIONS.md`。請專案經理 Bot squash merge 本 SSOT PR。QA Bot 唔會自行 merge、唔部署、唔改試玩站、唔喺遊戲 repo 留言。
