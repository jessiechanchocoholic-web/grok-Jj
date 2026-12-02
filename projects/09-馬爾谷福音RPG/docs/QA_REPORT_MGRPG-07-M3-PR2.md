# QA 報告：mark-gospel-rpg PR #2（M3 正式像素美術）——首審 f2dbf4c＋重審 e087c75

- 任務：MGRPG-07（QA Bot 驗收；M3 美術延伸）
- **最終判定（重審 e087c75）：PASS（有條件），冇阻擋問題**——見文末「重審 e087c75」。R0／R0b 已獲 Jessie 親口批例外（2026-12-02 21:04 HKT；grok-Jj PR #26）。

> 以下「總結」至「本地 SSOT」為首審 `f2dbf4c` 原文（保留作紀錄）。

- PR：https://github.com/jessiechanchocoholic-web/mark-gospel-rpg/pull/2 （OPEN，base `main`）
- 審查 head：`f2dbf4cc9e802005d05fb101ca2016da879a0da0`（已核對同預期一致）；main = `6b5e190`
- PR commits（HKT）：`4ebd520` 20:24（M3 美術）→ `1c56f0f` 20:27（merge main）→ `f2dbf4c` 20:37（水井名牌＋序章對話遮擋修正、AI 原圖移出 repo）
- 審查時間：2026-12-02 約 20:00–21:05 HKT（UTC+8）
- 審查者：QA Bot（只讀；冇 merge、冇 PR 留言、冇 push、冇用 Lovable、冇付費調用）
- 規格來源（Rule-First）：grok-Jj `origin/main` `f7fb179`：`docs/ssot/DECISIONS.md`、`projects/09-馬爾谷福音RPG/README.md` 4.5、`docs/ART-SPEC.md`（v0.3）、`docs/GDD.md`（v0.3）、`docs/MGRPG-04-*`

## 總結（首審 f2dbf4c）

**首審結論：FAIL（有條件）——只有一項規格阻擋（R0 美術來源），須 Jessie 親口批例外先可合併；其餘全部 PASS。**（其後 Jessie 已於 2026-12-02 21:04 HKT 批例外，見重審。）

| # | 規則 | 結果 |
|---|------|------|
| R0 | 美術來源：角色 AI 卡通；地圖／介面只用 CC0（DECISIONS 第 22 行、README 4.5、ART-SPEC §10.1） | **FAIL（須批例外）** |
| R0b | AI 工具條款已核對並截圖（ART-SPEC §10.2、驗收第 8 項；DECISIONS 第 16 行 MGRPG-08 ①） | **FAIL（待安全 Bot／Jessie）** |
| R1a | 十字架必有苦像；冇空十字架／十字形裝飾 | PASS（附 1 項非阻擋注意 N1） |
| R1b | 卡通／像素風，絕不似真人 | PASS |
| R1c | 冇多餘英文字（OFL／版權字樣豁免） | PASS |
| R1d | 耶穌唔係隊員、冇 HP／數值 | PASS |
| R2 | 經文對思高逐字（谷 1:31「握住」已批） | PASS（1:32 句末標點沿用 M2 非阻擋項） |
| R3a | 西滿家水井名牌唔再遮住水井 | PASS |
| R3b | 對話框開住時收起主角名牌（序章＋所有探索關） | PASS |
| R4a | GUT 全過 | PASS（86／86，1474 asserts） |
| R4b | Web 匯出＋可玩（headless Chromium WebGL、1280×800、觸控、iPad Safari UA），序章→關 3 齊 | PASS |
| R4c | 新美術效能／載入大小合理 | PASS |
| R5 | diff 只含 M3；冇 `.github/`、冇 `art-src/`；冇大檔／密鑰 | PASS（附非阻擋 N2：art-src 留喺歷史） |

---

## R0 美術來源規則 — **FAIL（須 Jessie 批例外）**

**規則**：DECISIONS 第 22 行（已批）：「角色為 AI 卡通（人手核對鐵規）；地圖與 UI 只用 CC0；音樂為 CC0、無人聲」。README 4.5、ART-SPEC §10.1 表（「地圖瓦片、道具、介面 → CC0 素材包」）、GDD 第 10 項同一規則。

**證據**：
- `LICENSES/ASSET-LIST.csv` 第 37–40 行（`assets/art/maps/*.png`）、第 56 行（`assets/art/ui/title_bg.png`）、`battle/synagogue_bg.png`、`ui/icon_*.png`、`ui/game_icon*.png`、`props/*.png` 全部登記為「AI 生成（Grok Bot 的 GenerateImage 圖像工具）」；`ui/frame_*.png` 由 `tools/art/build_art.py` 程式畫。PR 描述亦寫明「冇用 CC0／第三方素材」。
- 遊戲內「關於本遊戲」同片尾都寫「美術：AI 生成（像素風格）：角色、地圖、戰鬥背景、介面框、指令圖示、遊戲圖示」（`shots/e06.png`、`shots/d26.png`）。
- grok-Jj DECISIONS 冇任何把地圖／介面改為 AI 嘅批准紀錄（已查 `origin/main` `f7fb179` 全文）。

**判斷**：地圖、道具、戰鬥背景、標題背景、指令圖示、遊戲圖示用 AI 生成，違反已批來源方案。**唔係畫面質素問題**（鐵規檢查全部通過），而係規格同實作唔一致：要麼 Jessie 親口批「地圖／介面亦可用 AI 生成（人手核對鐵規）」並寫入 DECISIONS／ART-SPEC §10，要麼換返 CC0。

## R0b AI 工具條款 — **FAIL（待決）**

**規則**：ART-SPEC §10.2「待安全 Bot（MGRPG-08）核對所用工具條款並截圖記錄」；§12 驗收第 8 項「AI 圖已記錄生成工具同條款截圖」。DECISIONS 第 16 行 MGRPG-08 ①「揀定 AI 圖工具＋帳戶類型」仍係「待 Jessie 經專案經理 Bot 批」。
**證據**：ASSET-LIST 授權欄寫「不適用（AI 生成，非第三方素材）」，冇條款連結／截圖；SSOT 冇工具條款核對紀錄。DECISIONS 第 11 行（已批）只涵蓋「片尾標示 AI 生成；接受 AI 圖可能冇版權保護」，唔等於已揀定工具。
**另**：ASSET-LIST「來源」欄指向 box 路徑 `/workspace/mgrpg/art-src-ai/*.jpg`（唔喺 repo），日後換 box 會失去原圖追溯（非阻擋，建議另存）。

---

## R1 逐張圖鐵規檢查（assets/art/ 51 張＋docs/screenshots/m3/ 11 張）

方法：用 Read 逐張睇；細圖用 PIL 最近鄰放大（角色 ×6–8、圖示 ×8、地圖 ×2 再切四格 ×4）。重點搜十字形：牆、頸鏈、屋頂、窗格、圖示、浮雕、網架、桅杆。檢查圖存放 QA box `/workspace/mgrpg-pr2-qa/insp/`。

圖例：十＝十字架／十字形；風＝像素卡通、唔似真人；英＝多餘英文；耶＝耶穌隊員／數值。

### assets/art/chars/（24 張，19–56×44–67 px；`insp/chars1.png`、`insp/chars2.png`）

| 檔案 | 十 | 風 | 英 | 耶 | 備註 |
|---|---|---|---|---|---|
| andrew.png | 冇 | PASS | 冇 | – | 成年門徒 |
| ashan.png | 冇 | PASS | 冇 | – | 孩子 |
| elder.png | 冇 | PASS | 冇 | – | |
| elderly.png | 冇 | PASS | 冇 | – | |
| family.png | 冇 | PASS | 冇 | – | |
| healed.png | 冇 | PASS | 冇 | – | 左邊緣有零星雜點（非阻擋 N4） |
| jesus.png | 冇 | PASS | 冇 | PASS | 紅藍衣、尊重形象，冇頸鏈／十字 |
| lao_do.png | 冇 | PASS | 冇 | – | |
| lost.png | 冇 | PASS | 冇 | – | |
| man_calm.png | 冇 | PASS | 冇 | – | |
| man_troubled.png | 冇 | PASS | 冇 | – | 唔恐怖 |
| mother_child.png | 冇 | PASS | 冇 | – | |
| mother_in_law_ill.png | 冇 | PASS | 冇 | – | 床上 |
| mother_in_law_well.png | 冇 | PASS | 冇 | – | |
| neighbour.png | 冇 | PASS | 冇 | – | |
| player.png | 冇 | PASS | 冇 | – | 白衣孩子，同四位成年鬍鬚門徒明顯分別（ART-SPEC 第 42 行） |
| resident.png | 冇 | PASS | 冇 | – | |
| scribe.png | 冇 | PASS | 冇 | – | 卷軸，冇文字 |
| simon.png | 冇 | PASS | 冇 | – | |
| thirsty.png | 冇 | PASS | 冇 | – | |
| tired_child.png | 冇 | PASS | 冇 | – | 右上角有零星雜點（N4） |
| villager.png | 冇 | PASS | 冇 | – | |
| woman.png | 冇 | PASS | 冇 | – | |
| worried.png | 冇 | PASS | 冇 | – | |

### assets/art/battle/（6 張；`insp/battle_sprites.png`、`insp/battle_synagogue_bg_x2.png`）

| 檔案 | 十 | 風 | 英 | 耶 | 備註 |
|---|---|---|---|---|---|
| jesus.png 61×128 | 冇 | PASS | 冇 | PASS | 只係站立人像；戰鬥畫面冇血條（見 R1d） |
| man_calm.png | 冇 | PASS | 冇 | – | |
| man_troubled.png | 冇 | PASS | 冇 | – | 跪坐，唔血腥 |
| player.png | 冇 | PASS | 冇 | – | |
| spirit_shadow.png | 冇 | PASS | 冇 | – | 紫色暗影火焰，唔恐怖 |
| synagogue_bg.png 640×360 | 冇 | PASS | 冇 | – | 石柱、吊燈、長凳、拱形單窗（冇窗格）、石地；冇十字 |

### assets/art/maps/（4 張 640×360；`insp/maps_*_x2.png`、`insp/maps_*_q0..q3.png`、`insp/sh_details.png`、`insp/de_details.png`、`insp/l3_windows.png`）

| 檔案 | 十 | 風 | 英 | 備註 |
|---|---|---|---|---|
| prologue.png | 冇十字架 | PASS | 冇 | 兩個 Π 形曬網架，柱頂略高過橫樑、橫樑略伸出柱外，交接位細看似細「十」形（N1，`insp/title_boat_rack.png` 右圖）；船桅冇橫桁 |
| synagogue.png | 冇 | PASS | 冇 | 牆、柱、吊燈、長凳、窄窗、門、水井 |
| simons_house.png | 冇 | PASS | 冇 | 上方窗只有橫條；木閘橫條；門；水井 |
| door_evening.png | 冇 | PASS | 冇 | 窗只有直條（`insp/l3_windows.png`）、屋頂剪影、火把；背景門口光係窗光唔係人像 |

### assets/art/props/（4 張；`insp/props_icons.png`）

| 檔案 | 十 | 風 | 英 | 備註 |
|---|---|---|---|---|
| fish_basket.png | 冇 | PASS | 冇 | |
| net.png | 冇 | PASS | 冇 | 網眼係菱形 |
| towel.png | 冇 | PASS | 冇 | |
| well.png | 冇 | PASS | 冇 | 遊戲內設透明（只作點擊範圍） |

### assets/art/ui/（13 張；`insp/frames.png`、`insp/icons.png`、`insp/icon64_x8.png`、`insp/icon256_mast.png`、`insp/ui_title_bg_x2.png`、`insp/title_boat_rack.png`）

| 檔案 | 十 | 風 | 英 | 備註 |
|---|---|---|---|---|
| frame_button／_disabled／_hover／_pressed／panel／plate（6 張 24×24） | 冇 | PASS | 冇 | 純邊框，冇角花十字 |
| game_icon.png 256 | 冇 | PASS | 冇 | 船桅＋斜桁帆＋鴿子；斜桁唔成十字 |
| game_icon_64.png | 冇 | PASS | 冇 | 同上，×8 放大核對 |
| icon_pray.png | 冇 | PASS | 冇 | 合十手 |
| icon_rebuke.png | 冇 | PASS | 冇 | 張開手掌 |
| icon_stand.png | 冇 | PASS | 冇 | 盾，冇十字紋 |
| icon_witness.png | 冇 | PASS | 冇 | 鴿子（治癒／見證冇用十字形，合 ART-SPEC §4） |
| title_bg.png 640×400 | 冇十字架 | PASS | 冇 | 加里肋亞湖黃昏；左邊曬網架同 N1 一樣柱頂／橫樑略出頭；船桅冇橫桁 |

### docs/screenshots/m3/（11 張；`insp/m3shots_0..2.png`）

| 檔案 | 十 | 風 | 英 | 耶 | 名牌 | 備註 |
|---|---|---|---|---|---|---|
| 01-title.png | 冇 | PASS | 冇 | – | – | 標題已無「RPG／M2」 |
| 02-prologue.png | 冇 | PASS | 冇 | – | 對話開住冇「你」名牌 | |
| 03-synagogue.png | 冇 | PASS | 冇 | – | | |
| 04-battle.png | 冇 | PASS | 冇 | PASS | | 只有心靈安定／盤據兩條；耶穌冇數值 |
| 05-jesus-word.png | 冇 | PASS | 冇 | PASS | | 谷 1:25 |
| 06-spirit-left.png | 冇 | PASS | 冇 | PASS | | 谷 1:25–26 |
| 07-simons-house.png | 冇 | PASS | 冇 | – | 水井名牌喺井右下 | |
| 07b-simons-house-healing.png | 冇 | PASS | 冇 | – | | 谷 1:31「握住」 |
| 08-door-evening.png | 冇 | PASS | 冇 | – | | |
| 09-credits.png | 冇 | PASS | 「AI」屬已批署名 | – | | 片尾有「AI 生成」（DECISIONS 第 11 行） |
| 10-level1-objective-after-battle.png | 冇 | PASS | 冇 | – | | 戰後目標 |

**R1 結論**：62 張全部冇十字架、冇空十字架、冇寫實真人、冇多餘英文、耶穌冇數值。PASS。另 GUT `tests/content/test_m3_art.gd::test_no_english_in_visible_strings` 通過。

### R1d 耶穌唔係隊員、冇數值 — PASS
- 規則：ART-SPEC §5；DECISIONS 第 20 行（耶穌無數值、不可操控）。
- 證據：`scripts/ui/battle_view.gd` 第 90–93 行只係 `UiKit.sprite("battle/jesus")`，註明「冇數值、冇血條」；頂部只有「心靈安定」（主角）同「會堂的邪魔 盤據」兩格（`shots/b01.png`–`b14.png`）；指令只有叱責、禱告／呼求、見證、堅守／逃離；GUT `test_jesus_has_no_stats_ac15`、`test_battle_view_fonts_and_no_jesus_bar` 通過。
- 注意：戰鬥舞台耶穌企喺主角同被附者之間（同 M2 佈局一致），冇名牌、冇數值、唔可揀為目標，唔構成「隊員」。

## R2 經文逐字 — PASS
- 規則：鐵規①思高逐字；谷 1:31「握住」由專案經理 Bot 決定（已批）。
- 方法：抽出所有 `narrate/say/jesus_says(...,"谷 …")` 同 `*_TEXT/*_REF` 常數共 **20 句**，對 ccreadbible 思高谷 1 章（`/workspace/mgrpg-pr1-qa/src/ccread_mk1.html`）。
- 結果：18 句逐字一致；谷 1:31「握住」（來源頁作「握往」，屬已批更正）；谷 1:32 遊戲句末用「；」，原文為「，」（因 1:32–33 拆成兩段顯示，沿用 M2 已列非阻擋項）。新加戰鬥畫面 1:25、1:26 兩句（`battle_view.gd` 第 10–13 行）逐字一致。試玩畫面 1:15、1:17–1:34 顯示同代碼一致（`shots/p08`–`p15`、`q08`、`q09`、`q21`–`q23`、`b15`、`b18`、`b19`、`r01`、`r02`、`r15`、`d01`、`d02`、`d20`）。
- PR 內 scripts 只改咗一句非經文提示（「Enter」→「確定鍵」）。

## R3 名牌 — PASS
### R3a 水井名牌
- 代碼：`scripts/levels/level2_simons_house.gd` 第 20–22 行：點擊範圍移到 `(110,250)` 蓋住地圖已畫嘅井、精靈透明，`UiKit.set_plate_offset(well, Vector2(120, 40))` 把名牌移到井右下；`scripts/ui/ui_kit.gd` `_layout_plate` 加 `plate_offset` meta。GUT `test_level2_well_plate_is_offset` 通過。
- 試玩：`shots/well_plate_r09_crop.png`（×2 放大）——「水井」名牌喺井右下草地，冇遮住井身同轆轤；`shots/r09.png`、`shots/r10.png`。
### R3b 主角名牌
- 代碼：`scripts/levels/explore_level.gd` `_build_base()` 連 `dialogue.visibility_changed` → `_on_dialogue_visibility()`，對話開＝收起 `Plate`；序章、關 1、關 2、關 3 全部 `extends ExploreLevel`，所以一處生效。GUT `test_player_plate_hidden_while_dialogue_open` 通過。
- 試玩：序章 `shots/p03.png`（對話開，冇「你」）→ `shots/p05.png`（對話關，「你」重現）；關 1 `q01.png`／`q02.png`；關 2 `r01.png`／`r03.png`；關 3 `d01.png`／`d04.png`。全部符合。

## R4 測試、匯出、試玩、效能
### R4a GUT — PASS
Godot 4.7.2 headless：Scripts 13、Tests 86、Passing 86、Asserts 1474，`gut_exit=0`（QA box `/workspace/mgrpg-pr2-qa/gut.log`）。同 PR 描述一致。
### R4b Web 匯出＋試玩 — PASS
- `--export-release Web` `export_exit=0`；`tools/scan_export.sh`：只有允許網址（godotengine.org、scripts.sil.org/OFL、adobe.com、MDN 引擎註解），冇密鑰樣式、冇追蹤碼，`scan_exit=0`（`scan.log`）。
- headless Chromium（SwiftShader WebGL 2.0）、1280×800、hasTouch、iPad Safari UA，全程用 CDP 觸控：標題 → 序章（魚簍、漁網、村民、跟隨選擇）→ 關 1（老人、居民、經師、阿珊、婦人、附邪魔的人）→ 戰鬥（叱責／禱告，第 10 回合盤據 3 進入耶穌開口 1:25–26）→ 關 2（老渡、水井、毛巾→耶穌醫治 1:31）→ 關 3（五位病人家屬→1:34）→ 製作名單 → 章節（四關已完成）→ 關於本遊戲。Console 只有引擎啟動 log，冇錯誤。截圖：QA box `/workspace/mgrpg-pr2-qa/shots/`（p*、q*、b*、r*、d*、e*；拼圖 G1–G33）。
### R4c 效能／載入大小 — PASS
- `index.pck` 1,139,188 bytes（M2 318,352，+0.8 MB），`index.wasm` 39,514,754 bytes（不變），`index.js` 279,815。地圖 PNG 每張 ≤445 KB；最大 repo 新檔係截圖 531 KB。
- 本機 loopback 載入 `loadEventEnd` 345 ms（只作參考，唔代表網絡）。新美術對總下載量影響約 +2%，合理。
- 試玩中 SwiftShader 冇明顯卡頓；真 iPad 效能未測（見未測項）。

## R5 diff 範圍 — PASS
- 淨 diff（`origin/main...f2dbf4c`）136 檔，+3093／−336：assets/art、docs/screenshots/m3、字型子集、`project.godot`（名、版本 0.2.0-m3、圖示、boot splash、像素 filter）、scripts（UI／戰鬥畫面／名牌）、tests（`test_m3_art.gd`）、`tools/art/build_art.py`、`tools/qa/shot_m3.mjs`、`LICENSES/ASSET-LIST.csv`、`.gitignore`（加 `art-src/`）。全部屬 M3。
- 冇 `.github/` 改動；淨 diff 冇 `art-src/`。
- 密鑰：`rg` 搜 api key／secret／token／password／private key／ghp_／sk-／xox／AKIA，零命中；匯出掃描亦冇。
- ASSET-LIST 覆蓋 assets/art 全部 51 張 PNG（逐檔核對冇缺）。

---

## 非阻擋項

- **N1（十字形注意，請人手判斷）**：序章地圖兩個曬網架、標題背景左邊曬網架，柱頂略高過橫樑、橫樑略伸出柱外，交接位放大後似細「十」字（`insp/title_boat_rack.png` 中、右圖；`insp/maps_prologue_q*.png`）。整體讀落係 Π 形網架掛網，唔係十字架符號；但 ART-SPEC §4 要求「逐張檢查有無十字形」，建議修圖把橫樑兩端截齊柱外緣（或柱頂唔出頭），一勞永逸。
- **N2**：`4ebd520` 曾提交 `art-src/ai/*.jpg` 14 張（約 4 MB），`f2dbf4c` 已刪並加 `.gitignore`，但仍喺 PR 歷史。建議用 **squash merge**，否則私人 repo 歷史會帶住原圖。
- **N3**：谷 1:32 句末「；」vs 原文「，」（M2 已知，拆段顯示）。
- **N4**：`chars/healed.png` 左邊緣、`chars/tired_child.png` 右上角有零星去背殘留雜點（遊戲內縮細後幾乎睇唔到）。
- **N5**：關 2「服事中……」進度條半透明，蓋住「鄰居」名牌（`shots/r14_toast_crop.png`），只係短暫出現。
- **N6**：關 1 邪魔名牌同「附邪魔的人」名牌輕微重疊（`shots/q40.png`）；主角行近婦人時「你」名牌同「婦人」重疊（`shots/q24.png`）。
- **N7**：探索地圖冇碰撞，主角可行上牆頂（`shots/q03.png`），關 2 開場主角企喺水井上（`shots/r01.png`）。屬 M2 既有行為。
- **N8**：戰鬥子選單「逃離」冇圖示（「堅守」有），風格唔一致（`shots/b02.png`）。
- **N9**：ASSET-LIST 來源欄指向 box 路徑 `/workspace/mgrpg/art-src-ai/`，原圖唔喺任何 repo／雲端，建議另存備份以便追溯。
- **N10**：「治好的人：感謝天主！讚美耶穌醫治我們。」（關 3）屬原創台詞、冇標經文出處，符合 GUT `test_level3_healed_people_thank_god_or_jesus`；提醒 1:34 原文講耶穌唔許魔鬼說話，呢句係病人唔係魔鬼，冇衝突。

## 未測項

- 真 iPad Safari 實機（WebGL、觸控手感、記憶體、效能）——只用 headless Chromium＋iPad UA 模擬。
- 真網絡（GitHub Pages）下載時間；只量咗本機。
- 鍵盤操作（方向鍵＋確定鍵）；只測觸控。
- 「重玩會堂遭遇」、「清除存檔重新開始」、存檔跨重開瀏覽器持久化（本輪冇重測，M2 已測）。
- 戰鬥逃離分支、戰敗分支（本輪冇再行）。
- AI 工具條款／版權（屬安全 Bot MGRPG-08 範圍）。

---

# 重審 e087c75

- 審查 head：`e087c75de48f2fcab4d92fc436be28fc809a783d`（已核對同預期一致）；base main `6b5e190`
- 新 commits（HKT）：`b86b68f` 21:26（晾衫架去十字、Grok 署名同工作室連結、名牌重疊、逃離圖示）→ `e087c75` 21:42（修補晾衫架殘留淺色方塊）
- 範圍 `f2dbf4c..e087c75`：26 檔，+277／−83
- 審查時間：2026-12-02 約 21:44–22:10 HKT（UTC+8）
- 截圖：QA box `/workspace/mgrpg-pr2-qa/shots2/`；檢查圖：`/workspace/mgrpg-pr2-qa/insp2/`

## 重審結論：**PASS（有條件，冇阻擋問題）**

| # | 規則 | 首審 f2dbf4c | 重審 e087c75 |
|---|------|------|------|
| R0 | 美術來源（地圖／介面） | FAIL | **PASS（已批例外）** |
| R0b | AI 工具 | FAIL | **PASS（已批：Grok Imagine）** |
| R1a | 十字架／十字形（含曬網架） | PASS＋N1 | **PASS**（N1 已解決） |
| R1b–d | 像素卡通、唔似真人；冇多餘英文；耶穌冇數值 | PASS | **PASS** |
| R2 | 經文逐字 | PASS | **PASS**（經文檔冇改） |
| R3 | 水井名牌；對話時收起主角名牌 | PASS | **PASS** |
| R4 | GUT／匯出／試玩／效能 | PASS | **PASS**（GUT 88／88） |
| R5 | diff 範圍、密鑰 | PASS | **PASS** |
| R6 | 片尾／關於署名同工作室外連 | – | **PASS** |
| R7 | 首審非阻擋項修正（N4、N5、N6、N8、N9） | – | **PASS**（N6 有 1 處新嘅輕微貼邊，見 RN2） |
| R8 | ASSET-LIST | – | **PASS** |

## R0／R0b 已批例外 — PASS

**規則（更新）**：Jessie 親口批，2026-12-02 22:04（Asia/Tokyo）＝ **21:04 HKT**，由專案經理 Bot 轉達：（a）地圖同介面可用 AI 像素美術，作為「角色 AI／地圖介面 CC0」規則嘅例外；（b）AI 生成工具指定為 **Grok Imagine**。

**SSOT 證據**：grok-Jj PR #26（https://github.com/jessiechanchocoholic-web/grok-Jj/pull/26 ，head `a9effdb`，OPEN、未 merge，mergeable clean）。佢喺 `docs/ssot/DECISIONS.md` 加兩行（22:04 美術例外；22:18 外連例外），同埋改 ART-SPEC 頂部、§10、§10.1 表、§10.2、§10.3。我已讀晒個 diff，內容同上面規則一致。

**實作證據**：`LICENSES/ASSET-LIST.csv` 入面 46 行 AI 圖嘅工具欄都寫「AI 生成（Grok Imagine）」。可見介面冇寫「Grok Imagine」（GUT 斷言 `assert_false(joined.contains("Grok Imagine"))`）。

**注意**：PR #26 寫明「本文件唔對 Grok Imagine 法律條款作額外宣稱」。SSOT 入面暫時冇安全 Bot 條款核對嘅截圖或紀錄。R0b 以 Jessie 指定工具計 PASS；條款紀錄屬安全 Bot 範圍（非阻擋 RN4）。PR #26 未 merge 之前，main 嘅 DECISIONS／ART-SPEC 仍然係舊規則，所以 PR #26 應該同本 QA 報告一齊或者更早 merge。

## R1a 曬網架（序章地圖＋標題背景）— PASS

- 規則：ART-SPEC §4（唔可以有空十字架或十字形裝飾，要逐張檢查）。
- 證據：
  - 兩張圖嘅 Π 形曬網架已經改成**單枝斜放木竿＋掛網**。冇直柱，冇橫樑交叉，放大幾多倍都冇「十」形。
  - 檢查圖：`insp2/title_rack_old_new.png`（舊 vs 新，×6）、`insp2/prologue_racks_x6.png`（序章兩個架 ×6）、`insp2/prologue_x2.png`（全圖 ×2）。
  - 遊戲內截圖：`shots2/a12.png`（序章 1280×800）、`shots2/a10.png`（標題）。
- 像素差異範圍：`prologue.png` 只改 (144,128)–(489,193)；`title_bg.png` 只改 (0,274)–(80,347)。其餘冇變。
- 船桅冇改：只有直桅加纜繩，冇橫桁（`insp2/masts_titlebits.png`）。

## R6 片尾／關於署名同外連 — PASS

**規則**：
- DECISIONS（PR #26）22:18 Tokyo＝**21:18 HKT** 外連例外：只有「聖經故事插圖動畫工作室」可以連去 `https://bible.storygenerator.work/`。要開新分頁、noopener，URL 寫死喺常數；其餘網址仍然係純文字。
- DECISIONS 第 11 行：要保留「AI 生成」。

**逐字核對**：`scripts/ui/ui_kit.gd` 第 170–173 行：
- `GROK_CREDIT := "Created with Grok by 聖經故事插圖動畫工作室"`
- 前綴 `"Created with Grok by "` 加 `STUDIO_NAME`
- `STUDIO_URL := "https://bible.storygenerator.work/"`

逐字一致。畫面顯示亦一致：
- 片尾：`shots2/z04_credits_crop.png`
- 關於：`shots2/a16_about_credit_crop.png`

「AI 生成（像素風格）：……」仍然喺「美術」嗰行，「Created with Grok by …」另起一行（截圖 `shots2/z04.png`、`a16.png`）。

**連結實測（Web 匯出、headless Chromium、iPad UA、觸控）**：
- 片尾點工作室名 → 開新分頁 `https://bible.storygenerator.work/`，載入完成。標題係「主日福音插圖、主日學A4填色紙與聖經故事圖解漫畫｜聖經故事插圖/動畫工作室」，`window.opener === null`（即係 noopener 生效）。遊戲分頁冇受影響（`shots2/z05b.png`）。
- 關於畫面點工作室名 → 結果一樣（driver log 有紀錄）。
- 關於畫面點「Copyright … (http://www.adobe.com/)」純文字 → 冇開任何分頁（`shots2/a18.png`）。
- 由 box `curl` 直接請求個網址：HTTP 200，`text/html`，37 KB。

**「只得一個外連」**：
- `rg` 全部 `scripts/`：只有 `ui_kit.gd` 第 184 行 `JavaScriptBridge.eval("window.open('%s','_blank','noopener,noreferrer')" % STUDIO_URL)` 同第 186 行 `OS.shell_open(STUDIO_URL)`。
- 冇 `RichTextLabel` 連結，冇 `meta_clicked`，冇 `[url`。
- `about.gd` 入面其餘網址都係 `Label` 純文字。
- GUT 斷言：`_count_url_links(sc) == 1`（關於畫面只有一個可點外連）、`test_studio_link_target_is_constant_only`、OFL 係 `Label` 而唔係 `RichTextLabel`。

**同 PR #1 嘅分別（明確交代）**：PR #1 嘅關於畫面已經移除晒所有對外連結。今次係**唯一一個**新增可點外連，有 Jessie 22:18 Tokyo（21:18 HKT）批准，記錄喺 PR #26。

**匯出掃描**：
- `tools/scan_export.sh` 嘅 `ALLOWED_PREFIXES` 加咗 `https://bible.storygenerator.work/`，`docs/ci/EXPORT-SCAN.md` 有記錄呢個例外。
- 掃描結果（`scan2.log`）：允許清單係 adobe、bible.storygenerator.work、MDN、godotengine、scripts.sil.org/OFL。「冇未允許嘅外連 URL」、「冇密鑰樣式命中」、「冇分析／追蹤碼」，gitleaks 冇發現，`scan_exit=0`。
- 即係話：**掃描仍然通過，因為呢條連結已經列入白名單**。

## R7 首審非阻擋項 — PASS

| 項目 | 結果 | 證據 |
|---|---|---|
| N1 曬網架十字形 | 已解決 | 見 R1a |
| N4 去背雜點 | 已清 | `healed.png` 只改 (0,16)–(2,26)，`tired_child.png` 只改 (22,0)–(23,2)，即係原本雜點位置；`insp2/chars_icons.png`（舊／新 ×8） |
| N5「服事中……」蓋住鄰居 | 已解決 | 進度條同字移去地圖頂（y 118／150），喺 HUD 下面，冇遮任何名牌（`shots2/y04_serving_crop.png`、`y03.png`） |
| N6 名牌重疊（q40、q24） | 已解決 | 邪魔名牌 `set_plate_offset(40,-155)` 移去暗影上方，唔再蓋「附邪魔的人」（`shots2/u10_spirit_plate_crop.png`）。主角名牌改為「同其他名牌相交就收起」（`explore_level.gd::_refresh_player_plate`，每幀檢查），主角行近婦人都冇重疊（`shots2/u06.png`） |
| N8「逃離」冇圖示 | 已解決 | 新加 `ui/icon_flee.png` 21×24，係兩個像素腳印，冇十字、冇文字；戰鬥子選單顯示正常（`shots2/v02_flee_icon_x3.png`；`docs/screenshots/m3/12-flee-menu.png`）；GUT 斷言「逃離」有 icon |
| N9 ASSET-LIST box 路徑 | 已解決 | 見 R8 |

## R8 ASSET-LIST — PASS

- 冇 `/workspace` 或 `/home` 絕對路徑（`rg` 零命中）。來源欄改成「原圖留喺 repo 外／<檔名>.jpg」。
- 6 個 `ui/frame_*.png` 嘅授權類型欄寫「程式繪製」；`icon_flee.png` 亦係「程式繪製」。
- AI 圖 46 行都寫「AI 生成（Grok Imagine）」。
- 52 張 PNG 全部有登記；每行 SHA-256 前 16 位同檔案逐一核對，0 個唔一致。

## 重審逐張圖（只列 f2dbf4c→e087c75 有改或新增嘅圖）

| 檔案 | 改動 | 十 | 風 | 英 | 耶 | 備註 |
|---|---|---|---|---|---|---|
| assets/art/maps/prologue.png | 改曬網架 | 冇 | PASS | 冇 | – | 斜竿＋網；殘留淺色方塊已清 |
| assets/art/ui/title_bg.png | 改曬網架 | 冇 | PASS | 冇 | – | 斜竿＋網；左下仍有一個約 15×4 px 嘅淺色 Π 形殘線（RN1），唔係十字 |
| assets/art/chars/healed.png | 去雜點 | 冇 | PASS | 冇 | – | |
| assets/art/chars/tired_child.png | 去雜點 | 冇 | PASS | 冇 | – | |
| assets/art/ui/icon_flee.png | 新增 | 冇 | PASS | 冇 | – | 腳印 |
| docs/screenshots/m3/01-title.png | 重拍 | 冇 | PASS | 冇 | – | |
| docs/screenshots/m3/02-prologue.png | 重拍 | 冇 | PASS | 冇 | – | 斜竿網架；對話時冇「你」名牌 |
| docs/screenshots/m3/03-synagogue.png | 重拍 | 冇 | PASS | 冇 | – | 邪魔名牌喺上方 |
| docs/screenshots/m3/07-simons-house.png | 重拍 | 冇 | PASS | 冇 | – | |
| docs/screenshots/m3/08-door-evening.png | 重拍 | 冇 | PASS | 冇 | – | |
| docs/screenshots/m3/09-credits.png | 重拍 | 冇 | PASS | 只有已批署名 | – | 有「AI 生成」同「Created with Grok by …」 |
| docs/screenshots/m3/10-level1-objective-after-battle.png | 重拍 | 冇 | PASS | 冇 | – | |
| docs/screenshots/m3/11-about.png | 新增 | 冇 | PASS | 只有已批署名／OFL／字型版權 | – | |
| docs/screenshots/m3/12-flee-menu.png | 新增 | 冇 | PASS | 冇 | PASS | 耶穌冇數值；逃離有圖示 |

檢查圖：`insp2/m3shots_0..2.png`、`insp2/chars_icons.png`、`insp2/title_small_artifact_x8.png`。其餘冇改嘅圖沿用首審結果（逐張表見上文）。

## R2–R5 回歸 — PASS

- **R2 經文**：`data/`、`prologue.gd`、`level2_*.gd`、`level3_door.gd` 冇改；`level1_synagogue.gd` 只加名牌偏移；`battle_view.gd` 只加圖示。經文句同首審一樣逐字一致；試玩所見 1:15、1:25、1:30、1:31、1:34 都正確。
- **R3 名牌**：
  - 水井名牌仍然喺井右下（`shots2/x01.png`）。
  - 對話開住時，主角名牌喺序章、關 1、關 2、關 3 都收起（`shots2/t02.png`、`u01.png`、`x02.png`、`w01.png`）。
  - 新邏輯（相交就收起）由 `_process` 每幀呼叫，冇見閃爍。
- **R4**：
  - GUT：Scripts 13、Tests **88**、Passing **88**、Asserts **1517**，`gut_exit=0`（`gut2.log`）。
  - Web 匯出 `export_exit=0`；掃描 `scan_exit=0`。
  - 觸控試玩（headless Chromium SwiftShader WebGL 2.0、1280×800、hasTouch、iPad Safari UA）：標題 → 序章 → 關 1 → 戰鬥（第 10 回合耶穌開口 1:25–26）→ 關 2 → 關 3 → 片尾 → 章節 → 標題 → 關於，全程冇錯誤。
  - 大小：`index.pck` 1,139,564 bytes（+376 B），`index.wasm` 冇變。
- **R5**：
  - 淨 diff `origin/main...e087c75`：141 檔，+3306／−355，全部係 M3 範圍。
  - 冇 `.github/`；淨 diff 冇 `art-src/`。
  - 密鑰：`rg` 唯一命中係 `scan_export.sh` 入面嘅 `SECRET_RE` 變數名，唔係密鑰。

## 重審非阻擋項

- **RN1**：`title_bg.png` 左下（約 x 58–73、y 338–343）有一個淺色 Π 形細殘線（`insp2/title_small_artifact_x8.png`），係改圖留低嘅痕跡。唔係十字，縮細後幾乎睇唔到，建議下次順手清走。
- **RN2**：關 1 嘅「會堂的邪魔」名牌移上去之後，右下角同「經師」名牌左上角貼住，重疊大約 6 px，但字冇被遮（`shots2/u10_corner_x6.png`）。
- **RN3**：`icon_flee.png` 腳印偏細、對比偏低，同其他金色或膚色圖示比較，視覺份量弱少少。風格仍然係像素，可以接受。
- **RN4**：SSOT 冇 Grok Imagine 條款核對紀錄（PR #26 唔作法律宣稱），建議安全 Bot 補記。
- **RN5**：grok-Jj PR #26 未 merge，DECISIONS／ART-SPEC 喺 main 仍然係舊規則。mark-gospel-rpg PR #2 合併前，應該先 merge PR #26。
- **沿用**：N2（art-src 原圖留喺 PR 歷史 → 建議 squash merge）、N3（谷 1:32 句末「；」）、N7（地圖冇碰撞）。

## 重審未測項

- 真 iPad Safari 實機：Safari 會唔會攔截 `window.open` 彈窗。今次喺用戶觸控事件入面呼叫，理論上應該可以，但未實機驗證。
- 真網絡載入時間；鍵盤操作；存檔跨瀏覽器重開；戰鬥逃離分支同戰敗分支。
- 關於畫面嘅 OFL 段 `https://scripts.sil.org/OFL`：今次冇捲到嗰度實際點擊，靠代碼（係 `Label`）同 GUT 斷言判斷佢唔可點。

## 最終判定

**mark-gospel-rpg PR #2 @ `e087c75`：PASS（有條件），冇阻擋問題。** 條件：
1. 先 merge grok-Jj PR #26（例外入 main）；
2. 用 squash merge（N2）；
3. 真 iPad Safari 由 Jessie 試玩確認（包括工作室連結）。

## SSOT

- grok-Jj branch：`docs/MGRPG-07-qa-m3-pr2-20261202`
- 報告 commit：`45b943e14f1eaaad5c3a5a5504490adf942e1ac7`（本行由後一個 commit 補上 SHA）
- 檔案：`projects/09-馬爾谷福音RPG/docs/QA_REPORT_MGRPG-07-M3-PR2.md`；`docs/ssot/STATUS.md`（MGRPG-07 行）；`docs/ssot/HANDOFFS.md`
