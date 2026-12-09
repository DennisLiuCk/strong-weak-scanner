# 美國強迫勞動 Section 301 對台灣商品的新增關稅框架

<!-- research_topic
topic_id: MI-2026-07-23-US-SECTION301-TAIWAN
schema_version: 3
status: triaged
priority: p1
captured_at: 2026-07-27
source_published_at: 2026-07-23
last_reviewed_at: 2026-08-12
review_due: 2026-08-15
source_type: official_policy
publisher: USTR
publisher_domain: ustr.gov
canonical_url: https://ustr.gov/about/policy-offices/press-office/press-releases/2026/july/ustr-takes-action-forced-labor-section-301-investigations
source_chain_id: ustr-forced-labor-section301-20260723
stock_ids:
group_ids: passive,pcb,powersupply,thermal
trigger_type: trade_policy
evidence_role: candidate_source
route: policy_watch
thesis_claim_id: C6
base_confidence: medium
confidence_basis: 正式刊登 notice 支持台灣稅率公式、生效條件與 code-level 豁免，但公司實際 HTS、原產地、直出占比、交易責任與財務分母仍未完成映射
cross_company_numbers: false
schema_migrated_at: 2026-08-02
-->

<!-- transition
date: 2026-07-27
from: initial
to: inbox
reason: weekly_primary_source_scan
evidence: source_chain:ustr-forced-labor-section301-20260723
-->
<!-- transition
date: 2026-07-27
from: inbox
to: triaged
reason: policy_is_material_but_company_mapping_requires_hts_and_export_exposure
evidence: sources:S1,S2,S3
-->

<!-- transition
date: 2026-08-09
from: triaged
to: triaged
reason: editorial_glossary_for_repeated_terms_no_conclusion_change
evidence: editorial:high_frequency_glossary
-->

<!-- transition
date: 2026-08-12
from: triaged
to: triaged
reason: published_notice_confirmed_rate_formula_and_policy_to_company_exposure_framework
evidence: sources:S5,S6
-->

<!-- transition
date: 2026-08-12
from: triaged
to: triaged
reason: distinguished_tariff_export_control_sanctions_and_conformity_without_changing_section301_thesis
evidence: sources:S7,S8,S9,S10,S11
-->

<!-- transition
date: 2026-08-14
from: triaged
to: triaged
reason: added_customs_value_duty_incidence_and_tariff_to_financial_passport_without_thesis_clock_refresh
evidence: sources:S5,S12,S13
-->

## 新手先讀：這篇在講什麼

### 名詞小字典

- **Section 301**：美國可針對被認定不公平的外國政策或做法採取關稅等措施的貿易法工具，不是所有商品自動套用同一稅率。
- **CBP**：U.S. Customs and Border Protection，美國海關暨邊境保護局；負責進口申報、分類、估價與稅費執行。
- **USITC**：U.S. International Trade Commission，美國國際貿易委員會；本文引用其歷史關稅效果回顧，不把它當成未來預測。
- **HTS code**：美國進口報關使用的商品分類號碼；產品俗稱相同，也可能因規格、組態或用途而落在不同 code。
- **SKU**：Stock Keeping Unit，企業用來管理可銷售產品版本的料號；同一 SKU 不自動等於一個固定 HTS 或 entry。
- **MFN 稅率**：美國對一般貿易夥伴適用的基礎關稅；本題的 Section 301 稅要和它一起判讀。
- **Incoterms**：買賣雙方約定運輸、報關、風險與部分費用由誰負擔的條件，會影響新增關稅最終由誰承受。
- **Annex（附件）**：正式公告附帶的清單，用來逐項列出適用品目、豁免或條件；它不是另一套獨立關稅。
- **原產地（country of origin）**：海關依實質轉型等規則認定商品來自哪個經濟體，不一定等於供應商總部、出貨港或最後組裝地。
- **Importer of record**：向美國海關申報、先負責分類、估價與繳納進口稅費的法律主體；它不必然是最後承擔成本的人。
- **關稅歸宿／轉嫁（incidence／pass-through）**：關稅由誰先繳，與最後由供應商、進口商、品牌、客戶或需求量吸收，是兩個不同問題。
- **報關價值（Entered value／customs value）**：海關用來估價與計算從價稅的 entry 金額；本文教學先固定它，實務仍須依適用估價方法判定。
- **交易價值（Transaction value）**：通常以輸美銷售的實付或應付價格為起點，再納入法定加項；它不是任何情況都必然可用。
- **法定加項**：在尚未包含且有充分資料時，將 packing、selling commission、assist、特定 royalty／license fee 與回流賣方的後續 proceeds 加入交易價值。
- **從價稅（Ad valorem duty）**：以報關價值乘稅率計算的關稅；若稅則另採數量、重量等口徑，就不能沿用同一公式。
- **毛利／毛利率（Gross profit／gross margin）**：收入減銷貨成本，以及該毛利占收入的比例；兩者都不是關稅金額的別名。
- **Section 232**：美國以國家安全為由採取進口措施的另一套法律工具；同一商品若受 Section 232 管理，必須按 notice 的排除規則另外判讀。
- **EAR（Export Administration Regulations）**：美國商務部出口管理規則，管理受其管轄項目的出口、再出口與境內轉移；它不是進口關稅表。
- **ECCN**：美國 Commerce Control List 上用來做出口管制分類的五碼英數代號；BIS 明確說它與 HTS code 不同、彼此無關。
- **EAR99**：受 EAR 管轄、但未被 Commerce Control List 的特定 ECCN 收錄的項目；多數情境不需許可，不代表所有目的地、使用者與用途都可直接交易。
- **出口／再出口／境內轉移**：把受管制項目送出美國、由一個境外地點再送往別處，或在同一外國境內改交另一方的不同交易動作；適用判斷不能只看第一次出貨。
- **Entity List**：BIS 管理的出口管制名單；命中後可能新增許可要求並限制許可例外，不等於命中 OFAC 的 SDN List。
- **最終使用者／最終用途（end user／end use）**：最後由誰使用，以及拿去做什麼；即使項目分類或目的地本來不要求許可，特定使用者或用途仍可能改變結果。
- **OFAC**：美國財政部海外資產控制辦公室，執行制裁方案與相關交易限制；它和 BIS 的出口管制不是同一機關或同一套清單。
- **SDN List**：OFAC 的特別指定國民與被封鎖者名單；美國人通常不得與名單對象交易，並須依規則封鎖其受管財產。
- **制裁授權（general／specific license）**：OFAC 對原本可能受禁交易提供的一般或個別授權；它不是 BIS 出口許可，也不是客戶產品認證。
- **合格評定（conformity assessment）**：證明產品、流程或系統符合指定要求的活動，可包含供應商聲明、抽樣、測試、檢查、認證與認可。
- **第一方／第二方／第三方評定**：分別由供應商、買方／使用者或獨立機構執行的合格評定；「有測試」不必然等於已有獨立第三方證書或客戶簽收。
- **FAQ（常見問題）**：主管機關用問答澄清制度邊界的官方頁面；能支持頁面明載的通用解釋，不會自動替個案完成法律判定。
- **Blocking（封鎖）**：依適用制裁規則限制財產的轉移或處分，不是把付款退回去，也不等於沒收。
- **Rejecting（拒絕）**：在交易被禁止但沒有須封鎖權益的情境，不往收款方處理；不能和封鎖當成同一種資金結果。
- **ORS**：OFAC Reporting System，制裁處理的申報系統；提交報告不等於取得交易許可。

### 三句話抓重點

- 七月強迫勞動案的既有行動，與十一月產能過剩案的徵詢意見提案，是兩件不同程序；不能把新提案當已生效稅率。
- 新提案的稅率、扣抵與豁免仍須逐條核對，不能把新聞的百分比直接加在舊稅率上，也不能跨案件沿用豁免。
- 在取得公司實際報關分類、原產地、美國直出占比與 Incoterms 前，不能估算任何公司的毛利衝擊。

### 為什麼重要

政策新聞最容易把國家層級稅率誤寫成公司層級損益。真正的傳導要依序確認商品 code、豁免、
原產地、出貨路徑與合約承擔方；少一層都可能把本來豁免的伺服器或晶片，和未必豁免的裸
PCB、電源、散熱或被動元件混為一談。

### 接下來怎麼追

- 追 USTR／Federal Register 是否修改 Annex、豁免、在途規則或生效條件。
- 產能過剩案已找到12月3日正式刊登版；接著追修訂、2027年1月5日意見／聽證申請期限及1月25日華府聽證，正式刊登仍不等於新增關稅已生效。
- 追公司一手文件或可追溯報關資料是否揭露實際 HTS、原產地、美國直出占比與 Incoterms。
- 優先核對裸 PCB、電源、散熱與被動元件，不用產品俗稱猜測報關分類。
- 遇到付款受阻的消息，先找同一交易的付款指示、處理結果及適用規則，再判斷是詢問、拒絕還是封鎖；申報回執不替代交易授權。

### 想一想

- 同一台伺服器裡的整機、零件與材料，為什麼可能適用不同關稅結果？
- 即使某項產品未豁免，新增稅負一定由台灣供應商吸收嗎？
- 缺少公司報關 code 時，直接用美國營收占比估毛利衝擊會漏掉哪些變數？
- 客戶只問能否付款，和銀行已收到付款指示，為什麼不能都算成一筆被拒交易？
- 同樣稱為Section 301，為什麼七月的最終行動不能替十一月的新提案提供生效日？

## 12月9日更新：正式刊登的是提案，不是課徵命令

**證實：文件已正式刊登，法律狀態仍要另外看。** [GovInfo保存的12月3日Federal Register正式文字](https://www.govinfo.gov/content/pkg/FR-2026-12-03/html/2026-24558.htm)
編號為2026-24558，刊於第91卷第231期79022–79130頁。ACTION仍是認定、徵詢意見及聽證通知；
第V節仍以「考慮」最高15%及附條件替代方案最高25%表述，並非本通知已使提案稅率生效。
意見／聽證申請仍列2027年1月5日，聽證仍列1月25日上午10時華府時間。[S27；C25]

**新手可以把它想成三張不同的收據：** 找到正式刊登文件，是「程序已公告」；找到最終措施和
生效條款，才是「何時適用」；找到同一產品的HTS、原產地、交易責任及財務分母，才有資格研究
「誰承擔多少」。第一張收據不能代替後兩張。本輪只核HTML的程序與提案文字，沒有逐碼核完整
附件，不能斷言某家公司的產品已豁免、已被課稅或毛利受損。

**推論／待驗證：** USTR案件入口本輪仍連向11/25預刊版，但不能據此說正式版不存在。
後續回查要用案件、文件編號與版本共同定位。原T7要求的條款變更、最終措施或公司共同鍵
尚未由「刊登」本身滿足，因此回查仍記待驗，不把程序進展灌成主命題的新支持。
12/16再查修訂及最終行動；1/5、1/25是原文程序節點，不保證當天已有結論。

想一想：如果入口頁沒有更新，卻找到正式公報，應以哪份文件判斷刊登狀態？即使日期和提案文字
相同，為什麼仍不能說稅率已生效？若後續25%方案出現，還必須逐項核對哪些扣抵與豁免條件？

## 12月2日更新：新提案不是新的已生效稅率

**先辨認是哪一個案件。** USTR於11月25日公布產能過剩案的台灣認定與擬採行動，
不是直接改寫七月強迫勞動案。官方[台灣預刊通知](https://ustr.gov/sites/default/files/files/Press/Releases/2026/Taiwan%20FRN.pdf)
第1、16–18頁仍是徵詢意見，不能由公布日期推定已開始課徵。[S24–S26；C22]

**兩個方案的扣抵文字也不同。** 第16頁提出考慮最高15%，扣除MFN與既有Section 301；
第17頁的替代方案則以現行諮商與承諾被認定不滿意為前提，提出考慮最高25%，文字只列扣除
既有Section 301。兩者都附豁免，不能直接把15或25再加到七月10上，也不能替25%方案
自行補上相同MFN扣抵。這裡保留提案原文差別，不計算個案應納稅額。[C23]

**下一個可驗證節點是程序與產品共同鍵。** 通知列2027年1月5日書面意見及聽證申請期限，
1月25日上午10時於華府開始聽證；後者相當於台北當日23時。原文未給截止鐘點，不替
1月5日補時區換算。後續要找正式刊登／修正版、最終行動、生效與在途規則，再對同一產品
查HTS、原產地與承擔方。這次只核引用頁，未逐碼審完這份136頁文件中的Annex，不能宣布台灣科技品
全面豁免或受損。[C22–C24；T7]

## 為何值得進佇列

USTR 7 月 23 日公布最終行動；對未豁免的台灣商品，Section 301 稅與 MFN 稅合計以
10% 為框架，並自美東 7 月 24 日 00:01 起生效。附件初查同時顯示，電腦／伺服器、
其零件、半導體設備、網通傳輸設備與晶片等多個核心科技類別已列入一般豁免；因此這是
需要按 HTS code 分流的成本／需求風險，不是「所有台灣科技品一律加 10%」。在確認
原產地、實際報關分類與各公司的美國出貨／Incoterms 前，不能寫成任何一家公司的
毛利衝擊。

## 先分流：四種「受限制」不是同一件事

同一批 AI 伺服器、晶片或零件可能同時出現在進口、再出口、交易對手審查與客戶驗收流程，
但四種檢查的判斷單位不同。本文不是要替產品作法律或合格判定，而是先防止研究者拿其中
一張通行證，替另外三張背書。

| 本文四種檢查 | 判斷對象 | 最少要固定哪些欄位 | 可能得到的結果 | 通過後仍不知道什麼 |
|---|---|---|---|---|
| 進口關稅／Section 301 | 一筆進入美國的商品 entry | 商品形態、HTS、原產地、豁免、估價、進口主體與日期 | 適用稅率、豁免或其他 entry 條件 | 之後能否再出口、交易對手是否受制裁、產品是否通過客戶測試 |
| EAR 出口管制 | 受 EAR 管轄的商品、軟體、技術或特定活動 | 是否受 EAR 管轄、ECCN／EAR99、管制理由、目的地、交易各方、最終用途、許可與例外 | 不需許可、可用例外、需要許可或不得依預定方式進行 | 進口時繳多少關稅、OFAC 是否允許交易、客戶是否接受產品 |
| OFAC 制裁 | 人、實體、所有權、財產、地區、活動與交易 | 適用方案、名單／所有權、司法連結、交易活動、一般／個別授權 | 封鎖、拒絕／不進行，或在授權範圍內處理 | ECCN 與 EAR 許可結果、HTS 稅率、產品性能與可靠度 |
| 技術合格評定／客戶資格 | 指定產品、版本、流程或系統 | 要求、樣品、測試條件、執行者、原始結果、pass criteria、變更控制與簽核 | 通過、失敗、條件式接受或改版重驗 | 跨境交易是否合法、是否免稅、交易對手是否可收付款 |

四列可以同時成立，也可能由不同團隊在不同時間處理。它們不是固定先後順序：例如產品可以先完成
實驗室測試，仍在等待出口許可；也可以依法進口，卻尚未通過買方 qualification。

### HTS 與 ECCN 都是代碼，卻回答不同問題

HTS 服務進口商品分類與稅率；ECCN 服務出口管制分類。BIS 的現行分類頁直接寫明兩者
「不同且完全無關」，並要求先確認項目是否受 EAR 管轄，再依 ECCN、管制理由與目的地判斷
許可需求。即使項目是 EAR99，特定目的地、最終使用者或用途仍可能觸發許可，因此也不能把
「沒有特定 ECCN」改寫成「沒有出口限制」。

### 同樣出現在「清單」，BIS 與 OFAC 的後果仍不同

BIS 的 Entity List、Denied Persons List 等服務出口／再出口／境內轉移管制；OFAC 的 SDN
與其他制裁名單服務其各自的制裁方案。OFAC 官方 FAQ 明示兩邊的法律目標與要求不同，不能
合成一張清單。研究工作底稿至少要分開保存命中哪張名單、哪個法規、涉及哪一方、要求許可、
封鎖、拒絕還是可以依授權進行，不能只寫「被美國列管」。

### 技術合格也不等於只有一張第三方證書

NIST 把合格評定拆成供應商聲明、抽樣與測試、檢查、認證、管理系統評估與認可，執行者也可能是
供應商、買方、獨立第三方或政府。對 AI 硬體而言，元件實驗、平台 qualification、客戶簽收與
量產變更重驗可能是不同證據物件；其中任一張 pass report 都不會替 HTS、EAR 或 OFAC 作答。

### 同一產品要留下四欄，而不是一個「合規」標籤

研究中心對具名產品至少分開記錄：`entry／HTS／origin`、`EAR scope／ECCN／destination／
parties／end use`、`OFAC program／party／ownership／authorization`、`requirement／test／
pass／change control`。四欄沒有同一產品、版本、交易、日期與責任人時，只能說哪一欄已有
資料；不能把「合法進口」「不需出口許可」「未命中制裁」或「客戶測試通過」互相替代，更不能
直接寫成公司出貨、收入或毛利已受影響。

## 先用七關把國家稅率拆到公司財務

國家名稱和 headline rate 只是第一關。要把政策落到公司，七關必須依序保留；前一關的
答案不能替後一關作答。

| 關卡 | 要回答的問題 | 本文目前能證明什麼 | 還缺什麼 |
|---|---|---|---|
| 1. 政策行動與範圍 | 哪個法律行動、經濟體、稅率公式、生效與在途規則適用？ | 正式刊登 notice 支持台灣的 10% 合計稅率公式與生效框架 | 後續修正、corrigendum 或執行指引 |
| 2. HTS 商品分類 | 實際進口品在 entry 上使用哪個 HTS code？ | Annex 可按 code 查規則 | 公司料號、組態與報關 code 的可追溯對照 |
| 3. Annex 豁免 | 該 code 是否落入一般豁免、Section 232 排除或其他條件？ | 多類電腦、設備、傳輸與半導體 code 已列在一般豁免 | 每個具名產品的 code 與豁免逐項核對 |
| 4. 海關原產地 | 商品依法被認定來自哪裡？ | 政策以進口商品與適用經濟體執行 | 實質轉型、製程、工廠與 ruling／申報依據 |
| 5. 出貨與交易責任 | 誰是 importer of record，Incoterms 與合約如何分配先繳責任？ | Notice 規定 entry 與在途條件 | 直出占比、進口主體、報價幣別、Incoterms 與價格調整條款 |
| 6. 需求與成本轉嫁 | 稅後價格由誰吸收，數量、替代與議價如何反應？ | 尚無公司級證據 | 客戶協商、替代路徑、價格／量變化與實際 pass-through |
| 7. 公司財務歸因 | 多少收入、成本、毛利與現金流可歸因於這項政策？ | 尚無可重建的公司分母 | 同一產品、期間、數量、價格、成本與公司總額的橋接 |

這七關刻意把「法律上是否課到」和「經濟上誰受影響」拆開。第 1–3 關多半是規則與商品
問題，第 4–5 關是海關與交易問題，第 6–7 關才開始成為需求與財務問題。

### 同一商品有三個名字

- **銷售名稱／SKU**回答客戶買了什麼，通常服務產品管理與報價。
- **海關 HTS code**回答 entry 如何分類，會因功能、材質、組態或完成度而不同。
- **會計 segment**回答公司把收入與損益放在哪個揭露分母，通常比 SKU 粗很多。

因此，「AI 伺服器營收」不能直接替代伺服器內每個進口零件的 HTS；某個 HTS 被豁免，
也不能直接推出整個會計 segment 都不受影響。

### 關稅由誰先付，和誰最後吸收，是兩個問題

Importer of record 先向海關負責，不代表它一定獨自承擔經濟成本。之後可能透過調價、
供應商折讓、重新議價、改變原產與出貨路徑、轉向替代品，或讓需求量下降而分散。沒有
合約條款與實際價格／數量資料時，只能列出可能的傳導路徑，不能指定最後輸家。

### 新手最常混淆的六件事

1. **「台灣 10%」不等於每項台灣商品再加 10 個百分點。** 本案要把既有 MFN 與 Section 301 公式合併判讀。
2. **商品來自台灣，不等於供應商總部在台灣。** 原產地是商品規則，不是公司國籍標籤。
3. **整機豁免，不等於所有單獨進口零件也豁免。** Entry 的商品形態與 HTS 才是判斷單位。
4. **美國營收占比，不等於美國進口曝險。** 還要知道出貨地、原產地、進口主體與交易條件。
5. **先繳關稅，不等於最後吸收關稅。** 稅負可能經價格、數量與供應鏈重新配置轉移。
6. **成本方向，不等於公司損益金額。** 沒有產品分母與公司總額橋接，不能寫毛利率衝擊。

### 在研究中心裡接著怎麼學

讀完本篇，可接著讀「半導體 PFAS 七關曝險鏈」：兩篇都從法規文字出發，但 Section 301
主要沿商品分類、原產地與交易責任傳導；PFAS 則沿物質身分、製程用途、法域義務與變更
資格傳導。把兩條路放在一起，能看見「政策已發布」和「公司財務已受影響」之間為何總有
多個不可省略的交接點。

## 公告稅率不是毛利率：從 entered value 到成本歸宿的三本帳

國家 headline rate、單筆 entry duty 與公司毛利是三本不同的帳。第一本只按正式 notice 與
HTS 規則決定稅率；第二本把稅率乘到可接受的報關價值；第三本才追進口商、供應商與客戶如何
透過價格、數量、折讓、替代或重新配置分擔。跳過中間一本，就會把百分比相同誤認成分母相同。

### 先把稅率公式和金額分開

S5 對未豁免台灣商品的公式是：MFN 低於 10% 時，Section 301 補足到合計 10%；MFN 已達
10% 時，本項 Section 301 為零。以下固定報關價值 100,000 美元，只做從價稅教學。

| MFN 稅率 | Section 301 稅率 | 兩者合計 | MFN 金額 | Section 301 金額 | 合計 duty |
|---:|---:|---:|---:|---:|---:|
| 0.0% | 10.0% | 10.0% | 0 美元 | 10,000 美元 | 10,000 美元 |
| 4.5% | 5.5% | 10.0% | 4,500 美元 | 5,500 美元 | 10,000 美元 |
| 12.5% | 0.0% | 12.5% | 12,500 美元 | 0 美元 | 12,500 美元 |

第三列最能防錯：Section 301 是零，不代表總關稅是零；合計也不是被壓回 10%。反過來，若
4.5% MFN 的同一商品確認落入本案一般豁免，Section 301 為零，教學中的合計就只剩 4,500
美元。是否豁免要先由 HTS、商品形態、原產地與 Annex 判定，不能在算式裡自行切換。

CBP 對 commercial invoice 的現行說明也固定另一個分母：通常以美國買方為輸入商品支付的
價格為起點，不是商品在美國轉售的價格；freight 與 insurance 通常不放入這個 price-paid
基礎，但 selling commission、assist、royalty、production／packing 與 proceeds 等項目要依
規則處理。實際 entry 若不符合 transaction value 條件，必須改用適用估價方法，不能拿本表代替。

### 同一筆 10% 關稅，供應商毛利率可能是三個答案

再做一個刻意簡化的商業情境：固定已完成 entry 的 duty 為 10,000 美元，供應商原收入
100,000 美元、銷貨成本 70,000 美元。以下只把供應商以合約調整吸收 0、5,000、10,000
美元視為收入減項；不重算 customs value，也不模擬數量、匯率、物流、稅務或會計分類。

| 供應商吸收額 | 調整後收入 | 固定銷貨成本 | 毛利 | 毛利率 |
|---:|---:|---:|---:|---:|
| 0 美元 | 100,000 美元 | 70,000 美元 | 30,000 美元 | 30.000000% |
| 5,000 美元 | 95,000 美元 | 70,000 美元 | 25,000 美元 | 26.315789% |
| 10,000 美元 | 90,000 美元 | 70,000 美元 | 20,000 美元 | 22.222222% |

即使 entry duty 都是 10,000 美元，供應商毛利率仍可能維持 30%、降至 26.315789%，或降至
22.222222%。這不是三個預測，而是三種固定分攤假設；也說明 10% tariff 不能直接改寫成毛利率
少 10 個百分點。若成本、售價、數量或合約處理不同，答案會再變。

### 歷史 pass-through 只能當先驗，不能當 2026 台灣係數

USITC 對 2018–2021 年 Section 232 與中國 Section 301 的回顧，觀察到 importer prices 大致隨
tariff 一比一上升，並表述美國進口商承擔近乎全部的 border cost。這是重要歷史證據，但同一
文件也明示：分析聚焦直接且受影響最大的產業，Section 301 下游未完整估計，期間只到短期，
不是 forward-looking，也不是完整 economy-wide 效果。

因此「歷史約一比一」只能提醒研究者不要先假設外國供應商自動降價，不能直接填成 2026 台灣
PCB、電源、散熱或被動元件的 100% pass-through。經濟體、產品、稅率、替代性、庫存、合約、
議價力與時間窗都變了；具名公司仍要回到自己的價格、數量與成本資料。

### 一份 tariff-to-financial passport 至少有十欄

| 欄位 | 最少記錄 | 沒有它會混淆什麼 |
|---|---|---|
| 1. Policy identity | 法源、notice、Annex、版本、生效與 entry 日期 | 新聞標題冒充有效規則 |
| 2. Product identity | SKU、完成度、組態、材質、用途與 shipment 形態 | 整機豁免冒充零件豁免 |
| 3. HTS 與原產 | classification rationale、origin、ruling／entry 證據 | 公司國籍冒充商品原產 |
| 4. Exemption stack | 一般豁免、Section 232、其他 Chapter 99 與適用條件 | 只看 headline rate |
| 5. Customs value | 估價方法、price paid／payable、法定加項、排除與幣別 | 公司營收冒充 duty base |
| 6. Duty arithmetic | MFN、Section 301、其他 duty、公式與逐項金額 | Section 301 為零冒充總稅為零 |
| 7. Entry responsibility | importer of record、報關、付款與紀錄責任 | 先繳者冒充最終承擔者 |
| 8. Economic incidence | Incoterms、調價、折讓、數量、替代與供應鏈改道 | 法律責任冒充成本歸宿 |
| 9. Company bridge | 具名產品、期間、直出量、收入、成本、毛利與現金流分母 | 單筆 entry 冒充公司材料性 |
| 10. Uncertainty and update | 情境、範圍、敏感度、修正公告與下一份證據 | 歷史係數冒充未來確定值 |

護照不是報關單、法律意見或財務預測。它只要求每次外推都留下分母與責任人；找不到第 2–5 欄，
就停在政策／分類研究，找不到第 8–9 欄，就不能升成公司毛利方向。

### 多空小作文共用同一張護照

**偏多版本。** 具名產品落入豁免，或客戶／進口商吸收 duty，供應商未降價且數量穩定；另一條
路徑是非豁免品相對替代供應縮減，讓有合規原產與供貨能力者取得議價或轉單。要成立，仍需
entry、價格、數量、客戶與公司分母共同鍵，不能只看 HTS 清單。

**偏空版本。** 具名單獨進口零件未豁免，供應商為維持客戶關係提供折讓，需求又因稅後價格或
替代品下降，導致收入與毛利同時受壓。要成立，也必須看到相同共同鍵，不能用美國營收占比乘
headline rate 當損失。

兩個版本的共同反證是：實際 HTS／origin／exemption、customs value 與 duty、importer／Incoterms、
政策前後成交價與數量、替代路徑、供應商調整及公司財務橋接。只要其中一層不符，敘事就要縮窄。

### 樣本、誤差與可外推範圍

稅率教材是 3 個固定 MFN 情境加 1 個固定豁免情境；毛利教材是同一匿名假想供應商的 3 個固定
吸收情境。兩組都是決定性算式，不是抽樣，因此不報抽樣 SE 或 t 值。Python Fraction 與獨立
awk 逐項得到相同的 10%／10%／12.5%、10,000／10,000／12,500／4,500 美元，以及
30.000000%／26.315789%／22.222222%。

真實 company、SKU、entry、HTS、origin、importer、contract、shipment、customer 與財務期間
樣本 N=0，因此不能估台灣 121 檔或四個觀察族群的平均 duty、pass-through、需求、收入、毛利、
股價或投資效果。USITC 的歷史研究是 2018–2021 美國直接受影響產業的回顧，不是本案的產品、
公司、客戶或預測樣本；CBP 與 USTR 文件也只建立估價與政策規則。

## 來源與證據邊界

<!-- research_source
source_id: S1
role: regulator_or_policy
publisher: USTR
title: USTR Takes Action in Forced Labor Section 301 Investigations
published_at: 2026-07-23
captured_at: 2026-07-27
accepted_at: 2026-07-27
status: active
url: https://ustr.gov/about/policy-offices/press-office/press-releases/2026/july/ustr-takes-action-forced-labor-section-301-investigations
locator: 台灣最終行動、稅率框架與生效時點段落
limitation: 新聞稿只提供政策框架，不能決定個別商品 HTS、公司出貨暴露或關稅承擔方
-->

<!-- research_source
source_id: S2
role: regulator_or_policy
publisher: USTR / Federal Register
title: Forced Labor Section 301 Investigation Final Action Notice and Annexes
published_at: 2026-07-23
captured_at: 2026-07-27
accepted_at: 2026-07-27
status: active
url: https://ustr.gov/sites/default/files/files/Press/Releases/2026/FLIP%20301%20Investigation%20Final%20Action%20FRN%207-23-26%20FINAL.pdf
locator: 台灣適用 Annex、一般豁免 HTS、在途例外與 Section 232 排除段落
limitation: 附件是 code-level 規則，不等於任一家公司的所有產品、組態或出貨路徑都已完成分類
-->

<!-- research_source
source_id: S3
role: regulator_or_policy
publisher: The White House
title: Presidential Memorandum on Section 301 Forced Labor Investigations
published_at: 2026-07-23
captured_at: 2026-07-27
accepted_at: 2026-07-27
status: active
url: https://www.whitehouse.gov/presidential-actions/2026/07/actions-by-the-united-states-in-the-investigations-under-section-301-of-the-trade-act-of-1974-of-the-acts-policies-and-practices-of-60-economies-related-to-the-failure-of-each-economy-to-impose-and/
locator: 總統行動與各經濟體 Annex 入口
limitation: 提供政策授權與附件入口，不提供台灣上市公司的報關 code、原產地或損益暴露
-->

<!-- research_source
source_id: S5
role: regulator_or_policy
publisher: USTR / Federal Register / GovInfo
title: Notice of Actions in Section 301 Investigations of 60 Economies Related to Forced Labor
published_at: 2026-07-28
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.govinfo.gov/content/pkg/FR-2026-07-28/pdf/2026-15181.pdf
locator: Federal Register 2026-15181；台灣 Annex、MFN 未滿 10% 補足至 10%、MFN 已達 10% 時 Section 301 為零、生效與在途規則
limitation: 正式刊登 notice 只提供政策與 code-level 規則，不提供公司料號 HTS、海關原產地、進口主體、交易條款或財務分母
-->

<!-- research_source
source_id: S6
role: regulator_or_policy
source_kind: living_index
publisher: USTR
title: Section 301 Forced Labor Investigations Official Docket and Updates
published_at:
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://ustr.gov/trade-topics/enforcement/section-301-investigations/section-301-failure-impose-and-effectively-enforce-prohibition-importation-goods-produced-forced
locator: final Notice of Actions、後續 amendments、hearings 與相關文件入口
limitation: 動態索引本身不是修正公告，也不能支持任何公司的產品適用、關稅承擔或財務衝擊
-->

<!-- research_source
source_id: S7
role: regulator_or_policy
source_kind: living_index
publisher: U.S. Bureau of Industry and Security
title: Classify Your Item
published_at:
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://media.bis.gov/licensing/classify-your-item
locator: subject to the EAR、ECCN 定義、ECCN 與 HTS 完全無關、EAR99 仍可能因 destination／end user／end use 需要許可的段落
limitation: 這是現行通用分類指引，不替任何具名產品判定 EAR jurisdiction、ECCN、許可、例外或交易結果
independence_group: bis-export-controls
-->

<!-- research_source
source_id: S8
role: regulator_or_policy
source_kind: living_index
publisher: U.S. Bureau of Industry and Security
title: Country Guidance
published_at:
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://media.bis.gov/licensing/country-guidance
locator: Commerce Country Chart 以 CCL 管制理由與目的地判斷許可、country groups 與特殊管制的段落
limitation: Country Chart 只是出口許可判斷的一部分，不能替代 item scope／classification、end-user／end-use、embargo、license exception 或個案事實
independence_group: bis-export-controls
-->

<!-- research_source
source_id: S9
role: regulator_or_policy
source_kind: living_index
publisher: U.S. Bureau of Industry and Security
title: Guidance on End-User and End-Use Controls and U.S. Person Controls
published_at:
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://media.bis.gov/licensing/guidance-on-end-user-and-end-use-controls-and-us-person-controls
locator: Entity List／restricted parties、EAR99 與 CCL items、transaction parties、end-use controls 與 Know Your Customer red flags 段落
limitation: 通用指引不替任何台灣公司、產品、客戶或用途完成 restricted-party screening、知情判斷、許可申請或法律結論
independence_group: bis-export-controls
-->

<!-- research_source
source_id: S10
role: regulator_or_policy
publisher: U.S. Office of Foreign Assets Control
title: FAQ 56 — SDN List and Commerce Department Lists
published_at: 2015-01-30
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://ofac.treasury.gov/faqs/56
locator: SDN 的交易／財產封鎖結果、BIS Denied Persons／Entity List 與兩套名單不能合併的段落
limitation: 這是制度差異的官方通用說明；實際交易仍須查當時有效的制裁方案、名單、所有權、授權、EAR 規則與個案事實
independence_group: ofac-sanctions
-->

<!-- research_source
source_id: S11
role: standard
publisher: U.S. National Institute of Standards and Technology
title: Conformity Assessment Basics
published_at: 2023-02-10
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.nist.gov/standardsgov/conformity-assessment-basics
locator: specified requirements、supplier declaration、sampling／testing、inspection、certification／accreditation 與 first／second／third／government party 段落
limitation: 這是通用合格評定框架，不指定 AI 硬體產品的實際要求、測試方法、認證機構、客戶 pass criteria 或法規適用性
independence_group: nist-conformity-assessment
-->

<!-- research_source
source_id: S12
role: regulator_or_policy
source_kind: document
publisher: U.S. Customs and Border Protection
title: What value should be on the commercial invoice submitted to U.S. Customs and Border Protection?
published_at: 2026-07-12
captured_at: 2026-08-14
accepted_at: 2026-08-14
status: active
url: https://www.help.cbp.gov/s/article/Article-1162?language=en_US
locator: Date Published 7/12/2026；commercial invoice 採美國買方支付而非美國轉售價、price paid duty base、freight／insurance 排除與 selling commissions／assists／royalties／production／packing／proceeds 等申報項目
limitation: CBP 客服頁是通用估價入口，不是具名 entry ruling；不替任何產品判定 transaction value 是否可用、關係人價格、法定加項、HTS、原產、豁免或實際 duty
independence_group: cbp-customs-valuation
-->

<!-- research_source
source_id: S13
role: regulator_or_policy
source_kind: document
publisher: U.S. International Trade Commission
title: Certain Effects of Section 232 and 301 Tariffs Reduced Imports and Increased Prices and Production in Many U.S. Industries
published_at: 2023-03-15
captured_at: 2026-08-14
accepted_at: 2026-08-14
status: active
url: https://www.usitc.gov/press_room/news_release/2023/er0315_63679.htm
locator: 2018–2021 importer prices 約隨 tariff 一比一、U.S. importers 近乎承擔全部成本的結果；以及直接受影響產業、Section 301 下游缺口、短期、非 forward-looking 與非 economy-wide 限制
limitation: 回顧的是 2018–2021 Section 232 與中國 Section 301，不是 2026 台灣 forced-labor 行動、任何 universe 公司或未來 pass-through 係數
independence_group: usitc-tariff-incidence
-->

- [USTR 官方新聞稿](https://ustr.gov/about/policy-offices/press-office/press-releases/2026/july/ustr-takes-action-forced-labor-section-301-investigations)（2026-07-23）。
- [USTR Federal Register notice／完整 Annex](https://ustr.gov/sites/default/files/files/Press/Releases/2026/FLIP%20301%20Investigation%20Final%20Action%20FRN%207-23-26%20FINAL.pdf)（2026-07-23，431 頁）。
- [Federal Register／GovInfo 正式刊登 notice](https://www.govinfo.gov/content/pkg/FR-2026-07-28/pdf/2026-15181.pdf)（2026-07-28）。
- [USTR 官方 investigation docket](https://ustr.gov/trade-topics/enforcement/section-301-investigations/section-301-failure-impose-and-effectively-enforce-prohibition-importation-goods-produced-forced)（持續更新入口）。
- [白宮總統備忘錄與 Annex 入口](https://www.whitehouse.gov/presidential-actions/2026/07/actions-by-the-united-states-in-the-investigations-under-section-301-of-the-trade-act-of-1974-of-the-acts-policies-and-practices-of-60-economies-related-to-the-failure-of-each-economy-to-impose-and/)（2026-07-23）。
- [BIS「Classify Your Item」](https://media.bis.gov/licensing/classify-your-item)（持續更新；EAR scope、ECCN／EAR99 與 HTS 邊界）。
- [BIS「Country Guidance」](https://media.bis.gov/licensing/country-guidance)（持續更新；管制理由與目的地判讀入口）。
- [BIS end-user／end-use guidance](https://media.bis.gov/licensing/guidance-on-end-user-and-end-use-controls-and-us-person-controls)（持續更新；交易各方、使用者與用途邊界）。
- [OFAC FAQ 56](https://ofac.treasury.gov/faqs/56)（2015-01-30；OFAC 與 BIS 名單制度差異）。
- [NIST「Conformity Assessment Basics」](https://www.nist.gov/standardsgov/conformity-assessment-basics)（2023-02-10；合格評定活動與執行角色）。
- [CBP commercial invoice value FAQ](https://www.help.cbp.gov/s/article/Article-1162?language=en_US)（2026-07-12；price paid 與申報項目）。
- [USITC Section 232／301 歷史效果回顧](https://www.usitc.gov/press_room/news_release/2023/er0315_63679.htm)（2023-03-15；border pass-through 與限制）。

Notice 對台灣指定 Annex I 與 Annex II Parts A、K；一般豁免清單至少明列：

- 8471.30–8471.90 自動資料處理機與 processing units，以及 8473.30 相關零件；
- 8486 半導體製造設備、8517.62 資料傳輸設備；
- 8541 半導體元件、8542 積體電路，以及 3818 半導體用摻雜化學元素／化合物類別。

在途例外限於 7 月 24 日前已裝船且在最後運輸段，並在 7 月 28 日前進口；Section 232
適用商品及其零件也另受豁免。上述是 code-level 初查，不等於任一家公司的所有產品都
豁免：裸 PCB、電源、散熱等品項可能使用不同 HTS，伺服器零件也可能依組態改分類。
目前仍沒有公司別報關 code、台灣原產直出占比與關稅承擔方，因此不建立 company-level
impact、不改正式公司筆記或 H# 終態；本文只建立 passive、PCB、power supply 與 thermal
的 group-level watch，`review_due` 前繼續完成公司暴露 triage。

## Claim–evidence ledger

<!-- research_source
source_id: S4
role: exchange
source_kind: living_index
publisher: Taiwan Stock Exchange
title: 公開資訊觀測站公司申報查詢入口
published_at:
captured_at: 2026-07-27
accepted_at: 2026-07-27
status: active
url: https://mops.twse.com.tw/mops/web/index
locator: 受影響公司季報、法說與重大訊息的後續查找入口
limitation: 這是會持續變動的查詢入口；只有後續實際附件能支持 HTS、直出占比、Incoterms 與毛利承擔
-->

<!-- research_claim
claim_id: C1
label: verified
status: active
claim: USTR 在 2026-07-23 公布最終行動，對未豁免台灣商品採 Section 301 與 MFN 合計 10% 的框架並設定生效時點
supporting_source_ids: S1,S2,S3
contrary_source_ids:
as_of: 2026-07-27
basis: 三份政府文件的最終行動、授權與附件文字直接支持政策框架及日期
boundary: 不能把國家層級框架改寫成所有台灣科技產品一律新增 10% 或任何公司的確定毛利衝擊
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C2
label: verified
status: active
claim: 一般豁免清單列入多項自動資料處理機與零件、半導體設備、資料傳輸設備、半導體元件與積體電路 HTS 類別
supporting_source_ids: S2
contrary_source_ids:
as_of: 2026-07-27
basis: S2 Annex 的 8471、8473.30、8486、8517.62、8541、8542 與 3818 等 code 可直接定位
boundary: code-level 豁免不表示特定公司的所有產品、裸零件、組態或不同原產地出貨都豁免
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C3
label: inference
status: active
claim: 公司層級成本與需求風險必須依 HTS、豁免、原產地、實際直出路徑與 Incoterms 分流，不能只按產業名稱判斷
supporting_source_ids: S1,S2,S3
contrary_source_ids:
as_of: 2026-07-27
basis: 政策以 code、原產與進口條件執行，而不同科技產品與零件落在不同附件與排除條件
boundary: 這是研究映射方法，不是對任何公司的稅負、售價、需求或毛利方向作出估計
verification_needed: 公司或可追溯報關資料補齊實際分類、原產直出占比與合約承擔方
resolution:
-->

<!-- research_claim
claim_id: C4
label: unverified
status: active
claim: 裸 PCB、電源、散熱、被動元件或任何特定台灣公司會承擔明確新增關稅與毛利損失
supporting_source_ids:
contrary_source_ids:
as_of: 2026-07-27
basis: 現有政策文件沒有公司別 HTS、原產地、直出占比、客戶條款或關稅承擔資料
boundary: 暫不建立 impact block，不把政策框架寫入正式公司筆記或 H# 終態
verification_needed: 公司一手文件或可追溯報關資料須同時確認 HTS、原產地、美國直出占比與 Incoterms
resolution:
-->

<!-- research_claim
claim_id: C5
label: verified
status: active
claim: 2026-07-28 正式刊登 notice 確認台灣商品若既有 MFN 低於 10% 則以 Section 301 補足合計至 10%，若 MFN 已達或高於 10% 則本項 Section 301 稅率為零
supporting_source_ids: S5
contrary_source_ids:
as_of: 2026-08-12
basis: S5 台灣適用段落逐項寫明 MFN 低於 10% 與達到 10% 兩種公式，並以正式 Federal Register 文件固定發布版本
boundary: 公式不表示所有品項都未豁免，也不回答實際 HTS、原產地、其他稅費、進口主體、轉嫁或公司財務
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C6
label: inference
status: active
claim: 把台灣 Section 301 國家層級行動映射到公司財務，必須依序拆開政策範圍、HTS 分類、Annex 豁免、海關原產地、出貨與進口／Incoterms 責任、需求與成本轉嫁、公司財務歸因七關
supporting_source_ids: S1,S2,S3,S5
contrary_source_ids:
as_of: 2026-08-12
basis: 政府文件能固定前段政策、code 與 entry 規則，但本身不含後段公司料號、原產、交易與財務欄位；七關是把已證與未證分開的研究框架
boundary: 七關不是法律意見、報關判定或公司損益模型，也不主張每一關必然造成負面成本、需求下降或毛利損失
verification_needed: 以同一具名產品、entry、原產地、交易條款、價格／數量與公司分母完成端到端重建
resolution:
-->

<!-- research_claim
claim_id: C7
label: verified
status: active
claim: BIS 的現行官方指引把出口管制判斷拆成是否受 EAR 管轄、ECCN／EAR99、管制理由與目的地，以及最終使用者／用途；並明示 ECCN 與進口 HTS code 不同且完全無關
supporting_source_ids: S7,S8,S9
contrary_source_ids:
as_of: 2026-08-12
basis: S7 直接區分 ECCN 與 HTS 並說明 EAR99 邊界，S8 固定 CCL reason-for-control × destination，S9 補上 end-user／end-use 仍可獨立觸發許可
boundary: 這只驗證通用決策欄位，不判定任何具名 AI 晶片、軟體、技術、交易、目的地、使用者或用途的 EAR 適用、ECCN 或許可結果
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C8
label: verified
status: active
claim: OFAC 官方 FAQ 明確區分 SDN／其他制裁名單與 BIS Denied Persons／Entity List，並說明兩邊目標與法律要求不同，不能合併成同一張限制名單
supporting_source_ids: S10
contrary_source_ids:
as_of: 2026-08-12
basis: S10 逐項說明 SDN 的交易與財產結果、BIS 名單的出口管制角色，以及不能合併的制度理由
boundary: 名單制度不同不表示任一交易只受其中一套規則，也不替個案判定是否命中、所有權歸屬、封鎖、拒絕、許可或例外
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C9
label: verified
status: active
claim: NIST 的合格評定框架包含供應商聲明、抽樣與測試、檢查、認證、管理系統評估及認可，並可由供應商、買方、獨立第三方或政府執行
supporting_source_ids: S11
contrary_source_ids:
as_of: 2026-08-12
basis: S11 對 conformity assessment activities 與 first／second／third／government party 的現行公開定義直接支持
boundary: 通用框架不表示某項 AI 產品已通過任何標準、法規、第三方認證、平台 qualification 或客戶簽收
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C10
label: inference
status: active
claim: 研究同一具名科技產品時，應把進口關稅、EAR 出口管制、OFAC 制裁與技術合格評定保存成四份平行底稿；任一制度的分類、許可、未命中或通過，不能替另外三份底稿背書
supporting_source_ids: S5,S7,S8,S9,S10,S11
contrary_source_ids:
as_of: 2026-08-12
basis: S5 的 Section 301 entry／HTS 規則、S7–S9 的 EAR item／destination／party／end-use 決策、S10 的制裁名單邊界與 S11 的技術合格評定各自使用不同判斷單位與結果
boundary: 四份底稿是研究防錯框架，不是法律意見、報關決定、出口許可、制裁篩查、產品認證或公司財務模型，也不主張四種制度一定按固定順序發生
verification_needed: 以同一產品版本與交易固定 entry／HTS／origin、EAR scope／ECCN／destination／parties／end use、OFAC program／ownership／authorization、requirement／test／pass／change control，再由合格法律與技術責任人簽核
resolution:
-->

<!-- research_claim
claim_id: C11
label: verified
status: active
claim: CBP 的現行 commercial-invoice value 說明以美國買方支付的商品價格而非美國轉售價為申報起點，通常不含 freight／insurance，並要求 selling commissions、assists、royalties、production／packing 與 proceeds 等適用項目納入申報
supporting_source_ids: S12
contrary_source_ids:
as_of: 2026-07-12
basis: S12 逐項說明 invoice value、price paid duty base、freight／insurance 邊界與需申報項目
boundary: 通用客服說明不判定任何具名 entry 的 transaction value 可用性、關係人交易、加項金額、HTS、原產、豁免或最終 appraised value
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C12
label: verified
status: active
claim: USITC 對 2018–2021 Section 232 與中國 Section 301 的回顧估計 importer prices 約隨 tariffs 一比一上升且美國進口商近乎承擔全部成本；同一文件明示 Section 301 下游未完整估計、只看短期且不是 forward-looking 或完整 economy-wide 分析
supporting_source_ids: S13
contrary_source_ids:
as_of: 2023-03-15
basis: S13 findings 的 importer-cost 與約一比一段落，以及 scope／downstream／short-term／not forward-looking／not economy-wide 限制直接支持
boundary: 歷史中國與 Section 232 結果不能直接當成 2026 台灣商品、特定公司、客戶、產品或合約的 pass-through 係數
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C13
label: inference
status: active
claim: 在固定非豁免與 100,000 美元報關價值的教學情境中，MFN 0%、4.5%、12.5% 依台灣公式得到 Section 301 10%、5.5%、0%，兩者合計 duty 為 10,000、10,000、12,500 美元；同一 4.5% MFN 情境若適用一般豁免則只剩 4,500 美元
supporting_source_ids: S5,S12
contrary_source_ids:
as_of: 2026-08-14
basis: S5 固定台灣 MFN 未滿 10% 補足與已達 10% 時 Section 301 為零的公式；S12 固定 price-paid customs-value 起點；Python Fraction 與獨立 awk 對四個固定情境逐項重算一致
boundary: 這是決定性假想算式，不判定任何具名 HTS、豁免、原產、entry、appraised value、其他 duty、公司稅負或財務結果
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C14
label: inference
status: active
claim: 從 Section 301 公告走到公司財務至少要用十欄 tariff-to-financial passport，把政策、產品、HTS／原產、豁免、customs value、duty、entry 責任、經濟歸宿、公司橋接與不確定度分開保存
supporting_source_ids: S5,S12,S13
contrary_source_ids:
as_of: 2026-08-14
basis: S5 提供 policy／HTS／exemption／duty 公式，S12 提供 customs-value 分母，S13 顯示 border incidence 與下游／長期效果不能混成一層，因此需再分 entry、economic incidence 與 company bridge
boundary: 十欄是研究中心的防錯框架，不是 CBP 報關表、USTR／USITC 正式標準、法律意見、會計政策或公司財務預測
verification_needed: 以同一具名 SKU 與 entry 固定十欄，由合格報關／法律責任人及公司／客戶資料共同核對價格、數量、成本與財務分母
resolution:
-->

## 影響路由

<!-- impact
group_id: passive
stock_ids:
direction: uncertain
hypothesis_refs:
note_action: watch
action_due: 2026-08-15
rationale: 被動元件可能以單獨零件、模組內元件或整機內含件進口，商品形態與 HTS 不同就可能落入不同豁免與原產判定
evidence_boundary: 沒有 universe 公司料號、entry HTS、原產地、直出占比、進口主體、轉嫁與財務分母；只建立分類查找路由
-->

<!-- impact
group_id: pcb
stock_ids:
direction: uncertain
hypothesis_refs:
note_action: watch
action_due: 2026-08-15
rationale: 裸板、組裝板、伺服器零件與整機不必然使用同一 HTS，需把 board identity 與實際進口形態逐項對上 Annex
evidence_boundary: 伺服器或相關零件部分豁免不能替裸 PCB 或特定公司產品背書，也沒有訂單、價格、成本、收入或毛利證據
-->

<!-- impact
group_id: powersupply
stock_ids:
direction: uncertain
hypothesis_refs:
note_action: watch
action_due: 2026-08-15
rationale: PSU、電源模組、零件與整機可能由不同主體、不同原產地與不同交易條件進口，需先完成 code 與 importer／Incoterms mapping
evidence_boundary: 電源在 AI 系統中的功能不等於關稅適用或成本由台灣供應商吸收；沒有公司級 pass-through 與財務歸因
-->

<!-- impact
group_id: thermal
stock_ids:
direction: uncertain
hypothesis_refs:
note_action: watch
action_due: 2026-08-15
rationale: 風扇、散熱器、冷板、模組與整機內含件可能使用不同分類與出貨路徑，產品俗稱不足以判定 Annex 結果
evidence_boundary: 沒有具名產品 HTS、原產、進口主體、合約轉嫁、需求反應或公司財務分母；不建立受惠或受損結論
-->

## 持續驗證帳本

<!-- monitoring_item
monitor_id: T1
status: retired
claim_ids: C1,C2,C3
metric: Annex、豁免、在途規則與 Section 232 排除的正式變動
source_ids: S1,S2,S3
watch_source_ids: S4
frequency: event_driven
next_check: 2026-07-30
trigger: USTR、Federal Register 或白宮發布修正附件、執行指引或新豁免
invalidation: 正式文件改變台灣適用稅率、豁免 code、在途期限或排除範圍
retired_at: 2026-08-12
retirement_reason: 正式政策變動應追 USTR investigation docket 而非公司申報入口；S5 已固定正式刊登版本，由 T3 以 S6 接續政策監測
-->

<!-- monitoring_item
monitor_id: T2
status: active
claim_ids: C3,C4
metric: 公司實際 HTS、原產地、美國直出占比、Incoterms 與毛利承擔
source_ids: S1,S2,S4
watch_source_ids: S4
frequency: quarterly
next_check: 2026-08-15
trigger: 公司法說、財報或可追溯報關資料首次提供可重建的產品分類與承擔方
invalidation: 產品確認豁免、不是台灣原產直出，或客戶依合約承擔新增稅負
-->

<!-- monitoring_item
monitor_id: T3
status: active
claim_ids: C1,C2,C5,C6
metric: 台灣稅率公式、HTS Annex、豁免、生效／在途與 Section 232 排除的正式變動
source_ids: S1,S2,S3,S5
watch_source_ids: S6
frequency: event_driven
next_check: 2026-08-26
trigger: USTR docket 或 Federal Register 出現正式 amendment、correction、updated Annex 或執行文件，改變台灣稅率公式、HTS 豁免、生效／在途或 Section 232 規則
invalidation: 新正式文件撤回或實質改變本文所用的 10% 合計公式、一般豁免、entry 時點或排除結構，使七關前段政策框架需重寫
-->

<!-- monitoring_item
monitor_id: T4
status: retired
retired_at: 2026-09-13
retirement_reason: 原監看入口只有USTR，未覆蓋trigger具名的BIS／OFAC／NIST；T5接續並保留原條件與期限，修補來源路由而非重設證據時鐘
claim_ids: C7,C8,C9,C10
metric: 關稅、EAR 出口管制、OFAC 制裁與技術合格評定四份底稿的制度欄位及具名產品閉合度
source_ids: S7,S8,S9,S10,S11
watch_source_ids: S5,S6
frequency: event_driven
next_check: 2026-08-26
trigger: BIS／OFAC／NIST 更新通用判斷架構，或公司與交易對手首次對同一具名產品公開 HTS／origin、ECCN／destination／parties／end use、制裁授權及 qualification pass／change control
invalidation: 新正式規則使本文四分法的適用範圍或結果需要重畫，或產品個案證明本文把不同制度的責任與授權錯接
-->

## 下一個可證明／否定的節點

- 由公司一手文件或可追溯報關資料確認實際 HTS、原產地、Incoterms 與美國直出占比。
- 優先釐清未被上述一般清單直接涵蓋的裸 PCB、電源、散熱與被動元件；不得用產品俗稱
  猜 HTS code。
- 只對有一手資料可重建美國出貨與關稅承擔的公司建立 impact；其餘保持政策觀察。
- 若產品被豁免或公司不是台灣原產直出，不應留下公司層級負面主張。

## 9 月補充：查到名字、取得申請編號，都還不是交易許可

**先分辨警報來自哪一套制度。** OFAC 9/9 更新的 FAQ 5 明說，查核工具可以同時
搜尋不同機關的名單；名字或地址相似，仍須比對完整身分與適用制度，再判斷授權及處理方式。
本文舊 C8 引用 FAQ 56 的「不能合併」是法律要求不能混為一套，不能讀成搜尋工具不能整合。
舊來源與主張保留，這裡補清工具層與法律層的差別。[S9][S10][S14]

**分開看授權文件與申請進度。** 一般授權公開列出適用条件；符合條件時不需另求授權。
個別授權則是給特定申請人與交易的非公開文件。因此，公開網站找不到某公司的許可，
不足以判定它沒有許可。Case ID 與 Reference ID 用來追蹤申請，不能當成已批准。[S15][S16]

**把問題帶回同一笔交易。** 新手先記住：搜尋警報、確認身分、適用授權與最後處理是不同
步驟。想一想：看到「已提出申請」後，你還需要哪份文件，才能知道授權涵蓋的對象、交易、
條件與期限？接下來追 OFAC 更新入口及實際適用文件；沒有同一產品和交易底稿，仍是待驗證。
本段不是法律意見或任何公司的合規判定，也不改變台灣關稅公式、公司曝險或 C6 的舊時鐘。

<!-- research_source
source_id: S14
role: regulator_or_policy
source_kind: document
publisher: OFAC
title: FAQ 5 制裁警報與有效身分命中的查核步驟（9/9更新版）
published_at: 2026-09-09
captured_at: 2026-09-13
accepted_at: 2026-09-13
status: active
url: https://ofac.treasury.gov/faqs/5
locator: Date Updated September 9 2026（非原始2015-01-30）；Steps1–6，尤以Step1多機關screening、Step3身分比對、Steps4–6授權處理及紀錄；更新公告https://ofac.treasury.gov/recent-actions/20260909
limitation: 更新後通用指引，不是本輪逐條法律修訂對照或任一公司交易的制裁認定；不得把工具彙整名單讀成法律效果統一
independence_group: ofac-sanctions
-->

<!-- research_source
source_id: S15
role: regulator_or_policy
source_kind: document
publisher: OFAC
title: FAQ 74 一般與個別授權（9/9更新版）
published_at: 2026-09-09
captured_at: 2026-09-13
accepted_at: 2026-09-13
status: active
url: https://ofac.treasury.gov/faqs/74
locator: Date Updated September 9 2026（非原始2016-06-16）；General License、Specific License與全部條件／紀錄／報告段
limitation: 通用定義不證明任何具名公司持有許可或交易符合條件；個別授權非公開，不能以公開索引未列判定不存在
independence_group: ofac-sanctions
-->

<!-- research_source
source_id: S16
role: regulator_or_policy
source_kind: document
publisher: OFAC
title: FAQ 1269 個別授權申請的Case ID與Reference ID
published_at: 2026-09-09
captured_at: 2026-09-13
accepted_at: 2026-09-13
status: active
url: https://ofac.treasury.gov/faqs/1269
locator: 2026-09-09；Case Identification Number、Reference ID及Application Alias定義與狀態追蹤段
limitation: 申請追蹤識別不是已發個別授權；未登入或取得任何私人申請資料
independence_group: ofac-sanctions
-->

<!-- research_source
source_id: S17
role: regulator_or_policy
source_kind: living_index
publisher: OFAC
title: Recent Actions 更新入口
published_at:
captured_at: 2026-09-13
accepted_at: 2026-09-13
status: active
url: https://ofac.treasury.gov/recent-actions
locator: 日期、FAQ修訂、授權與法規更新鏈；本輪由9/9項目定位S14–S16
limitation: 入口本身不判定制裁命中、公司許可或交易是否合法；不同公告不能任意套到台灣公司
independence_group: ofac-sanctions
-->

<!-- research_source
source_id: S18
role: regulator_or_policy
source_kind: living_index
publisher: NIST
title: Standards.gov What We Do 合格評定入口
published_at:
captured_at: 2026-09-13
accepted_at: 2026-09-13
status: active
url: https://www.nist.gov/standardsgov/what-we-do
locator: Conformity Assessment及resources、NVCASE、NVLAP、MRAs後續文件入口；頁尾更新2023-07-13，非9月新標準
limitation: 只補監測路由，不是具名產品測試、客戶資格、簽收或財務證據
independence_group: nist-conformity-assessment
-->

<!-- research_claim
claim_id: C15
label: verified
status: active
claim: OFAC 9/9更新FAQ5明載screening可整合其他機關名單，但須辨明警報的制度、完整身分、授權與後續處理；BIS的CSL入口也彙整多機關名單，工具整合不表示法律要求相同
supporting_source_ids: S14,S9,S10
contrary_source_ids:
as_of: 2026-09-09
basis: S14 Step1與Steps3–6，S9 CSL段及S10制度差異共同區分搜尋工具與法律結果；澄清C8可能的工具層誤讀，並非宣稱FAQ56被撤回
boundary: 不能據此判定任一具名公司命中、未命中、所有權、封鎖、拒絕或可出貨；沒有改動關稅公式
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C16
label: verified
status: active
claim: OFAC FAQ74把一般授權界定為公開且符合條件時不需另求授權，把個別授權界定為針對特定申請人及交易的非公開文件，兩者仍须符合各自條件
supporting_source_ids: S15
contrary_source_ids:
as_of: 2026-09-09
basis: S15 General License、Specific License與最後條件段直接支持
boundary: 公開查無個別授權不能證明不存在；本文沒有取得任何公司的實際授權或法律適用判定
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C17
label: inference
status: active
claim: 申請Reference ID或受理後Case ID只能證明申請追蹤階段，不能替代已發個別授權及同一交易的適用條件核對
supporting_source_ids: S15,S16
contrary_source_ids:
as_of: 2026-09-09
basis: S16分開提交識別與開始處理後的案件識別，S15另定義實際發給申請人的交易授權文件，因此不能跨階段代換
boundary: 研究證據門檻不是OFAC個案決定或法律意見，也不能由申請未公开推未獲批准
verification_needed: 同一申請人與交易的實際授權文件、條件、期限及負責人核對
resolution:
-->

<!-- monitoring_item
monitor_id: T5
status: active
claim_ids: C7,C8,C9,C10,C15,C16,C17
metric: 關稅、EAR 出口管制、OFAC 制裁與技術合格評定四份底稿的制度欄位及具名產品閉合度
source_ids: S7,S8,S9,S10,S11,S14,S15,S16
watch_source_ids: S4,S6,S7,S8,S9,S17,S18
frequency: event_driven
next_check: 2026-08-26
trigger: BIS／OFAC／NIST 更新通用判斷架構，或公司與交易對手首次對同一具名產品公開 HTS／origin、ECCN／destination／parties／end use、制裁授權及 qualification pass／change control
invalidation: 新正式規則使本文四分法的適用範圍或結果需要重畫，或產品個案證明本文把不同制度的責任與授權錯接
-->

<!-- transition
date: 2026-09-13
from: triaged
to: triaged
reason: add_ofac_screening_authorization_boundaries_and_repair_monitor_source_routing_without_thesis_clock_refresh
evidence: sources:S14,S15,S16,S17,S18
-->

## 11 月補充：付款卡住，要先問是哪一種狀態

**官方指引更新，不等於每家公司遇到新的禁令。** OFAC 在 10 月 26 日宣布更新封鎖、
拒絕與申報相關 FAQ。本輪核對的是更新後內容，沒有舊版逐句差異包，因此不把每個規定
都叫作「10 月新設義務」，也不把它當成 Section 301 關稅公式改變。[S19]

**封鎖與拒絕對資金的處理不同。** FAQ 36 區分被禁止、卻沒有須封鎖權益的交易，與
具有須封鎖權益的情境；前者不能繼續往收款人處理。FAQ 32 則說明封鎖資金的保管與
可追查紀錄。研究者不能把銀行拒絕一筆交易寫成資產已被封鎖，更不能由此直接估計
台灣公司的呆帳或營收損失。[S20,S21]

**先問是否已有付款指示。** FAQ 53 以銀行情境區分一般詢問與實際付款指示。只是詢問
能否匯款、並被告知不允許，不等於已發生一筆要申報的拒絕交易。反過來，已收到指示的
處理義務仍須按適用規則及權益判斷，不能靠一句「客戶沒有在名單上」直接放行。[S23]

| 本文三種訊息 | 研究時先找什麼 | 不能直接推成什麼 |
|---|---|---|
| 客戶詢問能否付款 | 是一般問題，還是已提交具體付款指示 | 已被拒交易、已封鎖金額 |
| 一筆交易被拒絕 | 適用禁止、是否有須封鎖權益、銀行實際處理紀錄 | 同金額資產被封鎖、客戶永久不可交易 |
| 財產被封鎖 | 受管財產與權益、責任主體、日期及適用授權 | 已沒收、已認列公司損失或取得解封許可 |

FAQ 49 明載封鎖與拒絕的報告須經 ORS，在處理日起十個工作日內提交，並附支持文件。
這是該指引的通用要求，不是本研究替特定銀行或台灣公司判定期限。報告可留下查核線索，
卻不是准許交易的執照；公司財務仍要接上同一交易、金額、會計處理與可回收性。[S22]

讀完可問自己：手上的文件證明了「發生什麼動作」，還是只證明「問過一個問題」？下一次
遇到停款新聞，先固定交易與責任人，再查適用方案與原件；不要把付款流程、關稅成本與
技術驗收合成一個「合規失敗」。本節是研究查核方法，不提供個案法律結論。[C21]

<!-- research_source
source_id: S19
role: regulator_or_policy
publisher: OFAC
title: 10月26日更新封鎖拒絕與申報常見問題公告
published_at: 2026-10-26
captured_at: 2026-11-02
accepted_at: 2026-11-02
status: active
url: https://ofac.treasury.gov/recent-actions/20261026
locator: 公告日期及列出更新FAQ10、32至36、41、42、49、50、53的正文
limitation: 公告證明指引修訂，不證明每一現行條款皆為新設義務；未作全部FAQ舊新版逐句法律對照
independence_group: ofac-sanctions
-->
<!-- research_source
source_id: S20
role: regulator_or_policy
publisher: OFAC
title: FAQ32 封鎖資金的保管與可回查紀錄 10月26日版
published_at: 2026-10-26
captured_at: 2026-11-02
accepted_at: 2026-11-02
status: active
url: https://ofac.treasury.gov/faqs/32
locator: Date Updated October26 2026；segregated interest-bearing account、OFAC-authorized debits及clear audit trail段
limitation: 原始日期2002-09-10與本版更新日分開；金融機構通用情境，不判定台灣公司財產已封鎖或已損失
independence_group: ofac-sanctions
-->
<!-- research_source
source_id: S21
role: regulator_or_policy
publisher: OFAC
title: FAQ36 拒絕與封鎖的區別 10月26日版
published_at: 2026-10-26
captured_at: 2026-11-02
accepted_at: 2026-11-02
status: active
url: https://ofac.treasury.gov/faqs/36
locator: 第一段prohibited但no blockable interest、reject and return及不得forward，後接具名方案例子
limitation: 原始日期2020-08-11；須依實際方案與授權判讀，不把FAQ例子套用任何台股供應鏈公司
independence_group: ofac-sanctions
-->
<!-- research_source
source_id: S22
role: regulator_or_policy
publisher: OFAC
title: FAQ49 封鎖與拒絕的申報 10月26日版
published_at: 2026-10-26
captured_at: 2026-11-02
accepted_at: 2026-11-02
status: active
url: https://ofac.treasury.gov/faqs/49
locator: ORS、date of action起10 business days、supporting documentation及501.603與501.604各自引用
limitation: 原始日期2017-07-28；不是具名個案期限裁定，申報不是授權；未以本輪捕捉日當法規生效日
independence_group: ofac-sanctions
-->
<!-- research_source
source_id: S23
role: regulator_or_policy
publisher: OFAC
title: FAQ53 詢問與付款指示 10月26日版
published_at: 2026-10-26
captured_at: 2026-11-02
accepted_at: 2026-11-02
status: active
url: https://ofac.treasury.gov/faqs/53
locator: payment instructions對照simply asks a question及末段nothing to reject
limitation: 原始日期2015-01-15；銀行例子不是任何特定企業已提交或被拒付款的證據
independence_group: ofac-sanctions
-->

<!-- research_claim
claim_id: C18
label: verified
status: active
claim: OFAC10月26日更新FAQ32與36，現版分開被禁止但無須封鎖權益的拒絕交易，以及須封鎖資金的保管和紀錄；拒絕不是封鎖的同義詞
supporting_source_ids: S19,S20,S21
contrary_source_ids:
as_of: 2026-10-26
basis: 公告列出本次更新項目，FAQ36第一段與FAQ32保管段直接支持此制度區別
boundary: 未對照舊版，不能說區別是本次才創設；不判定任何公司交易結果或損失，不改關稅主命題
verification_needed:
resolution:
-->
<!-- research_claim
claim_id: C19
label: verified
status: active
claim: OFAC現版FAQ53區分一般詢問與付款指示；銀行僅回答匯款詢問而沒有可拒絕的交易時，不需因此提交拒絕交易報告
supporting_source_ids: S23
contrary_source_ids:
as_of: 2026-10-26
basis: FAQ53的銀行情境及末段nothing to reject直接支持，保留前提而不推成所有接觸皆免申報
boundary: 不表示已收到付款指示可不處理，也不是產品放行、BIS許可或公司財務結果
verification_needed:
resolution:
-->
<!-- research_claim
claim_id: C20
label: verified
status: active
claim: OFAC現版FAQ49要求封鎖財產與拒絕交易的報告於處理日起十個工作日內透過ORS提交，並附支持文件
supporting_source_ids: S22
contrary_source_ids:
as_of: 2026-10-26
basis: FAQ49第一段及分別指向501.603與501.604的段落
boundary: 這是官方通用指引的措辭，不是本研究替個案認定義務起算或法律適用；報告不等於授權
verification_needed:
resolution:
-->
<!-- research_claim
claim_id: C21
label: inference
status: active
claim: 研究付款受阻時應先固定同一交易的指示、處理狀態、適用方案和責任人，再查申報與授權；詢問數、拒絕金額與封鎖財產不能互作分母或直接推估供應商損失
supporting_source_ids: S20,S21,S22,S23,S15
contrary_source_ids:
as_of: 2026-10-26
basis: 各FAQ對應不同事件與文件，S15又把實際授權分開，因此流程紀錄不能互相代換為法律或財務結果
boundary: 研究取證順序而非法律處理建議；缺同一交易的金額、會計及可回收性時不估台股營收毛利影響
verification_needed: 同一交易原始指示與銀行處理、適用授權、公司財務歸因及負責人確認
resolution:
-->
<!-- monitoring_item
monitor_id: T6
status: active
claim_ids: C18,C19,C20,C21
metric: OFAC指引版本與同一付款事件的詢問指示處理申報授權分層
source_ids: S19,S20,S21,S22,S23
watch_source_ids: S17
frequency: monthly
next_check: 2026-12-02
trigger: 後續正式指引修改上述事件或申報邊界，或公開同一事件原件可核對詢問付款處理與授權的不同狀態
invalidation: 新規則或原件顯示本文把詢問與實際指示、拒絕與封鎖、申報與授權混為一談
-->
<!-- transition
date: 2026-11-02
from: triaged
to: triaged
reason: add_updated_ofac_payment_state_and_reporting_boundaries_without_tariff_thesis_clock_refresh
evidence: sources:S19,S20,S21,S22,S23
-->

<!-- research_source
source_id: S24
role: regulator_or_policy
source_kind: document
publisher: USTR
title: 台灣結構性產能過剩案擬採行動預刊通知
published_at: 2026-11-25
captured_at: 2026-12-02
accepted_at: 2026-12-02
status: active
url: https://ustr.gov/sites/default/files/files/Press/Releases/2026/Taiwan%20FRN.pdf
locator: PDF第1頁程序與日期及第16–18頁擬採行動扣抵豁免和意見要求；1762585 bytes SHA256 9b5715ac1866664530fe81f0e5df6212a01a2e6b4135e4c7b77b23f017c6c888
limitation: USTR11/25發布鏈標示的預刊版，不冒稱Federal Register正式刊登日期；僅核引用頁與相鄰頁，未逐碼核完這份136頁文件中的Annex，不作個案法律或稅額判定
independence_group: ustr-section301
-->
<!-- research_source
source_id: S25
role: regulator_or_policy
source_kind: document
publisher: USTR
title: 十四經濟體產能過剩案認定及擬採行動公告
published_at: 2026-11-25
captured_at: 2026-12-02
accepted_at: 2026-12-02
status: active
url: https://ustr.gov/about/policy-offices/press-office/press-releases/2026/november/ustr-makes-determinations-and-proposes-actions-14-section-301-investigations-relating-structural
locator: 發布日期、Taiwan提案段及Read the pre-publication version連結
limitation: 與S24同一機關同案，不是第二份獨立經濟驗證；摘要不能取代通知條款
independence_group: ustr-section301
-->
<!-- research_source
source_id: S26
role: regulator_or_policy
source_kind: living_index
publisher: USTR
title: 結構性產能過剩Section 301案件更新入口
published_at:
captured_at: 2026-12-02
accepted_at: 2026-12-02
status: active
url: https://ustr.gov/trade-topics/enforcement/section-301-investigations/section-301-structural-excess-capacity-and-production-manufacturing-sectors
locator: 本輪台灣Notice of Proposed Actions與Report列日期11/25，分開原七月強迫勞動案入口
limitation: 動態入口可變，只證明本輪看到文件路由，不等最終措施或公司曝險
independence_group: ustr-section301
-->
<!-- research_claim
claim_id: C22
label: verified
status: active
claim: USTR於11月25日公布台灣產能過剩案的認定與擬採行動預刊通知；第1頁列2027年1月5日意見與聽證申請期限、1月25日華府上午10時聽證，屬徵詢意見程序而非本通知已使新增稅率生效
supporting_source_ids: S24,S25
contrary_source_ids:
as_of: 2026-11-25
basis: 官方公告發布日和預刊版第1頁的ACTION、SUMMARY及DATES逐項對讀
boundary: 不否定其他既有措施；未確認正式刊登日或後續最終行動，不把程序日期當課徵生效日，也不背書機關對產能過剩的因果指控
verification_needed:
-->
<!-- research_claim
claim_id: C23
label: verified
status: active
claim: 台灣預刊通知第16–17頁提出考慮最高15%扣除MFN及既有Section 301，另在現行諮商與承諾被認定不滿意的條件下考慮最高25%扣除既有Section 301；兩方案有豁免且扣抵文字不完全相同
supporting_source_ids: S24
contrary_source_ids:
as_of: 2026-11-25
basis: 原件第16頁第三段與跨頁條件、第17頁替代方案及豁免段，逐字保留up to和net of的各自受詞
boundary: 不是已生效稅率；不得逕加舊10%、替25%自補MFN扣抵或把七月豁免跨案套用；未逐碼審附件及公司產品
verification_needed:
-->
<!-- research_claim
claim_id: C24
label: unverified
status: active
claim: 此產能過剩提案最終會如何改變具名台灣公司同一產品的實際進口稅負與毛利
supporting_source_ids: S24,S25
contrary_source_ids:
as_of: 2026-12-02
basis: 已取得的是提案條款，尚不能接到公司產品和財務共同鍵
boundary: 不由國別稅率或美國營收占比推估公司損益；原七關主命題時鐘不變
verification_needed: 最終行動及生效在途規則、同產品HTS原產地豁免、交易承擔方與同期成本毛利分母
-->
<!-- monitoring_item
monitor_id: T7
status: active
claim_ids: C22,C23,C24
metric: 產能過剩案提案到正式刊登最終措施與同產品稅負橋接
source_ids: S24,S25
watch_source_ids: S26
frequency: event_driven
frequency_detail: 12/9先核正式刊登與改版；2027/1/5原文未列截止鐘點；1/25華府10時聽證對應台北23時，會後再查結果
next_check: 2026-12-09
trigger: 正式刊登或修正版更動提案範圍稅率扣抵豁免日期，或最終行動公布生效與在途規則，或具名產品完成公司稅負財務共同鍵
invalidation: 後續正式文件撤回或改寫兩方案條件，或同產品原件證明本文混淆提案與生效、扣抵或豁免時追加更正
-->
<!-- transition
date: 2026-12-02
from: triaged
to: triaged
reason: separate_excess_capacity_proposal_from_forced_labor_action_without_thesis_clock_refresh
evidence: sources:S24,S25,S26
-->

<!-- research_source
source_id: S27
role: regulator_or_policy
source_kind: document
publisher: USTR via GovInfo Federal Register
title: 台灣結構性產能過剩案正式刊登通知 FR Doc 2026-24558
published_at: 2026-12-03
captured_at: 2026-12-09
accepted_at: 2026-12-09
status: active
url: https://www.govinfo.gov/content/pkg/FR-2026-12-03/html/2026-24558.htm
locator: 卷91期231頁79022–79130；ACTION SUMMARY DATES及第V節擬採行動；HTML47685 bytes SHA256 95829312adf7cb6e1270985d51d42092f36c2ce72aae4c11885cd9ad3d48f82a
limitation: 同一USTR案件的正式刊登版本，不是另一條獨立經濟驗證；只採已讀HTML程序及提案文字，未逐碼核附件影像或另讀PDF，不作個案法律或稅額判定
independence_group: ustr-section301
-->
<!-- research_claim
claim_id: C25
label: verified
status: active
claim: 台灣產能過剩案2026-24558已於12月3日正式刊登；本通知仍徵詢擬採行動意見並安排2027年1月5日期限與1月25日華府上午10時聽證，不是新增提案稅率的生效命令
supporting_source_ids: S27
contrary_source_ids:
as_of: 2026-12-03
basis: 正式HTML刊頭、ACTION、DATES及第V節逐項核對；15%及條件式25%仍保留proposes to consider與各自net of受詞
boundary: 補足C22在11/25時點未確認的刊登狀態，不否定原歷史事實；沒有新公司HTS或財務共同鍵，也不宣稱附件逐碼相同或全案已有最終結論
verification_needed:
-->
<!-- transition
date: 2026-12-09
from: triaged
to: triaged
reason: confirm_formal_publication_without_equating_proposal_with_effective_duties_or_refreshing_thesis
evidence: sources:S27
-->
