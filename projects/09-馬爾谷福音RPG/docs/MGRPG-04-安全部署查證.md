# MGRPG-04 安全部署查證（只讀研究）

- **狀態**：研究紀錄；建議項一律 **待 Jessie 批**。本輪**沒有**改任何 GitHub／Cloudflare 設定，亦**沒有**安裝引擎、工具或 CLI。
- **任務關聯**：MGRPG-04（配合 Godot 實作交接）；由專案經理 Bot 轉達安全 Bot 於 [PR #20](https://github.com/jessiechanchocoholic-web/grok-Jj/pull/20) 提出的三項查證。
- **查證日期**：2026-12-02（HKT）
- **負責**：開發 Bot
- **相關文件**：[MGRPG-04-Godot實作交接.md](./MGRPG-04-Godot實作交接.md)

本文只記錄官方文件與官方發行檔的量度結果，唔作上線或改設定。託管與掃描方案的取捨見第 4 節，**待 Jessie 批**。

---

## 1. Godot 4.7.2 Web 匯出 `.wasm` 對 Cloudflare Pages 單檔上限

### 1.1 Cloudflare Pages 單檔上限（官方）

[Cloudflare Pages 限制](https://developers.cloudflare.com/pages/platform/limits/) 寫明：

> The maximum file size for a single Cloudflare Pages site asset is **25 MiB**.

同一頁建議：超過此上限的檔案，可上傳到 [R2](https://developers.cloudflare.com/r2/platform/limits/)，再用公開 bucket 或自訂域（例如 `static.example.com`）提供。

[Direct Upload](https://developers.cloudflare.com/pages/get-started/direct-upload/) 亦列 Wrangler 與拖放上傳均為單檔 **25 MiB**。此上限係**上傳的檔案本身**大小，唔係瀏覽器下載時經 gzip／Brotli 壓縮後的傳輸大小。把未壓縮的 37 MiB `.wasm` 直接上傳會被拒；主機其後即使會即時壓縮，亦無助於通過上傳檢查。

**Workers Static Assets 並非放寬此上限的出路。** [Workers 限制](https://developers.cloudflare.com/workers/platform/limits/) 列明：免費與付費計劃的「Individual Static Asset file size」同樣為 **25 MiB**。

R2 物件上限為 **每物件 5 TiB**（[R2 限制](https://developers.cloudflare.com/r2/platform/limits/)）。官方亦註明 `r2.dev` 有速率限制，**唔適合生產環境**；生產應用自訂域。

### 1.2 官方 Godot 4.7.2-stable Web 模板的 `.wasm` 大小

來源：官方發行頁 [Godot 4.7.2-stable](https://github.com/godotengine/godot/releases/tag/4.7.2-stable)（發布於 2026-08-18T16:12:28Z）中的 `Godot_v4.7.2-stable_export_templates.tpz`（1,281,349,702 bytes）。

2026-12-02（HKT）以 HTTP Range 只讀取該檔內的 8 個 `templates/web_*.zip`，再量其中 `.wasm`／`.js` 的未壓縮大小，並用 Python `gzip` 壓縮等級 9（`mtime=0`）估算壓縮後大小。**沒有安裝 Godot 或匯出模板。** 官方模板本身**不含**已預先 gzip 的 wasm 上傳檔。

25 MiB = 26,214,400 bytes。

第一版交接建議用**單執行緒 Release**（對應模板 `web_nothreads_release.zip`；官方文件自 4.3 起以單執行緒為預設／首選，見 [Exporting for the Web](https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_web.html)）。該引擎檔：

| 項目 | 數值 |
|---|---|
| 檔名（模板內） | `godot.wasm`（匯出後通常為 `index.wasm`） |
| 未壓縮 | **39,514,754 bytes（37.684 MiB）** |
| 本地 gzip -9 | 10,054,758 bytes（9.589 MiB） |
| 對比 Pages 25 MiB | **超出 13,300,354 bytes（約 12.68 MiB）** |

其餘官方 Web 模板引擎檔（主 `.wasm` 或 dlink 的 `godot.side.wasm`）同樣全部超過 25 MiB：

| 模板 zip | 引擎檔 | 未壓縮（bytes / MiB） | gzip -9（bytes / MiB） | 超過 25 MiB？ |
|---|---|---|---|---|
| `web_nothreads_release.zip`（單執行緒 Release，第一版建議） | `godot.wasm` | 39,514,754 / 37.684 | 10,054,758 / 9.589 | **是** |
| `web_release.zip`（多執行緒 Release） | `godot.wasm` | 38,820,072 / 37.022 | 10,093,002 / 9.625 | **是** |
| `web_nothreads_debug.zip` | `godot.wasm` | 37,902,138 / 36.146 | 10,027,646 / 9.563 | **是** |
| `web_debug.zip` | `godot.wasm` | 38,349,395 / 36.573 | 10,126,269 / 9.657 | **是** |
| `web_dlink_nothreads_release.zip` | `godot.side.wasm` | 44,078,870 / 42.037 | 10,474,784 / 9.990 | **是** |
| `web_dlink_release.zip` | `godot.side.wasm` | 43,275,872 / 41.271 | 10,463,347 / 9.979 | **是** |

dlink（GDExtension）變體的主 `godot.wasm` 約 1.4–1.5 MiB，低於上限，但伴隨的 `godot.side.wasm` 仍約 41–42 MiB，同樣無法直接上傳到 Pages。

官方文件亦寫：`.wasm`「usually large」，gzip 後大約可壓到原本的四分一，並可用 Brotli 再細；[GitHub Pages 會即時做 gzip](https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_web.html)。呢個講嘅係**傳輸**大小，唔改變 Pages「上傳檔不得超過 25 MiB」的限制。實際 gzip -9 約為官方單執行緒 Release wasm 的 25.4%，與「約四分一」相符。

**結論（事實，非決定）**：用官方 4.7.2-stable 預設 Web 模板匯出的引擎 `.wasm`（單執行緒或多執行緒、Release 或 Debug）**都不能**原樣作為 Cloudflare Pages（或 Workers Static Assets）的站點資產上傳。

### 1.3 若超過上限：可考慮的緩解（均待 Jessie 批）

下列只係可行方向，本輪**未實作、未編譯自訂模板、未改託管**。

1. **自訂匯出模板（關掉模組／為體積優化）**  
   官方說明見 [Optimizing a build for size](https://docs.godotengine.org/en/stable/engine_details/development/compiling/optimizing_for_size.html)。官方 Web 模板已用 `optimize=size`。可再試（須自行用 SCons／Emscripten 編譯，並實機量度）：
   - `optimize=size_extra`（Godot 4.5 起）
   - `disable_3d=yes`（官方估計約再細 **15%**；以 37.684 MiB 粗略估算約 **32.0 MiB**，**單此一項仍可能高於 25 MiB**）
   - 專案功能偵測的 `build_profile=…`
   - 後備文字伺服器（僅拉丁／希臘／西里爾文時）
   - 關掉用唔到的模組  
   **未編譯前不能保證能低於 25 MiB。** 若採用，屬新技術決定，待 Jessie 批。

2. **把 `.wasm` 放到 R2（或自訂域靜態資產），HTML／JS／PCK 仍可在 Pages**  
   符合 Pages 官方「大於 25 MiB 就用 R2」的建議。R2 單物件上限 5 TiB，足夠。生產環境應用自訂域，唔好依賴 `r2.dev`。單執行緒匯出一般唔需要 COOP／COEP；若日後改開執行緒，自訂域較易加 header。須處理正確 MIME（`application/wasm`）、快取與路徑。**Workers Static Assets 同樣 25 MiB，不能單靠它代替 R2。** 此方案待 Jessie 批。

3. **GitHub Pages**  
   官方 [GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)：建議來源庫 1 GB、已發布站點不得大於 **1 GB**、軟性頻寬每月 100 GB、每小時 10 次建置（Actions 工作流程除外）。官方**沒有** 25 MiB 單檔站點上限。Git 本身：[超過 50 MiB 會警告、超過 100 MiB 會拒絕](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github)（瀏覽器上傳還有 25 MiB 限制，但 CI／git 推送可用至 100 MiB）。37.684 MiB 的 wasm **低於** 100 MiB Git 硬上限。Godot 文件亦指 GitHub Pages 會做 gzip。  
   **取捨**：
   - 不能自訂 COOP／COEP，故只適合已建議的**單執行緒**匯出。
   - [GitHub Free 個人帳戶](https://docs.github.com/en/get-started/learning-about-github/githubs-plans) 只為**公開** repo 提供 GitHub Pages。
   - GitHub Pro 可為私人 repo 開 Pages，但[要令 Pages **網站本身**保持私人](https://docs.github.com/en/get-started/learning-about-github/githubs-plans)，必須係組織帳戶且用 GitHub Enterprise Cloud。否則即使來源庫私人，網站仍公開。
   - 已批方向係遊戲程式用**獨立私人 repo**，且第一版免費；若堅持 Free 個人帳戶，私人遊戲 repo **不能**用 GitHub Pages。此與專案計劃 4.8 對 `grok-Jj` 轉私人會影響現有 Pages 的注意一致。  
   是否改用 GitHub Pages（或升級方案）**待 Jessie 批**。

---

## 2. 免費私人 repo 的密鑰掃描替代

### 2.1 GitHub 原廠能力（官方）

- [About GitHub Advanced Security](https://docs.github.com/en/get-started/learning-about-github/about-github-advanced-security)：secret scanning 與 push protection 屬 **GitHub Secret Protection**。公開庫預設可用；**私人或 internal 庫必須購買**該產品。購買 Secret Protection／Code Security 須已在 **GitHub Team 或 GitHub Enterprise** 計劃。免費個人帳戶的私人 repo **沒有**原廠 repo 級 secret scanning／push protection。
- [Push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection) 分兩種：
  - **Push protection for repositories**：須啟用 GitHub Secret Protection；預設關閉。
  - **Push protection for users**（只在 GitHub.com，跟個人帳戶走）：**預設開啟**；官方條文係「Stops you from pushing secrets to **public** repositories on GitHub」。**唔涵蓋推送到私人 repo。** 繞過時，除非該庫亦開了 repo 級 push protection，否則唔產生 alert。

因此：免費私人遊戲 repo **不能**依賴 GitHub 原廠 secret scanning 或 repo 級／用戶級 push protection 來攔私人庫的推送。用戶級保護仍然對**公開**庫有用，但不能代替私人庫的掃描。

### 2.2 可用的第三方替代（免費私人庫）

均須由 Jessie 決定是否採用；本輪未安裝、未加 workflow、未改 hook。

1. **Gitleaks CLI + GitHub Actions 或官方 Action**  
   - CLI 專案：[gitleaks/gitleaks](https://github.com/gitleaks/gitleaks)（可在 Actions 裡直接跑官方 binary／映像，無需用其專有 Action）。
   - 官方 Action：[gitleaks/gitleaks-action](https://github.com/gitleaks/gitleaks-action)。README 寫明：`GITLEAKS_LICENSE` **只對 Organization 擁有的庫必要；個人帳戶擁有的庫唔需要 license key**。Action 自 v2.0.0 起改用專有授權（不再係 MIT）。若遊戲 repo 仍放在 Jessie 個人帳戶下，用官方 Action 按該說明唔使買 license；若日後改掛組織，就要到 [gitleaks.io](https://gitleaks.io) 申請（其說明稱組織有免費 key，但仍屬第三方條款，須 Jessie 批）。

2. **pre-commit hook**  
   官方 Gitleaks README 提供 [pre-commit](https://pre-commit.com/) 設定，例如：

   ```yaml
   repos:
     - repo: https://github.com/gitleaks/gitleaks
       rev: v8.24.2
       hooks:
         - id: gitleaks
   ```

   可在提交前掃描 staged 變更。Hook 可被跳過（`--no-verify`），故**不能單靠 hook**；應與 CI 一併用。

3. **TruffleHog**  
   開源專案：[trufflesecurity/trufflehog](https://github.com/trufflesecurity/trufflehog)，可在 CI 或本地跑，並提供 GitHub Action 用法。授權與供應商條款須 Jessie 批核後先加入。

**建議方向（待 Jessie 批）**：若遊戲程式用免費個人帳戶下的私人 repo，以 **CI 內的 Gitleaks（個人帳戶可用官方 Action，或只跑 CLI）＋可選 pre-commit** 補足原廠掃描的空缺；用戶級 push protection 只當作公開庫的額外一層，唔當私人庫的防護。唔建議為咗用原廠 Secret Protection 而單獨升級 Team／Enterprise，除非 Jessie 另有計劃。

---

## 3. GitHub App 可否裝在個人帳戶、並且只授權單一 repo

**可以。** 官方文件明確支援個人帳戶安裝，並可選「Only select repositories」，再逐個輸入 repo 名稱；只選一個即係單一 repo 授權。

出處：

- [Installing a GitHub App from GitHub Marketplace for your personal account](https://docs.github.com/en/apps/using-github-apps/installing-a-github-app-from-github-marketplace-for-your-personal-account)：若 App 要求 repo 權限，安裝時選擇 **All repositories** 或 **Only select repositories**；若選有限範圍，輸入每個要授權的 repo 名稱並選取。
- [Installing your own GitHub App](https://docs.github.com/en/apps/using-github-apps/installing-your-own-github-app) 同樣有上述兩個選項。
- [Reviewing and modifying installed GitHub Apps](https://docs.github.com/en/apps/using-github-apps/reviewing-and-modifying-installed-github-apps)：個人帳戶可在 Settings → Integrations → Applications → Installed GitHub Apps → Configure，其後改為 Only select repositories。

**注意（官方同一頁）**：若該 App **其後自行建立**任何 repo，會**自動**獲得那些新庫的存取權。只選現有一個庫，並不能阻止「App 自建庫即自動納入」呢一點。安裝前仍須審視 App 所要求的權限，並只授權信任的發行者。本輪**沒有**安裝任何 App。

---

## 4. 待 Jessie 批（本查證引出的新建議）

1. 官方 4.7.2 Web `.wasm` 超過 Pages／Workers Static Assets 的 25 MiB 單檔上限，**不能**把預設匯出直接佈到 Cloudflare Pages。託管要在以下（或組合）之中擇一，並待批：自訂瘦身模板（須先量度是否真的低於 25 MiB）、把 wasm 放到 R2＋自訂域、或改用 GitHub Pages（須接受 Free 只能用公開庫，或付費後網站仍可能公開等限制）。
2. 免費私人 repo 採用 Gitleaks（CI，個人帳戶可無 license；可加 pre-commit）作為密鑰掃描；必要時再評 TruffleHog。唔假設 GitHub 原廠 secret scanning／私人庫 push protection 可用。
3. 若要為單一遊戲 repo 安裝 GitHub App：可在 Jessie 個人帳戶用「Only select repositories」只授權該庫；同時注意 App 自建庫會自動納入。

要批准例外：無。本檔純研究，未改設定。
