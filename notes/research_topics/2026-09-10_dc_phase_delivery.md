# AI機房已全數簽租，何時才可交付？Beacon Point的兩期時間表

<!-- research_topic
topic_id: MI-2026-09-10-DC-PHASE-DELIVERY
schema_version: 3
status: triaged
priority: p1
captured_at: 2026-09-10
source_published_at: 2026-08-10
last_reviewed_at: 2026-09-10
review_due: 2026-10-10
source_type: mixed
publisher: J.P. Morgan
publisher_domain: jpmorgan.com
canonical_url: https://www.jpmorgan.com/insights/banking/capital-markets/financing-ai-infrastructure-data-centers
source_chain_id: beacon-point-phase-delivery-20260910
stock_ids:
group_ids: serverodm,powersupply,thermal
trigger_type: project_financing_and_phase_delivery
evidence_role: candidate_source
route: market_issue_watch
thesis_claim_id: C1
base_confidence: medium
confidence_basis: 機構文章提出融資與交付問題，公司逐期公告及季報提供可定位的差異；J.P. Morgan也是第一期承銷參與者，交易事實不算獨立信用驗證，實際交付仍待後續文件
cross_company_numbers: false
-->

<!-- transition
date: 2026-09-10
from: initial
to: inbox
reason: captured_institutional_project_finance_case
evidence: source_chain:beacon-point-phase-delivery-20260910
-->
<!-- transition
date: 2026-09-10
from: inbox
to: triaged
reason: separated_campus_lease_phase_financing_and_delivery_dates
evidence: sources:S1,S2,S3,S4,S5,S6
-->

## 新手先讀：這篇在講什麼

### 名詞小字典

- **Beacon Point**：Hut 8在美國德州Nueces County開發的資料中心園區，本文分開看兩期工程。
- **River Bend**：Hut 8的另一座園區；本文不能把它的容量或工程進度套到Beacon Point。
- **IT容量**：資料廳可供運算設備使用的功率；MW是功率單位，不是晶片數或實際運算量。
- **公用電力容量**：供應園區的電力規模，還要支應冷卻等設施；不能與IT容量混用。
- **全數簽租**：約定範圍已有租客承租，交付及付款仍依各期合約推進。
- **通電與資料廳交付**：前者是電力設施開始送電，後者是向客戶交付機房空間與約定設施，時間可以不同。
- **三淨租約（triple-net）**：通常由租客承擔約定的稅費、保險與維護支出，實際責任仍以合約為準。
- **無追索融資（non-recourse）**：本案債務由專案公司承擔，不能因此省略專案資產、限制用途資金與履約風險。
- **循環額度（revolver）**：在條件與總額限制內可借、還、再借的融資安排；承諾額度不是已到帳現金。
- **信用狀子限額（L/C sublimit）**：信用狀可占用總額度中的一部分；本案同額子限額不能再加一次當成雙倍資金。
- **搬遷買斷（buyout）**：為提前騰出既有場地而約定補償舊使用者；「已發通知」「已搬離」「已付款」要分開核對，不是新AI客戶已開始付租金。
- **比較基準調整**：新簡報可能先把舊期間數字按修改後合約重算，再呈現新增量；不能把調整額又當本期新增接單加一次。
- **American Bitcoin／Item／NOI**：American Bitcoin是本次披露的原場地使用者、也是Hut 8受控制關係企業；Item是申報章節編號；NOI為簡報定義的預估租約收入減不可轉嫁營運費用，不等自由現金流。

### 三句話抓重點

- Hut 8在12/1另公布18年租約及已通電容量的AI改造目標；公告把這筆容量與Beacon Point分列，不能替原園區第二期打勾。[S12/C13,C14]
- 11/4第三季披露仍在推進Beacon Point第二期融資，兩期資料廳交付目標為2027Q3與2028Q2；這是當時的計畫，不是已交付。[S10,S11/C11,C12]
- 目前可研究的是合約如何走向實際交付；台灣供應商的訂單、驗收與收款仍需另外核對。

### 為什麼重要

看到「一座園區已全數簽租」，很容易把整座機房想成即將一起啟用。Beacon Point提供了
一個更具體的情境：同一租客承租兩期，兩期卻有不同的融資與交付進度。研究AI供應鏈時，
這個差別會改變下一份該找的資料——電源設備可能在配電施工階段交付，伺服器和散熱系統
則要再對準資料廳及客戶的安裝驗收安排。這是研究順序，不是本文已掌握的供應商出貨表。

### 接下來怎麼追

- 12/14補讀的8-K說明舊使用者搬遷安排，不是AI租約全文；新案仍缺起租付款條件或實際改造、客戶接收與收款。12/21按週頻補同案文件，原主命題時鐘不動。
- 12月簡報另把Beacon Point第二期租期改列17年，但不是第二期融資或交付完成；逐期融資、工程及現金流繼續分開核對。[S13,S14/C16–C19]
- 按公司最新文件分別追蹤初次通電、第一期資料廳與第二期資料廳；取得租金起算及交付條款後再往現金流延伸。

### 想一想

- 如果第二期已簽租但仍待融資，新增租約最先增加的是需求可見度，還是已可使用的算力？
- 如果電力設施先通電，伺服器是否已安裝、驗收並開始替客戶工作，還需要哪些證據？
- 如果出租人要先補償原使用者搬走，付款義務與新租金何時發生？關係企業之間的金額，是否能直接當作集團對外現金流？

## 把兩期放回同一張時間表

J.P. Morgan在8月10日的公開文章把專案融資與供電限制放在一起討論，並以Beacon Point
的6月債券為案例。沿著這個案例回查，公司7月及8月文件已把園區拆成兩期。下表只列
有來源可定位的狀態；所有未來日期都是公司當時的目標，並非本站確認的完工日。

| 要看的事 | 第一期 | 第二期 |
|---|---|---|
| 已簽約的IT容量 | 352 MW | 另352 MW，租客與第一期相同 |
| 融資 | 6月9日完成42.5億美元專案債券 | 8月4日季報仍稱正在尋求建設融資 |
| 施工與通電 | 8月4日稱一期及變電站施工中，目標2027年第1季初次通電 | 7月簽租後進入公司「施工中」分類，未因此等同已交付 |
| 初次資料廳交付 | 8月4日目標為2027年第3季 | 7月20日公告及8月4日季報預期2028年第2季開始 |

容量與第二期時程見[S2：7月租約公告](https://www.hut8.com/news-insights/press-releases/hut-8-fully-commercializes-1-gw-beacon-point-ai-data-center-campus-with-second-352-mw-it-lease)；
一期工程目標見[S3：8月財報稿](https://www.hut8.com/news-insights/press-releases/hut-8-reports-second-quarter-2026-results)；
第二期融資狀態見[S4：季報第66頁](https://www.sec.gov/Archives/edgar/data/1964789/000110465926090025/hut-20260630x10q.htm)；
債券完成日期見[S5：融資公告](https://www.hut8.com/news-insights/press-releases/hut-8-closes-usd4-25-billion-of-investment-grade-senior-secured-notes-for-beacon-point-data)。

另一個容易混淆的地方是園區標題中的「1 GW」。7月公告將它用於公用電力容量，兩期
合計簽約IT容量為704 MW。讀者應保留這兩個名稱，不能把它們相減後就推成冷卻耗電、
能效或閒置率；目前缺少同一運轉負載下的實測資料。

## 錢先到位，下一關仍要逐期完成

銀行看長期租約，可以評估專案未來用什麼收入償債；設備供應商看同一份消息，還需要
知道哪一批工程已發包、何時交貨及由誰驗收。兩者都重視需求，卻使用不同的時間單位。
一張多年租約可以提高規劃的可見度，設備收入則要回到各筆契約和實際履行。

在本案，第一期已募得的資金有指定用途，包括資料中心、變電站、償債準備金及交易費用。
季報也說明，建設及償債專戶中的款項列為限制用途現金，租金預期是債券償付的主要來源。
這讓後續追蹤有了清楚順序：先辨認是哪一期的資金，再找工程、交付與現金開始流入的條件。
本文沒有取得足以裁決延遲交付時租金起算及賠償責任的完整條款，因此沒有替專案推算回收年限。

「無追索」也有指定對象。季報說這筆債務由Beacon Point專案公司承擔，母公司及租客
不提供保證。這是在說償債責任，不能順手寫成專案沒有負債，或由投資等級租客保證債券。
專案財務與母公司財務應各自查看。

## 有哪些證據支持繼續追蹤

### 12/14更新：騰出場地、修改租期，仍不是收到AI租金

**證實的是契約披露，不是款項已實現。** [12/1的8-K Item 1.01](https://www.sec.gov/Archives/edgar/data/1964789/000110465926133026/tm2630922d1_8k.htm)
披露11/27與受控制關係企業American Bitcoin的安排：各服務子公司有權、但非義務，要求
原使用者在收到通知後45天內搬離；未通知部分仍可繼續使用。11/27已對一個或多個場址
發出通知，約涉及200 MW公用電力容量，不能據此寫成當天已搬空或AI驗收。[S13/C16]

| 補償安排（美元） | 契約條件與範圍 | 不能當成什麼 |
|---|---|---|
| 合計2,500萬 upfront | 8-K列明的前期付款義務 | 本文未取得實際付款紀錄 |
| 合計2,500萬 removal-date | 須有通知且完成搬離，依各子公司分配 | 已全部到期或全數支付 |
| 搬離後36個月月付，最高合計約4.107億 | **假設全部服務子公司均發通知**；不是已通知約200 MW的專屬費用 | 同一AI案確定現金支出或合併對外成本 |

部分義務可用American Bitcoin對若干Hut 8子公司的應付款抵銷，且有年度上限；提前清償
月付款的15%年折現率是契約算法，不是投資報酬率。8-K預告完整買斷協議於2026年度10-K
作附件，並未在此提供AI租約全文。因此不能把這三列直接加總後從72億美元租約總值扣除，
當作利潤或回收期。[S13/C16]

**先問比較基準是否換過。** [12/1公司簡報第4、5、18頁](https://cdn.sanity.io/files/2iccs2ie/production/638bef261a18be7d015f5eac4589cb02f9ba66c8.pdf)
將Beacon Point第二期租期由15年調為17年，並註明增加約16億美元合約總值；第5頁的9/30
比較值已納入該調整。該表282億至354億美元之差72億，是在**同一份已調整基準**下的新案
增量，不能再加16億。舊文章記錄的原公布狀態仍保留，不倒填為當時已知17年。[S14/C17]

**預期起租與資金仍有條件。** 簡報第4頁稱新案基本租金預期2027Q2開始，第18頁仍把四案
交付列為未來目標。第24頁的128–134億美元預期成長資本支出及75億已融資，是多案彙總，
且註腳明言剩餘資金尚未安排或承諾；不能挪成Beacon Point第二期或新案已足額融資。
預估NOI也不是自由現金流。[S14/C18,C19]

**待驗證：** T3原門檻要求AI租約起租及付款條件，或同案實際改造、接收和收款。
本輪新增的是搬遷義務、比較基準與預期節點，未關閉該門檻，也沒有新增台灣供應商訂單線。
接下來值得問：收到的是「搬遷通知」，還是「已騰空驗收」？披露的是前瞻租金，還是當期現金？

### 12/7更新：新租約不能替另一座園區交付

**先對場址，再看總額。** Hut 8的[12/1公告](https://www.hut8.com/news-insights/press-releases/hut-8-signs-18-year-usd7-2-billion-lease-with-a-developer-of-frontier-ai-models-and-launches-its)
稱與未具名的前沿AI模型開發商簽下18年租約，基本租期合約價值72億美元，已包含每年3%的基本租金調升。
這不是已收現金，也不能以總額除年數當每年實際收款。[S12/C13]

**已通電，不等於AI機房已完成。** 公告把本案約200 MW公用電力容量與Beacon Point的1,000 MW、
River Bend的330 MW分列；它們不是同一期，也不是IT容量。新案由Hut 8關係企業自行改造，
公司目標2027Q2完成，不能用這個日期取代Beacon Point兩期資料廳目標。[S12/C14]

**資金計畫還要接到履約。** 本案資金安排仍用預期措辭，不能替原園區第二期融資或任何台廠收入補證。
本輪接受範圍是公告正文；未完成所連簡報及租約原件的條款核對。下一步要找同案起租、客戶驗收、
實際付款與供應商共同鍵；在此之前，新增租約只是新的研究對象，不是舊案交付的支持。[S12/C15]

### 11/7更新：兩期正在做不同的工作

Hut 8的[11/4財報稿數位基礎設施段](https://www.sec.gov/Archives/edgar/data/1964789/000110465926122347/tm2628741d1_ex99-1.htm)
新增季度工程描述：Beacon Point的變電站開始施工，第一期進行基礎及地下管線工作，第二期進行土木設計；兩期初次資料廳交付目標仍為2027Q3及2028Q2。[S10/C11]

**土木設計**是把場地、道路、排水與相關工程安排形成可施工設計的階段，不等於資料廳驗收。
因此，比起把「施工中」當成同一成熟度，下一步應追每一期的具體工作。
[同期10-Q的Liquidity and Capital Resources](https://www.sec.gov/Archives/edgar/data/1964789/000119312526446146/hut-20260930.htm)
仍說正在為第二期開發與施工尋求融資。[S11/C12]
這是有進度、仍有條件的狀態；讀者可以問：下一份文件證明的是設計、施工、通電，還是客戶接收？
本文沒有電網或客戶的獨立驗收，也沒有新增台廠營收歸因。

### 10/10補充：母公司多了額度，不能替第二期打勾

[9/28公告](https://www.hut8.com/news-insights/press-releases/hut-8-expands-corporate-liquidity-with-usd1-07-billion-senior-secured-revolving-credit-facility)
與[同日8-K的Item 1.01](https://cdn.kscope.io/d64496239aecaff7139dd1adb2137d00.html)顯示，
Hut 8於9/24簽訂四年期、10.70億美元的母公司有擔保循環額度；信用狀子限額包含在這個
總額內。8-K只說交割日尚未動用，不能延伸成10/10的餘額確認。

| 要分開的四件事 | 本次文件能證明什麼 | 還需要什麼 |
|---|---|---|
| 承諾額度 | 公司取得可在條件下使用的融資安排 | 動用條件及餘額的後續披露 |
| 實際動用 | 9/24尚無outstanding，不是已有同額現金 | 新日期的實際借款、信用狀及現金資料 |
| 專案資金 | 用途是公司一般用途及營運資金 | Beacon Point第二期的具名資金、用途及條件 |
| 工程交付 | 本次融資稿沒有代替現場結果 | 該期送電、資料廳、客戶驗收及起租紀錄 |

這筆額度可能提供開發期的財務彈性，但本文不以「母公司有錢可借」推成「第二期資金已足額
且工程會準時」。它與第一期專案債也有不同的債務承擔者和擔保範圍，不能相加成同一專案
可用現金。這是單一借款安排的揭露值，不是跨公司融資能力比較或投資判定。

接著問自己：借款人是誰？錢實際動用了嗎？用途能否對到同一期工程？誰提供交付驗收？
四個答案都對齊，才可能把融資訊息接到供應鏈需求。
[Q3日程公告](https://www.hut8.com/news-insights/press-releases/hut-8-schedules-third-quarter-2026-earnings-release-and-conference-call)
預告11/4美股開盤前公布結果、當日08:30 ET法說；這是下一取證節點，不是履約完成日。

目前的進度並非只剩規模宣傳。7月公司公告稱，園區完整電力容量已有AEP Texas的
電力輸送互聯協議，場地準備進行中，長交期關鍵設備也已採購。8月財報稿再列出第一期
及變電站施工。這些公司披露支持繼續追工程進度，也縮小了「只有意向、尚未執行」的疑慮。
不過，採購、送電及資料廳交付在文件中仍是不同節點；下一次更新應各自增加證據。

同時，J.P. Morgan明示自己是第一期債券的承銷參與者。它的公開說明很適合用來理解
融資結構及執行風險，但不能與Hut 8的同案公告相加，當成兩家互不相關機構替信用品質
背書。本文採用的是「機構提出問題，公司文件核對細節」的方法，而不是投行招牌的投票。

## 對台股族群，下一份有價值的資料長什麼樣

| 族群 | 下一步值得找的具體資料 | 它能解答什麼 |
|---|---|---|
| 電源供應 | 具名專案期別、設備交期、送電及系統驗收責任 | 設備是否能配合該期工程，而非只知道園區需要用電 |
| 散熱 | 冷卻設備的採購範圍、資料廳負載與現場驗收紀錄 | 從設計能力走到可維護、可交付的系統 |
| 伺服器組裝／機構 | 買方平台、安裝批次、交付驗收及付款安排 | 機房建設何時對上IT設備的實際需求 |

這三組問題是本案的研究路由。本輪未找到足以把Beacon Point訂單或營收歸到本站
台灣公司的證據，因此文章保留族群觀察，沒有填入個股受惠名單。若之後公司公布具名
產品或客戶，應先對上期別，再接出貨與財務資料。

11/7取得的Q3工程說明補上階段差異，季報仍列第二期融資為正在推進；這個判讀只適用文件所述時點，未全面查核
電網、地方建照與承包商。下一次仍先問：第二期是否取得確定融資？兩期交付目標有無調整？已採購設備
是否開始到貨、通電或驗收？若融資與交付條件已有實質進展，研究重心應隨之移動；若
日期延後或新增成本，則追延後的原因與責任。重複公告園區總規模，本身不增加交付證據。

## 主張與證據帳本

公司披露的合約及時點不是抽樣統計，SE／t不適用；未來交付目標未附誤差帶。
本案只有一個園區，不能據此估計整體產業的延遲率、回收期或台廠受惠程度。

<!-- research_source
source_id: S1
role: market_estimate
source_kind: document
publisher: J.P. Morgan Investment Banking
title: Powering progress: Financing the infrastructure behind US data center growth
published_at: 2026-08-10
captured_at: 2026-09-10
accepted_at: 2026-09-10
status: active
url: https://www.jpmorgan.com/insights/banking/capital-markets/financing-ai-infrastructure-data-centers
locator: How debt financing structures AI infrastructure capital；Why time to power is the critical constraint；Beacon Point承銷角色段
limitation: 投行業務團隊公開分析且參與第一期交易；不算同案信用的獨立驗證，本文未採CapEx總額與利差排名
independence_group: jpmorgan-project-finance-analysis
-->
<!-- research_source
source_id: S2
role: company_release
source_kind: document
publisher: Hut 8
title: Hut 8 Fully Commercializes 1 GW Beacon Point AI Data Center Campus with Second 352 MW IT Lease
published_at: 2026-07-20
captured_at: 2026-09-10
accepted_at: 2026-09-10
status: active
url: https://www.hut8.com/news-insights/press-releases/hut-8-fully-commercializes-1-gw-beacon-point-ai-data-center-campus-with-second-352-mw-it-lease
locator: Transaction Highlights與Partnership-driven execution段；原HTML的公開Nuxt正文資料
limitation: 公司宣告的簽約與工程狀態；交付目標前瞻，互聯協議不等於實際送電，沒有台灣供應商財務歸因
independence_group: hut8-beacon-point
-->
<!-- research_source
source_id: S3
role: company_release
source_kind: document
publisher: Hut 8
title: Hut 8 Reports Second Quarter 2026 Results
published_at: 2026-08-04
captured_at: 2026-09-10
accepted_at: 2026-09-10
status: active
url: https://www.hut8.com/news-insights/press-releases/hut-8-reports-second-quarter-2026-results
locator: Digital Infrastructure施工段、Capital Strategy第二期融資段；涵蓋截至6/30季度及7月後續事件
limitation: 2027通電與交付屬公司目標；頁面表格與正文分開，不能只讀搜尋摘要
independence_group: hut8-beacon-point
-->
<!-- research_source
source_id: S4
role: company_filing
source_kind: document
publisher: Hut 8／SEC
title: Form 10-Q for the quarter ended June 30, 2026
published_at: 2026-08-04
captured_at: 2026-09-10
accepted_at: 2026-09-10
status: active
url: https://www.sec.gov/Archives/edgar/data/1964789/000110465926090025/hut-20260630x10q.htm
locator: p.27 Beacon Point Notes；p.49 Phase 2；p.52施工分類；p.66第二期融資；SEC filing index為8/4、期末6/30
limitation: 季報兼有期末狀態與7月後續事件，須逐段讀時點；未在本輪取得足以裁決延遲交付租金起算的完整條款
independence_group: hut8-beacon-point
-->
<!-- research_source
source_id: S5
role: company_release
source_kind: document
publisher: Hut 8
title: Hut 8 Closes $4.25 Billion of Investment-Grade Senior Secured Notes for Beacon Point Data Center Project
published_at: 2026-06-09
captured_at: 2026-09-10
accepted_at: 2026-09-10
status: active
url: https://www.hut8.com/news-insights/press-releases/hut-8-closes-usd4-25-billion-of-investment-grade-senior-secured-notes-for-beacon-point-data
locator: 發債完成首段與Issuer intends to use the proceeds三項用途
limitation: 本次融資對應352 MW第一期及相關設施，不自動涵蓋7月才簽租的第二期
independence_group: hut8-beacon-point
-->
<!-- research_source
source_id: S6
role: company_release
source_kind: living_index
publisher: Hut 8
title: Press Releases
published_at:
captured_at: 2026-09-10
accepted_at: 2026-09-10
status: active
url: https://www.hut8.com/news-insights/press-releases
locator: 9/10可見8/10社區與電網公開信、8/4季度財報及7/20第二期租約；最新公開信仍描述Beacon Point開發中
limitation: 持續變動索引只作回查入口；當日未見新融資稿不能證明場外沒有事件
independence_group: hut8-beacon-point
-->

<!-- research_source
source_id: S7
role: company_release
source_kind: document
publisher: Hut 8
title: Hut 8 Expands Corporate Liquidity with $1.07 Billion Senior Secured Revolving Credit Facility
published_at: 2026-09-28
captured_at: 2026-10-10
accepted_at: 2026-10-10
status: active
url: https://www.hut8.com/news-insights/press-releases/hut-8-expands-corporate-liquidity-with-usd1-07-billion-senior-secured-revolving-credit-facility
locator: 公開HTML Nuxt正文的parent-level liquidity、four-year facility及letter-of-credit sublimit；原檔SHA256 f13edd31170f0ef44cb36ba70eb4d7b2f8fb9af6300868fcd77a511de8f50a9c
limitation: 公司母體額度公告，不是Beacon Point第二期融資完成或工程交付；未建立各專案實際分配表
independence_group: hut8-beacon-point
-->
<!-- research_source
source_id: S8
role: company_filing
source_kind: document
publisher: Hut 8
title: Form 8-K — September 28, 2026 corporate Credit Agreement
published_at: 2026-09-28
captured_at: 2026-10-10
accepted_at: 2026-10-10
status: active
url: https://cdn.kscope.io/d64496239aecaff7139dd1adb2137d00.html
locator: 公司IR直接連結；Item1.01、7.01及簽署日期；9/24 Closing Date；解壓HTML SHA256 3d6e1140dacab8d69dfc69b8433a0266c36db50c0a2fea520ff64e3516ddfe3e
limitation: 本輪核對8-K摘要，未完成Exhibit10.1整份條款法律審查；no outstanding只適用9/24，不可填10/10餘額，不是獨立信用背書
independence_group: hut8-beacon-point
-->
<!-- research_source
source_id: S9
role: company_release
source_kind: document
publisher: Hut 8
title: Hut 8 Schedules Third Quarter 2026 Earnings Release and Conference Call
published_at: 2026-10-08
captured_at: 2026-10-10
accepted_at: 2026-10-10
status: active
url: https://www.hut8.com/news-insights/press-releases/hut-8-schedules-third-quarter-2026-earnings-release-and-conference-call
locator: 頁首Posted10/8；Nuxt正文dateline10/7，日程11/4盤前及08:30ET；原檔SHA256 3103cd58cd23f1bc3b0389e18a184c4a64d84b95b48f4a89e0852bda74bc7651
limitation: 保留頁首與正文日期差異，不自行消除；只證明預定財報活動，不是Q3結果、第二期融資或交付更新
independence_group: hut8-beacon-point
-->

<!-- research_claim
claim_id: C1
label: inference
status: active
claim: Beacon Point的下一個資訊增量在分期融資、通電與資料廳交付，園區全數簽租應拆成各期進度追蹤
supporting_source_ids: S1,S2,S3,S4
contrary_source_ids:
as_of: 2026-09-10
basis: 機構提出執行風險，公司文件顯示兩期融資與交付時點不同
boundary: 這是單案研究框架，不是產業延遲率或債券信用判定
verification_needed:
-->
<!-- research_claim
claim_id: C2
label: verified
status: active
claim: 7/20公司公告第二期352 MW IT租約，兩期合計704 MW IT，對應園區1,000 MW公用電力容量
supporting_source_ids: S2
contrary_source_ids:
as_of: 2026-09-10
basis: 公告首段區分IT與utility capacity及同一租客
boundary: 簽約容量不是在運容量，也不提供可推算能效的實測分母
verification_needed:
-->
<!-- research_claim
claim_id: C3
label: verified
status: active
claim: 第一期42.5億美元債券於6/9完成；8/4季報仍稱正為第二期尋求建設融資
supporting_source_ids: S4,S5
contrary_source_ids:
as_of: 2026-09-10
basis: 融資公告與季報p.66逐期對照
boundary: 僅重述各文件時點，不宣稱第二期在9/10必然仍未融資
verification_needed:
-->
<!-- research_claim
claim_id: C4
label: verified
status: active
claim: 公司目標為一期2027Q1初次通電、2027Q3初次資料廳交付；第二期預期2028Q2開始交付
supporting_source_ids: S2,S3
contrary_source_ids:
as_of: 2026-09-10
basis: S3一期施工段與S2第二期Delivery Timeline
boundary: 只證實公司公布這些目標，不證實如期實現、全期完工或已起租
verification_needed:
-->
<!-- research_claim
claim_id: C5
label: verified
status: active
claim: 公司7月披露互聯協議、場地準備及長交期設備採購，8月披露第一期與變電站施工中
supporting_source_ids: S2,S3
contrary_source_ids:
as_of: 2026-09-10
basis: S2執行段與S3 Digital Infrastructure
boundary: 為公司工程披露，未由電網或承包商獨立驗收，也不代表資料廳交付
verification_needed:
-->
<!-- research_claim
claim_id: C6
label: verified
status: active
claim: 季報將建設及償債專戶款項列限制用途現金；第一期債券由專案公司承擔，母公司與租客未保證
supporting_source_ids: S4
contrary_source_ids:
as_of: 2026-09-10
basis: p.27 Beacon Point Notes的擔保與專戶說明
boundary: 不把無追索改寫成沒有負債，亦未評價債券償付機率
verification_needed:
-->
<!-- research_claim
claim_id: C7
label: unverified
status: active
claim: 各期租金起算、延遲交付責任及台灣供應商的具名驗收與收款，尚待取得可對應條款及公司證據
supporting_source_ids:
contrary_source_ids:
as_of: 2026-09-10
basis: 現有文件尚不能完成這些逐期及供應商層級判斷
boundary: 不由長約、客戶評級或園區容量推台廠訂單與收益
verification_needed: 合約起租及延遲條款、具名供應商公告和同一期別的驗收收款資料
-->

<!-- research_claim
claim_id: C8
label: verified
status: active
claim: Hut 8於9/24簽約並於9/28公告10.70億美元四年期母公司有擔保循環額度，包含同額信用狀子限額，8-K列交割日尚無outstanding
supporting_source_ids: S7,S8
contrary_source_ids:
as_of: 2026-09-28
basis: 公告與Item1.01核對借款人、Closing Date、aggregate principal、included sublimit、期限、用途及交割日動用狀態
boundary: 額度不等於現金，子限額不可重複相加；9/24狀態不填10/10，母公司擔保不能套用第一期專案債無追索描述
verification_needed:
-->
<!-- research_claim
claim_id: C9
label: inference
status: active
claim: 公司級承諾額度、實際動用、逐期專案融資與工程交付必須分開核對；本次母公司循環額度未提供Beacon Point第二期融資完成的共同鍵
supporting_source_ids: S4,S5,S7,S8
contrary_source_ids:
as_of: 2026-10-10
basis: S8限定一般用途與營運資金，S4／S5是一個指定期別的專案結構；借款人、用途及時點不同，不能混成第二期可用現金
boundary: 只裁決已讀材料的證據效力，不宣稱第二期至今仍未融資或全市場沒有工程新進度，不估台廠收入
verification_needed:
-->
<!-- research_claim
claim_id: C10
label: verified
status: active
claim: 公司預告2026-11-04美股開盤前發布第三季結果，當日08:30ET舉行法說
supporting_source_ids: S9
contrary_source_ids:
as_of: 2026-10-08
basis: 原HTML公開Nuxt正文與活動表日期一致；頁面Posted10/8及正文dateline10/7分列保留
boundary: 日程不是財報結果或融資完成；11/5為研究中心人工回查日，不是公司承諾發布另一份文件
verification_needed:
-->

<!-- transition
date: 2026-10-10
from: triaged
to: triaged
reason: separated_parent_revolver_drawn_cash_and_phase_financing_without_thesis_clock_refresh
evidence: sources:S7,S8,S9
-->

<!-- research_source
source_id: S10
role: company_release
source_kind: document
publisher: Hut 8
title: Hut 8 Reports Third Quarter 2026 Results
published_at: 2026-11-04
captured_at: 2026-11-07
accepted_at: 2026-11-07
status: active
url: https://www.sec.gov/Archives/edgar/data/1964789/000110465926122347/tm2628741d1_ex99-1.htm
locator: SEC 8-K Exhibit 99.1；Digital Infrastructure的Beacon Point施工及交付目標段；本輪HTML SHA256 fa9e63788f0670e4efd082f790004ad0e8b596892cd1ad00c88639de96a26274
limitation: 公司自述工程進度及未來交付目標，非電網或客戶獨立驗收；SEC刊載不增加獨立來源群組
independence_group: hut8-beacon-point
-->
<!-- research_source
source_id: S11
role: company_filing
source_kind: document
publisher: Hut 8
title: Form 10-Q for the quarter ended September 30 2026
published_at: 2026-11-04
captured_at: 2026-11-07
accepted_at: 2026-11-07
status: active
url: https://www.sec.gov/Archives/edgar/data/1964789/000119312526446146/hut-20260930.htm
locator: 印刷頁69 Liquidity and Capital Resources的Beacon Point Notes及Phase 2段；本輪HTML SHA256 0a2488b84d802c7e2fc1470f285da27a294a7672d332cc1076479c1a42f06163
limitation: 只接受指定融資段落的公司披露；未完成全部合約條款法律審查，不將期後未知事件寫成沒有發生
independence_group: hut8-beacon-point
-->
<!-- research_claim
claim_id: C11
label: verified
status: active
claim: Hut 8於11/4披露Beacon Point園區變電站開始施工、第一期進行基礎與地下管線工作、第二期進行土木設計；初次資料廳交付目標仍分別為2027Q3及2028Q2
supporting_source_ids: S10
contrary_source_ids:
as_of: 2026-11-04
basis: 財報稿數位基礎設施季度工程段，分開園區變電站、第一期及第二期，不將River Bend進度套到Beacon Point
boundary: 證實的是公司披露，不是客戶驗收、完成交付或如期保證；未延伸8月初次通電目標為11月再次確認，未增加供應商收入線
verification_needed:
-->
<!-- research_claim
claim_id: C12
label: verified
status: active
claim: 11/4第三季10-Q仍將Beacon Point第二期開發與施工融資描述為正在尋求，沒有把母公司循環額度列為該期融資完成
supporting_source_ids: S11
contrary_source_ids:
as_of: 2026-11-04
basis: Liquidity and Capital Resources p69的actively pursuing financing限定第二期；保留公司文件時點
boundary: 這是當期申報狀態而非11/7所有場外事件調查；第一期專案債及母公司額度不代填第二期資金，不判定信用或投資報酬
verification_needed:
-->
<!-- transition
date: 2026-11-07
from: triaged
to: triaged
reason: append_q3_phase_specific_construction_and_financing_status_without_thesis_clock_refresh
evidence: sources:S10,S11
-->

<!-- research_source
source_id: S12
role: company_release
source_kind: document
publisher: Hut 8
title: Hut 8 Signs 18-Year, $7.2 Billion Lease with a Developer of Frontier AI Models and Launches Its First In-House AI Data Center Build-Out
published_at: 2026-12-01
captured_at: 2026-12-07
accepted_at: 2026-12-07
status: active
url: https://www.hut8.com/news-insights/press-releases/hut-8-signs-18-year-usd7-2-billion-lease-with-a-developer-of-frontier-ai-models-and-launches-its
locator: 原HTML內公開NUXT正文之Transaction Highlights、Contracted Portfolio Highlights及風險段；137550 bytes，SHA256 5ec7e654c337bb78f9a3d0416060800499ce2c9cca2d6c26577815e39e8e6cd5；網頁Posted與正文dateline均12/1
limitation: 公司公告，不是租約全文或買方驗收；未完成所連簡報與正式合約附件核對；新案與Beacon Point分列，不把新聞稿當第二期融資、已實現收入或台廠財務
independence_group: hut8-beacon-point
-->
<!-- research_claim
claim_id: C13
label: verified
status: active
claim: Hut 8於12/1公告與未具名的前沿AI模型開發商簽訂18年三淨租約，基本租期合約價值72億美元，含每年3%的基本租金調升，由Hut 8專案子公司作出租人
supporting_source_ids: S12
contrary_source_ids:
as_of: 2026-12-01
basis: 公告首段及Transaction Highlights之Lease Structure與Base-Term Contract Value；只接受公司所述簽約內容
boundary: 18年合約總值不是當期營收、已收現金或每年等額收款；未具名租客不得猜成OpenAI或Anthropic；未取得租約全文，不評估信用或回收報酬
verification_needed:
-->
<!-- research_claim
claim_id: C14
label: verified
status: active
claim: 12/1公告將新案約200 MW已通電且互聯的公用電力容量與Beacon Point 1000 MW及River Bend 330 MW分列，並將新案首次自營AI改造完成目標定為2027Q2
supporting_source_ids: S12
contrary_source_ids:
as_of: 2026-12-01
basis: Capacity Profile、Build Approach、Contracted Portfolio Highlights之Utility Capacity及正文目標；三案均為utility capacity口徑，不換為IT容量
boundary: 新案電力已通電不等AI機房或伺服器已驗收；Q2是前瞻目標，不改寫Beacon Point一期2027Q3及二期2028Q2資料廳目標，不命中原T1/T2同案條件
verification_needed:
-->
<!-- research_claim
claim_id: C15
label: unverified
status: active
claim: 新18年租約的改造、起租、客戶驗收及實際收款可以對到同一專案與台灣供應商財務
supporting_source_ids:
contrary_source_ids:
as_of: 2026-12-07
basis: 公告的預期資金來源及目標日期尚非履約與財務共同鍵；旁支新案不填原園區融資缺口
boundary: 未具名客戶、完整合約附件及供應商映射不足，不建立收入或受惠結論
verification_needed: 同案公開合約及起租條件、改造完成與客戶接收紀錄、實際現金流及供應商產品期間分母
-->
<!-- transition
date: 2026-12-07
from: triaged
to: triaged
reason: separate_new_lease_site_utility_capacity_and_ai_buildout_from_beacon_point_without_thesis_clock_refresh
evidence: sources:S12
-->

<!-- research_source
source_id: S13
role: company_filing
source_kind: document
publisher: Hut 8
title: 2026-12-01 Form 8-K Item 1.01 Master Buyout Agreement
published_at: 2026-12-01
captured_at: 2026-12-14
accepted_at: 2026-12-14
status: active
url: https://www.sec.gov/Archives/edgar/data/1964789/000110465926133026/tm2630922d1_8k.htm
locator: Item 1.01全文及Item 8.01；公司SEC索引連結的合併原件 https://cdn.kscope.io/08d84b380dd57f6f826cbac57dc34359.html 原gzip SHA256 1e8741a1107ff503c1b97ada6ab457d0e306d8252f9f3e36a082e14f06df4cab；解壓HTML SHA256 2d0eb029a2d469732822df1e017a38ea7f9ec3e106e3bd21804295b13cafbc6b，保留兩者
limitation: 11/27事件於12/1申報，本輪才取得；買斷摘要非完整協議或AI租約，未核實際搬遷或付款，受控制關係企業安排不直接等於合併對外現金流
independence_group: hut8-beacon-point
-->
<!-- research_source
source_id: S14
role: company_release
source_kind: document
publisher: Hut 8
title: December 1 2026 Corporate Presentation
published_at: 2026-12-01
captured_at: 2026-12-14
accepted_at: 2026-12-14
status: active
url: https://cdn.sanity.io/files/2iccs2ie/production/638bef261a18be7d015f5eac4589cb02f9ba66c8.pdf
locator: 原PDF 29頁10476896 bytes SHA256 67511933a14135f00461accb25c4fb7c88de2c164a9ff5e2140a2867e31f454e；實際引用及圖核第2、4、5、18、24頁，前後頁僅作脈絡；12/1發布日據同包公司events-presentations索引的同一PDF列，索引SHA256 830048ff11dd1b31c9b95b0fad999c6ae52120d2e125c42b038cb5736c9db3a4
limitation: 公司前瞻簡報，與S12/S13同來源群；只核指定頁，不等完整租約審查、獨立驗收或融資到帳。比較欄已調整，不把新辨識舊文件當12月14日新事件
independence_group: hut8-beacon-point
-->
<!-- research_claim
claim_id: C16
label: verified
status: active
claim: 12/1申報披露11/27與American Bitcoin的搬遷買斷安排：通知後45天、合計2500萬美元前期及2500萬美元有條件搬離付款，另搬離後36個月月付；假設全部服務子公司發通知時月付總額最高約4.107億美元
supporting_source_ids: S13
contrary_source_ids:
as_of: 2026-12-01
basis: Item 1.01分開right not obligation、severally not jointly、所有子公司假設及已通知約200 MW範圍；另有部分抵銷、年度上限及15%年折現提前清償條款
boundary: 契約義務不等已付；最高月付總額不是已通知約200 MW專屬成本，受控制關係企業不等合併對外成本；15%不是投資收益，未以三列加總估利潤，完整協議預告年度10-K附件
verification_needed:
-->
<!-- research_claim
claim_id: C17
label: verified
status: active
claim: 12/1簡報將Beacon Point第二期租期由15年調為17年，增加約16億美元合約總值；第5頁9/30比較值282億美元已調整，對12/1的354億美元增量為72億
supporting_source_ids: S14
contrary_source_ids:
as_of: 2026-12-01
basis: 第4頁註2、第5頁註4與第18頁Lease Profile；35.4-28.2=7.2十億美元，均為基本租期TCV，不與續租選項總值混加
boundary: 只證實公司簡報的合約及比較基準說明，不是本輪新增訂單或實收，不倒填舊公布狀態；未取得修改後完整租約，亦非第二期融資完成
verification_needed:
-->
<!-- research_claim
claim_id: C18
label: verified
status: active
claim: 12/1簡報把新18年租約的基本租金開始及初次交付均預期為2027Q2，Beacon Point兩期初次交付仍分列2027Q3與2028Q2
supporting_source_ids: S14
contrary_source_ids:
as_of: 2026-12-01
basis: 第4頁December段base rent expected to commence及第18頁Initial Delivery Target；新案與原園區期別分列
boundary: 預期不是AI租約完整起租付款條件，也不是改造完成、客戶接收或已收租；不關閉T3，不刷新其他場址的證據時計
verification_needed:
-->
<!-- research_claim
claim_id: C19
label: verified
status: active
claim: 12/1簡報第24頁列多案預期成長資本支出128至134億美元，其中75億已融資，並明言其餘尚未安排或承諾
supporting_source_ids: S14
contrary_source_ids:
as_of: 2026-12-01
basis: 第24頁四案彙總與註5/6，排除維護性資本支出，剩餘金額時程及條件可能變更；第2頁NOI為預期租約收入減不可轉嫁營運費用的non-GAAP定義
boundary: 多案總額不能填某一期資金缺口，融資不等已花資本支出，未計TCV/capex投資報酬；NOI不是合併自由現金流，沒有台廠財務歸因
verification_needed:
-->
<!-- transition
date: 2026-12-14
from: triaged
to: triaged
reason: separate_related_party_removal_obligations_rebased_contract_values_and_forward_rent_from_actual_ai_acceptance
evidence: sources:S13,S14
-->

## 來源與證據邊界

- [S1：機構公開融資分析及交易參與角色](https://www.jpmorgan.com/insights/banking/capital-markets/financing-ai-infrastructure-data-centers)
- S2–S5已在時間表逐項連到原文；均為同一公司的不同文件，不增加獨立公司樣本。
- [S6：公司後續公告入口](https://www.hut8.com/news-insights/press-releases)。下一輪只在新文件改變主張時追加證據。

## 影響路由

<!-- impact
group_id: serverodm
stock_ids:
direction: uncertain
hypothesis_refs:
note_action: watch
action_due: 2026-10-10
rationale: 對照資料廳期別與IT設備安裝驗收
evidence_boundary: 缺少台灣公司的具名訂單與收款證據
-->
<!-- impact
group_id: powersupply
stock_ids:
direction: uncertain
hypothesis_refs:
note_action: watch
action_due: 2026-10-10
rationale: 核對工程供電設備的交貨及送電條件
evidence_boundary: 園區電力容量不能換算供應商營收
-->
<!-- impact
group_id: thermal
stock_ids:
direction: uncertain
hypothesis_refs:
note_action: watch
action_due: 2026-10-10
rationale: 對照各期冷卻系統負載與現場驗收
evidence_boundary: 缺少台灣供應商的採購範圍及實績
-->

## 持續驗證清單

<!-- monitoring_item
monitor_id: T1
status: active
claim_ids: C1,C3,C4,C5
metric: 第二期融資、各期通電與資料廳交付進度
source_ids: S2,S3,S4,S5
watch_source_ids: S6
frequency: monthly
next_check: 2026-10-10
trigger: 公司發布第二期融資完成、新工程時點或交付更新
invalidation: 原融資缺口已解決則移轉研究重心；時程延後或工程條件變更則修正進度判讀
-->
<!-- monitoring_item
monitor_id: T2
status: active
claim_ids: C6,C7
metric: 專案資金用途、起租條件及供應商驗收與收款
source_ids: S4,S5
watch_source_ids: S6
frequency: quarterly
next_check: 2026-11-10
trigger: 新季報或合約附件可對上期別、起租與實際現金流
invalidation: 若付款條件或工程範圍與原解讀不同，縮窄主張；仍缺供應商證據則維持觀察
-->
<!-- monitoring_item
monitor_id: T3
status: active
claim_ids: C13,C14,C15
metric: 12/1新18年租約的同案改造、起租、客戶接收與收款
source_ids: S12
watch_source_ids: S6
frequency: weekly
next_check: 2026-12-14
trigger: 公開合約附件釐清新案起租及付款條件，或同案文件提供改造完成、客戶接收及實際現金流
invalidation: 新案容量口徑、工程範圍或目標改變則縮窄；原場址未對齊、只報集團租約總值或未具名供應商時不得跨案填補
-->

## 12 月 28 日｜重新查核與判斷邊界

Hut 8 第三季申報區分 Beacon Point 第一期的基礎與地下管線施工、第二期的土木設計。首座資料廳交付目標各為 2027 年第三季與 2028 年第二季，不因同一租戶已簽約就同步啟用。（S10、S15）

園區官網的 1,000 MW 是公用電力容量，並非已部署 IT 容量。官網和申報同屬 Hut 8，不能算成兩個獨立驗收方。

**下一步**：下一次 Hut 8 季報逐期查工程、融資和交付日。未指明期別的送電公告不算交付；若業主改期或租約縮量，撤換原時間表。

<!-- research_source
source_id: S15
role: company_release
source_kind: living_index
publisher: Hut 8
title: Hut 8｜Beacon Point 園區
published_at:
captured_at: 2026-12-28
accepted_at: 2026-12-28
status: active
url: https://www.hut8.com/data-centers/beacon-point
locator: Utility Capacity、Project Status
limitation: 動態頁日後可能改變，12/28 僅記錄本次可見內容。園區官網的 1,000 MW 是公用電力容量，並非已部署 IT 容量。官網和申報同屬 Hut 8，不能算成兩個獨立驗收方。
independence_group: hut8-beacon-point
-->

<!-- research_claim
claim_id: C20
label: inference
status: active
claim: Hut 8 第三季申報區分 Beacon Point 第一期的基礎與地下管線施工、第二期的土木設計。首座資料廳交付目標各為 2027 年第三季與 2028 年第二季，不因同一租戶已簽約就同步啟用。
supporting_source_ids: S10,S15
contrary_source_ids:
as_of: 2026-12-28
basis: S10 Beacon Point：initial data hall delivery、foundation work、civil design；S15 Utility Capacity、Project Status
boundary: 園區官網的 1,000 MW 是公用電力容量，並非已部署 IT 容量。官網和申報同屬 Hut 8，不能算成兩個獨立驗收方。
verification_needed: 下一次 Hut 8 季報逐期查工程、融資和交付日。未指明期別的送電公告不算交付；若業主改期或租約縮量，撤換原時間表。
resolution:
-->

<!-- transition
date: 2026-12-28
from: triaged
to: triaged
reason: check_scope_and_limits_of_C20_without_extending_core_clock
evidence: sources:S10,S15
-->
