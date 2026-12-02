# QA 報告：mark-gospel-rpg PR #4（C2，谷 3:7–4:41，兼 F1／F2 同關 7 片尾）——審 head `4cd31620`

- 任務：MGRPG-07（QA Bot 驗收；C2 章節包）
- **判定：PASS（有條件）——冇阻擋問題。** 條件同需記錄事項見下方「非阻擋」同「需批／需記錄」。
- PR：https://github.com/jessiechanchocoholic-web/mark-gospel-rpg/pull/4 （審查時 **OPEN**；其後已於 2026-12-03 squash merge 為 `c8e99ac7ad4c9122a481c64e12f36358ffc2d9f9`，內容對應已審 head `4cd31620`。本報告唔重新審查、唔改判定。）
- 審查 head：`4cd316208550238b2668159b34e0e04c2a5d2ad4`（單一 commit，2026-12-02 15:46:29Z ＝ **23:46 HKT**，「feat(MGRPG-C2): 谷 3:7–4:41 四關，並修正存檔型別、外連掃描同關 7 製作名單」）
- 對照 base：`origin/main` `c3c9c344844dcd00be5f442915ba125a6b86e05f`（C1 squash-merge；`c3c9c344` 係 `4cd31620` 嘅祖先）
- 審查時間：2026-12-02 23:50 HKT 至 2026-12-03 00:16 HKT（UTC+8）
- 審查者：QA Bot（只讀；冇 merge、冇 PR 留言、冇 push、冇用 Lovable、冇付費調用）
- 規格來源（Rule-First）：
  - grok-Jj `origin/main` `9540b51`：GDD v0.3 §9.1（跟隨程度 0–10）、`MGRPG-04-戰鬥系統規格.md`（滿 10 仍然記錄任務／奇蹟、唔再加）、ART-SPEC、DECISIONS（片尾必須標示 AI 生成；22:18 外連例外；22:04 AI 像素例外；方案 A 十字架只喺後期關，路線圖為關 37）
  - 已批「關 7 完結顯示片尾，然後可去關 8；關 11 再顯示一次；唔再用『第一版到此完結』」
  - 專案經理 Bot 轉達嘅本審檢查（任務不變；先前「冊」一律按「冇」理解）

## 總結

| # | 規則 | 結果 |
|---|------|------|
| S1 | **獨立核實 C1 冇被還原** | **PASS** |
| S2 | 無處顯示「第一版到此完結」 | **PASS** |
| S3a | 介面冇多餘英文（只准已批署名／OFL／「AI」） | **PASS** |
| S3b | 耶穌唔係隊員、冇 HP／數值 | **PASS** |
| S4 | 跟隨上限 10 是否寫喺已批規格；實作有冇鉗 | **PASS**（規格有；實機 9→10，關 11 完成後仍係 10） |
| S5 | 瑪竇重用肋未 sprite（唔係「瑪簥」） | **PASS**（遊戲用思高「瑪竇」） |
| S6 | 確認框取消／✕ 唔開分頁；確定先開工作室、`opener=null` | **PASS** |
| R1a | C2 完全唔可以有十字架／十字形（方案 A 只限後期關；PR 文誤寫關 35，路線圖係關 37） | **PASS**（非阻擋 N2、N3） |
| R1b | 像素／卡通風，絕不似真人；耶穌同猶達斯都唔可以畫醜 | **PASS** |
| R2a | 標章節嘅句逐字對思高（谷 3–4 新增；全書標籤句） | **PASS**（C2 新句 0 差異；舊帳只係已知 M2 兩項） |
| R2b | 原創句唔掛出處；耶穌口中冇原創句 | **PASS** |
| R2c | 3:28-30 節錄（「耶穌隨後講了一段嚴肅的話。」，冇掛出處） | **需記錄**（N1；唔阻擋，但要 Jessie／PM 記入決定） |
| R3a | 章節選單 C2 分組；關 9 可選；關 10 喺關 8 後解鎖（可跳關 9）；關 8–11 冇戰鬥 | **PASS** |
| R3b | F1 存檔 `_safe_int`／壞型別唔爆 | **PASS**（GUT `test_save_types`；本審注入 C1 存檔可接續） |
| R3c | 跟隨程度：關 8–11 各 +1，8+4 本應 12，鉗喺 10 | **PASS** |
| R4a | 關 7 完結顯示製作名單（含「AI 生成」同 Grok 署名），然後可去關 8 | **PASS**（修咗 PR #3 嘅 F1） |
| R4b | 關 11 完結再顯示一次片尾 | **PASS** |
| R4c | 工作室連結先彈中文確認 | **PASS**（同 S6） |
| R5 | F2 掃描：可點 URL 同被動 URL 分開；冇新例外 | **PASS** |
| R6 | GUT／Web 匯出／`scan_export.sh`（獨立重跑，唔單信開發日誌） | **PASS**（17 scripts，113／113，2460 asserts；export 0；scan 0） |
| R7 | headless Chromium 觸控玩關 7 片尾＋關 8–11（1280×800、iPad UA），冇 console 錯誤 | **PASS** |
| R8 | diff 範圍；冇 `.github`／`art-src`／密鑰；ASSET-LIST SHA 同 Grok 來源 | **PASS**（19 張新美術 PNG＋字型子集 SHA 吻合） |

---

## 六項指定檢查（專案經理 Bot 轉達）

### 1）獨立核實 C1 冇被還原 — PASS

- `c3c9c344` 係 `4cd31620` 祖先。
- `scripts/levels/level4_*.gd/.tscn`、`level5_*`、`level6_*` 同 `c3c9c344` **完全相同**（`git diff c3c9c344 HEAD --` 呢批檔為空）。
- C1 美術檔仍在，內容未改。
- 關 7 只**加**咗 `await show_credits()`，然後 `end_level("level8_shore", "前往關 8：…")`（唔再停死喺 C1 終點）。冇刪 C1 關卡、任務或選單分組「谷 1:35–3:6」。
- 實機：用 C1 進度（跟隨 6、任務至癱子）可由章節進入關 7，C1 關卡按鈕仍在。

### 2）無處顯示「第一版到此完結」— PASS

- 程式碼／關卡腳本冇呢句。關 3 仍然去關 4，冇片尾、冇呢句。
- 關 7 完結旁白係「谷 1:35 至谷 3:6 呢一批到此完成。多謝你一路跟隨。」（`shots/21-l7-after-heal.png`），然後先出製作名單，再「本關完成。／前往關 8」。
- 關 8–11 完結只有「本關完成」或片尾，從未出現「第一版到此完結」。
- 只喺 README 解釋「唔再用」呢句，以及 `tests/flow/test_c2_flow.gd` **斷言唔可以出現**。

### 3）冇多餘英文；耶穌唔係隊員、冇數值 — PASS

- 實機 HUD 只有中文標題、目標、跟隨程度、名牌（「你」「耶穌」「瑪竇」等）。戰鬥 UI 喺關 8–11 冇出現。
- 英文只出現喺已批片尾／關於行：「Created with Grok by 聖經故事插圖動畫工作室」、以及「AI 生成」。確認框係中文「確認／即將開啟…／取消／確定」，冇預設英文 Please Confirm。
- 耶穌喺關 7–11 都只係場景人物或可互動見證對象（關 8 山上、關 10 聽比喻），名牌只有「耶穌」，**冇 HP、沒有入隊、不是十二人之一**（關 8 明文「你不是十二人之一」；玩家名牌「你」企喺十二人之外，見 `shots/44-l8-twelve.png`）。關 11 平息風浪係耶穌自己做。

### 4）跟隨上限 10 寫喺已批規格 — PASS

- GDD §9.1：跟隨程度範圍 **0–10**。
- `MGRPG-04-戰鬥系統規格.md`：滿 10 時事件仍然記錄任務／奇蹟，**唔再加 1**。
- 路線圖 `follow_level（0–10）`；「需批-3」講嘅係之後成長曲線，**唔係改上限**。要把上限改高，要 Jessie 另批。
- 本 PR 由 8 起再 +4 本應 12，正確鉗喺 10。本審實機（跳過可選關 6）：關 7 後 7，關 8 後 8，關 9 後 9，關 10 後 **9→10**（`shots/83-l11-intro.png`），關 11 完成後存檔 `follow_level: 10`（唔係 11）。

### 5）瑪竇重用肋未 sprite — PASS

- `scripts/levels/level8_shore.gd`：`add_figure(["matthew", "瑪竇", "chars/levi", …])`。
- 3:18 旁白用「瑪竇」（對得上思高／ccreadbible）。
- 實機名牌係「瑪竇」，紅衣稅吏造型同肋未，**唔係「瑪簥」亦唔係「瑪窦」**（`shots/44-l8-twelve.png`）。

### 6）確認框取消／✕ 唔開分頁 — PASS

喺關 7 片尾點工作室金色名稱，彈出中文確認（`shots/22-confirm-dialog.png`）。drv2 監聽新分頁同 `opener`：

- **取消**：對話關閉，日誌冇 `newpage`（`shots/24-after-cancel2.png`）。
- **✕**（`close_requested` → `queue_free`）：同樣關閉、冇新分頁（`shots/26-after-x.png`）。
- **確定**：`newpage: https://bible.storygenerator.work/`，載入後 `opener=null`（日誌；`shots/27-confirm-ok.png` 之後）。

程式：`UiKit.confirm_open_studio_site` 只喺 `confirmed` 先 `open_studio_site()`；`canceled`／`close_requested` 只 `queue_free`。

---

## C2 經文同流程

- 標章節句：對 ccreadbible 思高。全書 119 條標籤句，只得兩項已知 M2 舊帳（1:31「握住」、1:32 標點）。C2／第 3–4 章 59 條新標籤句 **0 差異**。新增 `jesus_says` 都係引號內原文子句；旁白逐字。
- 按路線圖跳過 4:11-12、4:21-32（關 10 由 4:10 接到 4:13，4:20 之後接到 4:33-34）。實機見到 4:34（`shots/80-l10-good.png`）。
- **3:28-30**：關 9 喺 3:27 之後出無出處旁白「耶穌隨後講了一段嚴肅的話。」（`shots/61-l9-excerpt.png`），然後 3:31。PR 已聲明節錄。呢個係有意唔抄聖經責備句，**要記入已批決定**（N1），唔當偷偷改經文。
- 田野居民四句（路旁／石頭地／荊棘／好地）係原創、唔掛出處、亦唔當成耶穌的話。符合 R2b。
- 關 8–11 皆探索、冇戰鬥（GUT `test_c2_flow` 同實機一致）。關 9 可選；完成關 8 之後關 9、關 10 一齊開，關 11 要關 10（`shots/47-hub-after-l8.png`、`shots/86-hub-l11.png`）。
- 關 8 由 3:16 起「西滿」改稱「伯多祿」；關 11 名牌已係「伯多祿」。

## F1／F2

- **F1**：`PlayerProgress._safe_int`／`_str_array`／`from_json_text`：壞型別或垃圾 JSON 回預設，唔變 null。GUT `test_save_types` 覆蓋。本審注入缺目錄項嘅 IDB 檔曾經令 `has_save()` 失敗（QA 注入方式問題，唔係遊戲 bug）；補齊 `/userfs/...` 目錄之後，C1 存檔正常讀入並接續關 7。
- **F2**：`CLICKABLE_URLS` vs `PASSIVE_URLS`。獨立 `scan_export.sh`：exit 0；1 個可點 `https://bible.storygenerator.work/`；4 個被動；`window.open`／`JavaScriptBridge`／`shell_open` 各 1。冇新 URL 例外。

## 美術同十字架

獨立目視（角色／道具 ×8～×10，地圖 ×2；`scan_cross.py`）：

- 新角色 12 人（含睡中耶穌、耶穌的母親藍頭巾冇光環、猶達斯）像素卡通，唔似真人，猶達斯冇醜化（`insp/judas_x10.png`）。
- 新地圖：`boat_deck` 冇桅、冇十字（枕頭、繩、凳、罐）；`field_four_soils` 四種土地；`night_sea` 只有月同海（本關未用，見 N4）；`mountain` 係麥田山坡，PR 已承認較似加里肋亞斜坡多過陡山（N3）。
- `small_boat` 係無桅小艇（`insp/small_boat_x10.png`）。關 8／10 海邊重用序章地圖，岸上兩隻船有**單桅無橫桁**（M3 已審過）；新船甲板同新小艇冇桅。
- `scan_cross.py` 對 C2 新圖 **0 新命中**；只重複 C1 兩個已知誤報（祭司庭地磚縫、麥田樹冠）。

官方 `docs/screenshots/c2/01–09` 同本審實機截圖一致，冇十字、冇多餘英文、耶穌冇數值。

## 獨立測試（唔單信 PR 描述）

- Godot 4.7.2 headless GUT：`gut_exit=0`，17 scripts，**113／113**，**2460** asserts。日誌：`/workspace/mgrpg-pr4-qa/gut.log`。
- `--export-release Web`：`export_exit=0`。
- `bash tools/scan_export.sh`：`scan_exit=0`。
- 實機：匯出放 127.0.0.1:8071，drv2（1280×800、iPad UA）完整走過關 7（片尾＋確認框）→ 關 8（十二人、瑪竇）→ 關 9（可選、3:28-30 節錄、母親／兄弟）→ 關 10（四土）→ 關 11（醒睡覺嘅耶穌、平息風浪、第二次片尾）。跟隨 6→7→8→9→10，關 11 後仍 10。drv 日誌冇 `pageerror`／script error。截圖：`/workspace/mgrpg-pr4-qa/shots/`。

ASSET-LIST：19 張新增 `assets/art/**.png` 全部登記，SHA-256 前 16 位吻合，來源標 Grok；字型子集 `5088a018b779232f76298e7850269f339b4decdd4b9ef90e2e433bd2b19b2325` 吻合。diff 86 檔、+2187／−54；冇 `.github`、冇 `art-src`、冇密鑰。

---

## 非阻擋觀察

- **N1（需記錄）**：關 9 用一句無出處旁白代替 3:28-30。路線圖／PR 已預告，但正式例外應寫入 DECISIONS 或 Jessie／PM 記錄，以免之後當漏經文。
- **N2**：PR 內文仍寫十字架方案 A 喺關 35；已批路線圖係 **關 37**。請開發 Bot 改正描述，唔好改規格。
- **N3**：`maps/mountain` 視覺係麥田山坡，唔係陡峭高山。PR 已承認。
- **N4**：`maps/night_sea.png` 已進 ASSET-LIST 但關 11 用 `boat_deck`，本關未用夜海圖。
- **N5**：章節頁見證卡長句會把右括號或「谷 3:31-35」折到下一行（例如「選定十二人」「奉行天主的旨意」「撒種的比喻」，`shots/96-l11-end2.png`）。可讀，建議之後收窄排版。
- **N6**：關 8 山上十二人名牌較密（「阿耳斐的雅各伯」「熱誠者西滿」），仍可辨識（`shots/44-l8-twelve.png`）。
- **N7**：`level8_shore.gd` `_witness()` 呼叫 `set_interactable_enabled("witness", false)`，但互動 id 其實係 `"jesus"`。實機任務仍然完成（可能靠 `_finished` 守衛）。建議改返正確 id，以免重入。
- **N8**：真機 iPad Safari 未測（本審係 headless Chromium、iPad UA）。

## 未測／範圍外

- 冇喺呢個 head 重玩完整序章至關 6（C1 檔案同一性＋由 C1 存檔接關 7 已核）。
- 冇另外手寫注入垃圾 JSON 之外嘅 GUT 已覆蓋 F1 個案。
- 冇 merge、冇 PR 留言、冇把本 SSOT 推上 grok-Jj。

## 建議

1. Jessie 已於 2026-12-03 **03:28 HKT** 親口批 squash merge PR #4；遊戲 repo 已 squash merge 為 `c8e99ac7ad4c9122a481c64e12f36358ffc2d9f9`（內容仍係已審 head `4cd31620`）。**QA 判定維持 PASS（有條件），冇阻擋問題。**
2. 3:28-30 節錄（N1）已由文件 Bot 寫入 DECISIONS（grok-Jj PR #30，已合入 `63cab0b`）；本 SSOT 變更**唔改** `docs/ssot/DECISIONS.md`。
3. 請開發 Bot 順手改：PR／說明嘅關 35→關 37（N2）、`_witness` 嘅 id（N7），同考慮名牌摺行（N5）。呢啲**唔阻擋**（遊戲 PR 已合併）。

本檔與 C1 QA 報告一併寫入 grok-Jj 分支 `docs/MGRPG-07-qa-c1-c2-20261203`，請專案經理 Bot squash merge 本 SSOT PR。
