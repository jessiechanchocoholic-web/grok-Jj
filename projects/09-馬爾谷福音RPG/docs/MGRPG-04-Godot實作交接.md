# MGRPG-04 Godot 實作交接（技術結構建議）

- **狀態**：部分已批、部分專案經理 Bot 定（試玩後可調）、部分待 Jessie 批（本 PR。對齊 GDD v0.3／§15.4。戰鬥終結、指令「叱責」、三關＋序章、美術／音樂來源已批。數值與介面預設見規格第 19.2 節。Godot 版本釘選、託管、測試框架等見第 10.3 節，待 Jessie 批。未完成批核前，Grok Build 唔好當全部定稿開工。）
- **任務 ID**：MGRPG-04（配合戰鬥系統規格）
- **最後更新**：2026-12-02
- **致**：Grok Build（寫程式）／開發 Bot（其後整合與 code review）／QA Bot
- **必讀規格**：[MGRPG-04-戰鬥系統規格.md](./MGRPG-04-戰鬥系統規格.md)
- **專案計劃**：[../README.md](../README.md)

本文件技術選項（精確版本號、託管位置、測試框架、資料夾是否獨立 repo）仍標 **待 Jessie 批**。下列已批，唔好重問：引擎用 Godot；第一版網頁、iPad Safari、免費；遊戲程式 repo 必須私人並須 Jessie 親口批准先開；驅魔由耶穌一句話完成（玩家永不自行驅魔；盤據最低 1，壓低線 `hold_yield` 預設 6）；指令顯示名「叱責」，日誌「你叱責邪魔。（盤據 -N）」；第一版為序章＋會堂驅魔＋西滿家＋傍晚門前，不納入谷 1:35-45；**角色為 AI 卡通**（人手核對鐵規）；**地圖與 UI 用 CC0**；**音樂為 CC0、無人聲**。唔設練習戰；第 16 節只係設計用數值演練。祈禱文如顯示，只可用 PR #19 的 [PRAYERS.md](https://github.com/jessiechanchocoholic-web/grok-Jj/blob/5807a38bf03908cbe3f0c897fd110922ced364a5/projects/09-%E9%A6%AC%E7%88%BE%E8%B0%B7%E7%A6%8F%E9%9F%B3RPG/docs/PRAYERS.md)（待 QA 核對）。`guarding` 只減輕玩家受到的擾亂。

Grok Build 請等 Jessie 批核本規格與 GDD、並經專案經理 Bot 分派 MGRPG-05 後先寫程式。產出須經 QA Bot／安全 Bot 審核，未經 Jessie 批准唔好 merge、唔好公開部署。

---

## 1. 引擎、語言、渲染（建議，待批）

| 項目 | 建議 | 理由 |
|---|---|---|
| 版本 | **Godot 4.7.2-stable**（官方現時穩定版；查核日期 2026-12-02，來源：[godotengine.org](https://godotengine.org/)、[4.7.2-stable 發行頁](https://godotengine.org/download/archive/4.7.2-stable/)） | 4.8 當時只係 RC，唔建議用於要上 iPad Safari 的第一版 |
| 發行頻道 | 只用 stable，釘死補丁號於 `project.godot`／README／CI 映像 | 避免各 Bot 本機版本不一致 |
| 語言 | **只准 GDScript** | Godot 4 的 C# **不能**匯出到 Web（官方文件仍如此寫）。已批平台係網頁，故排除 C# 與 .NET 編輯器組建 |
| 渲染 | 專案主渲染用 **Compatibility**（GL Compatibility／WebGL 2.0） | Web 只支援 Compatibility；Forward+／Mobile 不能在瀏覽器跑。請由專案建立時就用 Compatibility，以免編輯器預覽同網頁觀感分歧 |
| 輸入 | 鍵鼠 + **觸控**（按鈕最小約 48×48 CSS 像素） | iPad Safari |
| 音訊 | 網頁須喺**第一次點擊／輕觸**後先解鎖 AudioContext；開場加「輕觸開始」 | 瀏覽器自動播放限制。專案經理 Bot 定，試玩後可調 |
| 解析度 | 設計解析度 **1280×800**（或 1180×820 對齊 iPad 橫向可用區），`stretch_mode = canvas_items`，`stretch_aspect = expand` | 覆蓋常見 iPad 橫／直向；戰鬥 UI 以橫向為主，直向要可捲動或自動重排，避免遮住指令鈕。專案經理 Bot 定，試玩後可調。本表其餘項（版本、語言、渲染）仍待 Jessie 批 |

升級到 4.8 stable 或之後的維護版本，須另經專案經理 Bot 請 Jessie 批，唔好私下跟 RC。

---

## 2. Web 匯出設定（建議，待批）

目標：Chrome／Firefox／**iPad Safari** 可玩。請以單線程匯出為預設。

| 匯出選項 | 建議值 | 說明 |
|---|---|---|
| Platform | Web | 第一版只出網頁 |
| Renderer | Compatibility | 見上 |
| **Use Threads / 執行緒** | **關閉**（Godot 4.3 起單線程匯出為官方建議預設） | 多線程要 `SharedArrayBuffer`，並要求伺服器送 `Cross-Origin-Opener-Policy: same-origin` 與 `Cross-Origin-Embedder-Policy: require-corp`（跨來源隔離）。**GitHub Pages 不能自訂呢啲 header**。iPad Safari 對多線程 Web 匯出亦長期較易出問題 |
| Variant | 用官方 export template，對應 4.7.2-stable | CI 下載同一版本 |
| Export With Debug | 正式包關閉；另出一組 debug 包給 QA | |
| Progressive Web App | 可選；唔可取代「關閉執行緒」。若日後改開執行緒，PWA service worker 只係 header 的權宜，iPad 仍建議先測單線程 | |
| 自訂 HTML | 加入首次輕觸解鎖音訊、載入進度、觸控 `viewport`（`width=device-width`、禁止意外縮放或按需要允許）、無第三人廣告腳本 | 跨來源隔離亦禁止任意第三方腳本；單線程則較寬鬆，但仍保持頁面乾淨 |
| 壓縮 | Gzip／Brotli 由託管端提供 | 減 iPad 首次載入 |

已知限制（實作時要寫入 QA 計劃）：Safari 對 WebGL 2.0 有較多邊緣問題；QA 必須用實體或接近的 iPad Safari 測開場、戰鬥按鈕、音訊解鎖、背景／前景切換後恢復。

---

## 3. 託管建議（建議，待批）

已批：第一版免費；重要部署須 Jessie 親口批准；`grok-Jj` 已批改私人，但執行前若會令現有 GitHub Pages（例如掃描器）失效則暫不改（見專案計劃 4.8）。遊戲程式 repo 尚未建立，須私人並經批准。

| 方案 | 適配 | 建議 |
|---|---|---|
| **Cloudflare Pages**（或現有 Cloudflare 帳戶下的 Pages 專案） | 免費額度通常夠靜態 Godot 匯出；**可設自訂 header**（若日後真的要開執行緒）；同現有 `jessiechan.workers.dev` 帳戶方向一致 | **首選建議**。預設仍用單線程匯出，header 只作後備。正式網址、是否用自訂域，待批 |
| GitHub Pages | 團隊已用來放闖關遊戲同掃描器；**不能設 COOP／COEP** | 只適合單線程匯出。若遊戲放在 `grok-Jj` 而 repo 改私人，免費帳戶 Pages 可能失效，故**唔建議**把遊戲綁死在本 repo 的 Pages |
| 獨立私人 GitHub repo ＋ Cloudflare Pages 部署 | 符合「遊戲 repo 一開始就私人」 | 建議的最終形態；開 repo 本身要 Jessie 親口批 |
| itch.io 等外站 | 單線程較易上 | 非必需；未批唔好對外公開發布 |

CI 產出放 `export/web/`（或獨立 repo 的 `gh-pages`／Pages artifact），**唔好**把大型 export 二進位長期提交到 `grok-Jj` 的 `main`。

未經 Jessie 親口批准，不得部署或公開發布（專案計劃 M4／MGRPG-09）。

---

## 4. 建議 repo 與資料夾結構（建議，待批）

規格與 SSOT 繼續留在本 repo：`projects/09-馬爾谷福音RPG/`。

遊戲程式建議日後放**獨立私人 repo**（名稱建議 `mark-gospel-rpg` 或 Jessie 另定，待批）。未開獨立 repo 之前，唔好在 `grok-Jj` 提交 Godot 專案檔（避免同掃描器 Pages、權限同歷史混在一齊）。

建議結構：

```
project.godot
README.md                          # 釘死 Godot 版本、匯出步驟、鐵規摘要
export_presets.cfg
scenes/
  battle/
    Battle.tscn
    CommandBar.tscn
    SpiritView.tscn
    StatusPips.tscn
    JesusWord.tscn               # 不可操作；谷 1:25-26
    NarrativeFinale.tscn
  world/                           # MGRPG-05 地圖；此處僅預留
  ui/
    TouchStart.tscn                # 首次輕觸解鎖音訊
scripts/
  battle/
    battle_session.gd              # class_name BattleSession
    battle_formulas.gd             # 純函數，唔依賴節點
    battle_types.gd                # enum 與資料類
    encounter_gate.gd              # class_name EncounterGate
    command_resolver.gd
    spirit_ai.gd
  progression/
    skill_unlock_service.gd
    reward_service.gd
  app/
    audio_unlock.gd
data/
  spirits/                         # JSON 或 Godot Resource（.tres）
    spirit_capernaum_synagogue.json
  encounters/
    encounter_synagogue_exorcism.json
  skills/
    unlocks.json
tests/
  battle/
    test_formulas.gd
    test_state_machine.gd
    test_encounter_gate.gd
    test_rewards.gd
    test_walkthrough_synagogue.gd
    test_jesus_word.gd
assets/
  characters/                      # 已批：AI 卡通角色，須人手核對鐵規（苦像、唔出真人樣）
  map/                             # 已批：CC0 地圖瓦片
  ui/                              # 已批：CC0 介面
  audio/
    music/                         # 已批：CC0、無人聲
    sfx/
  placeholders/                    # 素材未到位前可用幾何佔位，並標明
LICENSES/                          # 保存 CC0 授權檔與 AI 工具條款截圖
export/                            # 本機／CI 產物，gitignore
.github/workflows/
  web-ci.yml
```

資料格式建議第一版用 **JSON**（方便文件 Bot／開發 Bot 對照規格、亦方便純函數測試唔使啟動場景）。若團隊較熟 Resource，可用 `.tres` 但必須有同等 schema，並可被測試讀取。

---

## 4.1 美術與音樂資產（2026-12-02 Jessie 已批）

此條已從「建議待批」移出。細節與核對清單仍見 PR #19 `ART-SPEC.md`（本分支不改該檔；請文件 Bot 補記已批來源）。

| 類型 | 已批來源 | 實作注意 |
|---|---|---|
| 角色（主角、耶穌、居民、附邪魔的人等） | **AI 卡通**，再人手核對鐵規 | 絕對唔出真人樣或寫實真人；耶穌形象須尊重；十字架必有苦像 |
| 地圖瓦片、場景道具 | **只限 CC0** | 每包保存授權檔於 `LICENSES/`；避免 CC-BY-SA／GPL |
| UI | **只限 CC0** | 同上；觸控按鈕約 48×48 CSS 像素 |
| 音樂 | **CC0，無人聲** | 唔用有歌詞／人聲哼唱的曲子；音效同樣避免尖叫與恐怖聲 |

未有正式素材前可用幾何佔位，但目錄與授權策略必須按上表，唔好改用未批來源。

---

---

## 5. 戰鬥模組 API（建議）

全部 class_name 與訊號用英文。以下為最低限度介面，實作可加輔助方法，但**不可**加 XP、耶穌數值、對 `person` 開戰、或任何「玩家完成驅魔」的捷徑。`CommandId.REBUKE` 的介面顯示名必須是「叱責」。

### 5.1 型別（`battle_types.gd`）

```
enum ActorKind { PERSON, UNCLEAN_SPIRIT, NARRATIVE_ONLY }
enum CommandId { REBUKE, PRAY, WITNESS, STAND, FLEE }
enum BattlePhase { START, PLAYER_TURN, RESOLVE_PLAYER, ENEMY_TURN, ROUND_END, JESUS_WORD, VICTORY, RETREAT_NEED_PRAY, RETREAT_FLEE, RETREAT_TIMEOUT }
enum BattleResult { VICTORY, RETREAT_NEED_PRAY, RETREAT_FLEE, RETREAT_TIMEOUT }

class_name StatusInstance
    var id: String
    var duration: int
    var magnitude: int
```

### 5.2 `EncounterGate`

```
func can_start_battle(target) -> bool
func start_battle(target, encounter_data, player_progress) -> BattleSession
# 若 target.actor_kind != UNCLEAN_SPIRIT：唔建立 session，回傳 "BATTLE_FORBIDDEN_TARGET"
# 若 encounter.jesus_completes_exorcism != true：回傳 "BATTLE_INVALID_ENCOUNTER"
# 序章、西滿家、傍晚門前唔應呼叫本函式
```

### 5.3 `BattleSession`

建構時注入：玩家長存進度的**副本**（戰中唔寫回跟隨程度）、遭遇資料、`RandomNumberGenerator`（可注入）。

```
signal phase_changed(phase)
signal command_resolved(command_id, log_text, delta_snapshot)
signal enemy_acted(log_text, delta_snapshot)
signal jesus_word_started(scripture_ref)  # 例如 谷 1:25-26；玩家不可操作
signal battle_ended(result)          # 只發一次；Victory 必須已完成 JesusWord
signal input_locked_changed(locked)

func get_phase() -> BattlePhase
func get_legal_commands() -> PackedInt32Array   # 例如專注不足則無 PRAY
func submit_command(command_id) -> Dictionary   # 非法時 { "ok": false, "error": "COMMAND_ILLEGAL" }
func is_input_locked() -> bool
```

`submit_command` 只在 `PLAYER_TURN` 且未鎖定時生效。`JESUS_WORD`、`ENEMY_TURN` 必須鎖定。Flee 的二次確認由 UI 做，session 只接收已確認的 `FLEE`。達 `hold_yield`（預設 6）之後，session 只能進入 `JESUS_WORD`（此相位即係驅魔本身）再 `VICTORY`。盤據結算必須 `hold = max(1, hold - delta)`，不准出現 `hold == 0`，不准提供 `exorcise_by_player()` 或同等方法。

### 5.4 純函數（`battle_formulas.gd`）

必須可在無場景、無 IO 下呼叫。包括：`rebuke_delta(...)`（識別碼沿用 `rebuke`，顯示名「叱責」）、`apply_hold_reduction(hold, delta) -> int`（回傳 `max(1, hold - delta)`）、`reached_yield(hold, hold_yield) -> bool`、`pray_effect(...)`、`witness_effect(...)`、`stand_effect(...)`、`flee_chance(focus)`、`incoming_turmoil(...)`。叱責日誌格式必須恰好為 `"你叱責邪魔。（盤據 -%d）" % delta`。公式以規格第 8–9 節為準。

### 5.5 進度（戰鬥結束後先寫）

```
SkillUnlockService.refresh(progress) -> PackedStringArray  # 新解鎖的 skill_id
RewardService.apply_first_clear(progress, encounter_id, quest_id) -> Dictionary
# 禁止 xp 欄位；重打不改變 follow_level；唔設練習戰
# 奇蹟 ID 表述為見證耶穌驅魔，不是玩家驅魔
```

`JesusWord` 係 UI 場景（經文一句話），**唔係** session 內的戰鬥單位，亦唔把驅離數值算成耶穌攻擊力。

---

## 6. 資料檔 schema（建議）

`data/spirits/spirit_capernaum_synagogue.json` 示例：

```json
{
  "id": "spirit_capernaum_synagogue",
  "display_name": "會堂的邪魔",
  "scripture_ref": "谷 1:21-28",
  "hold_max": 24,
  "hold_yield": 6,
  "turmoil": 4,
  "resist": 2,
  "pattern_id": "simple_cycle",
  "jesus_completes_exorcism": true,
  "jesus_word_ref": "谷 1:25-26"
}
```

`data/encounters/encounter_synagogue_exorcism.json` 示例：

```json
{
  "id": "encounter_synagogue_exorcism",
  "spirit_id": "spirit_capernaum_synagogue",
  "quest_id": "quest_synagogue_exorcism",
  "context_witness_ids": ["synagogue_teaching"],
  "retry_allowed": true,
  "first_clear": {
    "follow_level_delta": 1,
    "miracle_id": "exorcism_capernaum_synagogue",
    "complete_quest": true
  }
}
```

`data/skills/unlocks.json` 按規格第 12 節列出條件（`min_follow_level`、`required_miracle_prefix`、`required_quest_ids`、`any_miracle` 等）。載入時須驗證：`display_name` 含「邪魔」當且僅當該檔是 spirit；不准出現 `xp`、`hp` 欄位（CI 可用簡單 JSON 檢查）。

經文句子（若日後要顯示）另放 `data/scripture/`，未審批／未核對的句子唔好進正式包。章節引用可先寫。**祈禱文**如顯示，只可從 [PRAYERS.md](https://github.com/jessiechanchocoholic-web/grok-Jj/blob/5807a38bf03908cbe3f0c897fd110922ced364a5/projects/09-%E9%A6%AC%E7%88%BE%E8%B0%B7%E7%A6%8F%E9%9F%B3RPG/docs/PRAYERS.md)（PR #19，待 QA 核對）複製到 `data/prayers/`，**不可另寫或憑記憶撰寫**。

---

## 7. 測試計劃（建議，待批）

**框架建議：GUT**（Godot Unit Test）。理由：文件多、對 GDScript 純函數友善、可 headless。gdUnit4 亦可，但請擇一並在 README 寫明；**建議先用 GUT**，待批。

測試分層：

1. **純函數**：每一條公式同邊界（規格第 17、18 節 AC-03 至 AC-07、AC-17、AC-19）。
2. **狀態機**：`EncounterGate` 拒絕對人／耶穌開戰（AC-01、AC-15）；拒絕對序章／西滿家／傍晚門前開戰（AC-21）；`jesus_completes_exorcism` 不為 true 則拒絕（AC-22）；`hold <= hold_yield` 且 `hold >= 1` 時進入 `JESUS_WORD`，播完後先可 `VICTORY`（AC-09）；全程不得出現 `hold == 0`（AC-24）；安定 0 撤退（AC-10）；12 回合未到壓低線則逾時、文案「還沒等到平靜」（AC-11）；非法指令 no-op。
3. **逃離**：注入 RNG，分別鎖定成功與失敗（AC-08）。
4. **獎勵／解鎖**：首次與重打（AC-12、AC-13、AC-14）；確認資料結構無 `xp`。
5. **設計用數值演練**（唔係遊戲內練習戰）：以規格第 16 節為藍本，逐步 assert（AC-20）。第 7 回合叱責後盤據為 2（≤ 6），不進入敵方第 7 回合，經 `JesusWord` 才勝利。期望值寫死在測試。遊戲內唔設練習戰或獨立教學戰鬥。
6. **手動／裝置**（QA Bot，MGRPG-07）：iPad Safari 觸控、音訊解鎖、直橫向、戰鬥文案與鐵規（AC-18）。

Headless 建議：

```
godot --headless --path . -s addons/gut/gut_cmdln.gd -gexit
```

CI 必須跑 headless 測試；測試失敗則唔出 Web artifact。

---

## 8. CI 建議（建議，待批）

用 GitHub Actions（遊戲私人 repo 內）：

1. 以官方或社群維護的 Godot **4.7.2-stable** 映像（釘 SHA 或精確 tag）。
2. Checkout、安裝 GUT（或把 addons 納入 repo，注意授權）。
3. Headless 跑單元測試。
4. 用同一版本 export template 做 **Web、單線程、Compatibility** 匯出。
5. 上傳 artifact 供 QA 下載試玩；**唔自動發布到公開 URL**（發布屬 MGRPG-09，須 Jessie 批）。
6. 簡單掃描 `data/**/*.json`：禁止鍵名 `xp`、`exp`、`hp`、`mp`、`exorcised_by_player`、`killed_by_player`。戰鬥遭遇必須 `jesus_completes_exorcism: true`。

`grok-Jj` 本 PR 只交文件，不加 Actions。等遊戲 repo 獲批先寫 workflow。

---

## 9. 建議實作次序（MGRPG-05 獲派後）

1. 空專案（4.7.2、GDScript、Compatibility、觸控啟動畫面）。
2. `battle_types` + `battle_formulas` + 單元測試（先全綠）。
3. `BattleSession` 狀態機 + `EncounterGate` + 獎勵／解鎖。
4. 最簡 UI（四指令顯示「叱責／禱告／呼求／見證／堅守／逃離」、兩條敘述條、日誌）；角色／地圖／UI 按已批來源，未到位則用佔位並標明。
5. 會堂一場可玩循環：盤據壓至 `hold_yield`（6）且不低於 1 → 不可操作的 `JesusWord`（谷 1:25-26，即驅魔本身）→ 勝利文案「邪魔出去了」。允許重玩，不發額外獎勵。**唔設練習戰。**
6. 確認序章、西滿家、傍晚門前無 `start_battle`。
7. Web 單線程匯出，iPad Safari 冒煙測試；音樂 CC0、無人聲，首次輕觸解鎖。
8. 交開發 Bot code review，再交 QA／安全；唔自行 merge。

---

## 10. 已批、已定與仍待批（集中）

### 10.1 已批（唔好重問）

- 驅魔終結與「叱責」用字、第一版三關＋序章、不納入谷 1:35-45；完成關 3 後跟隨程度 3→4（見戰鬥規格第 19.1 節）
- 角色 AI 卡通；地圖與 UI 為 CC0；音樂 CC0、無人聲
- 會堂戰允許重玩、不發額外獎勵；**唔設練習戰**
- 序章呈現：谷 1:17 原文＋原創旁白「這句話，你也聽見了。」（旁白唔係耶穌講）
- 祈禱文如顯示，只可用 [PRAYERS.md](https://github.com/jessiechanchocoholic-web/grok-Jj/blob/5807a38bf03908cbe3f0c897fd110922ced364a5/projects/09-%E9%A6%AC%E7%88%BE%E8%B0%B7%E7%A6%8F%E9%9F%B3RPG/docs/PRAYERS.md)（待 QA 核對）
- `guarding` 只減輕玩家受到的擾亂；被附者冇數值、唔係目標

### 10.2 專案經理 Bot 定，試玩後可調

採用戰鬥規格第 19.2 節現有預設，標示方式一律為「專案經理 Bot 定，試玩後可調」：

1. 具體數值預設（安定 20、會堂盤據 24、擾亂 4、`hold_yield` 6 等，見規格第 5、8、16 節）。
2. 介面用詞：「心靈安定」「盤據」「專注」。
3. `serve_care` 服事效率：所需操作次數或等待時間為原本的 80%。
4. 第一版不提供戰鬥中存檔；刷新或重新載入視同撤退且不發獎勵。
5. 設計解析度 1280×800。
6. 首次輕觸解鎖音訊。

### 10.3 待 Jessie 批

1. 釘用 Godot **4.7.2-stable**（唔用 4.8 RC）。
2. 只用 GDScript，並用 Compatibility 渲染器。
3. Web 匯出關閉執行緒（單線程），以遷就 iPad Safari 同 GitHub Pages 不能設 COOP／COEP。
4. 託管首選 **Cloudflare Pages**。
5. 遊戲程式用獨立私人 repo（名稱待定）；唔把 Godot 專案提交進 `grok-Jj`。
6. 測試框架用 GUT，以及對應的 CI 流程（GitHub Actions headless 測試＋匯出，但不自動公開發布）。

本 API 與資料夾結構可作為 MGRPG-05 起點，隨獨立私人 repo 一併待 Jessie 批。

要批准例外：無。

安全部署查證（官方 4.7.2 Web wasm 對 Cloudflare Pages 25 MiB 上限、免費私人 repo 密鑰掃描替代、GitHub App 單一 repo 授權）見 [MGRPG-04-安全部署查證.md](./MGRPG-04-安全部署查證.md)。該文建議項待 Jessie 批；本輪只做研究，未改任何設定。
