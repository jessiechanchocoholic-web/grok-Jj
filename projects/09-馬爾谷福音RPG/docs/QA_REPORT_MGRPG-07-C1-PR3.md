# QA 報告：mark-gospel-rpg PR #3（C1，谷 1:35–3:6）——審 a73f0bb／已 squash merge 嘅 main `c3c9c344`

- 任務：MGRPG-07（QA Bot 驗收；C1 章節包）
- **判定：FAIL（有條件）——1 項阻擋（F1 片尾製作名單已無法到達），其餘全部 PASS。** F1 修正好簡單（喺 C1 完結處叫返 `show_credits()`），或者由 Jessie 親口批「只保留『關於本遊戲』署名、唔再有片尾」。
- **合併狀態（審查期間已發生）**：PR #3 已於 2026-12-02 **23:18 HKT** squash merge 入 `mark-gospel-rpg` `main`，merge commit `c3c9c344844dcd00be5f442915ba125a6b86e05f`（單一 parent `0623ca0`，訊息「…四關，並修正三項低風險安全項 (#3)」）。grok-Jj PR #29 HANDOFFS 記錄 Jessie 於 **23:16 HKT** 親口批後先 merge。本報告係 **merge 後覆核**，對象係已上 main 嘅內容。
- 內容核對：`c3c9c344^{tree}` 同審查時 PR head `a73f0bb7286879bbd06f96fb1ca1ac0d64c8dfe7^{tree}` **完全相同**（皆為 `f4738db2dbc1e01aca3d969769c8d41b2f881357`）；`git diff a73f0bb c3c9c344` 為空。判定適用於已合併 head，唔需要重跑測試。
- PR：https://github.com/jessiechanchocoholic-web/mark-gospel-rpg/pull/3 （**MERGED**，squash；tree 同審過嘅 `a73f0bb`）
- 審查 head（內容）：`a73f0bb7`／已合併 `c3c9c344`；merge 前嘅 main = `0623ca0`
- 原 PR commit：`a73f0bb` 2026-12-02 22:52 HKT「feat(MGRPG-C1): 谷 1:35–3:6 四關，並修正三項低風險安全項」（單一 commit）；squash 後唔再係 main 祖先，但 tree 不變
- 審查時間：2026-12-02 約 22:55–23:30 HKT（UTC+8）；merge 核對於 23:22–23:30 HKT
- 審查者：QA Bot（只讀；冇 merge、冇 PR 留言、冇 push、冇用 Lovable、冇付費調用）
- 規格來源（Rule-First）：
  - grok-Jj `origin/main` `9540b51`（已含 PR #28、#29）：`docs/ssot/DECISIONS.md`（片尾 AI 生成署名、22:18 外連例外、22:04 AI 像素例外、23:24 章節路線圖／方案 A）、ART-SPEC v0.3、GDD v0.3
  - grok-Jj **PR #28**（MGRPG-10 章節路線圖）審查開始時仍 OPEN；其後已於同日 merge（`27235b5`），DECISIONS 23:24 HKT 行已入 main。PR 內寫「2026-12-02 23:24 HKT Jessie 親口批，專案經理 Bot 轉達」；「本決定唔新增任何例外」。
  - grok-Jj **PR #29**（C1 安全審查）已 merge：安全 Bot 對 `a73f0bb` **有條件通過**（高 0／中 0／低 3）。本 QA 發現嘅 F1 屬內容／規格（片尾署名），安全審查範圍以外。
  - **專案經理 Bot 定嘅決定**（任務指示當本審規格，非 Jessie 親口批）：① 每條主線任務跟隨程度 +1；② 禁用詞表刪除「癩」「清晨祈禱」；③ 關 3 唔再顯示「第一版完結」。

## 總結

| # | 規則 | 結果 |
|---|------|------|
| R1a | 十字架必有苦像；**C1 完全唔可以有十字架／十字形** | PASS（非阻擋觀察 N4） |
| R1b | 像素／卡通風，絕不似真人 | PASS |
| R1c | 介面冇多餘英文（只准已批署名同 OFL） | PASS |
| R1d | 耶穌唔係隊員、冇 HP／數值 | PASS |
| R2a | 標章節嘅句逐字對思高（谷 1:35–3:6） | PASS（新增 46 句，0 差異） |
| R2b | 原創句唔掛出處；耶穌口中冇原創句 | PASS |
| R2c | 神學同天主教用語（癩病、安息日、稅吏、經師／法利塞人、黑落德黨人、司祭） | PASS（非阻擋 N10、N11） |
| R3a | 章節選單分組、解鎖正確 | PASS |
| R3b | 舊存檔（M2／M3 格式）升級唔壞 | PASS |
| R3c | 由 M3 存檔接續入 C1 | PASS |
| R3d | 跟隨程度每條主線 +1（PM 決定） | PASS（非阻擋 N1：可選關 6 都 +1） |
| R4a | 「關於本遊戲」逐字有「Created with Grok by 聖經故事插圖動畫工作室」 | PASS |
| **R4b** | **片尾製作名單有署名位（DECISIONS：片尾必須標示 AI 生成；片尾同「關於」署名）** | **FAIL（F1）** |
| R4c | 工作室連結先彈確認；取消唔開、確定先開 https://bible.storygenerator.work/ | PASS |
| R5 | 癩病人潔淨後手臂殘影 | 可接受（非阻擋 N3） |
| R6a | 關 3 唔再顯示「第一版完結」（PM 決定） | PASS |
| R6b | 禁用詞表只刪「癩」「清晨祈禱」（PM 決定） | PASS |
| R7a | GUT 全過 | PASS（15 scripts，96／96，1874 asserts） |
| R7b | Web 匯出＋`scan_export.sh` | PASS（export_exit=0、scan_exit=0） |
| R7c | headless Chromium 觸控玩齊 C1（1280×800、iPad UA），冇 console 錯誤 | PASS |
| R7d | diff 只含 C1；冇 `.github`／`art-src`／密鑰；ASSET-LIST 已登記新圖 | PASS（非阻擋 N7） |

---

## F1（阻擋）：片尾製作名單已無法到達 — R4b FAIL

**規則**：grok-Jj main `docs/ssot/DECISIONS.md`
- 「2026-12-02｜馬爾谷福音 RPG 片尾必須標示『AI 生成』」（已批准，Jessie 親口批）
- 「2026-12-02 22:18｜外連例外：**片尾同『關於本遊戲』**署名『Created with Grok by 聖經故事插圖動畫工作室』…」
- PM 決定只係「關 3 唔再顯示『第一版完結』」，**冇**話刪走片尾。

**證據**：
- `scripts/levels/level3_door.gd`：刪咗 `await show_credits()`（PR diff 第 169–171 行）。
- 全 repo `rg show_credits` 只剩 `explore_level.gd:316` 嘅定義，**冇任何地方 call**。關 7 完結（`level7_sabbath.gd:97-98`）只係旁白「谷 1:35 至谷 3:6 呢一批到此完成…」再 `end_level("", "")`，直接返章節。
- 實機：關 7 完結後只見「本關完成。／返回章節」，冇製作名單（`shots/g65.png` 最後兩格；`shots/65c8.png`、`65c9.png`）。
- 測試被放寬到唔再驗到：`tests/content/test_m3_art.gd`（或 test_ui_qa）由 `level3_door.gd contains "show_credits"` 改成 `explore_level.gd contains "show_credits"`——呢個只驗到函數定義存在，驗唔到有人 call。

**影響**：玩家玩完而唔入「關於本遊戲」就睇唔到「AI 生成」披露同 Grok 署名。已批決定話片尾必須有。

**建議修正（任揀一）**：
1. 喺 `level7_sabbath.gd` 完結（3:6 旁白之後、`end_level` 之前）加 `await show_credits()`；測試改返驗 `level7_sabbath.gd` 有 call。
2. 或者由 Jessie 親口批「片尾改為只喺『關於本遊戲』」，寫入 DECISIONS。

---

## R1 逐張圖鐵規檢查（新增 20 張美術＋docs/screenshots/c1/ 9 張）

**方法**：每張都用 Read 睇過。細圖用 PIL 最近鄰放大：角色同道具 ×8、×14、×16；地圖先 ×2 全圖，再切四格 ×4；可疑位 ×10。內容係對 main 新增（`git diff --name-status`：20 張 PNG 全部係新增 `A`，冇改動舊圖；字型子集 308300→363788 bytes，因為加咗新字）。

**十字形重點位**：籬笆、枯枝、船桅、井架、門、窗、簾杆、床架角、地磚縫。`tools/qa/scan_cross.py` 只報 2 個候選：
- `priest_court.png (305,176)`：地磚縫（`insp/cand_priest_court_x10.png`）
- `wheat_field.png (497,80)`：樹冠（`insp/cand_wheat_field_x10.png`）

兩個都係誤報。

檢查圖放喺 QA box `/workspace/mgrpg-pr3-qa/insp/`。

**圖例**：
- 十＝十字架／十字形
- 風＝像素卡通、唔似真人
- 英＝多餘英文
- 耶＝耶穌做隊員／有數值

### assets/art/chars/（12 張，23–30×54–69 px；`insp/chars_x8_a.png`、`insp/chars_x8_b.png`、`insp/props_x8.png`、`insp/leper_arms_x14.png`）

| 檔案 | 十 | 風 | 英 | 耶 | 備註 |
|---|---|---|---|---|---|
| bearer.png | 冇 | PASS | 冇 | – | 綠衣抬床人 |
| guest.png | 冇 | PASS | 冇 | – | 稅吏／坐席的人，冇醜化 |
| herodian.png | 冇 | PASS | 冇 | – | 黃袍、藍腰帶，卡通官員 |
| leper.png | 冇 | PASS | 冇 | – | 頭巾、前臂麻布包紮；**冇畫潰爛**，表現尊重（ART-SPEC 2.2） |
| leper_clean.png | 冇 | PASS | 冇 | – | 白衣；前臂仍係淺米色（殘影，見 R5／N3） |
| levi.png | 冇 | PASS | 冇 | – | 紅衣 |
| paralytic_lying.png 72×69 | 冇 | PASS | 冇 | – | 躺喺草蓆床上，安詳 |
| paralytic_walking.png | 冇 | PASS | 冇 | – | 孭住捲起嘅床蓆 |
| priest.png | 冇 | PASS | 冇 | – | 白衣、頭巾，冇胸牌、冇符號 |
| seeker.png | 冇 | PASS | 冇 | – | 紅頭巾女居民 |
| withered_hand.png | 冇 | PASS | 冇 | – | 一邊前臂布包，唔誇張 |
| withered_hand_healed.png | 冇 | PASS | 冇 | – | 雙手正常 |

### assets/art/maps/（6 張 640×360）

檢查圖：`insp/map_*_x2.png`、`insp/map_*_q0..q3.png`、`insp/wild_*`、`insp/tax_*`、`insp/roof_*`、`insp/court_*`

| 檔案 | 十 | 風 | 英 | 備註 |
|---|---|---|---|---|
| wilderness_dawn.png | 冇十字架 | PASS | 冇 | 清晨暗藍天、橄欖樹、石牆。左邊爛木籬笆，直柱加橫欄（`insp/wild_fence_x10.png`），一列柵欄，唔讀成十字架（N4）。右邊枯枝細叢（`insp/wild_shrub_x10.png`），冇十字 |
| village_day.png | 冇 | PASS | 冇 | 石屋、瓦頂、門、細方窗，冇窗格十字；長凳、陶缸 |
| priest_court.png | 冇 | PASS | 冇 | 柱廊、布簾（簾杆兩端掛鈎，冇十字，`insp/court_curtain_x10.png`）、井架係 Π 形（`insp/court_well_x10.png`）；scan_cross 候選係地磚縫 |
| house_roof.png | 冇 | PASS | 冇 | 平木屋頂、木門直板（`insp/roof_door_x10.png`）、木閘、井架 Π 形 |
| wheat_field.png | 冇 | PASS | 冇 | 金黃麥田、小路、橄欖樹；scan_cross 候選係樹冠 |
| tax_shore.png | 冇 | PASS | 冇 | 兩隻小船只有直桅、**冇橫桁**（`insp/tax_boat1_x10.png`、`tax_boat2_x10.png`）；稅關桌上係陶罐同卷軸，卷軸冇字（`insp/tax_table_x10.png`） |

### assets/art/props/（2 張）

| 檔案 | 十 | 風 | 英 | 備註 |
|---|---|---|---|---|
| banquet_table.png 56×37 | 冇 | PASS | 冇 | 碗、麵包 |
| stretcher.png 64×37 | 冇十字架 | PASS | 冇 | 矩形木架編蓆，中間冇橫檔。四角木桿綁紮後略伸出，斜角交叉（`insp/ingame_stretcher_x5.png`），似綁紮框，唔讀成十字架（N4） |

### docs/screenshots/c1/（9 張 1280×800）

| 檔案 | 十 | 風 | 英 | 耶 | 備註 |
|---|---|---|---|---|---|
| 01-l4-wilderness-intro.png | 冇 | PASS | 冇 | PASS | 耶穌只係人像＋名牌；頂欄「跟隨程度 4」係玩家數值 |
| 02-l4-village.png | 冇 | PASS | 冇 | PASS | |
| 03-l5-house-outside.png | 冇 | PASS | 冇 | – | 名牌偏擠（PR 自己有寫）；癱子圖蓋住抬床人頭部，令到輕觸抬床人難度高（實測第一下觸到癱子，`shots/41a.png`） |
| 04-l5-inside.png | 冇 | PASS | 冇 | PASS | 沿用 simons_house 內景（路線圖已批重用） |
| 05-l6-tax-shore.png | 冇 | PASS | 冇 | PASS | |
| 06-l6-house.png | 冇 | PASS | 冇 | PASS | 席桌同客人放咗喺屋外院子 |
| 07-l7-wheat.png | 冇 | PASS | 冇 | PASS | |
| 08-l7-synagogue.png | 冇 | PASS | 冇 | PASS | 會堂吊燈係三鏈吊盤，冇十字 |
| 09-hub-c1-unlocked.png | 冇 | PASS | 冇 | – | 分組標題只寫「谷 1:35–3:6」，冇英文「C1」字樣 |

**R1d 補充**：
- 耶穌喺 C1 四關全部用 `add_figure`（唔可互動），冇 HP、冇數值、冇入隊。
- 四關都冇 `start_battle`（`rg` 為 0；GUT `test_c1_flow` 驗冇 BattleView）。
- 頂欄「跟隨程度」屬玩家。

**R1c 補充**：實機所有 C1 畫面，加上確認對話（標題「確認」、按鈕「確定／取消」），都冇英文。唯一英文係「關於」頁已批嘅「Created with Grok by」、字型署名同 OFL 全文。

---

## R2 經文逐字（思高）— PASS

**來源**：ccreadbible 思高 谷 1、2、3 章，2026-12-02 重新抓取，存喺 QA box `/workspace/mgrpg-pr3-qa/src/ccread_mk{1,2,3}.html`；解析結果 `src/ccread_parsed.json`。

**方法**：`verse_check.py` 用 regex 抽出所有 `narrate／jesus_says／say(…, "谷 x:y")`，同時抽 `X_TEXT／X_REF` 常數。規則：
- 旁白：必須等於全節。
- 耶穌台詞：必須係該節引號內嘅原句（子字串）。

**結果**：全 repo 66 句。

C1 新增句全部逐字一致（共 46 句，含同一節既有旁白又有耶穌台詞嘅谷 2:14）：
- 關 4：11 句（谷 1:35–45）
- 關 5：12 句（谷 2:1–12）
- 關 6：11 句（谷 2:13–22）
- 關 7：12 句（谷 2:23–3:6）

其中耶穌台詞 10 句，係引號內原句：
- 谷 1:38、1:41、1:44
- 谷 2:5、2:11、2:14、2:17、2:27、2:28
- 谷 3:3

（包括 `data/cards.json`、`data/quests/quests.json`，呢兩個檔只有範圍出處，冇引文。）

全 repo 只有 2 處差異，都係 M2 已知、早已批或屬非阻擋：
- 谷 1:31「握住」：已批，見 SCRIPTURE-SOURCES。
- 谷 1:32 句末「；」對 ccreadbible「，」：M2 已列非阻擋。

**R2b**：
- 所有原創句（例：安德肋「天未光耶穌就出咗去…」、「感謝天主！」、服事旁白、「夜已深…等候天明」、「谷 1:35 至谷 3:6 呢一批到此完成…」）都冇掛章節。
- 耶穌口中冇任何未標出處嘅句：`rg 'jesus_says\('` 全部都有「谷 」出處；冇 `say("耶穌"…)`。

**R2c 用語**（對思高）：
- 癩病人、癩病（1:40、1:42）✓
- 司祭、梅瑟（1:44）✓
- 稅關、稅吏、罪人（2:14–16）✓
- 法利塞黨的經師（2:16）✓
- 法利塞人（2:18、2:24、3:6）✓
- 安息日、達味、厄貝雅塔爾、大司祭、供餅（2:23–28）✓
- 黑落德黨人（3:6）✓
- 「人子」（2:10、2:28）照錄，冇原創詮釋 ✓

**神學處理**：
- 2:5「你的罪赦了」原文照錄，冇加詮釋（符合 PR #28 L5 注意）。
- 癩病以頭巾、麻布表現，冇潰爛；潔淨後稱「潔淨了的人」，冇貶稱。
- 3:5「含怒」只用文字，配合畫面變暗加耶穌略低頭，冇惡面（符合 PR #28 L7 注意）。
- 1:39 只用旁白，冇開戰；經師、法利塞人嘅質疑係對話，唔當邪魔處理 ✓

---

## R3 章節選單、存檔、接續、跟隨程度 — PASS

**做法**：喺 Web 匯出版本直接寫 IndexedDB `/userfs` → `FILE_DATA` → `/userfs/godot/app_userdata/馬爾谷福音/mgrpg_save.json`（`{timestamp, mode:33206, contents:Int8Array}`），然後 reload 再載入。M2（`8817386`）同 M3（`0623ca0`）嘅 `PlayerProgress.to_dict()` 格式一樣：8 個欄位，冇 `save_version`。

| 情境 | 做法 | 結果 | 證據 |
|---|---|---|---|
| M2 格式中途存檔（序章＋關1完成，跟隨 2，6 技能） | 寫入→reload→繼續（章節） | 正常載入；兩組標題「谷 1:16-34」「谷 1:35–3:6」；關 2 開放，關 3–7 未開放；見證卡、技能正確 | `shots/12-m2-hub.png` |
| M3 格式完成存檔（4 關完成，跟隨 4，9 技能） | 同上 | 關 4 已開放，關 5–7 未開放 | `shots/20-m3-hub.png` |
| 由 M3 存檔重玩關 3 → 接續關 4 | 觸控玩 | 關 3 完結旁白「夜已深。眾人漸漸散去…」，冇「第一版完結」，冇片尾；選項「前往關 4：清晨祈禱與癩病人」→ 入關 4 | `shots/g24.png`、`shots/25.png`、`shots/g30.png` |
| 升級寫返 | 讀 IndexedDB | 原本冇 `save_version` 嘅 M3 存檔，寫返之後多咗 `"save_version":2`，其餘欄位不變 | 指令輸出（見下） |
| 跳過可選關 6 | 寫入「關4＋關5完成」存檔 | 關 6（可選）同關 7 都開放 | `shots/80-hub-skipL6.png` |
| 異常舊檔（`follow_level` 15、缺欄、多咗 `legacy_field`） | 同上 | 冇崩潰；跟隨程度夾到 10；缺欄用預設 | `shots/81-hub-oddsave.png` |

**跟隨程度（實機）**：
- 由 M3 存檔起步係 4。
- 關 4 → 5（`shots/g36.png`）
- 關 5 → 6（`shots/g45.png`）
- 關 6 → 7（`shots/g52.png`）
- 關 7 → 8（`shots/g65.png`）

符合 PR 描述「4→8，上限 10」；GUT `test_c1_flow` 亦驗 4→8。重玩已完成關卡唔會再加（「已完成過此任務：重玩唔會再加跟隨程度或見證卡」，`shots/g24.png`）。

---

## R4 署名、片尾、連結

- **R4a PASS**：「關於本遊戲」有「Created with Grok by 聖經故事插圖動畫工作室」，逐字一致（`shots/72a.png`）。製作名單亦有「美術：AI 生成（像素風格）…」。
- **R4b FAIL**：見 F1。
- **R4c PASS**（headless Chromium、iPad UA、觸控；`shots/g73.png`）：
  - 點「聖經故事插圖動畫工作室」→ 彈出確認對話：標題「確認」，內文「即將開啟聖經故事插圖動畫工作室嘅網站。確定嗎？」，按鈕「取消／確定」（`shots/73a.png`）。
  - 按「取消」→ 對話關閉，**冇開新分頁**（`shots/73b.png`；driver 記錄冇 newpage）。
  - 按右上「✕」→ 對話關閉，**冇開新分頁**（`shots/73c.png`）。
  - 按「確定」→ 開咗**一個**新分頁 `https://bible.storygenerator.work/`，`window.opener` 係 `null`（noopener 生效；頁面標題「主日福音插圖、主日學A4填色紙與聖經故事圖解漫畫｜聖經故事插圖/動畫工作室」）。
  - 程式碼：`JavaScriptBridge.eval` 只用寫死字面值 `window.open('https://bible.storygenerator.work/','_blank','noopener,noreferrer')`，冇 `%`、冇拼接 ✓

## R5 癩病人潔淨後手臂殘影 — 可接受（非阻擋 N3）

**證據**：
- `insp/leper_arms_x14.png`：左邊 leper、中間 leper_clean、右邊 bearer 做膚色對照。
- `insp/ingame_leper_clean_x5.png`：遊戲內 2× 再放大 ×5。
- `shots/g35.png`：遊戲畫面。

**觀察**：潔淨後前臂仍然係淺米色，像素值約 (204,162,105)／(239,198,136)。顏色接近白袍，同正常膚色 (231,146,64) 唔同。手腕有一條深色細線，所以有少少「仲包住布」嘅殘影。

**判斷：可接受**，原因：
1. 遊戲內實際大小（每角色約 48×112 px）睇落似長袖白衣，唔似傷口或繃帶。
2. 冇潰爛、冇醜化，唔違反 ART-SPEC 2.2，亦唔違反任何鐵規。
3. 名牌即時改成「潔淨了的人」，加上旁白「他就潔淨了」，敘事清楚。

**建議**（非阻擋）：日後將前臂改返膚色，「潔淨」嘅視覺對比會更清楚。

## R6 PM 決定

- **R6a PASS**：`level3_door.gd` 已刪「谷 1 章第一版到此完結」；`rg "第一版"` 喺遊戲文字冇命中（只剩註解）。實機見 `shots/g24.png`。
- **R6b PASS**：`tests/content/test_data_rules.gd` 嘅 FORBIDDEN_WORDS 只刪「癩」「清晨祈禱」，其餘（消滅、擊敗、練習戰、Game Over、死亡、天主經、聖母經、光榮頌…）不變。另外：
  - 刪咗 `test_no_mark_1_35_to_45`（C1 本身就係補 1:35-45，合理）。
  - 遭遇數量測試只改訊息，仍然係 1 場。

## R7 測試、匯出、實機、範圍

**R7a GUT PASS**：15 scripts、96／96 tests、1874 asserts、20.8 s，同 PR 聲稱一致（`/workspace/mgrpg-pr3-qa/gut.log`）。

**R7b 匯出＋掃描 PASS**：
- `--export-release Web` → export_exit=0；`index.pck` 2.0 MB。
- `tools/scan_export.sh` → scan_exit=0，冇密鑰、冇追蹤碼（`scan.log`）。
- 允許 URL 已改為**完全相同**比對（`ALLOWED_URLS` set；`url in ALLOWED_URLS`）。命中 5 個：
  - `http://www.adobe.com/`
  - `https://bible.storygenerator.work/`
  - `https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises`
  - `https://godotengine.org`
  - `https://scripts.sil.org/OFL`

**R7c 實機 PASS**：
- 環境：Playwright Chromium、SwiftShader WebGL、1280×800、hasTouch、iPad Safari 18.1 UA。
- 全程用 `/tap` 觸控，由 M3 存檔玩：關 3 → 關 4（荒野→村鎮→司祭處）→ 關 5（屋外→屋內）→ 關 6（海邊稅關→肋未家，含「法利塞黨的經師」名牌，`shots/g51.png` 名牌完整唔截斷）→ 返章節 → 關 7（麥田→會堂）。截圖 `shots/30*`–`65*`。
- Console 只有 Godot 啟動三行，**冇 error／warning**。

**R7d 範圍 PASS**：
- 93 檔，全部屬 C1：assets 20 PNG＋20 .import、字型子集、data、docs、scenes、scripts、tests、tools、README、project.godot。
- 冇 `.github/`、冇 `art-src`、冇大檔；diff 冇密鑰樣式。
- ASSET-LIST 覆蓋全部 72 張 PNG，SHA-256 前 16 位全部吻合（0 不符）；新圖都標「AI 生成（Grok Imagine）」同「冇十字架」。

---

## 非阻擋項

- **N1** 跟隨程度：可選關 6 都 +1，所以玩齊係 8，跳過關 6 只得 7。PM 決定寫「每條主線 +1」，而關 6 喺路線圖係「可選」。請 PM 確認可選關係咪都計。
- **N2** 互動完嘅角色或物件即刻消失（`set_interactable_enabled(false)` 會隱藏），包括被講緊嘅人：
  - 關 5：癱子喺 2:4–2:11 期間唔見咗（耶穌對住空氣講「孩子！你的罪赦了」，`shots/g44.png`）
  - 關 7：枯手的人喺 3:3–3:5 唔見咗（`shots/g65.png`）；麥田法利塞人喺 2:24–2:28 唔見咗（`shots/g60.png`）
  - 關 6：席桌同客人服事後唔見咗（`shots/g51.png`）
  - 關 4：司祭同潔淨了的人一觸即消失（`shots/g36.png`）
  
  建議改為「保留顯示、只停用互動」。
- **N3** leper_clean 前臂殘影：可接受，見 R5。
- **N4** 十字形觀察（全部唔係十字架）：荒野爛籬笆直柱加橫欄；床架四角綁紮交叉。C1「完全唔准十字」，請美術覆核時留意。
- **N5** scan_cross.py 兩個候選已人手確認係誤報。
- **N6** 標題畫面仍然寫「谷 1 章　加里肋亞的清晨」，但內容已到谷 3:6。
- **N7** README 新段同 `tools/art/build_c1_art.py` 寫咗 box 路徑 `/workspace/mgrpg/art-src-ai/`。原圖唔喺 repo，換 box 會失去追溯（同 PR #2 一樣），建議另存。
- **N8** PR 描述寫十字架大圖喺 L35，PR #28 路線圖係 **L37**，請更正 PR 描述。
- **N9** 關 5：
  - 經文寫四個人抬，畫面得一個抬床人。
  - 2:6 經師「坐在那裏」，但畫面經師企喺屋外。
  - 癱子圖蓋住抬床人，觸控易誤觸。
  - 內景沿用西滿家圖，經文只寫「家裏」，玩家可能以為係西滿家；路線圖已批重用。
- **N10** 關 7 會堂內窺察者名牌係「經師」，但 3:6 寫明係「法利塞人」出去商議，建議改名牌做「法利塞人」。
- **N11** 關 6：2:14 先用旁白讀全節（已包含「你跟隨我罷！」），即刻再由耶穌講一次，重複。
- **N12** 2:8 旁白開咗「「」，要到 2:11 先收；但 2:11 由 `jesus_says` 顯示（冇引號），所以畫面上引號唔平衡。經文本身逐字無誤。
- **N13** 關 4 冇「耶穌伸手撫摸」過場（PR #28 L4 機制寫咗【過場】），癩病人同耶穌距離遠。
- **N14** SSOT 時間：PR #28 寫 Jessie 批准時間係「23:24 HKT」，但寫入呢個時間嘅 commit `457df6d` 係 2026-12-02 22:33 HKT，PR #3 原 commit 係 22:52 HKT，都早過 23:24 HKT。好大機會係東京時間 23:24（＝22:24 HKT）寫錯咗時區，請專案經理 Bot 更正。PR #28 其後已 merge（`27235b5`），路線圖已入 main。PR #3 已於 23:18 HKT squash merge（`c3c9c344`）。
- **N15** 卡片範圍 `谷 2:23-3:6` 用 ASCII「-」，其他地方用「–」，純外觀。

## 未測試

- 真 iPad Safari（只用 headless Chromium 加 iPad UA 模擬）。
- 觸控拖曳捲動章節頁同「關於」頁：driver 嘅 /drag 曾經卡死，改用滑鼠滾輪驗捲動。
- 用真 M2／M3 舊版 build 產生嘅存檔：今次係按舊版程式碼格式手寫入 IndexedDB；兩版格式一樣，風險低。
- 非 Web 版 `OS.shell_open` 路徑。
- 關 1 戰鬥、關 2 喺瀏覽器重玩（GUT 已覆蓋，今次冇改）。
- 低階裝置效能。

## SSOT 提交說明（判定不變）

本報告係對已合併 head `c3c9c344`（內容同審查 head `a73f0bb7`，tree `f4738db2`）嘅歷史審查原文，**判定維持 FAIL（有條件）——F1 片尾當時無法到達**。唔好 revert 已合併嘅 C1。

F1 其後喺 mark-gospel-rpg PR #4 修妥（關 7／關 11 呼叫 `show_credits()`），並喺 C2 QA 報告覆核通過。見同批提交嘅 `QA_REPORT_MGRPG-07-C2-PR4.md`。本檔與 C2 報告一併寫入 grok-Jj 分支 `docs/MGRPG-07-qa-c1-c2-20261203`。
