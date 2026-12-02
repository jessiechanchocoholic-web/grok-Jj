# MGRPG-M3 安全審查：私人 repo `mark-gospel-rpg` PR #2（正式像素美術）

- **任務 ID**：MGRPG-M3（專案 09 馬爾谷福音 RPG）
- **審查者**：安全 Bot ｜ **日期**：2026-12-02（HKT）｜ **狀態**：審查完成（只讀，冇 merge、冇改設定、冇 push main、冇改寫歷史、冇 force push）
- **對象**：https://github.com/jessiechanchocoholic-web/mark-gospel-rpg/pull/2（分支 `feat/mgrpg-m3-art`，OPEN，可合併）
- **審查 head SHA**：`f2dbf4cc9e802005d05fb101ca2016da879a0da0`。**已用 `gh pr view` 確認。** 之後如有新 commit，本審查失效，要重審。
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

**條件**：合併 PR #2 時**唔好用普通 merge**，以免 `4ebd520` 嘅 14 張 AI 原圖（連 C2PA）進入 `main` 歷史。建議 squash（或重建唔含該 commit 樹嘅分支）。公開 repo 或把 git 歷史带到 `mark-gospel-rpg-web` 之前，要另作歷史清理評估。**改寫歷史／force push 必須 Jessie 親口批；本審查只評估，冇做。**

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
| L2 | AI 條款（MGRPG-08） | **低** | 工具已可核實為 xAI Grok Imagine。遊戲片尾／關於只寫「AI 生成」，未寫「Grok／xAI」或 MGRPG-08 建議嘅「Created with Grok」。純 AI 輸出版權不確定，ASSET-LIST 已標「不適用」。 |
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
1. **（中，合併方式）** 請用 **squash merge**（或由頭再建一條唔包含 `4ebd520` 樹嘅分支再 PR），令 `main` 歷史**唔出現** `art-src/ai/*.jpg`。普通 merge／rebase 保留該 commit 的話，原圖會永久留喺預設分支歷史。呢項要專案經理 Bot 轉達；**實際點樣 merge 由 Jessie 決定**。

**公開發佈／把 git 歷史帶到公開地方之前：**
1. 公開成品 repo `mark-gospel-rpg-web` **只可放已批 export**，唔好把 `mark-gospel-rpg` 連歷史 mirror 過去。
2. 若要把私人遊戲 repo 改公開，或任何會暴露完整 git 物件嘅動作：先做歷史清理（見 §6），**要 Jessie 親口批**。
3. **建議（低）**：片尾／關於嘅美術署名補「Grok Imagine（xAI）」或「Created with Grok」；ASSET-LIST 去掉本機絕對路徑，介面框改標「程式繪製」。

合併仍然只可由 **Jessie 以自己嘅話批准**。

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
- 未逐條重取 xAI 最新條款全文（依 MGRPG-08 既有結論＋今次 C2PA 工具名）。
- 唔係法律意見。

## 5. 合併條件

- **PR #2 只可由 Jessie 以自己嘅話批准先 merge。** Bot 轉述唔算。
- 本審查建議：**批准嘅同時指定 squash**（或同等唔把 `4ebd520` 寫入 `main` 嘅做法）。
- 本 SSOT PR 亦要 Jessie 親自批准先 merge。

## 7. 來源（2026-12-02 取回／核對）

- PR：https://github.com/jessiechanchocoholic-web/mark-gospel-rpg/pull/2 （head `f2dbf4cc9e802005d05fb101ca2016da879a0da0`）
- 前序：`SECURITY_REVIEW_MGRPG-08.md`、`SECURITY_REVIEW_MGRPG-M2-PR1.md`
- C2PA／工具名：由 `4ebd520` 原圖 APP11 字串讀出（Grok Imagine、SpaceXAI）
