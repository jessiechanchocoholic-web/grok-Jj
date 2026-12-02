# 截圖檔名核對（2026-12-02）

來源目錄 `/workspace/grok-imagine-terms/` 10 張 PNG。逐張用 Read 對過畫面同網址列。
多張**檔名同畫面唔對**（似係匯出時錯配）。庫內只用更正後檔名。
原檔 PNG 塊只有 IHDR／IDAT／IEND，冇 tEXt／iTXt／eXIf／C2PA。畫面未見帳戶名、私人電郵或本機路徑；瀏覽器右上角有一個無法辨認嘅圓形圖示；部分幀有網站 cookie 橫幅同公開聯絡 legal@x.ai。桌面時鐘顯示 Wed Dec 2 1:06–1:07 PM（對應約 13:06–13:07 UTC＝2026-12-02 22:06–22:07 HKT）。

| 原檔名 | 庫內檔名 | 核對結果 |
|---|---|---|
| `consumer-tos_minors_age.png` | `consumer-tos_top_date.png` | 實際係 Consumer ToS 頁首（標題、Last Updated: October 27, 2026、目錄）。原檔名 minors_age 錯，畫面完全冇年齡條款。 SHA-256 `6fb9e277818cf89462f273bb705870fe9dd8db73c080c926ea9f9c050a7b49c7`。 |
| `consumer-tos_ownership_attribution.png` | `consumer-tos_ownership_attribution.png` | 檔名正確：User Content 擁有權、署名／Brand Guidelines 要求、授予 SpaceXSI 嘅廣泛授權。 SHA-256 `a27210b62165d621d0de840fb516163506e8a92274e06f0d3ea1403b381dc87a`。 |
| `consumer-tos_ai_disclosure.png` | `consumer-tos_ai_disclosure.png` | 檔名正確：AI-Generated Disclosures、Accuracy、Similarity of Content。 SHA-256 `1f01ac9ce0c5b5d50117571116a94c002612fcebe96d27dbf2d50e0e8d905a81`。 |
| `enterprise-tos_no_misrepresent_human.png` | `enterprise-tos_top_date.png` | 實際係 Enterprise ToS 頁首（Last Updated: October 27, 2026、18+ 註）。原檔名講「不得謊稱人手做」，該句其實喺 output_ownership 截圖。 SHA-256 `c4d637f97ec3e09829bf692f91f15e9a1e6618f140186d0c5bf8069938e0068e`。 |
| `enterprise-tos_output_ownership.png` | `enterprise-tos_output_ownership.png` | 檔名正確：§3.2 Output 擁有權／轉讓；同一畫面亦有「不得謊稱 Output 係人手做」。 SHA-256 `42316e0034ceaa2aa2581c243e047b5ec6a880df0fbfd4827ca2133200e05c45`。 |
| `enterprise-tos_top_date.png` | `aup_top_date.png` | 實際係 AUP 頁首（Effective: August 14, 2026）同部分「損害服務」限制。原檔名 enterprise-tos_top_date 錯。 SHA-256 `70e3f4bfe4d50860f667541685f6dc9fe5eff208d61dace8afec566a9546f7a2`。 |
| `aup_top_date.png` | `aup_children_and_output_restrictions.png` | 實際係 AUP 中段：reselling Input or Output、性化／剝削兒童等。原檔名 aup_top_date 錯。 SHA-256 `c03bfa1f3fa7980f68b7d1366a28236bc9104eebfaa48c4c5e534e09ae439055`。 |
| `aup_children_and_output_restrictions.png` | `brand-guidelines_content_attribution.png` | 實際係 Brand Guidelines（February 14, 2025）Content Attribution，含完整「Written with Grok」「Created with Grok」。原檔名 AUP 錯。此幀無 cookie 橫幅遮住署名句，故作引據，優於原檔名正確但被橫幅裁切嘅那張。 SHA-256 `2099be87016282c8a5ca10fccb6755313c987d51229207f1ff0f83c6bf8d44e2`。 |

## 未入庫

- `consumer-tos_top_date.png`（SHA-256 `07b10399ac9d89d445c2dfbd626e724ff1d79994362777995d51969a21c5e2b4`）：實際係 Enterprise ToS 頁首，與 enterprise-tos_no_misrepresent_human.png 幾乎同一頁（hash 唔完全相同）。檔名寫 consumer 係錯。唔另存，以免同真正嘅 Consumer 頁首混淆。
- `brand-guidelines_content_attribution.png`（SHA-256 `d199cad37dbf5db229df272db617221fe1f2d3fcf6c62c77661f28d813b506ae`）：檔名正確，但 cookie 橫幅遮住「Created with Grok」下半。內容同上一張 Brand Guidelines 截圖重疊，唔另存。
