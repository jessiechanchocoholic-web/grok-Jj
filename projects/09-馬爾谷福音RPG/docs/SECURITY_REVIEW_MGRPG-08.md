# MGRPG-08 安全審查：AI 卡通圖條款、CC0 素材、Grok Build 寫碼權限

- **任務 ID**：MGRPG-08（專案 09 馬爾谷福音 RPG）
- **審查者**：安全 Bot ｜ **日期**：2026-12-02 ｜ **狀態**：審查中（只讀審查，冇改任何 repo／帳戶設定）
- **對象**：免費公開網頁遊戲；玩家包括兒童同家長；天主教（思高）內容。
- **審查範圍**：PR #19（ART-SPEC v0.2、GDD）、PR #18（戰鬥規格＋Godot 交接）、main 上 README／CONVENTIONS／STATUS／DECISIONS／HANDOFFS。
- **方法**：條款、授權頁、GitHub 文件全部於 **2026-12-02** 用 curl／WebFetch 即時取回；設定用 `gh api` 只讀。**唔係法律意見**；涉及版權／合約嘅結論請當風險提示。
- **提問渠道**：下面「須 Jessie 決定」只由專案經理 Bot 向 Jessie 提出。

---

## 0. 結論一覽

| # | 項目 | 判定 | 風險 | 一句講晒 |
|---|---|---|---|---|
| a1 | AI 卡通圖（角色／卡）用於免費公開遊戲 | **有條件** | 中 | 文件**未指明用邊個工具**。主要工具（xAI／OpenAI／Google／Midjourney）條款都容許用輸出，但各有條件（署名、AI 標示、輸入授權、帳戶類型）。揀定工具前唔好大量生成。 |
| a2 | AI 圖版權歸屬 | **有條件** | 中 | 條款多數寫「你擁有輸出」，但**法律上純 AI 輸出可能冇版權**（美國）；香港有「電腦產生作品」條文但未經法院測試。要做人手修改同保存記錄；唔好聲稱獨家。 |
| a3 | 內容限制（似真人、未成年、商標／畫風、宗教） | **有條件** | 中 | 取回嘅條款冇禁宗教題材；但禁侵犯版權／商標、冒充真人。兒童遊戲必須逐張人手核對。 |
| b1 | Kenney（CC0） | **可以用** | 低 | 官方寫明 CC0、毋須署名；唔好單獨用 Kenney 標誌。 |
| b2 | OpenGameArt 嘅 CC0 項目 | **有條件** | 中 | 第三方上傳嘅「CC0」可能唔準；逐件核對作者同來源。 |
| b3 | 音樂 | **有條件** | 中 | 只准 CC0＋無人聲。「免費」≠CC0（CC-BY、CC-BY-NC、音樂庫自訂授權等**唔准**）。 |
| b4 | 字型 Noto Sans TC（OFL） | **可以用** | 低 | 要附 OFL 文本；子集化後唔好用保留名稱「Source」。 |
| b5 | CREDITS／LICENSES 登記 | **必做** | 低 | 每件素材：來源 URL、作者、授權、下載日期、哈希、有冇修改。 |
| c1 | Grok Build 經 GitHub 寫碼 | **有條件** | **高（未處理前）** | **現時技術上做唔到「只准開 PR、只有 Jessie 先 merge」**：Jessie 嘅 GitHub 係免費版，私人 repo 用唔到分支保護／rulesets（已實測）。要改為「部署閘」或升級付費。 |
| c2 | Bot 共用 Jessie 本人 GitHub 身份 | **唔建議** | 中至高 | box 上 `gh` 以 Jessie 帳戶登入（scope：`repo` 等），所有 Bot 同 Jessie 分唔開，亦有能力 merge／改設定。 |
| c3 | 遊戲 repo 保持私人＋免費託管 | **有條件** | 低至中 | GitHub Pages 私人 repo 要 Enterprise Cloud 組織，**免費／Pro 個人帳戶都用唔到**；改用 Cloudflare Pages（支援私人 repo）。 |
| c4 | grok-Jj 本身設定 | **有缺口** | 中 | 仍然係 **public**（同「全部私人」鐵規唔一致）、`main` 冇保護、冇 CODEOWNERS、Dependabot 停用。 |

**高風險項目**：c1（merge 閘門無法技術強制）。其他為中／低。本審查**無發現密鑰外洩**；冇改任何設定。

---

## 1. 文件入面指明咗乜（盤點）

| 範疇 | 文件所寫 | 出處 |
|---|---|---|
| AI 卡通圖工具 | **冇指明工具。** 只寫「AI 生成卡通圖＋人手核對」，條款「待安全 Bot 核對」，核對前「唔好鎖定工具或大量生成」 | PR #19 ART-SPEC §10.1–10.2 |
| 地圖／介面 | CC0；舉例 Kenney（Tiny Town 等）；OpenGameArt 只取 CC0 | ART-SPEC §10.3 |
| 音樂／音效 | CC0、無人聲；舉例 OpenGameArt、Kenney 音訊（Music Jingles、RPG Audio、Interface Sounds）；FreePD 已關站 | ART-SPEC §10.4 |
| 字型 | Noto Sans TC（OFL 1.1），要求安全 Bot 覆核子集化 | ART-SPEC §9 |
| Grok Build | 只寫遊戲程式；唔寫設計文件；產出經 QA／安全 Bot 審先可 merge；遊戲另開**私人** repo；唔放入 grok-Jj；託管首選 Cloudflare Pages；CI 用 GitHub Actions headless 測試＋匯出，**唔自動公開發布** | 專案 09 README §3 鐵規 7、§10；PR #18 Godot 交接 |
| 資料／帳號／支付 | 第一版**冇帳號、冇支付、冇廣告、唔收集個人資料**；日後改變須先過 MGRPG-08 | GDD §9.4 |

> 因為工具未指明，§2 涵蓋最可能用到嘅工具（xAI／Grok、OpenAI、Google、Midjourney）。Adobe Firefly 條款頁被擋（HTTP 403），**未核實**。

---

## 2. (a) AI 卡通圖：工具條款與版權

### 2.1 各工具條款（2026-12-02 取回）

> xAI 同 OpenAI 嘅頁面自己標示「previous version」，可能已有新版。**揀定工具後、第一次大量生成前須重取並存檔**（截圖或 PDF 放私人遊戲 repo `LICENSES/ai-terms/`；ART-SPEC §11 第 8 項本來已要求）。

#### xAI／Grok（SpaceXSI）

| 條款 | 原文要點（英文照錄，短引） | 對本專案 |
|---|---|---|
| **消費者條款「User Content」**（Last Updated: October 27, 2026） | "To the extent permitted by applicable law, and as between you and SpaceXSI, you retain your ownership rights to the User Content."（User Content＝Input＋Output） | 輸出可歸 Jessie（受適用法律限制） |
| 同上 | "When using Output or SpaceXSI's name, logos, trademarks, or other brand elements, you are required to obtain our permission and attribute your generation of the Output to the Service, as detailed in our Brand Guidelines." | 字面用「required」。**保守做法：credits 頁寫「Created with Grok」** |
| Brand Guidelines（2025-02-14） | "If you used Grok to generate text or images, please attribute them to SpaceXSI and Grok by displaying one of the following phrases… 'Written with Grok' 'Created with Grok'"；禁 "Use our Marks in any app title, domain name…" | 同上；唔好用 Grok／SpaceXSI 標誌，或放入遊戲名／網域 |
| 同上「AI-Generated Disclosures」 | "you may be required to apply or SpaceXSI may apply a disclosure stating that the content was generated or altered by artificial intelligence." | credits 加「角色與卡牌插圖由 AI 生成，經人手核對」 |
| 同上「Our Use of User Content」 | 你授予 SpaceXSI 對 Input "irrevocable, perpetual, transferable, sublicensable, royalty-free, and worldwide" 嘅使用權；登入可揀唔畀佢哋用嚟訓練；唔登入使用則 "you grant us full rights… for product development and model training" | **唔好上載真人／兒童相片或未公開文件做參考圖**；用登入帳戶並關閉訓練選項 |
| 同上「Minimum Age」 | 用戶須 13 歲或以上；13–17 歲須家長同意 | 只係生成者年齡限制；Jessie 本人使用冇問題 |
| **AUP**（Effective: August 14, 2026） | 禁："Violating copyright, trademark, or other intellectual property law"；"Deceptively impersonating a real person"；"Sexualizing or exploiting children"；"Stripping, altering or circumventing embedded provenance metadata or watermarks" | 唔好叫 AI 畫現成角色／商標；**唔好刻意剝走水印／來源 metadata**（匯出縮圖、轉 WebP 時要保留原檔喺私人存檔） |
| **Enterprise／API 條款**（Last Updated: October 27, 2026） | Customer "owns all right, title, and interest in the Output in perpetuity and, to the fullest extent possible under applicable law, SpaceXSI hereby assigns to Customer all of its right, title, and interest in such Output"；唔准 "misrepresent that any Output was human-generated"；"Outputs are probabilistic and may not be unique" | 經 API 用，歸屬寫得更清楚；同樣要如實標示 AI |

**判定（xAI）**：消費者版＝**有條件，中**；API 版＝**有條件，低至中**。

#### OpenAI

| 條款 | 原文要點 | 對本專案 |
|---|---|---|
| Terms of Use（Effective: January 1, 2026） | "you (a) retain your ownership rights in Input and (b) own the Output. We hereby assign to you all our right, title, and interest, if any, in and to Output."；"output may not be unique and other users may receive similar output" | 擁有權寫得清楚；本次取回內容冇見強制署名條款 |
| Usage Policies（Effective: November 20, 2026） | 禁 "use of someone's likeness, including their photorealistic image or voice, without their consent in ways that could confuse authenticity"；禁性化／剝削兒童 | 同「絕不似真人」鐵規一致 |

**判定**：**有條件，低至中**。

#### Google（Gemini 等）

| 條款 | 原文要點 | 對本專案 |
|---|---|---|
| Google Terms of Service（Effective July 30, 2026） | "Some of our services allow you to generate original content. Google won't claim ownership over that content." | Google 唔主張擁有權（冇話轉讓畀你，寫法同 OpenAI／xAI-API 唔同） |
| Gemini API Additional Terms（Effective March 23, 2026） | 用戶須 18 歲以上；"will not use the Services as part of a website, application, or other service… that is directed towards or is likely to be accessed by individuals under the age of 18"；"Google may generate the same or similar content for others" | **遊戲運行時唔可即時呼叫 Gemini API**（對象有兒童）。離線生成靜態圖應該唔受此限，但須確認 |
| Generative AI Prohibited Use Policy（Last Modified: December 17, 2024） | 禁侵犯他人私隱／知識產權；禁 "Misrepresenting the provenance of generated content by claiming it was created solely by a human, in order to deceive" | 同樣要如實標示 AI |

**判定**：離線生成靜態圖＝**有條件，中**；遊戲內即時呼叫＝**唔建議**。

#### Midjourney

| 條款 | 原文要點 | 對本專案 |
|---|---|---|
| Terms of Service（Version Effective Date: May 27, 2026） | "You own all Assets You create with the Services to the fullest extent possible under applicable law."；年收入逾 100 萬美元公司須訂 Pro／Mega 先擁有；你授予 Midjourney 永久、可轉授權嘅使用權；"By default, Your Content is publicly viewable and remixable"（Stealth 須 Pro／Mega）；"You may not use automated tools to access, interact with, or generate Assets" | 預設公開同可被重混，**唔適合未發佈設計稿**；唔可用腳本自動生成 |

**判定**：**有條件，中**。

#### 共通結論

1. 免費公開遊戲：以上來源條款**都冇禁**用輸出做遊戲素材（只要守其他條款）。
2. 宗教題材：取回嘅 AUP／使用政策**冇禁宗教題材**，只禁仇恨、暴力煽動、性化兒童等。我**未逐字審盡全部子條款**；生成被拒絕時，唔好繞過安全過濾（各家條款都禁）。
3. 全部要求你自己負責內容合法同合適；xAI 條款自己警告輸出可能含 "suggestive… violence" 內容，所以兒童遊戲**必須逐張人手核對**（ART-SPEC §11 已有）。

### 2.2 版權狀態（AI 輸出未必有版權）

| 地區 | 要點 | 來源 |
|---|---|---|
| 美國 | Copyright Office Part 2（2025-01-29）：「純 AI 生成材料」唔受版權保護；"prompts do not alone provide sufficient control"；人手創作部分、**創意性選擇／編排／修改**可受保護 | copyright.gov Part 2 報告 |
| 香港 | 《版權條例》（第 528 章）第 11(3) 條：電腦產生嘅文學／戲劇／音樂／藝術作品，作者視為「為創作作品而作出必要安排嘅人」；保護期 50 年（自作品製作起）。AI 圖是否屬此類、「必要安排者」係用戶定平台，**未經香港法院測試** | 知識產權署 2024-07 諮詢文件 §2.4–2.7；HKU 圖書館指引 |

**實務含義（中風險）**：
- 純 AI 角色圖，Jessie 可能**享有有限或冇版權**，別人複製未必侵權；遊戲程式、文字、關卡設計、人手修改／編排部分仍有保護。
- 因此 credits **唔好聲稱 AI 圖「版權所有、不得轉載」**；改為「程式與設計 © Jessie；AI 圖按所用工具條款提供」。
- 增加人手貢獻同日後可舉證：保存**提示詞、生成版本、人手修圖步驟**（私人 repo `LICENSES/ai-log/`）；角色用「造型表＋人手修圖」製作。
- 反向風險：AI 輸出可能**意外酷似現有受版權角色／畫作**。唔好用「某畫家／某動畫公司風格」或現成角色名做提示詞；交圖前人手核對。天主教傳統聖像（公有領域）可作參考，但唔好照搬現代畫家聖咭作品。

### 2.3 (a) 必須條件（建議寫入 ART-SPEC／遊戲 repo 規則）

1. 揀定**一個**工具同**帳戶類型**（消費者／API），截圖存檔條款頁同日期；條款改版要重核。
2. credits 頁寫：AI 生成標示＋「Created with Grok」（如用 Grok；其他工具按其要求）。
3. 輸入（提示詞、參考圖）**唔包含**真人相片、兒童相片、未公開文件；登入帳戶並關閉「用於訓練」（如有選項）。
4. 提示詞唔引用在世藝術家、商標角色或畫風；唔試圖繞過安全過濾。
5. 保存原檔同 metadata／水印；遊戲內用嘅縮圖版本另存，唔做「刻意剝除」。
6. 鐵規逐張核對（十字架苦像、絕不似真人、思高字樣）；核對記錄同素材表一齊存檔。
7. 遊戲運行時唔呼叫任何 AI API。

---

## 3. (b) CC0 素材、音樂、字型

### 3.1 Kenney

- 官方 [Support 頁](https://kenney.nl/support)（2026-12-02）："all game assets on the asset pages are public domain licensed (CC0). You're free to use them, even in commercial projects. For full details, see the included license file or visit the asset page."
- 署名："Attribution is not required. If you want to support us mention "Kenney" or use one of the badges. Refrain from using the 'Kenney' logo seen on top of the page separately."
- 逐包頁面：Tiny Town、Music Jingles、RPG Audio、Interface Sounds、UI Pack 各頁均標示 **「CC0 License」**（2026-12-02）。
- CC0 1.0 法律文本 §4(a)："No trademark or patent rights held by Affirmer are waived, abandoned, surrendered, licensed or otherwise affected by this document."（[legalcode](https://creativecommons.org/publicdomain/zero/1.0/legalcode.en)）→ **「Kenney」名稱／標誌嘅商標權唔受 CC0 影響**：唔好將 Kenney 標誌當自己標誌，唔好暗示 Kenney 背書。
- 轉售／原包再分發：CC0 容許；但建議**唔好將原包原樣放喺公開位置**（ART-SPEC §3.5 已規定素材唔入 grok-Jj）。
- **未核實**：包內 `License.txt`（下載需互動按鈕，本次未下載）。開發 Bot 下載後須核對包內授權檔並存檔。
- **判定**：**可以用，低**。

### 3.2 OpenGameArt（OGA）

- [FAQ](https://opengameart.org/content/faq)：容許上載他人作品，要求上載者 "make absolutely certain" 授權；他人 CC0 作品只係 "we appreciate if you include a link back to the source"；"We make an effort to verify that PD content is actually in the public domain" ──平台只係**盡力核實**。
- 風險：第三方轉載者標錯 CC0；來源唔明嘅樣本／素材。
- 條件：只取**作者本人帳戶上載、頁面明確標 CC0** 嘅項目；截圖頁面（作者、授權、日期）；音樂另確認冇人聲、冇採樣；見到 CC-BY／CC-BY-SA／GPL 一律唔用。
- **判定**：**有條件，中**。

### 3.3 音樂

- 已批準則：CC0＋無人聲（ART-SPEC §10.4）。
- 「免費」≠CC0。常見陷阱：**CC-BY**（須署名）、**CC-BY-SA**（衍生須同授權）、**CC-BY-NC**（唔准商用，將來收費就出事）、音樂庫自訂「免版稅但限使用範圍」授權（例如 YouTube 音樂庫類）、AI 生成音樂（工具條款同版權另計）。以上**一律唔用，除非 Jessie 另批**。（YouTube 音樂庫條款本次**未取回核對**，只作一般提示。）
- Kenney 音訊（Music Jingles、RPG Audio、Interface Sounds）頁面標 CC0；Music Jingles 係短 jingle，未必夠做循環音樂。
- FreePD 已關站，唔好依賴（沿用 ART-SPEC 結論）。
- **判定**：**有條件，中**。

### 3.4 字型

- Noto Sans TC 嘅 `OFL.txt`（google/fonts）首行："Copyright 2014-2021 Adobe (http://www.adobe.com/), with Reserved Font Name 'Source'"。OFL 1.1 第 3 條：Modified Version 唔可使用 Reserved Font Name。
- 即係子集化（裁剪字集）嘅字型**唔可以叫「Source …」**；改叫 `mgrpg-tc-subset` 之類即可。要隨遊戲附 OFL 全文同版權行；字型唔可單獨出售（本專案免費，冇問題）。
- 回應 ART-SPEC §9「由安全 Bot 於 MGRPG-08 覆核」。**判定：可以用，低**。

### 3.5 Godot 同其他第三方

- Godot MIT：遊戲內要附 Godot 授權文本（credits 畫面或連結 godotengine.org/license）；官方亦建議附 `GODOT_COPYRIGHT.txt`（第三方元件）。來源：[Complying with licenses](https://docs.godotengine.org/en/stable/about/complying_with_licenses.html)。
- GUT 等 addon：入 repo 前核對授權（交接文件已提醒）。

### 3.6 CREDITS／LICENSES 登記（必做）

遊戲 repo 設 `LICENSES/ASSET-LIST.csv`＋遊戲內 Credits 畫面。每件（或每包）記錄：

| 欄位 | 說明 |
|---|---|
| asset_id／檔名 | 對應 `assets/` 路徑 |
| 類型 | 圖／音樂／音效／字型／AI 圖 |
| 來源 URL | 具體頁面，唔係首頁 |
| 作者 | 帳戶名／真名 |
| 授權 | CC0 1.0／OFL 1.1／MIT／AI＋工具名＋條款版本 |
| 下載／生成日期 | YYYY-MM-DD |
| 授權證據 | 頁面截圖或包內授權檔路徑 |
| SHA-256 | 防止「換咗檔唔知」 |
| 有冇修改 | 是／否＋簡述 |
| 鐵規核對 | 音樂：無人聲；圖：十字架／似真人核對人＋日期 |
| AI 圖額外 | 工具、帳戶類型、提示詞檔路徑、人手修改記錄 |

任何一欄缺失＝唔准入 `main`。

---

## 4. (c) Grok Build 經 GitHub 寫程式：權限風險

### 4.1 現況（只讀，2026-12-02，`gh api`）

| 項目 | grok-Jj 現況 | 缺口 |
|---|---|---|
| 可見性 | **public**；GitHub Pages（legacy，`main` `/`）公開 | 同「所有 repo 一律私人」鐵規（專案 09 README §3 第 7 條）唔一致；轉私人會令 Pages 失效（見 4.4） |
| `main` 分支保護 | **冇**（API 404 "Branch not protected"） | 任何寫權限者可直推、強推、刪除 |
| Rulesets | `[]`（冇） | 同上 |
| CODEOWNERS／`.github/` | 冇 | 冇指定必須由 Jessie 審 |
| 協作者 | 只有 Jessie 帳戶 | 見 4.2：Bot 共用此身份 |
| Secret scanning／Push protection | 已啟用 | OK |
| Dependabot alerts／security updates | **停用** | 建議啟用（免費） |
| Actions | 啟用；允許所有 action；SHA pinning 關；預設 workflow 權限 **read**；Actions 不可批准 PR；外來貢獻者 PR 批准政策＝`first_time_contributors` | 預設權限 OK；建議外來 PR 改為所有外來貢獻者須批准 |
| Merge 方式 | merge／squash／rebase 全開；merge 後唔自動刪分支 | 低 |
| 其他 repo | **homework-ans、hk-revision-game 亦係 public**；其餘 6 個私人 | 同鐵規唔一致，須 Jessie 決定 |
| 方案 | `/user` API 唔回傳 plan；**私人 repo 查分支保護／rulesets 回 403 "Upgrade to GitHub Pro or make this repository public"**（biblestorygenerator、question-bank 實測） | **Jessie 帳戶＝GitHub Free：私人 repo 冇分支保護、冇 rulesets** |

### 4.2 關鍵發現

**發現 1（高）：現方案下，私人遊戲 repo 無法技術強制「只准開 PR、只有 Jessie 先可 merge」。**
- [GitHub's plans](https://docs.github.com/en/get-started/learning-about-github/githubs-plans)：Free 個人帳戶私人 repo 係 "limited feature set"；"Required pull request reviewers… Protected branches… Code owners… GitHub Pages" 列為 **Pro／Team** 私人 repo 功能。[Rulesets 文件](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets)："available in public repositories with GitHub Free… and in public and private repositories with GitHub Pro, GitHub Team, and GitHub Enterprise Cloud."
- 即係：Grok Build（或任何有寫權限嘅 token）可以直推 `main`、自己 merge、改 workflow。「唔准 merge」暫時**只係口頭規則**。

**發現 2（中至高）：Bot 同 Jessie 共用同一個 GitHub 身份。**
- box 上 `gh auth status`：以 Jessie 帳戶登入，token scope＝`gist, read:org, repo`（對所有 repo 有完整讀寫＋admin）。PR #19 等作者都係 Jessie 帳戶。
- 後果：分唔到邊個 Bot 做乜；Bot 有能力 merge、改 repo 設定（本審查自我約束冇改）。就算將來有分支保護，「PR 作者唔可以自己批准」令 Jessie 帳戶開嘅 PR 無法由同一帳戶批准。

**發現 3（中）：Grok Build 嘅 GitHub 整合係「Cursor GitHub App」，權限比「最小」闊。**
- [官方文件](https://docs.grok.com/build/agents-window/integrations/github)列出 App 權限：Repository access、Pull requests、Issues、Checks and statuses、**Actions and workflows**、**Administration（讀分支保護）**、Custom repository roles、Organization custom properties；文件寫 "All permissions follow the principle of least privilege"，亦寫設定需 "Grok Build admin access and GitHub org admin access"。
- Cloud Agent VM 內 `git`／`gh` 用「另一個較窄 token」，**唔可觸發／重跑 workflow**；如要，可加個人 PAT 作 `GH_TOKEN` secret。
- 風險：App 權限唔可自選收窄；個人（非 org）帳戶可否安裝／行為**未驗證**。

### 4.3 建議（最小權限；以下設定全部要 Jessie 批准並由 Jessie 親自操作，Bot 唔可自行改）

**A. 身份與 token**
1. 為 Grok Build 用**獨立身份**：優先 fine-grained PAT 或 GitHub App，**只授權新私人遊戲 repo**（唔係 "All repositories"）。
2. 權限只要：`Contents: Read and write`、`Pull requests: Read and write`、`Metadata: Read`。**唔要** Administration、Workflows（除非 Jessie 明確批某次需要）、Secrets、Actions、Environments、Webhooks、Deploy keys。
3. Token 設到期日（例如 30–90 日）；唔存放喺 repo；唔放 Actions secrets；懷疑外洩即撤銷重發。
4. 如必須用 Cursor GitHub App：安裝時選 **Selected repositories**＝只遊戲 repo；唔裝喺 grok-Jj 或其他 repo。
5. 其他 Bot 亦應改用**各自**限定 repo 嘅 fine-grained token，唔再共用 Jessie 本人 OAuth（現況 `repo` scope 過闊）。

**B. 「只有 Jessie 先可 merge」嘅兩條路（Jessie 揀）**
- **路 1：升級 GitHub Pro（付費）**：啟用 ruleset／分支保護：`main` 要 PR＋1 個批准＋code owner 審（CODEOWNERS：`* @jessiechanchocoholic-web`，`.github/` 同 `LICENSES/` 另列）、禁強推、禁刪除、要求狀態檢查通過、唔准繞過。**前提**：Grok Build／Bot 用**另一個身份**開 PR（發現 2），否則 Jessie 批唔到自己嘅 PR。個人 repo 無法按人限制 merge 掣（bypass list 同限制 push 嘅 team 功能屬 organization；[文件](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)），實際控制點係「**必須有 Jessie 批准先可 merge**」。此點未實測。
- **路 2：維持免費（唔付費）**：**將控制點移到部署**。Cloudflare 自動部署全部關閉（[文件](https://developers.cloudflare.com/pages/get-started/git-integration/)：Git 整合下可關閉所有分支自動部署，之後用 Wrangler 手動部署），**只由 Jessie（或經佢批准嘅部署 Bot）手動發佈**；`main` 上未批代碼唔會自動上線。加上：所有 PR 由 QA／安全 Bot 審；Jessie 每次 merge 前睇 PR。**殘餘風險**：repo 內容仍可被有寫權限者改，但唔會自動影響公開網站同兒童。
- 安全 Bot 建議：**路 2 即時做（零成本），路 1 視預算再決定**。

**C. Repo 設定（遊戲 repo 建立時）**
- 私人；唔啟用 Pages；Actions 預設 `GITHUB_TOKEN` 權限 read；**唔用 `pull_request_target`**；第三方 action 釘 commit SHA；**唔放任何 Actions secrets**（CI 只做 headless 測試＋匯出，唔部署）。
- `.gitignore` 排除 `.env`、`*.key`、`export_credentials.cfg`（Godot 匯出憑證）、`.godot/`；README 寫明「冇 API key 入 repo」。
- Dependabot：啟用 alerts／security updates／version updates（Actions 同 addon 生態）；個人免費方案可用（[Security features](https://docs.github.com/en/code-security/getting-started/github-security-features)）。
- **Secret scanning／Push protection：私人 repo 屬 GitHub Secret Protection（Team／Enterprise Cloud 付費產品）**，免費個人私人 repo 預計**用唔到**（公開 repo 先免費）。替代：Bot 提交前本機跑 gitleaks／rg 掃描，CI 加一步開源掃描（唔需 secret）。**未實測，開發 Bot 驗證**。
- Grok Build 專案設定（`.grok/config.toml`，如用）只可放 MCP／plugin／權限規則，**唔可放任何 token**。

**D. 流程**
- 每個 PR 經 QA Bot＋安全 Bot 審；安全審重點：新增依賴、新增網絡請求、外部 URL、分析／追蹤碼、`eval`／動態載入、素材授權表有冇更新。
- 遊戲包上線前：CSP／安全標頭（Cloudflare `_headers`）、唔載入外部 CDN／字型／分析腳本、存檔只用瀏覽器本地（IndexedDB）。

### 4.4 私人 repo 與公開遊戲託管

- **GitHub Pages**：官方計劃說明，Free 個人帳戶只有 "GitHub Pages in public repositories"；Pro／Team 項下註明 "To publish a GitHub Pages site privately, you need to have an organization account. Additionally, your organization must use GitHub Enterprise Cloud." → **私人遊戲 repo 用 GitHub Pages：免費版唔得；Pro 個人帳戶亦唔得**。
- **grok-Jj 轉私人嘅後果**：現有掃描器、闖關遊戲嘅 GitHub Pages 網址會失效（PR #18 §4.8 已記錄同一判斷）；要先搬去 Cloudflare（參考 `docs/HOSTING.md` 既有路線）。
- **Cloudflare Pages**：官方確認 GitHub 整合 "Both private and public repositories are supported"；Free：500 builds／月、單檔上限 **25 MiB**、20,000 檔；官方亦建議新專案用 Workers Builds（Workers Static Assets）。**開發須知**：Godot 網頁匯出嘅 `.wasm` 可能超過 25 MiB（未實測），要精簡匯出模板或另想辦法（如 R2）。
- **公開網站 ≠ 公開原始碼**：私人 repo 一樣可以喺 Cloudflare 免費公開發佈。

### 4.5 兒童／家長私隱

- GDD §9.4：冇帳號、冇支付、冇廣告、唔收集個人資料——**呢個係安全前提，本審查按此判斷**；若加分析、排行榜、留言、廣告、內購，須重新審查（GDD 已寫明）。
- Cloudflare 有一般連線日誌（IP）；標題頁加一行私隱說明：「本遊戲唔收集個人資料，進度只存喺你部裝置」。
- 唔載入任何第三方追蹤（YouTube 嵌入、Google Fonts 動態載入、分析腳本）。

---

## 5. 須做事項（按優先次序）

| # | 事項 | 負責 | 時限 |
|---|---|---|---|
| 1 | 確定 AI 圖工具＋帳戶類型，取條款存檔（§2.3 第 1 點）；揀定前唔好大量生成 | 專案經理 Bot → Jessie 揀；文件 Bot 更新 ART-SPEC | 開始生成前 |
| 2 | ART-SPEC 加入：AI 標示／署名、輸入限制、唔用在世畫家畫風、保存 metadata／提示詞記錄、CREDITS 欄位（§3.6） | 文件 Bot | 下一版 |
| 3 | 建遊戲私人 repo 前：決定路 1／路 2；Grok Build 用獨立限定 token／App（§4.3 A、B） | 專案經理 Bot → Jessie | MGRPG-05 開工前 |
| 4 | Cloudflare 自動部署預設關閉，只手動發佈（路 2） | 部署 Bot（Jessie 批） | 首次部署前 |
| 5 | Kenney／OGA／音樂下載後核對包內授權檔，填 ASSET-LIST.csv | 開發 Bot；安全 Bot 抽查 | 每批素材入庫前 |
| 6 | grok-Jj 設定缺口（§4.1）：決定可見性；啟用 Dependabot；`main` 保護（grok-Jj 係 public，免費 ruleset 可用） | Jessie（Bot 唔改設定） | 待決定 |
| 7 | 驗證：Godot wasm 大小 vs Cloudflare 25 MiB；私人 repo 免費掃密鑰替代方案 | 開發 Bot | M2 前 |

---

## 6. 須 Jessie 決定（只經專案經理 Bot 提出）

1. **AI 圖用邊個工具、用乜帳戶**（免費 Grok／付費／API）？同意 credits 寫「AI 生成＋Created with Grok（或所用工具要求嘅字句）」？
2. **接受 AI 圖可能冇版權保護**（別人可能自由複製角色圖）？唔接受就要人手重繪或委託畫師（ART-SPEC 後備 C，涉及付款，另批）。
3. **遊戲 repo 保護方案**：路 1（升級 GitHub Pro，付費）定路 2（免費，自動部署全關、只手動發佈）？
4. **Bot 身份分離**：同意為 Grok Build 同各 Bot 另建限定 token／專用帳戶（由 Jessie 親自建立同撤銷）？
5. **Grok Build 接入方式**：fine-grained PAT／專用帳戶（建議），定安裝 Cursor GitHub App（權限較闊，須只選遊戲 repo）？
6. **grok-Jj、homework-ans、hk-revision-game 嘅可見性**：維持 public（同「全部私人」鐵規唔一致，要 Jessie 明確豁免或改規則），定轉私人（Pages 掃描器／闖關遊戲要先搬）？

---

## 7. 來源（全部 2026-12-02 取回，除另註）

**AI 工具條款**
- xAI（SpaceXSI）消費者條款：https://x.ai/legal/terms-of-service （Last Updated: October 27, 2026）
- xAI Enterprise 條款：https://x.ai/legal/terms-of-service-enterprise （Last Updated: October 27, 2026）
- xAI AUP：https://x.ai/legal/acceptable-use-policy （Effective: August 14, 2026）
- xAI Brand Guidelines：https://x.ai/legal/brand-guidelines （February 14, 2025）
- OpenAI Terms of Use：https://openai.com/policies/terms-of-use/ ；ROW 版 https://openai.com/policies/row-terms-of-use/ （Effective: January 1, 2026）
- OpenAI Usage Policies：https://openai.com/policies/usage-policies/ （Effective: November 20, 2026）
- Google Terms of Service：https://policies.google.com/terms （Effective July 30, 2026）
- Gemini API Additional Terms：https://ai.google.dev/gemini-api/terms （Effective March 23, 2026）
- Google Generative AI Prohibited Use Policy：https://policies.google.com/terms/generative-ai/use-policy （Last Modified: December 17, 2024）
- Midjourney Terms of Service：https://docs.midjourney.com/hc/en-us/articles/32083055291277-Terms-of-Service （Version Effective Date: May 27, 2026）
- Adobe Firefly：https://www.adobe.com/legal/licenses-terms/adobe-gen-ai-user-guidelines.html — **HTTP 403，未核實**

**版權**
- US Copyright Office, Copyright and AI Part 2：https://copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-2-Copyrightability-Report.pdf
- 香港知識產權署，版權與 AI 諮詢文件（2024-07-08）：https://www.ipd.gov.hk/filemanager/ipd/en/share/consultation-papers/Eng-Copyright-and-AI-Consultation-Paper-20240708.pdf ；https://www.ip.gov.hk/en/types-of-ip/copyright/requirements-for-copyright/index.html
- 香港條例原文頁（elegislation.gov.hk）動態載入，本次取唔到；第 11(3) 條文字引自知識產權署文件。

**素材授權**
- Kenney Support：https://kenney.nl/support ；包頁：https://kenney.nl/assets/tiny-town 、/music-jingles 、/rpg-audio 、/interface-sounds 、/ui-pack
- CC0 1.0 Legal Code：https://creativecommons.org/publicdomain/zero/1.0/legalcode.en
- OpenGameArt FAQ：https://opengameart.org/content/faq
- Noto Sans TC OFL：https://raw.githubusercontent.com/google/fonts/main/ofl/notosanstc/OFL.txt
- Godot 授權：https://docs.godotengine.org/en/stable/about/complying_with_licenses.html

**GitHub／託管／Grok Build**
- GitHub plans：https://docs.github.com/en/get-started/learning-about-github/githubs-plans
- About protected branches：https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
- About rulesets：https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets
- GitHub security features：https://docs.github.com/en/code-security/getting-started/github-security-features
- Grok Build GitHub 整合：https://docs.grok.com/build/agents-window/integrations/github
- Cloudflare Pages Git 整合：https://developers.cloudflare.com/pages/get-started/git-integration/ ；限制：https://developers.cloudflare.com/pages/platform/limits/
- grok-Jj 設定：`gh api repos/jessiechanchocoholic-web/grok-Jj`（及 `/branches/main/protection`、`/rulesets`、`/actions/permissions`，2026-12-02 只讀）

---

## 8. 限制同未核實

- 唔係法律意見；條款頁可能有新版，**生成前重核**。
- 未下載 Kenney 壓縮包核對包內 `License.txt`；未取回 YouTube 音樂庫、Adobe 條款。
- 未實測：Godot wasm 大小 vs 25 MiB；Cursor GitHub App 可否裝喺個人（非 org）帳戶；免費私人 repo 嘅 secret scanning；個人 repo 能否按人限制 merge。
- 本審查冇改任何 repo／帳戶設定，冇用 Lovable，冇向 Jessie 直接提問。
