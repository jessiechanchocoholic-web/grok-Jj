# MGRPG-M3 安全審查：私人 repo `mark-gospel-rpg` PR #2（正式像素美術）

- **任務 ID**：MGRPG-M3（專案 09 馬爾谷福音 RPG）
- **審查者**：安全 Bot ｜ **日期**：2026-12-02（HKT）｜ **狀態**：審查完成；同日 22:08 HKT 起補入 Grok Imagine 條款核對（只讀，冇 merge、冇改設定、冇 push main、冇改寫歷史、冇 force push）
- **對象**：https://github.com/jessiechanchocoholic-web/mark-gospel-rpg/pull/2（分支 `feat/mgrpg-m3-art`，OPEN，可合併）
- **審查 head SHA（初審）**：`f2dbf4cc9e802005d05fb101ca2016da879a0da0`。
- **重審 head SHA**：`e087c75de48f2fcab4d92fc436be28fc809a783d`（2026-12-02 22:44 HKT 用 `gh pr view` 確認；見 §9）。之後如有新 commit，本審查失效，要重審。
- **base**：`main`＝`6b5e19031181169f1b9e36835da52246c61c30e9`（已核對）。
- **PR #1**：已於 2026-12-02 20:10 HKT merge（`mergedAt` 11:10:28Z），merge commit 即而家嘅 `main`；內容 head `8817386`。PR #2 已 merge 過 `origin/main`（`1c56f0f`），所以 base 已包含 M2 原型。
- **提問渠道**：必改項同歷史清理只經專案經理 Bot 向 Jessie 提出。**唔係法律意見。**

---

## 0. 總結論：**有條件通過**

| 等級 | 數量 |
|---|---|
| 高 | 0 |
| 中 | 1（合併方式：普通 merge 會把已刪嘅 AI 原圖寫入 `main` 歷史） |
| 低 | 2（Grok 署名未寫工具名；ASSET-LIST 寫本機路徑／介面框標成「AI 生成」） |
| 資訊 | 其餘 |

HEAD 工作樹已冇 `art-src/`；遊戲成品 PNG 已重新輸出，冇 C2PA／EXIF／prompt／密鑰。gitleaks 零發現；再匯出同 `scan_export.sh` 通過；遊戲碼仍 0 個 `shell_open`／HTTP／WebSocket／JavaScriptBridge；`.github` 仍然唔存在；`.gitleaks.toml` 同 export 排除規則相對 `main` **無改**。抽睇畫面同歷史原圖：像素卡通、未見十字架、未見寫實真人。

**條件**：合併 PR #2 須用 **squash merge**，以免 `4ebd520` 嘅 14 張 AI 原圖（連 C2PA）進入 `main` 歷史。公開 repo 或把 git 歷史带到 `mark-gospel-rpg-web` 之前，要另作歷史清理評估。**改寫歷史／force push 必須 Jessie 親口批；本審查只評估，冇做。** 公開發佈前必須依 Brand Guidelines 喺發佈位置清晰顯示「Created with Grok」（見 §8）。

**Jessie 決定（2026-12-02 22:04 HKT，經專案經理 Bot 轉達，已核對）**：AI 工具用 Grok Imagine；PR #2 用 squash merge；歷史清理暫時唔做。本 SSOT PR 仍要 Jessie 親自批准先 merge。

---

## 1. 發現一覽

| # | 範疇 | 等級 | 一句講晒 |
|---|---|---|---|
| S1 | gitleaks | 資訊（通過） | PR 範圍、全歷史（7 個 commit）、工作目錄、以及由 `4ebd520` 抽出嘅 14 張原圖，皆 **no leaks found**。 |
| S2 | 現用圖 metadata | 資訊（通過） | 51 張 `assets/art/*.png` 同 11 張 m3 截圖只有標準 PNG 塊（IHDR／IDAT／IEND／PLTE／tRNS），冇 EXIF、tEXt／iTXt、C2PA、prompt、路徑、帳戶。 |
| S3 | 歷史原圖 metadata | 資訊（見 H1） | 14 張 JPEG **全部**有 C2PA（`Grok Imagine`／`SpaceXAI`／`trainedAlgorithmicMedia`）。未見 prompt、API key、本機路徑、帳戶名。 |
| E1 | 匯出掃描 | 資訊（通過） | `scan_export.sh` exit 0；單獨字型 0；22 個 `.gdc` 已解壓；允許網址只有官方／OFL 純文字；`.pck` 冇 addons／tests／tools／`art-src`。 |
| E2 | 成品體積 | 資訊 | `export/web` 約 40 MiB，其中官方 `index.wasm` 37.7 MiB（已知）、`index.pck` 1.1 MiB。合理。 |
| T1 | `build_art.py` | 資訊（通過） | 只用 Pillow／numpy／scipy 做本機處理；冇網絡、subprocess、`shell=True`、eval、刪檔。環境變數只有 `MGRPG_ART_SRC`（輸入目錄）。`tools/` 已排除，唔入成品。 |
| T2 | `shot_m3.mjs` | 資訊 | Playwright 開本機 `http://127.0.0.1:8060` 截圖；硬編碼本機 Chrome 路徑；repo 內冇 `package.json`。只開發機用，已排除。 |
| C1 | `.github`／設定 | 資訊（通過） | repo 仍然冇 `.github/`。`.gitleaks.toml`、`export_presets.cfg` 相對 `main` 無改（排除仍係 `addons/gut/*, tests/*, tools/*, export/*, docs/*, data/scripture/*`）。`.gitignore` 只加咗 `art-src/`。 |
| C2 | 遊戲碼出站 | 資訊（通過） | `scripts／scenes／data／project.godot`：**0** 個 `OS.shell_open`／`HTTPRequest`／`WebSocket`／`JavaScriptBridge`。 |
| L1 | ASSET-LIST 對應 | 資訊（通過） | `assets/art` 51 張 PNG **全部列出**，SHA-256 前 16 位 **全部相符**。冇 Kenney。冇漏列遊戲美術檔。 |
| L2 | AI 條款／署名 | **已修復（重審 e087c75）** | 片尾同「關於本遊戲」已清晰顯示「Created with Grok by 聖經故事插圖動畫工作室」，並分行保留「AI 生成」。詳見 §8、§9。純 AI 輸出版權未必受保護（對應 MGRPG-08）此點仍成立。 |
| L3 | ASSET-LIST 用詞／路徑 | **低** | 來源欄寫箱內路徑 `/workspace/mgrpg/art-src-ai/`；介面框其實係腳本繪製，卻標「AI 生成（程式繪製）」。`docs/screenshots/m3` 未列入（遊戲截圖，可接受）。 |
| A1 | 畫面鐵規抽睇 | 資訊 | 標題、序章、會堂、戰鬥、西滿家、傍晚門前、片尾，以及歷史角色表：皆像素卡通，**未見十字架**，**未見寫實／真人樣**。邪魔為抽象紫影。 |
| H1 | git 歷史仍有 AI 原圖 | **中** | 見 §6。HEAD 已刪，但 `4ebd520`／`1c56f0f` 仍可取出約 4.1 MiB、14 張 JPEG。普通 merge 會寫入 `main` 歷史。 |

---

## 2. 詳細

### 2.1 密鑰同圖片 metadata（S1–S3）

- 工具：gitleaks v8.30.1。`origin/main..HEAD`（工具報 2 個有文字 diff 嘅 commit）、`--all`（7 commits）、`gitleaks dir .`、另對抽出嘅原圖目錄再掃，全部 0 發現。
- 現用 PNG：逐張解析 PNG 塊同 PIL info，冇 tEXt／iTXt／zTXt／eXIf／C2PA。`build_art.py` 用 Pillow 重新存檔，已剝走原圖嘅 C2PA。
- 歷史 JPEG（只由 `git show 4ebd520:...` 讀到暫存目錄核對，冇寫回 repo）：每張 JPEG APP11 有 JUMBF／C2PA，內容為 `softwareAgent: Grok Imagine`、組織 `SpaceXAI`、`digitalSourceType: trainedAlgorithmicMedia`、簽署 `c2pa-ephemeral-ca.local`。**冇**發現 prompt、API key、電郵、帳戶名、`/home/`／`/workspace/` 路徑。gitleaks 對呢批檔亦 0 發現。

### 2.2 匯出（E1–E2）

用官方 Godot 4.7.2（先前已核 SHA-512）由 head 做 Web release：

- 單獨 `.ttf/.otf/.woff`＝0。
- `index.pck` 174 個檔：冇 `addons/`、`tests/`、`tools/`、`docs/`、`data/scripture/`、`art-src/`。
- `scan_export.sh` exit 0；解壓 22 個 `.gdc`；允許網址仍只係 Godot／MDN 註解同 OFL／Adobe 純文字。
- 體積：`index.wasm` 39,514,754 bytes（官方引擎，已知）、`index.pck` 1,139,188 bytes、合計約 40 MiB。同 M2 同一級，合理。

### 2.3 開發腳本（T1–T2）

`tools/art/build_art.py`（207 行）：註解寫明「只用 Pillow + numpy + scipy；冇網絡」。代碼核對：冇 `urllib`／`requests`／`http`／`socket`；冇 `subprocess`、`os.system`、`shell=True`、`eval`／`exec`；唔刪檔，只寫入 `assets/art/` 硬編碼相對路徑。讀 `os.environ.get("MGRPG_ART_SRC", "/workspace/mgrpg/art-src-ai")` 作為原圖目錄（唔係密鑰）。表名寫死，冇路徑穿越。本盒套件版本：Pillow 13.0.0、numpy 2.5.5、scipy 1.18.1（repo **冇** pin `requirements.txt`）。

`tools/qa/shot_m3.mjs`：`playwright-core` 開本機 `127.0.0.1:8060`，截圖寫到 `/workspace/mgrpg-shots/m3/`；Chrome 路徑用 `HOME`。唔呼叫外部 API。repo 內冇 Node 依賴清單，屬箱內作業腳本。

兩者都喺 `tools/`，`exclude_filter` 已排除；`tools/.gdignore` 係空檔，但排除規則仍然有效（實測）。

### 2.4 設定同遊戲碼（C1–C2）

- 冇 `.github/`。`.gitleaks.toml` 仍係 `useDefault = true`、冇 allowlist。`export_presets.cfg` 同 `main` 一致。`.gitignore` 新增 `art-src/`，有助防止再提交原圖。
- 遊戲碼出站 API 搜尋為 0。關於頁仍以純文字顯示 OFL 全文（M2 第四審狀態維持）。

### 2.5 授權同畫面（L1–L3、A1）

- 51／51 遊戲美術 PNG 已列，hash 相符。**冇用 Kenney 或其他 CC0 素材。** 6 個介面框來源係 `build_art.py` 程式繪製（應標「自製／程式繪製」，唔好同 GenerateImage 混為一談）。
- 最後一行登記箱內 14 張原圖「唔入 repo」，並自行註明 `4ebd520` 仍在歷史。來源寫絕對路徑 `/workspace/mgrpg/...`，唔適合作為對外授權表（建議改為「箱內工作目錄，唔入 git」）。
- `docs/screenshots/m3`（11 張）係遊戲截圖，未列入，可接受。
- MGRPG-08：已能確認工具為 Grok Imagine（C2PA）。遊戲內有「AI 生成」標示（關於頁同片尾製作名單），但未寫 Grok／xAI。建議公開前補一句。唔好聲稱獨家版權。
- 「部分以 art-mockups 基底圖作風格參考」：mockup 在箱內 `/workspace/mgrpg/art-mockups/`，**唔喺呢個 git repo**。本次未把 mockup 當第三方素材入包。若日後公開流程，應記明 mockup 自身來源。
- 抽睇（只記觀察，唔當全面美術驗收）：所見畫面同歷史角色表均為 16-bit 像素卡通，五官簡化，冇相片／寫實真人；抽睇畫面**未見任何十字形**（因而未觸發「必須有苦像」條款）。邪魔為抽象紫影。

---

## 3. 必改項

**合併 PR #2 前：**
1. **（中，合併方式）** 用 **squash merge**，令 `main` 歷史**唔出現** `art-src/ai/*.jpg`。Jessie 已於 2026-12-02 22:04 HKT（經專案經理 Bot 轉達）批准 squash。普通 merge 仍會把原圖寫入預設分支歷史，唔好用。

**公開發佈／把 git 歷史帶到公開地方之前：**
1. **（公開前必改，重審 e087c75 已做）** 片尾同「關於本遊戲」已顯示 **「Created with Grok by 聖經故事插圖動畫工作室」**，並保留「AI 生成」披露。此項關閉。
2. 公開成品 repo `mark-gospel-rpg-web` **只可放已批 export**，唔好把 `mark-gospel-rpg` 連歷史 mirror 過去。
3. 若要把私人遊戲 repo 改公開，或任何會暴露完整 git 物件嘅動作：先做歷史清理（見 §6），**要 Jessie 親口批**。Jessie 已於 22:04 決定歷史清理暫時唔做（repo 仍 private 嘅前提下）。
4. **建議（低）**：ASSET-LIST 去掉本機絕對路徑，介面框改標「程式繪製」。

合併仍然只可由 **Jessie 以自己嘅話批准**（squash 已獲親口批；實際按掣仍須按其指示）。

---

## 6. git 歷史入面嘅 AI 原圖（只評估，唔清理）

### 6.1 有啲乜、喺邊

| 項目 | 內容 |
|---|---|
| 路徑 | `art-src/ai/*.jpg`（另有空嘅 `art-src/.gdignore`） |
| 數量／體積 | **14 張 JPEG，合共約 4.1 MiB** |
| 加入 | `4ebd52067e33c3c460f82b02c2ebd1dba1474f6b`（2026-12-02 20:24 HKT，開發 Bot） |
| 仍存在於樹 | `1c56f0fa4b9f3436d250ac01bfdefa4d1c2b9ed2`（merge `origin/main` 進本分支；檔案無改但樹仍有） |
| 從工作樹刪除 | `f2dbf4cc9e802005d05fb101ca2016da879a0da0`（本 PR head） |
| 現時 `main` | **樹入面冇**；`4ebd520` **唔係** `main` 嘅祖先。而家只喺 `feat/mgrpg-m3-art`／本 PR 引用。 |

檔案同大小（bytes）：`battle_bg.jpg` 324086、`game_icon.jpg` 305887、`map_door_evening.jpg` 417419、`map_prologue.jpg` 507515、`map_simons_house.jpg` 473012、`map_synagogue.jpg` 446215、`sheet_battle.jpg` 191769、`sheet_door.jpg` 234004、`sheet_house.jpg` 182646、`sheet_icons.jpg` 147494、`sheet_objects.jpg` 170464、`sheet_prologue.jpg` 208128、`sheet_synagogue.jpg` 220274、`title_bg.jpg` 275622。

### 6.2 內容風險

- **密鑰／prompt／帳戶／路徑**：檢查後未見。C2PA 只标明產生工具（Grok Imagine／xAI），屬出處資訊，唔係秘密。
- **畫面**：抽睇角色表仍係像素卡通，唔似真人。未見十字架。
- **授權**：同成品一樣係 AI 生成圖；C2PA 反而有助證明來源。風險主要係**高解像原圖／角色表**可被還原，而唔係私隱外洩。

### 6.3 若公開會點

- **而家**：repo **private**；成品 `mark-gospel-rpg-web` 若只放 export，**唔會**自動帶住呢段歷史。
- **普通 merge 本 PR 到 `main`**：`4ebd520` 成為 `main` 歷史一部分。之後任何人 clone 私人（或將來得公開嘅）repo，都可以 `git show 4ebd520:art-src/ai/…` 取回原圖。
- **Squash merge**：新 commit 用 PR **最終樹**（冇 `art-src/`），`main` **唔會**含呢啲 blob。但 GitHub 仍會保留 `refs/pull/2/head` 等 PR 引用，直到（而且未必會）被垃圾回收；分支 `feat/mgrpg-m3-art` 一日存在，原圖一日撈得到。私人狀況下可接受；**改公開前仍要另計**。
- **誤把成個遊戲 repo（連 `.git`）推去公開成品庫**：會洩漏。只複製 `export/web/` 就唔會。

### 6.4 建議（唔即刻清）

評級：**公開前清**（唔使「即刻清」，因為冇密鑰、repo 仍 private、HEAD 已刪；但**唔好用普通 merge**）。

若 Jessie 決定清歷史，方法概要（**未執行**）：

1. 約定維護窗口；所有 Bot **暫停 push**。
2. 用 `git filter-repo`（或 `git filter-branch`／BFG）從所有要保留嘅分支移除 `art-src/`，並清理 reflog 同未引用物件。
3. **force push** 受影響分支（至少 `feat/mgrpg-m3-art`；若已入 `main` 就連 `main`）。此舉改寫歷史，**必須 Jessie 親口批**。
4. 開緊嘅 PR 要重 base／重開；各 Bot 同本機 **刪舊 clone、重新 clone**，唔好喺舊 repo 再 push。
5. GitHub 上嘅 PR ref 可能仍暫存舊物件，公開前可向 GitHub 支援查詢或等 GC；唔好假設 squash 就等於公開安全。
6. 之後靠 `.gitignore` 嘅 `art-src/`，原圖只留箱內、唔入 git。

---

## 4. 方法同限制

- 只讀：`gh`、`git fetch`／`checkout` 到指定 SHA、gitleaks、Godot 官方 binary 匯出、由 `git show` 把歷史檔寫到 `/tmp` 核對。冇 push 去 `mark-gospel-rpg`，冇改設定，冇 filter-repo，冇 force push。
- 未喺 iPad Safari 實機測；未跑 GUT；CI 仍未啟用。
- 美術抽睇唔等於全面驗收每一塊磚、每一個像素。
- 條款：2026-12-02 以 `curl`（瀏覽器 User-Agent）確認 `https://x.ai/legal/*` **308** 轉到 `https://spacexsi.com/legal/*`；再用 WebFetch 取回 Consumer／Enterprise ToS、AUP、Brand Guidelines 全文，並逐張核對提供嘅截圖。截圖集**冇**拍到 Consumer ToS 年齡段落，該段只引用官網原文。
- 唔係法律意見。

## 5. 合併條件

- Jessie 已於 2026-12-02 22:04 HKT（經專案經理 Bot 轉達）批准：用 Grok Imagine、PR #2 **squash merge**、歷史清理暫緩。實際合併仍須按其指示執行；Bot 唔好自行 merge。
- 本 SSOT PR（grok-Jj #25）亦要 Jessie 親自批准先 merge。

## 7. 來源（2026-12-02 取回／核對）

- PR：https://github.com/jessiechanchocoholic-web/mark-gospel-rpg/pull/2 （head `f2dbf4cc9e802005d05fb101ca2016da879a0da0`）
- 前序：`SECURITY_REVIEW_MGRPG-08.md`、`SECURITY_REVIEW_MGRPG-M2-PR1.md`
- C2PA／工具名：由 `4ebd520` 原圖 APP11 字串讀出（Grok Imagine、SpaceXAI）
- 條款全文（2026-12-02 取回）：[Consumer ToS](https://spacexsi.com/legal/terms-of-service)、[Enterprise ToS](https://spacexsi.com/legal/terms-of-service-enterprise)、[AUP](https://spacexsi.com/legal/acceptable-use-policy)、[Brand Guidelines](https://spacexsi.com/legal/brand-guidelines)。`x.ai/legal/*` 308 至上述網址。
- 截圖證據：`evidence/grok-imagine-terms/`（檔名對照見該目錄 `FILENAME-MAP.md`）

## 8. Grok Imagine 條款核對（2026-12-02）

**本節唔係法律意見。** 以下係對公開條款嘅核對同引用，供專案經理 Bot／Jessie 判斷，唔構成法律建議。

公司現稱 **SpaceX Super Intelligence LLC（SpaceXSI）**。用瀏覽器 User-Agent 訪問 `https://x.ai/legal`、`https://x.ai/legal/terms-of-service`、`https://x.ai/legal/terms-of-service-enterprise`、`https://x.ai/legal/acceptable-use-policy`、`https://x.ai/legal/brand-guidelines`，均 **HTTP 308** 轉到對應嘅 `https://spacexsi.com/legal/…`。四份現行文件全文（WebFetch）**都冇出現「Grok Imagine」**；圖像生成同其他產出一律稱為 **Output**（Brand Guidelines 則寫 “If you used Grok to generate text or images”）。本遊戲原圖 C2PA 標示 `softwareAgent: Grok Imagine`、組織 SpaceXAI，故仍按 Grok／SpaceXSI 呢套條款理解。

使用 **consumer 帳戶**（Grok 消費者服務，而非已簽約嘅 Enterprise API）即受 **Consumer ToS** 同 AUP、Brand Guidelines 約束。Enterprise ToS 另錄，方便對照，但除非另有企業合約，否則唔適用於今次製作。

### 8.1 結論（商用／署名）

- **可以將 Output 用於本遊戲並發佈**：Consumer ToS 規定，在適用法律允許範圍內、作為用戶同 SpaceXSI 之間，用戶**保留 User Content（含 Output）擁有權**。條款**沒有**獨立「商用授權」章節；「personal, commercial, or other purposes」只出現在集體訴訟棄權，表明 consumer 服務並非寫成限於非商業用途。結合擁有權條款，合理理解為可用於本天主教遊戲發佈，但必須遵守署名、AUP 同可能嘅 AI 披露。此理解唔係法律意見。
- **公開發佈前必須署名「Created with Grok」**：Consumer ToS 要求使用 Output 時「obtain our permission and attribute your generation of the Output to the Service, as detailed in our Brand Guidelines」。Brand Guidelines（2025-02-14）要求喺 Grok 生成物料**發佈或分發之處**，以清晰可讀方式顯示「Created with Grok」或「Written with Grok」。圖像應使用 **「Created with Grok」**。而家片尾／關於只寫「AI 生成」，**未達此要求**。此項由先前嘅低風險建議，升為**公開發佈前必改**。私人原型試玩若尚未對外廣泛發佈，可喺公開上線前補上。
- **考慮同時保留／加強「AI 生成」披露**：Consumer ToS「AI-Generated Disclosures」寫明，你可能需要自行加上、或由 SpaceXSI 加上「由人工智能生成或改動」嘅披露。遊戲已有「AI 生成」字樣，建議公開時與「Created with Grok」一併保留。
- **兒童受眾唔等於違反年齡限制**：Consumer ToS 最低年齡（13 歲；13–17 歲要家長或監護人同意）約束嘅係**使用 Grok 服務嘅人**（即 Jessie／開發者），唔係遊玩本遊戲嘅終端玩家。Enterprise ToS 另註企業用戶須 18 歲或以上。截圖集**沒有**拍到 Consumer 年齡段落（見下），該段以官網原文為準。AUP 禁止「Sexualizing or exploiting children」；本審查抽睇嘅美術未見此類內容。
- **AI 圖版權未必受保護**：Output「may not be unique」；權利唔延伸到他人相似產出。此點對應 MGRPG-08 同 Jessie 已批決定（片尾須標「AI 生成」；接受 AI 圖可能冇版權保護）。唔好聲稱獨家版權。
- **AUP**（2026-08-14）禁止 scraping／harvesting／**reselling any Input or Output**，以及性化或剝削兒童等。把用戶擁有嘅 Output 作為遊戲美術發佈，同批量轉售或擷取 Output 唔應混為一談；若有疑問應另諮詢。亦禁止剝除來源元數據；本 PR 成品 PNG 經 Pillow 重存已冇 C2PA，歷史原圖仍有 C2PA——公開前如需保留出處證明，可考慮另存紀錄（唔等於而家要改寫 git 歷史）。

### 8.2 Consumer Terms of Service

- **URL**：https://spacexsi.com/legal/terms-of-service（由 https://x.ai/legal/terms-of-service 308 轉入）
- **頁面標示**：Terms of Service - Consumer；**Last Updated: October 27, 2026**（有 previous version 連結）
- **截圖**：`evidence/grok-imagine-terms/consumer-tos_top_date.png`（頁首／日期；此檔來自原檔 `consumer-tos_minors_age.png`，檔名已更正）、`consumer-tos_ownership_attribution.png`、`consumer-tos_ai_disclosure.png`

![Consumer ToS 頁首同更新日期](evidence/grok-imagine-terms/consumer-tos_top_date.png)

**擁有權同署名（§4 User Content）：**

> You Own Your User Content. You may provide input … to the Service (“ Input”) and receive output from the Service (excluding output from Grokipedia and excluding system metadata and logs) based on the Input (“ Output”). Collectively, Input and Output are “ User Content.”

> To the extent permitted by applicable law, and as between you and SpaceXSI, you retain your ownership rights to the User Content. … When using Output or SpaceXSI’s name, logos, trademarks, or other brand elements, you are required to obtain our permission and attribute your generation of the Output to the Service, as detailed in our Brand Guidelines.

中文：在適用法律允許範圍內，用戶同 SpaceXSI 之間，用戶保留 User Content（含 Output）擁有權。使用 Output 或品牌元素時，須取得對方許可，並按《品牌指引》把產出歸於本服務。

![Consumer ToS 擁有權同署名要求](evidence/grok-imagine-terms/consumer-tos_ownership_attribution.png)

同一節授予 SpaceXSI「irrevocable, perpetual, transferable, sublicensable, royalty-free, and worldwide」權利，以使用、複製、處理、散布 User Content，包括維持服務、改進產品同其他業務目的。即用戶保留擁有權，同時畀出非常廣泛、永久嘅授權。

**AI 披露同「未必獨特」：**

> AI-Generated Disclosures. When you generate Output using the Service, including through Agentic Actions, you may be required to apply or SpaceXSI may apply a disclosure stating that the content was generated or altered by artificial intelligence. By using the Service, you agree that you will apply such disclosures or such disclosures may be applied by SpaceXSI to your Outputs.

> Similarity of Content. Due to the nature of artificial intelligence, Outputs may not be unique, and different users may receive similar Output from our Service. Your rights to the Output do not extend to others’ rights, and you agree that we are not liable for such similarity of Outputs.

中文：可能需要標明 AI 生成或改動；Output 可能唔獨特，你嘅權利唔覆蓋他人相似產出。

![Consumer ToS AI 披露同相似性](evidence/grok-imagine-terms/consumer-tos_ai_disclosure.png)

**年齡（官網原文；截圖集未包括此段）：** 提供嘅 10 張圖之中，原檔名 `consumer-tos_minors_age.png` 實際只係 Consumer ToS **頁首同目錄**，完全睇唔到年齡條款。以下引自 2026-12-02 取回嘅全文（§2 Registration and Access）：

> Minimum Age. You must be at least 13 years old or the minimum age required in your country to use the Service, and you must confirm that you meet the minimum age requirement. If you are a teenager between the ages of 13 and 17 years old, you must have your parent or legal guardian's permission to use the Service, and they must agree to our Terms of Service. If you are the parent or legal guardian of a minor using the Service, you and the minor accept and agree to be bound by these Terms and are responsible for all use of the Service.

中文：使用**本服務**須至少 13 歲（或所在地更高門檻）；13–17 歲須家長或監護人同意。此限制針對用 Grok 嘅人，唔係遊戲終端玩家。

**「personal / commercial」出現位置（同樣無獨立截圖，引自全文 §14）：**

> THE FOREGOING APPLIES TO ALL USERS (BOTH NATURAL PERSONS AND ENTITIES), REGARDLESS OF WHETHER YOU HAVE OBTAINED OR USED THE SERVICE FOR PERSONAL, COMMERCIAL, OR OTHER PURPOSES.

中文：呢句係集體訴訟／陪審團棄權嘅適用範圍，**不是**單獨嘅商用授權條款。它表明不論個人、商業或其他用途都受同一套 Consumer ToS 約束。

### 8.3 Enterprise Terms of Service（對照；非今次製作依據）

- **URL**：https://spacexsi.com/legal/terms-of-service-enterprise
- **頁面標示**：Terms of Service - Enterprise；**Last Updated: October 27, 2026**
- **截圖**：`enterprise-tos_top_date.png`（來自原檔 `enterprise-tos_no_misrepresent_human.png`）、`enterprise-tos_output_ownership.png`

![Enterprise ToS 頁首、更新日期同 18+ 註](evidence/grok-imagine-terms/enterprise-tos_top_date.png)

> *Note: These terms are for enterprise (business) users of the SpaceXSI API and related SpaceXSI Services (including Grok) who are at least 18 years old. For consumer use of Grok, please see our Terms of Service — Consumer.

中文：企業條款適用於 API 及相關商業服務用戶，且須 **18 歲或以上**。消費者請用 Consumer ToS。

> 3.2. Rights in Input and Output. Customer (a) retains all right, title, and interest (including all intellectual-property rights) in and to the Input; and (b) owns all right, title, and interest in the Output in perpetuity and, to the fullest extent possible under applicable law, SpaceXSI hereby assigns to Customer all of its right, title, and interest in such Output (but excluding, for clarity, the SpaceXSI Technology (defined below)). … Customer will not, and will not permit any third party to: (i) use any Output to train any foundation models, large language models, or other artificial intelligence systems except as may be expressly permitted in an Order Form; or (ii) misrepresent that any Output was human-generated.

中文：Customer 永久擁有 Output；SpaceXSI 在法律允許範圍內轉讓其對 Output 嘅權利（不包括 SpaceXSI 技術）。不得將 Output 用於訓練模型（除非訂單另准），亦**不得謊稱 Output 係人手製作**。後一句同「Created with Grok」／AI 披露方向一致。

![Enterprise ToS §3.2 Output 擁有權同不得謊稱人手做](evidence/grok-imagine-terms/enterprise-tos_output_ownership.png)

### 8.4 Acceptable Use Policy

- **URL**：https://spacexsi.com/legal/acceptable-use-policy
- **頁面標示**：SpaceX Super Intelligence Acceptable Use Policy；**Effective: August 14, 2026**
- **截圖**：`aup_top_date.png`（來自原檔 `enterprise-tos_top_date.png`）、`aup_children_and_output_restrictions.png`（來自原檔 `aup_top_date.png`）

![AUP 頁首同生效日期](evidence/grok-imagine-terms/aup_top_date.png)

> Scraping, harvesting or reselling any Input or Output, or distilling model data or Outputs

> Sexualizing or exploiting children

中文：禁止擷取、收集或轉售任何 Input／Output，或蒸餾模型數據；禁止性化或剝削兒童。AUP 適用於消費者同企業用戶。

![AUP：轉售 Output 同兒童相關禁制](evidence/grok-imagine-terms/aup_children_and_output_restrictions.png)

### 8.5 Brand Guidelines

- **URL**：https://spacexsi.com/legal/brand-guidelines
- **頁面標示**：SpaceX Super Intelligence Brand Guidelines；**February 14, 2025**
- **截圖**：`brand-guidelines_content_attribution.png`（來自原檔 `aup_children_and_output_restrictions.png`；選呢張係因為完整顯示兩句指定用語，無 cookie 橫幅遮擋。原檔名正確嘅另一張被橫幅裁切，唔另存。）

> If you used Grok to generate text or images, please attribute them to SpaceXSI and Grok by displaying one of the following phrases in a legible and noticeable manner wherever the Grok-generated material is published or distributed:
>
> - Written with Grok
> - Created with Grok

中文：用 Grok 生成文字或圖像，須在該物料**發佈或分發嘅位置**，以清晰可讀、可被注意嘅方式顯示上述其中一句。本遊戲美術應使用 **「Created with Grok」**。

![Brand Guidelines：Created with Grok／Written with Grok](evidence/grok-imagine-terms/brand-guidelines_content_attribution.png)

### 8.6 截圖檔名錯位同未入庫檔

提供嘅 10 張圖有 **7 張檔名同畫面唔對**（詳見 `evidence/grok-imagine-terms/FILENAME-MAP.md`）。庫內 8 張已改用正確檔名。未入庫兩張：原 `consumer-tos_top_date.png` 其實係 Enterprise 頁首（避免同真正 Consumer 頁首混淆）；原 `brand-guidelines_content_attribution.png` 被 cookie 橫幅裁切署名句。

**沒有任何一張拍到 Consumer ToS 年齡條款。** 「personal, commercial」句亦無專圖。該兩段以 2026-12-02 官網全文為準。

畫面未見登入帳戶名、私人電郵或本機路徑。部分幀有公開 cookie 橫幅同 legal@x.ai。原檔已無 EXIF／tEXt／iTXt；入庫檔保持 IHDR／IDAT／IEND。

### 8.7 Jessie 22:04 HKT 決定（經專案經理 Bot 轉達）

2026-12-02 **22:04 HKT**，Jessie 親口批准（由專案經理 Bot 轉達，安全 Bot 按此記錄，並未直接聯絡 Jessie）：

1. AI 工具採用 **Grok Imagine**；
2. `mark-gospel-rpg` **PR #2 用 squash merge**；
3. **歷史清理暫時唔做**。

本節條款核對支持喺 Consumer ToS 下使用 Grok Imagine 產出嘅像素美術，但公開發佈前必須補上「Created with Grok」。squash 與暫緩清歷史，同 §3、§6 建議一致（repo 仍 private）。**grok-Jj PR #25 同實際按掣合併，仍須 Jessie 親自批准／指示；本審查唔 merge。**

## 9. 重審 `e087c75` 同 grok-Jj PR #26（2026-12-02）

- **對象**：https://github.com/jessiechanchocoholic-web/mark-gospel-rpg/pull/2
- **新 head（已用 `gh pr view` 確認）**：`e087c75de48f2fcab4d92fc436be28fc809a783d`（2026-12-02 13:42:34Z ＝ 22:42 HKT）。其上一筆 `b86b68f9900645f4a5a6f398a4a9ca9f22c4fdf4`（22:26 HKT）加入 Grok 署名同工作室外連；`e087c75` 主要修補晾衫架殘留像素。
- **base**：仍為 `main`＝`6b5e19031181169f1b9e36835da52246c61c30e9`。PR 狀態 OPEN、MERGEABLE。
- **Jessie 外連例外（專案經理 Bot 轉達，本節只核實實作，唔代替親口批）**：2026-12-02 22:18 HKT，署名「Created with Grok by 聖經故事插圖動畫工作室」入面，工作室名可連去 `https://bible.storygenerator.work/`。
- **同時審查**：https://github.com/jessiechanchocoholic-web/grok-Jj/pull/26（head `a9effdbb72e85032c141aca4ee5726d36b927d62`）。**冇 merge、冇 approve。**

**重審結論：仍為有條件通過。** 「Created with Grok」公開前必改項已在 head 關閉。新發現均為**低／資訊**（離開確認、掃描器前綴而非精確相等、`eval` 插值加固、文件絕對路徑、PR #26 文件滯後同與 PR #25 嘅 DECISIONS 衝突）。冇高、冇中（合併方式條件同初審：須 squash）。

### 9.1 唯一外連（獨立核實）

遊戲碼（`scripts/`、`scenes/`、`data/`、`project.godot`，唔計已排除嘅 `addons/gut`）入面，**唯一會真正出站嘅點**係 `scripts/ui/ui_kit.gd`：

```
const STUDIO_URL := "https://bible.storygenerator.work/"
static func open_studio_site() -> void:
    if OS.has_feature("web"):
        JavaScriptBridge.eval("window.open('%s','_blank','noopener,noreferrer')" % STUDIO_URL)
    else:
        OS.shell_open(STUDIO_URL)
```

- URL **寫死常數**，完全等於 `https://bible.storygenerator.work/`（https、有結尾 `/`）。測試 `test_m3_art.gd`／`test_ui_qa.gd` 亦斷言此常數。
- 觸發：`grok_credit_line()` 建立扁平按鈕，`link.pressed.connect(open_studio_site)`——**按下先開**。冇 `meta_clicked`、冇 `[url]` BBCode、冇由用戶輸入或資料檔拼接 URL。
- 只用喺片尾（`explore_level.gd`）同「關於本遊戲」（`about.gd`）；只有工作室名稱可點，「Created with Grok by 」係普通 Label。
- **Web**：實際寫法係 `JavaScriptBridge.eval("window.open('%s','_blank','noopener,noreferrer')" % STUDIO_URL)`。而家常數無引號、無 `%`、無換行，展開後即 `window.open('https://bible.storygenerator.work/','_blank','noopener,noreferrer')`，符合要求。**低**：用字串插值而非把同一常數寫死喺 JS 字面值；若日後改常數而夾入 `'`，會有 `eval` 注入風險。建議改為寫死字面值，或先斷言 `url == "https://bible.storygenerator.work/"` 再呼叫、並做 escape。
- **非 Web 後備**：`OS.shell_open(STUDIO_URL)`，用系統預設瀏覽器開啟同一常數。同樣冇確認框。
- **離開確認**：**冇**。對應先前 X4。Jessie 已批呢條外連例外，但面向兒童／青少年仍**建議（低）**喺開新分頁前加一句確認（例如「即將離開本遊戲，開啟工作室網站。是否繼續？」）。
- 其他網址：`about.gd`／OFL 嘅 Adobe、`data/scripture/mark_1_sigao.json` 嘅來源 URL 仍係**純文字**（scripture 仍被 export 排除）。`addons/gut` 仍有 `shell_open(str(meta))`，唔入成品。

### 9.2 `scan_export.sh`

相對 `main` 只喺 `ALLOWED_PREFIXES` 加咗 `"https://bible.storygenerator.work/"`。比對方式仍係 `url.startswith(p)`（前綴），**唔係精確相等**。因有結尾 `/`，以下攻擊樣式**唔會**過關（已實測 exit 1）：

| 注入 | 結果 |
|---|---|
| `https://evil.example/path` | exit 1 |
| `https://bible.storygenerator.work.evil.com/` | exit 1 |
| `http://bible.storygenerator.work/` | exit 1 |
| `https://evil.bible.storygenerator.work/` | exit 1 |
| 假密鑰 `AKIAIOSFODNN7EXAMPLE`、`github_pat_…` | exit 1 |
| 正常匯出；只注入精確允許 URL | exit 0 |

**低**：注入 `https://bible.storygenerator.work/extra` **exit 0**（被當成允許前綴）。建議對呢一條例外改為 `url == "https://bible.storygenerator.work/"`，官方／OFL 註解網址可繼續用前綴。

官方 Godot 4.7.2 Web 匯出：`scan_export.sh` **exit 0**；單獨字型 0；22 個 `.gdc` 已解壓；允許清單見到工作室 URL；`.pck` 176 個檔，**冇** addons／tests／tools／docs／scripture／art-src。體積仍約 40 MiB。

### 9.3 「Created with Grok」署名

抽睇 `docs/screenshots/m3/09-credits.png`、`11-about.png`：片尾製作名單同關於頁均以 24px 清晰顯示「Created with Grok by 聖經故事插圖動畫工作室」（工作室名金色可點），上一行保留「AI 生成（像素風格）：…」。字句包含 Brand Guidelines 指定用語「Created with Grok」。未見 Grok／SpaceXSI logo，亦無「官方認可」之類暗示背書。可見介面唔寫「Grok Imagine」（工具名留喺 ASSET-LIST／文件）。**此前公開前必改項關閉。**

### 9.4 ASSET-LIST 同絕對路徑

`LICENSES/ASSET-LIST.csv`：**冇** `/workspace`、`/home`、`/Users`、`C:\`。介面框已標「程式繪製」；AI 圖工具欄填 Grok Imagine；新增 `icon_flee.png` 已列。

全 repo（排除 `.import`、`.godot`、addons）仍有絕對路徑（**資訊**，唔喺 ASSET-LIST）：

- `README.md`、`docs/ci/EXPORT-SCAN.md`：敘述箱內 `/workspace/mgrpg/art-src-ai/`
- `tools/art/build_art.py`：預設 `MGRPG_ART_SRC`＝`/workspace/mgrpg/art-src-ai`（開發腳本）
- `tools/qa/shot_m3.mjs`：輸出 `/workspace/mgrpg-shots/m3/`
- `tools/scan_export.sh`：尋找 `/workspace/tools/gitleaks/gitleaks`（既有後備路徑）

建議文件改為「repo 外工作目錄」，唔寫死箱路徑；唔阻擋合併。

### 9.5 gitleaks、設定、新圖 metadata

- gitleaks v8.30.1：`f2dbf4c..HEAD`（2 commits）、`origin/main..HEAD`（4）、`--all`（9）、工作目錄，全部 **no leaks found**。
- 冇 `.github/`。`.gitleaks.toml` 相對 `main` **無改**（`useDefault = true`，冇 allowlist）。
- `.gitignore` 仍只多咗 `art-src/`（相對 main）。`export_presets.cfg` 無改。
- `assets/art` 52 張 PNG 同全部 m3 截圖：只有 IHDR／IDAT／IEND（或同等標準塊），PIL info 空，冇 tEXt／EXIF／C2PA。

### 9.6 grok-Jj PR #26

- URL：https://github.com/jessiechanchocoholic-web/grok-Jj/pull/26 ；head `a9effdbb72e85032c141aca4ee5726d36b927d62`；base `main`＝`f7fb179…`；只改 `docs/ssot/DECISIONS.md`（+2 行）同 `projects/09-馬爾谷福音RPG/docs/ART-SPEC.md`。
- **準確處**：記錄 22:04 兩項美術例外（地圖／介面可用 AI 像素；工具 Grok Imagine）同 22:18 外連例外；只寫**一條** URL `https://bible.storygenerator.work/`；批准人 Jessie、經專案經理 Bot 轉達、時間同時區有寫；範圍限於片尾／關於署名入面嘅工作室名；要求 URL 寫死常數、其餘網址不可點。冇密鑰、帳戶或私人資料。
- **不足（低／資訊）**：
  - **未寫明「日後加例外要再經 Jessie 親口批」**（精神上「其餘網址仍不可點」已接近，建議補一句）。
  - PR 描述同對應遊戲 head 仍寫 `b86b68f`，而 PR #2 而家係 `e087c75`（後者係像素修補，外連實作已在 `b86b68f` 引入，記錄本身未過時，但 SHA 滯後）。
  - ART-SPEC 標頭「最後更新」只寫 22:04，但 10.2 已含 22:18 外連；第 12 節第 4 點仍寫「要批准例外：無」；v0.3 補充仍寫「未核實前唔指定生成工具」——同正文新例外矛盾，建議順手改正。
  - Web 行為文件多寫 `noopener`，實作仲有 `noreferrer`（可補寫，唔係錯誤）。
- **同 PR #25 嘅關係**：內容**無抵觸**（#25 記條款核對、squash、歷史清理暫緩、「Created with Grok」要求；#26 記美術來源例外同外連例外）。但兩邊都在 `DECISIONS.md` 表頂插入，**本地試合併確認有衝突**。合併時須人手保留三邊內容（22:18 外連、22:04 美術例外、#25 嘅 squash／條款行），唔好只揀一邊。本審查只評估，唔改 #26、唔 merge。

### 9.7 squash 後 `main` 會唔會有 `4ebd520` AI 原圖（只評估，冇做）

`e087c75` 樹**冇** `art-src/ai/`。核對 `4ebd520` 嘅 14 張 JPEG blob（約 4.1 MiB）**全部唔在** `e087c75` 樹，亦**唔在**而家嘅 `origin/main`。`art-src/.gdignore` 嘅空 blob（`e69de29…`）係 git 常見空檔，本來就喺 main，唔構成原圖洩漏。

GitHub **squash merge** 會用 PR **最終樹**（即 head 樹）在 `main` 上新建一粒 commit，**唔會**把 `4ebd520` 納入 `main` 歷史，因而上述 JPEG blob **唔會**出現在 squash 後嘅 `main`。普通 merge 則會。分支 `feat/mgrpg-m3-art` 同 `refs/pull/2` 仍可取回原圖（同初審 §6）。Jessie 已批 squash、歷史清理暫緩。**本審查唔執行 merge。**

### 9.8 重審後必改／建議

- **合併 PR #2**：按已批，用 **squash**（Bot 唔好自行按掣）。
- **建議（低）**：開工作室網站前加離開確認；`scan_export.sh` 對工作室 URL 改精確相等；`JavaScriptBridge.eval` 寫死字面值或先鎖死比對；README／EXPORT-SCAN 去掉箱內絕對路徑。
- **PR #26**：建議補「日後加例外要再批」、更新遊戲 head SHA、清理 ART-SPEC 自相矛盾句；同 PR #25 一齊合入時人手解決 DECISIONS 衝突。

