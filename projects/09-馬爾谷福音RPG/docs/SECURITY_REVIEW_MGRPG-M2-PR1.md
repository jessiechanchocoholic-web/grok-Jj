# MGRPG-M2 安全審查：私人 repo `mark-gospel-rpg` PR #1（Godot 原型）

- **任務 ID**：MGRPG-M2（專案 09 馬爾谷福音 RPG）｜ 接續 MGRPG-08
- **審查者**：安全 Bot ｜ **日期**：2026-12-02（HKT）｜ **狀態**：覆審完成（只讀審查，冇改任何 repo／帳戶設定，冇 merge，冇 push 去遊戲 repo）
- **對象**：https://github.com/jessiechanchocoholic-web/mark-gospel-rpg/pull/1（分支 `feat/mgrpg-m2-prototype`，狀態 OPEN，未 merge）
- **首次審查 head SHA**：`fd57314ee1fe4c652daf6b0bcb9dc99a47c02ede`（commit `3ac1e50`、`fd57314`）
- **覆審 head SHA**：`edccf48d9193cc149ead100de639c135e0201a4e`（新增 `edccf48`：`fix(MGRPG-M2): 按安全審查補字型署名、收緊 gitleaks 同 CI 草稿`；作者 開發 Bot；時間 2026-12-02 19:28 HKT）。**已用 `gh pr view` 確認 PR #1 head 正係呢個 SHA。** 之後如有新 commit，本審查失效，要重審。
- **base**：`main` = `cf5011d`
- **對象受眾**：兒童／主日學（私隱同追蹤要特別嚴）；天主教（思高）內容。
- **提問渠道**：下面「必改項」同決定只經專案經理 Bot 向 Jessie 提出。**唔係法律意見**。

---

## 0. 總結論：**有條件通過（維持）**

首次審查（`fd57314`）同覆審（`edccf48`，2026-12-02 19:33 HKT 完成）都係**有條件通過**。合併私人原型**已無必改項**。公開發佈前剩低風險建議（見 §7）。無新高／中風險。

| 等級（覆審後未關閉） | 數量 |
|---|---|
| 高 | 0 |
| 中 | 0 |
| 低 | 3（F3 剩餘：遊戲內冇 OFL 全文或授權頁連結；G2／GUT 字型授權檔不完整；scan_export 對壓縮 .gdc 掃描有限制） |
| 資訊 | 其餘（舊低風險項 S2、S3、F4、F5、C3、C4 已修） |

開發 Bot 聲稱已修嘅項目，全部經獨立驗證，唔係照信：gitleaks allowlist 已刪並用假密鑰實測 `export/` 唔再漏；遊戲「關於本遊戲」署名已入匯出包；`tools/scan_export.sh` 已審並實跑（通過，失敗個案會非 0 退出）；再匯出確認冇單獨字型檔、冇 addons／tests；CI 草稿 SHA／hash／timeout／權限均已核對。詳見 §7。

---

## 1. 發現一覽

| # | 範疇 | 等級 | 一句講晒 |
|---|---|---|---|
| S1 | 密鑰掃描 | 資訊（通過） | gitleaks v8.30.1 掃全部歷史（3 個 commit）＋工作目錄＋PR diff：**0 個發現**；人手 grep 亦冇。 |
| S2 | `.gitleaks.toml` | **低** | allowlist 排除 `^export/`。目前 `export/` 已 gitignore，但 `git add -f` 就會**完全唔被掃**（已用假密鑰實測）。註解仲寫「同第三方測試框架字型」，同實際唔符。 |
| S3 | 掃描機制 | 低 | 掃描只靠 pre-commit（要各人自己安裝）同未啟用嘅 CI，**而家冇強制閘**。 |
| F1 | 字型授權 | 資訊（通過） | OFL.txt 同上游**逐字相同**，版權聲明保留；已改名；冇單獨出售。 |
| F2 | Reserved Font Name | 資訊 | **更正預期**：Noto Sans TC 嘅 RFN 係 **'Source'**（Adobe，由 Source Han Sans 衍生），**唔係冇 RFN**。新名「MGRPG UI TC Subset」冇用 'Source'，合規。 |
| F3 | 公開發佈署名 | **低（公開前必做）** | 匯出嘅 `.pck` **冇** OFL.txt（實測），遊戲內亦冇 credits；現時只靠字型內嵌 metadata（版權、OFL 連結）符合第 2 條。公開 repo／遊戲內要有可見署名。 |
| F4 | 字型 metadata | 低 | 字型 name table 仍寫「Thin」（`nameID 1/4/6/17`），但輪廓實際係 Regular 400（逐字核對）。名稱誤導，非授權問題。 |
| F5 | 記錄 | 低 | `ASSET-LIST.csv` 未記上游 commit／版本、字型 SHA-256、裁剪字元數（801）、fontTools 版本。 |
| G1 | GUT 來源 | 資訊（通過） | `addons/gut`（259 檔）同上游 `bitwes/Gut` tag `v9.7.1`（commit `aeb5d4f3`）**逐檔相同**；`LICENSE.md`（MIT）有入 repo；無可執行檔。 |
| G2 | GUT 隨附字型 | 資訊 | GUT 自帶 Anonymous Pro／Courier Prime／Lobster Two（各附 OFL.txt）同 `source_code_pro.fnt`，**冇列入 ASSET-LIST**；只測試用，匯出已排除。`source_code_pro.fnt` 授權未逐一核。 |
| G3 | GUT 網絡碼 | 資訊 | GUT `update_detector.gd` 有 `HTTPRequest`（連 api.github.com，編輯器用）。**實測匯出 `.pck` 冇 `addons/gut`**，遊戲唔會帶出。 |
| G4 | 匯出排除 | 資訊（通過） | `exclude_filter="addons/gut/*, tests/*, tools/*"` 有效：實跑 `--export-pack`，66 個檔，冇 addons／tests／tools／docs。 |
| C1 | CI 狀態 | 資訊 | `docs/ci/web-ci.yml` 喺 `docs/`（另有 `docs/.gdignore`），**未啟用**；repo 冇 `.github/`。要搬去 `.github/workflows/` 先生效。 |
| C2 | CI 權限 | 資訊（通過） | `permissions: contents: read`；冇 `pages`／`id-token`／`write`；冇用 secrets；冇 `pull_request_target`；觸發＝`pull_request`、`push main`、`workflow_dispatch`；只 build＋上載 artifact（7 日），**唔部署**。Repo 預設 workflow 權限亦係 `read`。 |
| C3 | CI action 版本 | **低** | `actions/checkout@v4`、`cache@v4`、`upload-artifact@v4` 用 tag，唔係 SHA（官方 action，風險低）；`checkout` 預設保留 token。 |
| C4 | CI 下載驗證 | **低** | gitleaks／Godot 嘅 checksum 同下載檔**喺同一個 release**，只防損壞，唔防 release 被換。建議將已知 hash 寫死。 |
| C5 | CI 其他 | 資訊 | `--import … \|\| true` 會吞錯；Godot 緩存 key 冇 hash 且命中後唔重驗；冇 `timeout-minutes`。 |
| N1 | 網絡請求 | 資訊（通過） | 遊戲碼（`scripts／scenes／data／tests／tools`）**0 個**命中 `HTTPRequest／HTTPClient／WebSocket／WebRTC／JavaScriptBridge／OS.shell_open／OS.execute／*Peer`。只用 `FileAccess`／`DirAccess` 存取 `user://`。 |
| N2 | 外部資源 | 資訊（通過） | 遊戲碼冇 `http(s)://`；URL 只出現喺 README、ASSET-LIST、CI、`tools/subset_font.py`。冇 CDN／外連字型或圖片。冇音訊。 |
| N3 | HTML shell | 資訊 | `custom_html_shell`、`head_include` 皆空，PWA 關；Godot 4.7.2 預設 shell（源碼 `misc/dist/html/full-size.html`）冇外部 CDN／analytics。**未解開官方 template 逐字核**。 |
| N4 | 私隱（兒童） | 資訊（通過） | 冇帳號、廣告、追蹤、個人資料、自訂名字；只喺瀏覽器 IndexedDB 存進度 JSON（跟隨程度、見證卡、已學技能）。 |
| R1 | Repo 設定 | 資訊 | `mark-gospel-rpg`＝**private**；`main` 無分支保護（API 403「Upgrade to GitHub Pro」，免費 plan 已知）；Actions 預設 `read`；Pages 未開；只有 `main`＋`feat/mgrpg-m2-prototype`。 |
| A1 | 美術 | 資訊（通過） | 冇外來美術、冇圖片資產；只有程式畫嘅圓角色塊＋「佔位」字樣；6 張截圖逐張睇過：**冇十字形、冇真人／寫實人像**。 |

---

## 2. 詳細

### 2.1 密鑰外洩（S1–S3）

- **工具**：gitleaks v8.30.1（官方 release，SHA-256 `551f6fc8…f2470eb` 核對無誤），喺 box 上跑。
- **掃描**：
  1. `gitleaks git .`（用 repo 設定）：**2 commits scanned，no leaks found**。（工具只計有文字 diff 嘅 commit：`3ac1e50` 同根 commit `cf5011d`；`fd57314` 只加 6 張 PNG＋空 `docs/.gdignore`，冇文字 diff，所以唔計。PNG 另查：只有 IHDR／IDAT／IEND，冇 tEXt／iTXt 等 metadata 區塊。再用 `gitleaks dir` 掃 `3ac1e50` 同根 commit 嘅完整檔案樹，亦係 0。）
  2. `-c /dev/null`（只用預設規則，無任何 allowlist）：0。
  3. `gitleaks dir .`（全部工作目錄，3.57 MB）：0。
  4. PR 範圍 `cf5011d..HEAD`（即 PR 內容）：0（同上，1 個有文字 diff 嘅 commit）。
- **人手 grep**：`api_key／secret／token／passw／bearer／authorization／private key／keystore／BEGIN … KEY／AKIA／ghp_／github_pat_／sk-／xox` 於 `.gd／.tscn／.json／.cfg／.md／.py／.yml`（不含 GUT 同截圖）：**0 命中**。冇 `.env／.pem／.key／.jks／.keystore／.p12／.exe／.dll／.so／.sh／.apk` 等檔。冇 email 地址（除 git 作者 `dev-bot@users.noreply.github.com`，係 noreply，無問題）。
- **`export_presets.cfg`**：只有 Web preset；`encrypt_pck=false`；**冇 keystore／密碼／token／Android／iOS 欄位**。`.gitignore` 有 `export_credentials.cfg`、`export.cfg`，好。
- **S2 allowlist 實測**：喺暫存 repo 於 `scripts／data／addons/gut／docs／tests／assets／export` 七個目錄各放假 AWS key＋假 GitHub token，並用 `git add -f`：gitleaks 用此 `.gitleaks.toml` 報 6 個發現，**只有 `export/` 被漏掉**。其他路徑（包括 `addons/gut`）冇被排除，所以唯一缺口就係 `^export/`。
- **S3**：`.pre-commit-config.yaml` 只喺有裝 pre-commit 嘅機器生效；`rev: v8.30.1` 用 tag。CI 掃描要等 CI 啟用。**今次審查係人手掃，唔等於日後自動掃。**

### 2.2 Noto Sans TC 裁剪版（F1–F5）

- 檔案：`assets/fonts/mgrpg_ui_tc_subset.ttf`（280,808 bytes，SHA-256 `cc852ea4…c7b57`）、`OFL.txt`（4,388 bytes）、`.import`。
- **OFL.txt**：同 `google/fonts` `ofl/notosanstc/OFL.txt`（取回日 2026-12-02）**逐字相同**；係完整 SIL OFL 1.1，首行版權：`Copyright 2014-2021 Adobe (http://www.adobe.com/), with Reserved Font Name 'Source'`。
- **Reserved Font Name**：上游 OFL 同字型 `nameID 0` 都寫明 RFN＝**'Source'**。條件 3：Modified Version 唔可用 RFN 作**主要字型名**。裁剪版主名係「MGRPG UI TC Subset」（`nameID 1/4/6/16`），**冇 'Source'**，合規。`nameID 0`（版權＋RFN 聲明）、`nameID 7`（Adobe 商標聲明）、`nameID 13／14`（OFL 連結）都保留；`nameID 25` 仍有「NotoSansTC」（variations 前綴，**'Noto' 唔係 RFN**，無問題）。
  > 注意：我原先預期「Google Noto 一般冇 RFN」係**唔準確**——呢隻（源自 Source Han Sans）有 RFN。MGRPG-08 寫「子集化唔好用保留名稱 Source」正確。
- **不得單獨出售**：字型只係遊戲內嵌，遊戲免費。**唔好**將 `.ttf` 當獨立檔放去公開 repo `mark-gospel-rpg-web` 供下載或售賣。
- **裁剪記錄**：`tools/subset_font.py`（fontTools；先 `instantiateVariableFont(wght=400)` 再按 `scripts／scenes／data` 內出現字元＋標點＋ASCII 裁剪；**801 個字元**；`layout_features=*`）。我拎上游 `NotoSansTC[wght].ttf`（11,941,968 bytes）用 wght=400 實例化，逐字比對 4 個漢字同 2 個拉丁字嘅 advance／輪廓邊界：**完全一致**，即係無夾帶、無改動其他字形。
- **F3**：OFL 第 2 條要求「每份副本附版權聲明＋授權」，metadata 欄位亦可（要「易被用家查看」）。實跑匯出：`.pck` 只含 `mgrpg_ui_tc_subset.ttf.import`＋`.fontdata`，**冇 OFL.txt**；遊戲內冇 credits 畫面。metadata 內有，但一般玩家睇唔到。→ 公開前要加 credits 或隨公開 repo 附 OFL.txt／版權。
- **F4**：名稱寫「Thin」但輪廓係 400。不影響授權；建議腳本輸出時一併改 `nameID 2/17` 做「Regular」，避免日後混淆。

### 2.3 GUT addon（G1–G4）

- 版本：`addons/gut/plugin.cfg` `version="9.7.1"`，作者 Butch Wesley。上游 `bitwes/Gut` 最新 release 之一：`v9.7.1`（2026-07-10，branch `godot_4_7`，tag 指向 commit `aeb5d4f3f7f0a6c9b5e178876d6c99b791fda605`）。
- **比對**：下載上游 tag tarball（SHA-256 `6da99c4e…13385`），`diff -rq` 同 repo 嘅 `addons/gut`：**259 個檔全部相同**（包括 `LICENSE.md` SHA-256 `872fea6e…ef917`）。冇額外或被改檔案。
- **授權**：`addons/gut/LICENSE.md`＝MIT（Copyright © 2018 Tom "Butch" Wesley），有入 repo；`ASSET-LIST.csv` 有登記。
- **內容**：86 個 `.gd`、23 個 `.tscn`、87 個 `.uid`、12 個 `.ttf`、9 個 `.png`、其餘文字／設定。**冇 ELF／PE／Mach-O／`.so`／`.dll`／`.wasm`／腳本檔案**；冇執行權限檔；冇 symlink。
- **dev 依賴**：`project.godot` 冇 `[editor_plugins]`（GUT 唔係自動啟用），`scripts／scenes／data` 冇引用 `res://addons`。匯出 filter 實測有效（G4）。**建議**：維持排除；日後如想減少 repo 體積同供應鏈風險，可改為 CI 下載固定版本＋hash（可選，非必須）。
- **G2**：GUT 自帶字型各有 OFL.txt（Anonymous Pro 同樣有 RFN），因為係原樣再散佈且只作測試，唔影響遊戲；建議 ASSET-LIST 加一行註明。

### 2.4 `docs/ci/web-ci.yml`（C1–C5）

- **未啟用**：檔案喺 `docs/ci/`，repo 冇 `.github/`；開發 Bot 嘅 token 冇 `workflow` 權限所以推唔到。搬去 `.github/workflows/` 先會生效。**搬之前要由有權限嘅人（經專案經理 Bot／Jessie 批）再審一次。**
- **做咗乜**：`gitleaks`（全歷史，`fetch-depth: 0`）→ `test-and-export`（GUT headless → Web 單執行緒 release 匯出 → `upload-artifact` 7 日）。**冇部署步驟**、冇 `pages`／`id-token`、冇 `secrets.*`。
- **權限**：頂層 `permissions: contents: read`；兩個 job 冇另設更高；`gh api …/actions/permissions/workflow` 回 `default_workflow_permissions: read`。
- **危險觸發**：冇 `pull_request_target`、冇 `workflow_run`、冇 `issue_comment`。`pull_request` 用 PR 自己嘅 code 跑 GUT（會執行 PR 嘅 GDScript），因為 token 唯讀、冇 secret，風險可接受；repo 係 private（但 `allow_forking: true`）。
- **C3**：三個第一方 action 用 `@v4`。建議 pin 到 commit SHA；`actions/checkout` 加 `persist-credentials: false`。
- **C4**：Godot 4.7.2：`SHA512-SUMS.txt` 同 zip／tpz 同喺 `github.com/godotengine/godot/releases/download/4.7.2-stable`，來源正確、版本固定。我核對咗 `Godot_v4.7.2-stable_linux.x86_64.zip` 嘅 SHA-512（`9aa00f7a…ed54c65`）同官方一致，gitleaks tarball SHA-256 亦同官方 checksums 一致。建議將呢啲 hash 直接寫死喺 workflow，由「同源 checksum」變成「釘死 hash」。
- **C5**：`--import … || true` 失敗唔會停；緩存命中後唔再驗 hash；冇 `timeout-minutes`。非安全阻塞，啟用時順手改。

### 2.5 網絡請求／外部資源／私隱（N1–N4）

- **GDScript grep**（`scripts／scenes／tools／tests／data／project.godot`）：`HTTPRequest、HTTPClient、WebSocket、WebRTC、JavaScriptBridge、JavaScript.、OS.shell_open、OS.execute、OS.create_process、StreamPeerTCP、TCPServer、UDPServer、PacketPeer、ENet、eval、Expression、load_resource_pack、clipboard、OS.get_unique_id` → **全部 0 命中**。`FileAccess／DirAccess` 只用於 `user://mgrpg_save.json`（存檔／刪檔）同 `tests/` 內讀 `res://` 目錄。
- **URL grep**：遊戲碼 0；只有文件、CI、`tools/subset_font.py`、`ASSET-LIST.csv`。
- **實測匯出**：用官方 Godot 4.7.2（SHA-512 核對）`--export-pack "Web"` 出 `.pck`（289,688 bytes），`strings` 搜 `http(s)://、ws://、analytics、HTTPRequest、JavaScript、eval`：**冇命中**。
- **HTML shell／模板**：`custom_html_shell=""`、`head_include=""`、`progressive_web_app/enabled=false`（無 service worker）、`variant/extensions_support=false`、單執行緒（唔需要 COOP／COEP）。**限制**：我冇解開官方 Web export template，只按 4.7.2 tag 嘅 `misc/dist/html/full-size.html` 源碼核對，冇外部 `<link>／<script src>`（除 Godot 自己嘅 `index.js`）。部署 Bot 出貨前應對**實際輸出嘅 `index.html`** 再 grep 一次。
- **私隱**：冇帳號、冇輸入個人資料、冇自訂名字、冇追蹤、冇廣告、冇音訊。存檔係本機 IndexedDB，只含進度。對兒童風險低。**日後如加自訂名字／回饋表單／分析／雲端存檔，必須先過安全審查。**
- 本機存檔由 `JSON.parse_string` 讀入再 `from_dict`，被改只影響玩家自己嘅進度（資訊）。

### 2.6 Repo 同美術（R1、A1）

- Repo：`private`；PR #1 OPEN、可合併；`main` 無保護（免費 plan 私人 repo，已知，見 MGRPG-08 c1）；`has_pages=false`；Actions 預設 `read`；`sha_pinning_required=false`。
- 美術：`assets/` 只有字型。6 張截圖（`docs/screenshots/m2/`）逐張睇：只有圓角色塊同「佔位」標籤，**冇十字形、冇真人／寫實人像**；`ui_kit.gd` 註解亦寫明「唔畫任何十字形」。正式美術到位後仍要按鐵規核對（十字架必須有苦像、卡通／動畫風）。

---

## 3. 必改項（覆審後已更新）

**合併 PR #1 前（私人原型）：**
1. 無。上次公開前／啟用 CI 前嘅必改項，喺 `edccf48` 已喺源碼同 CI **草稿**做完（見 §7）。**合併仍然只可由 Jessie 親口批**（見 §5）。

**公開發佈前（`mark-gospel-rpg-web`／開 Pages 之前）：**
1. **建議（低）**：喺「關於本遊戲」補上 OFL 授權頁連結（例如 `https://scripts.sil.org/OFL` 或 `https://openfontlicense.org/`），或顯示 OFL 全文。而家有版權、已裁剪改名同授權名稱，但「授權全文見遊戲原始碼內的 assets/fonts/OFL.txt」對網頁玩家打唔開（F3 剩餘）。
2. 公開 repo 只放已批 export；**唔好**單獨放字型檔；出貨前跑 `bash tools/scan_export.sh`（已有）。
3. 出貨前仍應對實際 `index.html`／`.js` grep 一次（本覆審已做，只見官方 Godot／MDN 註解網址）。

**啟用 CI 前（搬去 `.github/workflows/`）：**
1. 草稿已 pin SHA、寫死 hash、去 `|| true`、加 timeout、`persist-credentials: false`。搬檔本身仍要由有權限者做，**搬咗之後再交安全 Bot 覆審一次**（確認放對路徑、冇加部署步驟）。

**建議（非必須）：** 更正 `ASSET-LIST.csv`「GUT 各字型各有 OFL.txt」嘅不準（實際只有 Anonymous Pro 嘅 OFL.txt；見 §7 G2）；掃描腳本可加強解壓 `.gdc` 再搜 URL（見 §7 X1）。

---

## 4. 方法同限制

- 所有操作只讀：`gh pr view`／`gh api`（只 GET）、`git clone`／`checkout` 到 box 暫存目錄、gitleaks／Godot 官方 binary（hash 已核對）。冇 push 去 `mark-gospel-rpg`，冇 merge，冇改任何設定，冇用 Lovable。
- 執行 Godot 只做 `--import`／`--export-pack`（全部 `@tool`／`EditorPlugin` 已 grep 為 0，冇執行 PR 嘅測試碼）。**冇跑 GUT 64 項測試**（開發 Bot 已報；非安全範圍）。
- 冇解開官方 Web export template（N3）；冇喺 iPad Safari 實機測；未核 GUT 隨附 `source_code_pro.fnt` 授權；唔評審遊戲內容用字（QA／專案經理 Bot 負責）。
- 免費 plan 私人 repo 無 secret scanning／push protection（MGRPG-04 已記）；gitleaks 係唯一自動掃描。
- 唔係法律意見；字型授權結論係按 OFL 1.1 文本同上游檔案核對。

## 5. 合併條件

- **PR #1（mark-gospel-rpg）只可由 Jessie 以自己嘅話批准先 merge**；Bot 轉述「Jessie 批咗」唔算。
- 本審查 PR（grok-Jj）亦**需 Jessie 親自批准先 merge**。

## 6. 來源（2026-12-02 取回）

- PR：https://github.com/jessiechanchocoholic-web/mark-gospel-rpg/pull/1 （head `fd57314ee1fe4c652daf6b0bcb9dc99a47c02ede`）
- Noto Sans TC 上游：https://github.com/google/fonts/tree/main/ofl/notosanstc ；SIL OFL 1.1：https://openfontlicense.org/ ；https://scripts.sil.org/OFL
- GUT：https://github.com/bitwes/Gut/releases/tag/v9.7.1
- gitleaks v8.30.1：https://github.com/gitleaks/gitleaks/releases/tag/v8.30.1
- Godot 4.7.2-stable：https://github.com/godotengine/godot/releases/tag/4.7.2-stable
- 前一輪審查：`SECURITY_REVIEW_MGRPG-08.md`

---

## 7. 覆審（2026-12-02 19:33 HKT）

- **確認 head**：`gh pr view 1` 回 `headRefOid`＝`edccf48d9193cc149ead100de639c135e0201a4e`，同 `git rev-parse` 一致。新 commit 只呢一個，改 18 個檔（+387／-51）。
- **方法**：獨立再跑 gitleaks、假密鑰 canary、讀署名同測試碼、靜態審 `scan_export.sh` 並實跑（含故意失敗個案）、用官方 Godot 4.7.2（SHA-512 已核）再做 Web release 匯出、解析 `.pck` 目錄、解壓 `about.gdc`／`title.gdc` 核對字串、向 GitHub API 核對 action tag→SHA、向官方 release 核對全部 hash、核 GUT 字型 name table 同 Adobe Source Code Pro 上游 OFL。冇照信開發 Bot 或 `docs/ci/EXPORT-SCAN.md`。

### 7.1 舊發現狀態

| # | 舊等級 | 覆審狀態 | 驗證 |
|---|---|---|---|
| S1 密鑰掃描 | 資訊（通過） | **維持通過** | gitleaks v8.30.1 再跑：全歷史（3 commits scanned，含新 commit）、`--all` 無設定、工作目錄 dir、`cf5011d..HEAD`、只掃 `fd57314..HEAD`，全部 **no leaks found**。人手 grep 新 diff 冇真實密鑰。 |
| S2 allowlist `^export/` | 低 | **已修** | `.gitleaks.toml` 已刪成個 `[allowlist]`，註解改為「冇路徑排除」。假密鑰 canary：7 個目錄（包括 `export/web`）`git add -f` 之後，git 模式同 dir 模式各報 **7** 個發現，`export/web/canary.txt` **有被掃到**。 |
| S3 掃描閘 | 低 | **部分修（資訊）** | 仍靠 pre-commit（自願安裝）。CI 草稿已加 `gitleaks git`＋匯出後 `gitleaks dir`，但 workflow **仍未啟用**（repo 仍然冇 `.github/`）。啟用後先有強制閘。 |
| F1 字型 OFL 文本 | 資訊（通過） | **維持通過** | `OFL.txt` SHA-256 仍係 `1c05c68c…d7d9`，同上游相同。 |
| F2 RFN 'Source' | 資訊 | **維持合規** | 新 name table 主名仍係「MGRPG UI TC Subset」，冇用 'Source'。 |
| F3 公開署名 | 低（公開前必做） | **大致已修，剩餘低** | 標題頁有「關於本遊戲」掣（已喺匯出嘅 `title.gdc` 解壓核到按鈕文字同 `goto("about")`）。`About.tscn` 已入 `.pck`。`scripts/ui/about.gd` 嘅 `FONT_CREDIT` 含 Adobe 2014-2021 版權、Google 發行、SIL OFL 1.1 名稱、已裁剪、改名「MGRPG UI TC Subset」。解壓匯出包內 `about.gdc`（GDSC＋zstd）確認以上字串**確實在成品入面**。畫面用 Label 顯示（碼已讀）。**剩餘**：冇 OFL 全文，亦冇授權頁 URL，只寫「授權全文見遊戲原始碼內的 assets/fonts/OFL.txt」（網頁玩家打唔開）。署名有 `http://www.adobe.com/`，只係版權引用文字，遊戲碼冇 `OS.shell_open`。未做實機截圖（headless `-s` 開 About 會因 Autoload 編譯失敗）；按 1280×800、面板 1120×720 估算，現時文案應該入到，但冇 ScrollContainer，日後加長可能被裁。 |
| F4 name table Thin | 低 | **已修** | 覆查 nameID 1/2/4/6/16/17＝「MGRPG UI TC Subset」／「Regular」／「MGRPGUITCSubset-Regular」。`subset_font.py` 已改。 |
| F5 ASSET-LIST 記錄 | 低 | **已修**（GUT 行有一處不準，見 G2） | 已記上游 commit `b950a7257470b900078f2bf3223823a8602de7e1`（2022-12-09，我向 GitHub 核過；該 commit 嘅 `NotoSansTC[wght].ttf` SHA-256＝`864727d2…bd44f`，同 CSV 同我下載嘅檔一致）、fontTools 4.65.0、收集 811／cmap 812、裁剪後 SHA-256＝`1231b0ea…4c21`（我對現行 `.ttf` 核過）。 |
| G1 GUT 來源 | 資訊（通過） | **維持**（呢次 commit 冇改 `addons/gut`） | — |
| G2 GUT 隨附字型授權 | 資訊 | **已核；更正上次「各有 OFL.txt」** | 見 §7.3。匯出排除仍然有效。 |
| G3 GUT HTTPRequest | 資訊 | **維持**（唔入成品） | 新匯出 `.pck` 目錄 70 個檔，0 個 `addons/`。 |
| G4 匯出排除 | 資訊（通過） | **維持通過** | `exclude_filter` 而家仲加咗 `export/*`、`docs/*`。實跑 Web release：單獨 `.ttf/.otf/.woff/.woff2`＝0；`.pck` 檔案清單冇 addons／tests／tools／docs；冇 `http(s)` 明文字串（腳本係壓縮嘅）。 |
| C1 CI 未啟用 | 資訊 | **維持**（仍未啟用） | 仍然只有 `docs/ci/web-ci.yml`，冇 `.github/`。 |
| C2 CI 權限／只 build | 資訊（通過） | **維持通過** | `permissions: contents: read`；冇 pages／id-token／write／secrets／`pull_request_target`；只上載 artifact（`if-no-files-found: error`）；註解同步驟都寫唔部署。 |
| C3 action 未 pin SHA | 低 | **已修** | 見 §7.2。 |
| C4 checksum 同源、未寫死 | 低 | **已修** | 見 §7.2。 |
| C5 `\|\| true`／timeout | 資訊 | **已修** | 已刪全部 `\|\| true`（workflow 內出現次數＝0）；import 改為成功後 `test -f .godot/global_script_class_cache.cfg`；`timeout-minutes`：gitleaks 15、test-and-export 45。緩存命中後仍會再核 Godot bin／template hash。 |
| N1–N4 網絡／私隱 | 資訊（通過） | **維持通過** | 新 commit 嘅遊戲碼（`.gd`／`.tscn`／`.json`）**0** 個 `HTTPRequest`／`WebSocket`／`JavaScriptBridge`／`OS.shell_open`／`OS.execute`。新增 URL 只出現喺署名文字、掃描腳本允許清單同偵測規則。冇新追蹤、帳號或個人資料。 |
| R1 repo 設定 | 資訊 | **維持** | 仍 private；`main` 無保護（免費 plan 已知）。 |
| A1 美術 | 資訊（通過） | **維持** | 呢次 commit 冇新畫面資產。 |

### 7.2 CI 草稿（`docs/ci/web-ci.yml`）核對

全部喺 2026-12-02 向官方來源即時核對：

| 項目 | 草稿所寫 | 核對結果 |
|---|---|---|
| `actions/checkout@11d5960a326750d5838078e36cf38b85af677262`（註解 v4.4.0） | pin SHA | 同 `actions/checkout` tag `v4.4.0` 嘅 object SHA **一致**（當日浮動 tag `v4` 亦指向同一 SHA） |
| `actions/cache@0057852bfaa89a56745cba8c7296529d2fc39830`（註解 v4.3.0） | pin SHA | 同 tag `v4.3.0` **一致**（當日 `v4` 同指呢個 SHA） |
| `actions/upload-artifact@ea165f8d65b6e75b540449e92b4886f43607fa02`（註解 v4.6.2） | pin SHA | 同 tag `v4.6.2` **一致**（當日 `v4` 同指呢個 SHA） |
| `persist-credentials` | `false`（兩處 checkout） | 有 |
| `GITLEAKS_TAR_SHA256` | `551f6fc8…2470eb` | 同官方 gitleaks v8.30.1 `checksums.txt` 嘅 `linux_x64.tar.gz` **一致** |
| `GODOT_ZIP_SHA512` | `9aa00f7a…ed54c65` | 同官方 `SHA512-SUMS.txt` 嘅 `Godot_v4.7.2-stable_linux.x86_64.zip` **一致** |
| `GODOT_TPZ_SHA512` | `ca4d71c4…cb84079` | 同官方 `export_templates.tpz` **一致** |
| `GODOT_BIN_SHA512` | `ac9f3af3…7cabbc` | 同我解壓出嚟嘅官方 `Godot_v4.7.2-stable_linux.x86_64` **一致** |
| `GODOT_WEB_RELEASE_SHA512` | `33a52b6d…a9b8ea` | 同本機官方 template `web_nothreads_release.zip` **一致** |
| `GODOT_WEB_DEBUG_SHA512` | `1a45b7d5…2ed62a` | 同 `web_nothreads_debug.zip` **一致** |
| 下載後核對 | 寫死 hash，唔再用「同源 SUMS 檔」做唯一依據 | 有；緩存命中後都會再 `sha512sum -c` |
| `\|\| true` | 已刪 | 核對出現次數＝0 |
| `timeout-minutes` | 15／45 | 有 |
| 權限 | `contents: read` | 有；冇升高 |
| 部署 | 無 | 無 pages／wrangler／gh-pages 等 |
| 啟用 | 未搬去 `.github/workflows/` | 確認仍然未啟用 |

### 7.3 GUT 隨附字型授權（G2 補核）

- **Anonymous Pro**：`addons/gut/fonts/OFL.txt` **只記錄呢隻**（Copyright 2009 Mark Simonson，RFN「Anonymous Pro」）。name table 一致。SIL OFL 1.1。
- **Courier Prime**：repo **冇**獨立 OFL.txt。name table：Copyright 2015 The Courier Prime Project Authors（quoteunquoteapps/CourierPrime），SIL OFL 1.1，有 FAQ 連結。
- **Lobster Two**：repo **冇**獨立 OFL.txt。name table：Copyright 2011 Pablo Impallari，RFN「Lobster」，SIL OFL 1.1。
- **`source_code_pro.fnt`**：Godot BitmapFont（內嵌 PNG），資源入面有路徑 `../Gut/source_code_pro.otf`，即由 Source Code Pro OTF 轉成點陣。GUT **冇**附 OFL 或版權檔。我取回 Adobe 官方 `adobe-fonts/source-code-pro` 嘅 `LICENSE.md`（2026-12-02）：`Copyright 2010-2020 Adobe … Reserved Font Name 'Source'`，SIL OFL 1.1。`gut_fonts.gd` 同 `.gd`／`.tscn` **冇引用**呢個檔，似廢棄資源，但仍隨 addon 一齊入 repo。
- **匯出**：`exclude_filter` 含 `addons/gut/*`；實測 `.pck` 冇呢啲字型。對遊戲成品**無影響**。
- **更正**：`ASSET-LIST.csv` 寫「各有 OFL.txt」**不準**；應改為「只有 Anonymous Pro 附 OFL.txt；其餘靠 name table／上游 OFL；source_code_pro.fnt 未附授權檔，來源為 Adobe Source Code Pro（OFL 1.1，RFN Source）」。屬記錄問題，低風險。

### 7.4 `tools/scan_export.sh` 審查同實跑

**靜態審：**
- 有 `set -euo pipefail`；shebang 係 bash（用咗 `mapfile`）。
- **冇**外部下載、冇 `eval`、冇刪檔、冇改系統。只用本機 `find`／`gitleaks`／`python3`。
- 搵唔到 gitleaks 或匯出目錄：exit 1。
- 單獨字型檔、未允許 URL、密鑰樣式、追蹤碼：exit 1。
- `gitleaks` 發現密鑰時本身非 0，`set -e` 會令腳本失敗（實測成立）。
- **軟檢查（唔算靜默失敗，但唔會擋）：** `.pck` 搵唔到 `mgrpg_ui_tc_subset` 只印警告，仍然繼續。
- **限制（新發現 X1，低／資訊）：** URL／密鑰掃描對 `.wasm` 跳過；對其他二進位用可列印字串。Godot `.gdc` 係 `GDSC`＋zstd 壓縮，明文 URL（例如署名入面嘅 `http://www.adobe.com/`）**唔會**被呢步掃到。呢次漏掃嘅只係版權文字，唔係網絡請求；但惡意字串若只寫喺編譯腳本入面，呢個腳本可能睇唔到。建議將來解壓 `GDSC` 再掃，或同時掃源碼（匯出前）。

**實跑（本機，`GITLEAKS` 指向已核對嘅 v8.30.1；對象係我自己用官方 Godot 匯出嘅 `export/web/`，唔係照信開發 Bot 嘅紀錄）：**
- 正常匯出：exit 0。單獨字型檔 0；gitleaks dir no leaks；允許嘅官方網址只有 `https://godotengine.org`、`https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises`（我自己打開 `index.html`／`.js`／worklet 核過：`index.html` 冇外連 script，只有本地 `index.js`）。
- 目錄不存在：exit 1。
- 加 `https://evil.example.com/track.js`：exit 1。
- 放 `sneaky.ttf`：exit 1。
- 放假 AWS key：exit 1（gitleaks 報 1 個發現）。

### 7.5 新發現（呢次覆審）

| # | 等級 | 一句講晒 |
|---|---|---|
| X1 | 低／資訊 | `scan_export.sh` 對壓縮 `.gdc`／`.pck` 入面嘅字串掃描力弱（見 §7.4）。 |
| X2 | 低（記錄） | `ASSET-LIST`「GUT 各字型各有 OFL.txt」不準；`source_code_pro.fnt` 確認係 Adobe Source Code Pro（OFL 1.1，RFN Source），但 GUT 冇附授權檔（見 §7.3）。 |
| X3 | 資訊 | F3 剩餘：遊戲內冇 OFL 全文或授權頁連結（見上）。 |

無新網絡請求，無新密鑰，無新高／中風險。

### 7.6 做唔到嘅嘢

- 未用圖形介面／iPad Safari 截「關於本遊戲」實機畫面（headless `-s` 開 About 會因 `GameState` autoload 編譯失敗）；改為解壓成品 `about.gdc`／`title.gdc` 同閱讀場景碼來確認署名已入包、有按鈕可入。
- 未再跑 GUT 測試（包括新嘅 `test_about_credit.gd`；嗰個測試只檢查常數，唔檢查畫面有冇顯示）。
- 未解開官方 `web_nothreads_release.zip` 逐檔同呢次 `index.js` 做 diff（已 grep 實際匯出嘅 html／js）。
- CI 仍未啟用，所以冇真實 GitHub Actions run 日誌。
