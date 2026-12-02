# QA 報告：mark-gospel-rpg PR #1（MGRPG-M2 原型）

> **SSOT 版本說明**：本檔由 QA Bot 本機報告 `qa-report-2026-12-02.md` 複製（任務 MGRPG-07）。文中 `shots/…`、`*.log`、`src/…`、`repo/` 等證據檔案存放喺 QA Bot box 嘅 `/workspace/mgrpg-pr1-qa/`，冇放入 grok-Jj（截圖約 230 張，避免撐大 repo）；需要時向專案經理 Bot 索取。首審原文提及「冇 push grok-Jj」係首審當時狀況；寫入 SSOT 經 Jessie 親口批（專案經理 Bot 轉達，2026-12-02）。

> **最新結論（重審 8817386，2026-12-02 19:05 HKT）：PASS（有條件），冇阻擋問題。** 見文末「重審 8817386」一節；第 0–9 節係首審（`fd57314`）原文，保留作紀錄。

- **審查對象**：https://github.com/jessiechanchocoholic-web/mark-gospel-rpg/pull/1（私人 repo，未 merge）
- **PR head SHA**：`fd57314ee1fe4c652daf6b0bcb9dc99a47c02ede`（commit `3ac1e50` feat＋`fd57314` docs 截圖；base `main` `cf5011d`）
- **PR commit 時間**：2026-12-02 18:13 HKT
- **審查時間**：2026-12-02 約 18:15–18:35 HKT
- **審查者**：QA Bot（只報專案經理 Bot）
- **對照文件**：grok-Jj `main`（淺 clone）`projects/09-馬爾谷福音RPG/` README、`docs/GDD.md`（v0.3）、`docs/ART-SPEC.md`（v0.3）、`docs/PRAYERS.md`、`docs/MGRPG-04-戰鬥系統規格.md`、`docs/MGRPG-04-Godot實作交接.md`、`docs/ssot/DECISIONS.md`
- **冇做嘅事**：冇 merge、冇留 PR comment／review、冇 push 任何 repo（包括 grok-Jj SSOT；本報告只存喺本機 `/workspace/mgrpg-pr1-qa/`）、冇用 Lovable、冇用付費 API。
- **證據位置**：截圖 `/workspace/mgrpg-pr1-qa/shots/`；GUT log `/workspace/mgrpg-pr1-qa/gut.log`；匯出 log `/workspace/mgrpg-pr1-qa/export.log`；PR 原始碼 `/workspace/mgrpg-pr1-qa/repo/`。

---

## 0. 結論摘要

| 項目 | 結果 |
|---|---|
| GUT（Godot 4.7.2 headless） | **64／64 通過**（9 個 script，1260 asserts，0 失敗，0 pending） |
| Web 匯出（`Web` preset，單執行緒） | **成功**（exit 0；`index.wasm` 39.5 MB） |
| 實機式試玩（headless Chromium＋WebGL 2／SwiftShader，1280×800，觸控 tap，iPad Safari UA） | **序章 → 關1（含戰鬥）→ 關2 → 關3 全部玩通**；另測「再想一想」、逃離確認＋逃離失敗、JesusWord 期間鎖指令、重玩會堂遭遇唔再發獎勵；console 0 錯誤 |
| 數值（hold_yield 6、§6 狀態規則、跟隨 1→4） | **PASS** |
| 鐵規 | **全部 PASS** |
| 經文逐字 | 耶穌台詞（谷 1:15、1:17、1:25）及全句引文 **PASS**；有 2 處標點差、1 處「握住／握往」待印刷本、2 處標咗章節嘅旁白唔係原文（非阻擋） |
| 原創對白神學／用語 | **PASS**（冇基督新教用語）；4 項非阻擋建議 |
| PRAYERS.md 對香港教區版本 | 天主經 **PASS**；聖母經 **FAIL（未定稿）**；大光榮頌 **FAIL（檔案冇收錄）**——唔影響本 PR（遊戲冇顯示任何禱文） |
| **整體** | **PASS（有條件）**：冇阻擋問題，可交 Jessie 試玩；非阻擋問題同 PRAYERS.md 待辦另列 |

---

## 1. 測試執行

### 規則 T-1：GUT 測試要全過
- **證據**：`godot --headless --path . -s addons/gut/gut_cmdln.gd -gexit`（Godot 4.7.2-stable，`/workspace/tools/godot/`）。`gut.log` 結尾：Scripts 9／Tests 64／Passing 64／Asserts 1260／7.7 秒；「All tests passed」；exit 0。各檔：test_encounter_gate 6、test_formulas 15、test_jesus_word 4、test_state_machine 17、test_walkthrough_synagogue 1、test_data_rules 7、test_font_coverage 1、test_level_flow 5、test_rewards 8。
- **結果**：**PASS**

### 規則 T-2：本機 Web 匯出，序章玩到關 3（iPad 尺寸／觸控）
- **證據**：`--export-release "Web"` exit 0（`export.log`）。本機 `python3 -m http.server` 開，Playwright headless Chromium：viewport 1280×800、`hasTouch: true`、iPad Safari 18 UA；全部操作用 `touchscreen.tap`。WebGL 正常：console「OpenGL ES 3.0 (WebGL 2.0) – Compatibility」，冇 error／pageerror。
  - 標題：`shots/00-load.png`、`01-title-menu.png`（虛構人物聲明、思高、存檔提示）
  - 序章：`02`–`11`（聲明、搬魚、村民、谷 1:16 旁白、谷 1:15、谷 1:17、選擇、「再想一想」回到同一畫面 `09-rethink-loop.png`）→ 章節頁跟隨程度 1 `12-hub-after-prologue.png`
  - 關1：`13b`–`18f`（會堂老人、谷 1:21／1:22、居民、經師、谷 1:23-24、阿珊、婦人、對「附邪魔的人」只出幫助文案 `18e-man.png`）；戰鬥 `20`–`30`；結算 `zz-g9.png`（1→2）
  - 關2：`32`–`34f`（谷 1:29、1:30、老渡、陪伴家人、水井、通知鄰居、谷 1:31、2→3）
  - 關3：`35`–`39f`（谷 1:32、1:33、服事提示、5 名病人／家屬、「等一陣」、谷 1:34、3→4）；`40-hub-complete.png`
  - 重玩：`41`–`45e`（逃離確認、逃離失敗、堅定叱責、JesusWord、回章節頁跟隨仍 4、見證卡不變）
- **結果**：**PASS**
- **備註**：WebGL 用 SwiftShader 軟件渲染，唔等於真 iPad Safari（見殘餘風險）。章節頁有一次第一下 tap 冇反應、第二下先入關（只見過一次，可能係模擬器現象）。

---

## 2. 數值核對（MGRPG-04；§6 為準）

### 規則 N-1：`hold_yield` = 6；會堂邪魔 24／4／2
- **證據**：`data/spirits/spirit_capernaum_synagogue.json`：hold_max 24、hold_yield 6、turmoil 4、resist 2、jesus_completes_exorcism true、jesus_word_ref「谷 1:25-26」；`battle_session.gd:51`；戰鬥畫面「壓低線 6」`shots/20-battle-start.png`。`encounter_gate.gd` 另擋 hold_yield < 1 或 ≥ hold_max。
- **結果**：**PASS**

### 規則 N-2：盤據永不歸零、達壓低線即 JesusWord、敵方唔再行動
- **證據**：`battle_formulas.gd` `apply_hold_reduction = maxi(1, hold - delta)`；`battle_session.gd:131-135`；VICTORY 只喺 `complete_jesus_word()`（`:239-245`）。實機：第 7 回合叱責後 4／24 即彈「耶穌開口」，指令灰咗；JesusWord 期間撳「叱責」日誌冇多一行 `29-r7-jesusword.png`、`30-jesus-after.png`。重玩：盤據正好 6 即觸發 `zz-g17.png`。
- **結果**：**PASS**

### 規則 N-3：§6 狀態規則（§6 同 §16 表有衝突時以 §6 為準）
- **證據**：`status_instance.gd`（`fresh`＝施加嗰回合結束唔扣）、`battle_session.gd:272-291`（同 ID 唔疊加、取較強數值、重整時間）、`run_enemy_turn`（平安→堅守→護持次序，最低 0，傷害後即移除三個「直到下一次敵人行動」狀態）。實機逐回合數值同 §16 表第 1–6 回合完全一樣：20/2/24 → 18/2/24 → 18/2/17（-7）→ 15/2/17 → 15/2/14 → 12/2/14（叫囂＋動搖）→ 12/2/9（-5）→ 9/2/9 → 9/3/9（堅守清動搖）→ 8/3/9 → 11/2/9 → 10/2/9（第 6 敵方回合叫囂）`zz-g6.png`、`zz-g7.png`。
  - 第 7 回合：§16 表寫 delta 7、盤據 2，但當中假設抗拒 0；按 §6「抗拒減弱 2 個完整回合」，第 3 回合施加嘅減弱已於第 5 回合結束移除，所以第 7 回合抗拒係 2，delta = 4+1+4+0−2−2 = 5，盤據 9→4（≥1 且 ≤6，照樣入 JesusWord，冇敵方第 7 回合）。實作同 `test_walkthrough_synagogue.gd` 都跟 §6，實機見「盤據 -5」、4／24。
  - 其他：rebuke_firm 護持 −2（重玩：擾亂 4→2、叫囂 3→1）；逃離失敗加動搖、敵人照行動 `42-flee-result.png`；逃離成功率 `clamp(55+focus*5,40,90)`。
- **結果**：**PASS**（實作跟 §6）。**文件問題**：§16 表第 7 回合要改（見非阻擋 NB-1）。

### 規則 N-4：跟隨程度 1→2→3→4，只由任務結算加，重玩唔加
- **證據**：`data/quests/quests.json`（序章 set 1；會堂、西滿家、門前各 +1）；`reward_service.gd`；實機：章節頁 1 `12`、關1 結算「1 → 2」、關2「2 → 3」、關3「3 → 4」`zz-g16.png`；重玩會堂後仍係 4、見證卡無變 `zz-g19.png`。解鎖：關1 後見證（奇蹟）、深切呼求、安然堅守；關2 後堅定叱責、服事（同 §12 一致）。冇 XP 欄位（`test_data_rules.gd` 禁止鍵）。
- **結果**：**PASS**

---

## 3. 鐵規

### 規則 R-1：思高用語（人名、地名、用詞）
- **證據**：遊戲字串用：耶穌、西滿、安德肋、雅各伯、若望、載伯德、加里肋亞（海）、葛法翁、會堂、安息日、經師、附邪魔的人、西滿的岳母、谷（簡稱）。`rg` 全 repo（排除 addons）冇「上帝／主禱文／牧師／聖靈／污靈／斥責／HP／血量／經驗值／擊殺／驅離／你驅魔／你趕走／奉主的名」。
- **結果**：**PASS**

### 規則 R-2：經文逐字對照思高
對照來源：ccreadbible 思高《馬爾谷福音》第 1 章 https://www.ccreadbible.org/chinesebible/sigao/Mark_bible_Ch_1_.html ；梵蒂岡新聞室思高 PDF https://press.vatican.va/chinese/bibbia/nuovo-testamento/Vangelo-Marco_zh-t.pdf （2026-12-02 讀取）。

| 位置（檔案：行） | 遊戲文字 | 思高原文 | 結果 |
|---|---|---|---|
| `prologue.gd:57` 谷 1:15（耶穌） | 時期已滿，天主的國臨近了，你們悔改，信從福音罷！ | 同 | PASS |
| `prologue.gd:60` 谷 1:17（耶穌；前句旁白「耶穌向他們說：」） | 來跟隨我！我要使你們成為漁人的漁夫。 | 同 | PASS（原文照用，冇加減） |
| `level1_synagogue.gd:52` 谷 1:22 | 人都驚奇他的教訓，因為他教訓他們正像有權威似的，不像經師們一樣。 | 同 | PASS |
| `battle_view.gd:10` 谷 1:25（耶穌） | 耶穌叱責他說：「不要作聲！從他身上出去！」 | 同 | PASS |
| `level1_synagogue.gd:135` 谷 1:28 | 他的聲譽遂即傳遍了加里肋亞附近各處。 | 同 | PASS |
| `level2_simons_house.gd:33` 谷 1:29 | 他一出會堂，就同雅各伯和若望來到了西滿和安德肋的家裏。 | 同 | PASS |
| `level2_simons_house.gd:34` 谷 1:30 | ……有人就向耶穌提起她來**。** | ……提起她來**，** | PASS（只係句末標點） |
| `level2_simons_house.gd:68` 谷 1:31 | 耶穌上前去，**握住**她的手…… | 兩個來源都係「**握往**」 | 待印刷本（GDD §1.2-8 已判斷「握往」係誤植；我冇印刷本） |
| `level3_door.gd:32` 谷 1:32 | ……都帶到他跟前**；** | ……跟前**，** | PASS（只係標點） |
| `level3_door.gd:33` 谷 1:33 | 閤城的人都聚在門前。 | 同 | PASS |
| `level3_door.gd:71` 谷 1:34 | 耶穌治好了許多患各種病症的人，驅逐了許多魔鬼，並且不許魔鬼說話，因為魔鬼認識他。 | 同 | PASS |
| `level1_synagogue.gd:51` 谷 1:21 | 安息日，耶穌進入會堂教訓人。 | 一到安息日，耶穌就進入會堂教訓人。 | 刪節句，用書面語，又標咗章節（NB-2） |
| `level1_synagogue.gd:134` 谷 1:27 | 那人鬆了一口氣，靜靜休息。眾人都驚愕，彼此詢問。 | 眾人大為驚愕，以致彼此詢問說：…… | 前半句唔係經文，但標咗谷 1:27（NB-2） |
| 意譯旁白（谷 1:16、1:18、1:19-20、1:21、1:23-24） | 廣東話概述 | — | 同 GDD 7.2／7.3 寫法一致，唔當引文 |

- **結果**：**PASS**（耶穌台詞同全句引文都啱；非阻擋見 NB-2、NB-3）

### 規則 R-3：耶穌唔可以操控、冇數值
- **證據**：`battle_session.gd` 冇任何耶穌欄位；`explore_level.add_figure`（唔可以互動）放耶穌；`encounter_gate.gd` `narrative_only` 拒絕開戰；戰鬥畫面耶穌只係佔位色塊，冇條、冇數字 `20-battle-start.png`；喺地圖撳耶穌，主角只係行過去，冇任何互動 `16-tap-jesus.png`。
- **結果**：**PASS**

### 規則 R-4：主角永遠唔可以自己驅魔
- **證據**：冇「玩家驅離」嘅結果碼或旗標（`battle_types.gd`）；VICTORY 只經 JesusWord；勝利文案「耶穌開口／暗影散去，那人漸漸安寧。／邪魔出去了。」`30-jesus-after.png`；關3 驅魔只喺旁白（谷 1:34），冇 `start_battle`（`EncounterGate.BATTLE_SCENES` 只有會堂）；見證卡寫「（見證耶穌驅魔）」。
- **結果**：**PASS**

### 規則 R-5：指令用「叱責」，對象叫「邪魔」
- **證據**：指令列「叱責／禱告／呼求／見證／堅守／逃離」，有 rebuke_firm 時顯示「堅定叱責」；日誌正正係「你叱責邪魔。（盤據 -N）」；對手「會堂的邪魔」；勝利文案「邪魔出去了」。谷 1:34 原文用「魔鬼」，按 GDD 3.1 保留。
- **結果**：**PASS**

### 規則 R-6：冇人聲（音訊）
- **證據**：repo（排除 addons）冇 .ogg／.wav／.mp3／.opus／.flac；冇 `AudioStreamPlayer`；`LICENSES/ASSET-LIST.csv` 列明「無音訊」。匯出多咗嘅 `index.audio*.worklet.js` 係引擎標準檔，唔係素材。
- **結果**：**PASS**

### 規則 R-7：遊戲內唔念正式禱文
- **證據**：「禱告／呼求」日誌只係「你禱告呼求。（心靈安定回復 N，專注 -1）」；全 repo 冇天主經／聖母經／光榮頌／亞孟等字。
- **結果**：**PASS**

### 規則 R-8：冇十字形或空十字架
- **證據**：冇圖像素材（`find` 只搵到 docs 截圖）；角色全部係程式畫嘅圓角色塊，寫住「佔位」；所有截圖都睇過，冇十字形。`ui_kit.gd:4` 註明唔畫十字形。匯出 icon／splash 係 Godot 預設機械人 logo，冇十字 `zz-icons.png`。
- **結果**：**PASS**（正式素材到位之後要再審，見殘餘風險）

### 規則 R-9：唔似真人
- **證據**：只有平面色塊加文字，冇臉、冇相片 `shots/*`。
- **結果**：**PASS**

---

## 4. 原創 NPC 對白同旁白（神學／天主教用語）

### 規則 C-1：冇基督新教或錯誤用語，冇將原創說話放落耶穌口中，冇貶低被附者
- **證據**：所有原創字串都喺 `scripts/levels/*.gd`、`scripts/ui/*.gd`、`data/*.json`。冇「上帝／主禱文／牧師／聖靈／弟兄姊妹聚會」等字。耶穌只講谷 1:15、1:17、1:25。「附邪魔的人」有尊嚴：「佢係受苦、需要幫助嘅人，唔係敵人。」（`level1_synagogue.gd:113`）。選項都係陪伴／幫手，冇暴力或嘲笑。
- **結果**：**PASS**
- **建議**：見 NB-4 至 NB-7。

---

## 5. PRAYERS.md 對香港教區版本

### 規則 P-1：天主經
- **PRAYERS.md**：我們的天父，願祢的名受顯揚；願祢的國來臨；願祢的旨意奉行在人間，如同在天上。求祢今天賞給我們日用的食糧；求祢寬恕我們的罪過，如同我們寬恕別人一樣；不要讓我們陷於誘惑；但救我們免於凶惡。亞孟。
- **對照**：天主教香港教區 教區婚姻與家庭牧民委員會 https://dpcmf.catholic.org.hk/2025/05/23/tianzhujing/ （2026-12-02 直接下載）：**逐字一樣**（包括祢、食糧、誘惑、凶惡、亞孟同分號）。聖瑪加利大堂 https://smc.catholic.org.hk/prayers/ ：字一樣，只係用逗號。另見：海星堂〈慈悲串經〉用「阿們」；海星堂〈日常祈禱經文〉用「你」。
- **結果**：**PASS**（同教區網上版本一樣；未見印刷本，見殘餘風險）

### 規則 P-2：聖母經
- **PRAYERS.md**：狀態「待核」，冇定採用文字。
- **對照**：
  - 天主教香港教區週報《公教報》〈句斟字酌「滿被聖寵者」〉（2014-09-12）https://kkp.org.hk/past/detail/36719/ ：語體文上半段「萬福瑪利亞／你充滿聖寵／主與你同在／你在婦女中受讚頌／你的親子耶穌同受讚頌」（用「你」）。
  - 聖瑪加利大堂 https://smc.catholic.org.hk/hail_mary/ ：「萬**褔**瑪利亞，你充滿聖寵！主與你同在。你在婦女中受讚頌，你的親子耶穌同受讚頌。天主聖母瑪利亞，求你現在和我們臨終時，為我們罪人祈求天主。亞孟。」（「褔」應係「福」嘅誤植）
  - 海星堂 https://star.catholic.org.hk/zh/category/common-prayers/ ：同一網站兩個版本，〈慈悲串經〉用「妳」＋「阿們」，〈聖母經〉用「你」＋「亞孟」。
  - 教區禮儀委員會 http://www.catholic-dlc.org.hk/rosary.htm ：只有又聖母經（亦係你／妳混用），冇聖母經全文；《教會聖事簡編》PDF 用 box 下載同 archive.org 都係 HTTP 500。
- **差異**：① 你／妳；② 福／褔；③ 亞孟／阿們；④ 標點（！／，／。）。
- **建議採用（待印刷本確認）**：萬福瑪利亞，你充滿聖寵，主與你同在，你在婦女中受讚頌，你的親子耶穌同受讚頌。天主聖母瑪利亞，求你現在和我們臨終時，為我們罪人祈求天主。亞孟。
- **結果**：**FAIL**（PRAYERS.md 未定稿，未可以放入遊戲；本 PR 冇用，唔阻擋）

### 規則 P-3：光榮頌／大光榮頌
- **PRAYERS.md**：只有聖三光榮經（小光榮頌）：「願光榮歸於父，及子及聖神，起初如何，今日亦然，直到永遠。亞孟。」——同聖瑪加利大堂〈聖三光榮經〉字同標點都一樣；同一頁〈聖母讚主曲〉同聖愛德華堂 https://st-edward.catholic.org.hk/issue02.php 就寫「願光榮歸於父、及子、及聖神。起初如何，今日亦然，直到永遠。亞孟。」（只係標點唔同）。**大光榮頌（彌撒光榮頌）冇收錄**。
- **香港教區版本（供文件 Bot 補入）**：教區禮儀委員會〈彌撒常用經文〉http://catholic-dlc.org.hk/eu_1.pdf （box 打唔開，只讀到搜尋摘錄）：「天主在天受光榮。主愛的人在世享平安。主、天主、天上的君王，全能的天主聖父，我們爲了**你**無上的光榮，讚美你、稱頌你、朝拜你、顯揚你、感謝你。主、耶穌基督、獨生子；主、天主、天主的羔羊，聖父之子；除免世罪者，求你垂憐我們。除免世罪者，求你俯聽我們的祈禱。坐在聖父之右者，求你垂憐我們；因爲只有你是聖的，只有你是主，只有你是至高無上的。耶穌基督，你和聖神，同享天主聖父的光榮。亞孟。」同一網站 2025 年講座 PDF（http://catholic-dlc.org.hk/新界西南總鐸區禮儀培育講座5.pdf ，搜尋摘錄）用「**祢**」，字句一樣。差異：你／祢；「全能的天主聖父」前用逗號定頓號。
- **結果**：**FAIL**（大光榮頌冇收錄；本 PR 冇用，唔阻擋）

---

## 6. 阻擋問題

**冇。**

---

## 7. 非阻擋問題（建議交開發 Bot／文件 Bot）

- **NB-1（文件）**：MGRPG-04 §16 表第 7 回合（delta 7、盤據 2、抗拒 0）同 §6「抗拒減弱 2 個完整回合」有衝突。實作跟 §6 係啱嘅（delta 5、盤據 4，照樣 ≤6 入 JesusWord）。開發 Bot 喺 `test_walkthrough_synagogue.gd` 註明「要批准例外」——請專案經理 Bot 確認，再叫文件 Bot 改 §16 表（AC-20 嗰句「第 7 回合叱責後盤據為 2」都要一齊改）。
- **NB-2（經文呈現）**：谷 1:21「安息日，耶穌進入會堂教訓人。」係刪節；谷 1:27 前半句「那人鬆了一口氣，靜靜休息。」唔係經文——兩句都係書面語又標咗章節，玩家會當係原文。建議：要麼用思高全句，要麼將原創／概述部分同引文分開，或者標「參閱 谷 1:xx」。
- **NB-3（經文）**：谷 1:31「握住／握往」要對思高印刷本（GDD 已列 QA 待核，我手上冇印刷本）。谷 1:30、1:32 句末標點同原文唔同（拆句造成，可以接受）。
- **NB-4（神學語氣）**：關3 唯一一句治好嘅人說話係「多謝你喺度陪住我哋。」——治病係耶穌做嘅，但感謝對象係主角。建議加一句歸光榮於天主或者望向耶穌（唔可以將新對白放落耶穌口中）。
- **NB-5（尊嚴／連貫）**：驅魔之後地圖仍然標住「附邪魔的人」，治好之後仍然標住「西滿的岳母（臥病）」。建議改做「那人」／「西滿的岳母」。
- **NB-6（任務文字）**：關2 目標最初寫「取水、毛巾、通知鄰居、陪伴家人（至少兩項）」，但「陪伴家人」唔計數（只計取水／毛巾／通知鄰居），撳完計數仍係 0／2 `zz-g11.png`。要改文字或者改邏輯。
- **NB-7（UI）**：會堂老人同老渡嘅選項出嚟時對話框係空白（冇提示句）`14b-elder-choice.png`；地圖標籤「阿珊（孩子）」爆框；地圖標籤字約 16–18 px，ART-SPEC 8 建議最少約 24 px（對話字夠大）。
- **NB-8（範圍差距，M2 可接受）**：GDD 有、但原型未做：自訂名、男／女兩款造型、改名提示、字級兩級、可選支線同「略過支線」、關1 第 5 步同三位居民對話。每關實玩大約 3–5 分鐘，同 GDD 15–30 分鐘差好遠（M2 原型可以接受，M3 前要校正）。
- **NB-9（發佈前）**：匯出 icon／splash 係 Godot 預設圖，正式發佈前要換（換嘅時候都要跟 ART-SPEC 4.2，唔可以有十字形）。GDD 11 寫 1280×720，project 用 1280×800（專案經理 Bot 指定），GDD／ART-SPEC 3.2 要同步。

---

## 8. 殘餘風險（未能測試）

1. **真 iPad Safari 未測**：只用 headless Chromium＋SwiftShader WebGL 2，加 iPad UA 同觸控模擬。真機 WebKit／WebGL、記憶體（wasm 39.5 MB）、Safari 觸控、IndexedDB 存檔（私密瀏覽）都未驗。章節頁見過一次第一下 tap 冇反應，要真機再睇。
2. **香港教區印刷本未見**：天主經／聖母經／大光榮頌只係對照教區網站同堂區網站；教區禮儀委員會 PDF（`sacraments.pdf`、`eu_1.pdf`）用 box 同 archive.org 下載都係 HTTP 500，只讀到搜尋摘錄。
3. **思高印刷本未見**：谷 1:31「握住／握往」未決。
4. **畫面細節**：數值用睇截圖核對；動畫（暗影淡出 tween）只見靜態截圖。
5. **正式美術／音樂未到位**：十字形、似真人、人聲、CC0 授權全部要喺素材入 repo 嗰陣再審。
6. **未測路徑**：第一次玩關1 嗰陣戰敗（安定 0）或第 12 回合逾時，喺遊戲入面未行過（GUT 有測）；逃離成功只喺 GUT 測（實機嗰次失敗）；重新整理網頁＝撤退未測。
7. **CI**：`docs/ci/web-ci.yml` 只係草稿，未啟用，未測。

---

## 9. 整體判定

**PASS（有條件）**——鐵規、數值、經文（耶穌台詞同全句引文）、測試同 Web 匯出都合格，冇阻擋問題，可以交 Jessie 試玩同批示。批之前建議專案經理 Bot：① 確認 NB-1（§16 表跟 §6）；② 決定 NB-2／NB-4 要唔要喺 M2 修；③ PRAYERS.md 聖母經同大光榮頌交文件 Bot 補齊，對印刷本核對之後先可以入遊戲。**唔好 merge 住**，要等 Jessie 親口批。

---

## 重審 8817386

- **重審對象**：PR #1 最終 head `8817386f95e8da4263793605be4b12e70ae81559`（`gh pr view` 確認；PR 仍 OPEN、未 merge）。首審之後新增 3 個 commit：`edccf48`（18:28 HKT，安全審查：字型署名、gitleaks、CI 草稿）、`8253684`（18:45 HKT，QA 條件：思高原文、標籤、選項、字級、章節頁點擊）、`8817386`（18:54 HKT，關於畫面改顯示 OFL 全文、移除對外連結）。
- **重審時間**：2026-12-02 約 18:47–19:05 HKT。先喺 `8253684` 開始重審，18:55 HKT 接專案經理 Bot 通知改以 `8817386` 為準，GUT／匯出／試玩全部喺 `8817386` 重做（`8253684` 嘅截圖留喺 `shots/recheck-8253684/` 作參考）。
- **冇做嘅事**：冇 merge、冇喺 mark-gospel-rpg PR #1 留 comment／review、冇 push mark-gospel-rpg、冇用付費 API、冇用 Lovable。
- **證據**：GUT `gut3.log`；匯出 `export3.log`；匯出掃描 `scan3.log`；截圖 `shots/recheck-8817386/`（109 張，`zz-*.png` 係拼圖）；思高對照 `src/ccread_mk1.html`；OFL 對照 `src/ofl_gf_notosanstc.txt`、`src/ofl_gf_b950.txt`、`src/ofl_official.txt`。

### R0. 結論一覽

| # | 項目 | 結果 |
|---|---|---|
| 1 | GUT | **77／77 通過**（12 個 script，1414 asserts，0 失敗；首審 64／64） |
| 2 | Web 匯出＋`tools/scan_export.sh` | **成功**（exit 0；`index.wasm` 39.5 MB；`index.pck` 318 KB；掃描通過：冇密鑰、冇未允許外連、冇追蹤碼） |
| 3 | 試玩：序章 → 關1（戰鬥）→ 關2 → 關3（1280×800、觸控、iPad Safari UA） | **完成**；跟隨程度 1→2→3→4；console 0 錯誤（只有瀏覽器 AudioContext 自動播放提示，冇聲音資源） |
| 4 | 谷 1:21、1:27 標出處必須逐字；虛構句唔標出處 | **PASS** |
| 5 | 谷 1:31「握住」，其餘逐字 | **PASS**（專案經理 Bot 決定：網上「握往」當手民之誤） |
| 6 | 關3 治好的人「感謝天主！讚美耶穌醫治我們。」 | **PASS**（感謝對象係天主／耶穌；冇再多謝主角） |
| 7 | 治癒後標籤「附邪魔的人」「（臥病）」移除 | **PASS** |
| 8 | 關2「陪伴家人」目標同計數一致 | **PASS** |
| 9 | 選項唔再喺空白對話框出現 | **PASS** |
| 10 | 地圖標籤 ≥ 24 px（ART-SPEC） | **部分 FAIL（非阻擋）**：人物／物件／地圖名已改 24 px；關1「會堂（佔位）」大區塊標籤仍係 20 px |
| 11 | 章節頁第一下輕觸有效 | **PASS**（兩次由章節頁單擊即入關） |
| 12 | 聖母經／大光榮頌唔喺第一版顯示 | **PASS**（遊戲內冇任何正式禱文） |
| 13 | NB-1：grok-Jj PR #22 改正 §16 第 7 回合／AC-20 | **PASS**（盤據 4、delta 5，同 §6 同實作一致；PR #22 仍 OPEN，我冇 merge 亦冇 comment） |
| 14 | 關於畫面：冇對外連結；OFL 全文；1280×800 可讀、可觸控捲動；同官方 OFL 1.1 一致；字型版權行正確 | **PASS**（OFL 字級 18 px，低過 ART-SPEC 24 px 建議——非阻擋） |
| 15 | 首審 PASS 項目回歸 | **冇回歸**（數值、鐵規、跟隨程度、耶穌鎖定全部同首審一樣） |
| — | **整體** | **PASS（有條件）**，冇阻擋問題 |

### 規則 RR-1：GUT 要全過

**結果：PASS。** `8817386` 上 headless 執行：Scripts 12、Tests 77、Passing 77、Asserts 1414、Failing 0。新增測試：`test_scripture_labels.gd`（凡標出處嘅句子要同 `data/scripture/mark_1_sigao.json` 逐字一致、唔准範圍出處掛刪節句、1:31 要「握住」）、`test_ui_qa.gd`（選項唔空白、地圖字 ≥24、關2 文案、關3 感謝對象、關於畫面 OFL）、`test_about_credit.gd`。

### 規則 RR-2：匯出同試玩

**結果：PASS。** `--export-release Web` exit 0；`tools/scan_export.sh` 解開 PCK 22 個 `.gdc` 掃描，冇問題。試玩：

- 序章：免責聲明 → 幫手 → 谷 1:16 → 1:15 → 1:17 → 揀「再想一想」會返轉頭（`20-rethink`）→ 揀「跟隨」→ 1:18 → 虛構「你跟喺一行人後面。」（冇出處）→ 1:19 → 1:20 → 卡、跟隨 0→1（`zz-p1`～`zz-p3`）。
- 關1：intro「你跟一行人來到葛法翁。今日係安息日。」冇出處 → 老人選項有提示「你會點回應？」→ 谷 1:21 全句 → 1:22 → 居民、經師 → 虛構「忽然，會堂裏傳來喊叫聲……」冇出處 → 1:23 → 1:24 → 安撫阿珊、婦人 → 附邪魔的人 → 戰鬥（`zz-l1a`～`zz-l1d`、`zz-b1`）。
- 戰鬥：禱告、叱責、見證、叱責、堅守、禱告、叱責；盤據 24→24→17→14→9→9→9→**4**，第 7 回合入 JesusWord，指令鎖住（`56b-locked-tap`）；耶穌開口顯示谷 1:25，再顯示谷 1:26 全句同「邪魔出去了。」（`58-jw-126`）。
- 戰後：地圖標籤變「那人」；「那人鬆了一口氣，靜靜休息。」**冇出處**；之後谷 1:27 全句、1:28；跟隨 1→2。
- 關2：谷 1:29、1:30 全句 → 老渡選項有提示 → 先做「家人」，計數仍 0／2，目標寫明「陪伴家人可選，唔計進度」→ 水井、毛巾 2／2 → 谷 1:31「握住」→ 標籤變「西滿的岳母」；跟隨 2→3（`zz-l2a`、`zz-l2b`）。
- 關3：谷 1:32、1:33 → 幫 5 人 → 谷 1:34 →「治好的人：感謝天主！讚美耶穌醫治我們。」→ 卡 → 跟隨 3→4 →「谷 1 章第一版到此完結」（`zz-l3a`、`zz-l3b`）。

### 規則 RR-3：凡標出處嘅句子要係思高原文；虛構句唔標出處

**結果：PASS。** 我用程式將 `mark_1_sigao.json` 谷 1:15–34 同即日取回嘅 ccreadbible.org 思高網頁（`src/ccread_mk1.html`）逐節比對：18 節完全相同。另外 2 節唔同：

- 1:31 係「握住／握往」，已按專案經理 Bot 決定接受。
- 1:32 句末原文「，」，遊戲「；」（見 RR-N1）。

再 grep 全部 `scripts/`，標咗「谷 1:x」嘅對白都喺上表入面，同 GUT 掃描結果一致。

- 谷 1:21 而家係全句「他們進了葛法翁；一到安息日，耶穌就進入會堂教訓人。」
- 谷 1:27 而家係全句「眾人大為驚愕，以致彼此詢問說：『這是怎麼一回事？這是新的教訓，並具有權威；他連給邪魔出命，邪魔也聽從他。』」虛構嘅「那人鬆了一口氣，靜靜休息。」已拆開，冇出處。
- 序章 1:16、1:18、1:19、1:20 亦改為全句，唔再用範圍出處掛概述。
- 關卡標題、見證卡用「谷 1:21-28」呢類範圍做標題，唔係引文，可以接受。

### 規則 RR-4：谷 1:31

**結果：PASS。** 「耶穌上前去，握住她的手，扶起她來，熱症遂即離開了她；她就伺候他們。」除咗「住」字，其餘同 ccreadbible 逐字一致。`docs/SCRIPTURE-SOURCES.md` 同 JSON 註明咗決定同理由。

### 規則 RR-5：關3 感謝對象

**結果：PASS。** 「感謝天主！讚美耶穌醫治我們。」感謝同讚美都歸天主／耶穌，係天主教常用講法，冇將新對白放落耶穌口中。舊句「多謝你喺度陪住我哋」已刪，GUT 都有斷言。

### 規則 RR-6：治癒後標籤、關2 目標、選項提示、地圖字級、章節頁點擊

- 標籤：**PASS**。戰鬥畫面同地圖都變「那人」；關2 變「西滿的岳母」。
- 關2：**PASS**。目標同計數一致，「家人」唔計數，有寫明。
- 選項：**PASS**。全部選項都有提示句（「你會點回應？」「你會點做？」「你想點樣幫手？」「這句話，你也聽見了。」），而家冇提示句都會自動補「請選擇：」。
- 字級：**部分 FAIL**。`UiKit.placeholder` 預設、互動物件、人物、地圖名、海都已改 24 px，但 `level1_synagogue.gd:20` 嘅「會堂」大區塊仍係 `20`（見 RR-N2）。
- 章節頁：**PASS**。由章節頁單擊「關 1」「關 2」「關 3」各一次都即刻入關（`32-l1-firsttap`、`70-l2`、`90-l3-132`）。修法係延後換場景、新畫面頭兩幀唔收輸入、清走殘留點擊。真 iPad 仍要再睇（見 RR-R1）。

### 規則 RR-7：第一版唔顯示聖母經／大光榮頌

**結果：PASS。** 喺 `scripts/`、`scenes/`、`data/`、`assets/` 用 rg 搵「萬福／聖母經／光榮頌／天主經／我們的天父／亞孟／阿們」，冇結果。試玩全程亦冇禱文畫面，只有「你禱告呼求」呢類旁白同指令名。PRAYERS.md 嘅聖母經、大光榮頌（首審 P-2、P-3 FAIL）唔影響第一版；以後入遊戲前要先定稿。

### 規則 RR-8：NB-1，grok-Jj PR #22

**結果：PASS。** 讀咗 [grok-Jj PR #22](https://github.com/jessiechanchocoholic-web/grok-Jj/pull/22)：文件 Bot 開，head `d71ad69`，OPEN、MERGEABLE，未 merge。

- MGRPG-04 §16 第 7 回合改為「你叱責邪魔。（盤據 -5）」、`delta = 4+1+4+0-2-2 = 5`、盤據 `max(1, 9-5) = 4`、4 ≤ 6 入 JesusWord，表後段落一齊改。
- AC-20、§21.1 第 7 項、`MGRPG-04-Godot實作交接.md` 測試藍本、GDD §8.3 例子都改為 4。
- §6 寫明「N 個完整回合」由下一回合起計。DECISIONS 有兩行，標明「專案經理 Bot 定；非 Jessie 親批」。
- PR head 入面 grep 唔到殘留嘅「盤據 2」「delta 7」。
- 同實作（GUT walkthrough）同我試玩嘅 9→4 一致。

我冇 merge，亦冇喺 PR #22 留 comment。

### 規則 RR-9：關於畫面（`8817386` 新改動）

**結果：PASS。**

- **冇對外連結**：`about.gd` 刪咗 `RichTextLabel`、`[url]`、`meta_clicked`、`OS.shell_open`。全部 `scripts/`、`scenes/` 都搵唔到 `shell_open`、`meta_clicked`、`[url`、`HTTPRequest`、`JavaScriptBridge`、`window.open`。`index.html` 只有兩個本機 icon `href`。剩低嘅 `http://www.adobe.com/`、`https://scripts.sil.org/OFL` 只係授權文字（普通 Label，撳唔到），掃描工具亦列做允許清單。
- **OFL 全文**：`assets/fonts/OFL.txt` 已用 `include_filter` 包入 PCK（PCK 搵到 "SIL OPEN FONT LICENSE"），遊戲內由檔案讀出顯示。
- **同官方一致**：`OFL.txt` 同 Google Fonts 上游 `ofl/notosanstc/OFL.txt` **逐字節相同**，包括 main 同 ASSET-LIST 記錄嘅 commit `b950a72`。同 openfontlicense.org 官方 OFL 1.1 範本比較，由 PREAMBLE 起只差一個行尾空格（上游原文就係咁），內容一致。
- **字型版權行**：第一行係 `Copyright 2014-2021 Adobe (http://www.adobe.com/), with Reserved Font Name 'Source'`，同上游一致。中文署名寫明 Adobe／Google、OFL 1.1、已裁剪並改名「MGRPG UI TC Subset」（冇用保留名「Source」）。
- **1280×800 可讀、觸控捲動**：用 CDP 觸控拖曳，`ScrollContainer` 順利由頂捲到 DISCLAIMER 結尾（`zz-about.png`、`06-about-end.png`）。英文字清楚，冇截字；「返回標題」正常。OFL 正文 18 px，低過 ART-SPEC 24 px 建議（見 RR-N3）。

### 規則 RR-10：首審 PASS 項目冇回歸

**結果：PASS。**

- `hold_yield` 6、24／4／2，戰鬥每回合數值同首審一樣。
- 盤據 ≥1，JesusWord 期間鎖指令。
- 耶穌冇數值、唔可以點。主角冇驅魔指令，驅魔由耶穌一句話完成。用詞係「叱責」「邪魔」。
- 冇聲音資源，冇十字形，全部係佔位色塊。
- 跟隨 1→4。思高人名地名不變。

`8253684`→`8817386` 嘅程式改動只有 `about.gd`（另有 export preset、測試、掃描腳本），遊戲流程同 `8253684` 一樣。重玩唔發獎勵呢次冇喺遊戲內再行，由 GUT `test_rewards.gd` 覆蓋。

### 重審新發現（全部非阻擋）

- **RR-N1（經文標點）**：谷 1:32 句末，ccreadbible 係「，」，JSON／遊戲係「；」。只係標點，建議跟網頁改「，」，或者喺 `SCRIPTURE-SOURCES.md` 註明。
- **RR-N2（字級）**：`level1_synagogue.gd:20` 嘅「會堂（佔位）」仍係 20 px。戰鬥面板「盤據」「心靈安定」標題 22 px、數值行 20 px；章節頁「（未有）」20 px。ART-SPEC 寫「最細不少於約 24 px」。建議美術階段一併處理。
- **RR-N3（字級）**：關於畫面 OFL 全文 18 px，清楚可讀，但低過 24 px 建議；授權文字可接受，如要跟足規範可改 22–24 px。
- **RR-N4（版面）**：改 24 px 之後，佔位方塊細嘅標籤會爆框，例如「你（佔位）」嘅「）」、「阿珊（孩子）（佔位）」、「安德肋」、「會堂的邪魔（暗影）（佔位）」、「附邪魔的人」。正式美術換圖時會消失；M2 可接受。
- **RR-N5（小事）**：關1 戰後頂欄目標仍顯示「面對會堂的邪魔：壓低盤據……」直到離開關卡；探索時主角可以行到畫面底邊外少少。

### 殘餘風險（重審後）

1. **RR-R1**：仍未喺真 iPad Safari 測，包括觸控、WebGL、記憶體、IndexedDB、章節頁點擊。
2. **RR-R2**：思高印刷本同香港教區禱文印刷本仍未見。1:31 已有專案經理 Bot 決定。
3. **RR-R3**：首審第 8 節第 4–7 項（正式美術／音樂、遊戲內敗陣／逾時／逃離成功、重新整理、CI）未變。
4. **RR-R4**：今次重審冇喺遊戲內重玩會堂戰，由 GUT 覆蓋。

### 重審判定

**PASS（有條件）**。首審 NB-2（經文標出處）、NB-3（1:31）、NB-4（感謝對象）、NB-5（標籤）、NB-6（關2 文字）、NB-7（空白選項；字級大部分），以及 NB-1（文件，PR #22）都已處理。新發現 RR-N1～N5 全部非阻擋。遊戲內冇顯示聖母經／大光榮頌，所以 PRAYERS.md 嘅 P-2、P-3 唔阻擋第一版。可交專案經理 Bot 轉 Jessie 試玩同批示；**mark-gospel-rpg PR #1 同 grok-Jj PR #22 都要等 Jessie 親口批先 merge**，QA Bot 唔會 merge。
