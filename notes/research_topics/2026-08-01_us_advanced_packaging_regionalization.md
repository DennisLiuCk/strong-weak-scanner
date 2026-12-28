# Amkor Arizona 擴至 120 億美元計畫：Phase 2 時程不等於量產與收入

<!-- research_topic
topic_id: MI-2026-08-01-US-ADVANCED-PACKAGING-REGIONALIZATION
schema_version: 3
status: triaged
priority: p1
captured_at: 2026-08-01
source_published_at: 2026-07-28
last_reviewed_at: 2026-10-04
review_due: 2026-10-31
source_type: mixed
publisher: Amkor Technology
publisher_domain: amkor.com
canonical_url: https://ir.amkor.com/node/24576/html
source_chain_id: amkor-nvidia-prepayment-arizona-20260728
stock_ids: 3711
group_ids: packtest,semiequip,material
trigger_type: capacity_funding_and_regionalization
evidence_role: candidate_source
route: market_issue_watch
thesis_claim_id: C18
base_confidence: medium
confidence_basis: Amkor 9/8 官方公告更新 Phase 2 範圍與建設時鐘，NIST award-project、5/21 管理簡報和日月光高雄公告保留各自版本；新文件仍屬同一 Amkor 公司鏈，並非客戶獨立確認。主命題只更新區域化計畫階段，兩地工具、資格、實際產出、利用率、獲利及訂單替代仍待同產品同期間驗證，基準可信度不升級
cross_company_numbers: false
schema_migrated_at: 2026-08-02
-->

<!-- transition
date: 2026-08-01
from: initial
to: inbox
reason: primary_source_contract_and_filing_scan
evidence: source_chain:amkor-nvidia-prepayment-arizona-20260728
-->
<!-- transition
date: 2026-08-01
from: inbox
to: triaged
reason: separated_funding_commitment_from_receipt_revenue_and_operating_capacity
evidence: sources:S1,S2,S3,S4,S5
-->
<!-- transition
date: 2026-08-08
from: triaged
to: triaged
reason: corroboration_backfill_second_source_chain_no_clock_change
evidence: sources:S7
-->

<!-- transition
date: 2026-08-09
from: triaged
to: triaged
reason: editorial_glossary_for_repeated_terms_no_conclusion_change
evidence: editorial:high_frequency_glossary
-->
<!-- transition
date: 2026-08-09
from: triaged
to: triaged
reason: editorial_plain_language_wave8_learning_no_conclusion_change
evidence: editorial:plain_language_wave8
-->
<!-- transition
date: 2026-08-12
from: triaged
to: triaged
reason: reconciled_chips_award_project_scope_with_expanded_campus_and_nine_gate_conversion
evidence: sources:S4,S8,S9
-->
<!-- transition
date: 2026-08-14
from: triaged
to: triaged
reason: customer_prepayment_contract_liability_and_capacity_cash_ledgers_added_without_project_progress_upgrade
evidence: sources:S2,S10
-->
<!-- transition
date: 2026-08-14
from: triaged
to: triaged
reason: arizona_break_even_full_utilization_and_taiwan_concurrent_build_clocks_reconciled
evidence: sources:S11,S12
-->
<!-- transition
date: 2026-10-04
from: triaged
to: triaged
reason: phase2_scope_and_construction_clock_updated_without_production_or_financial_upgrade
evidence: sources:S13
-->
<!-- transition
date: 2026-11-04
from: triaged
to: triaged
reason: q3_arizona_costs_and_us_korea_grant_status_separated_without_thesis_clock_upgrade
evidence: sources:S15
-->
<!-- transition
date: 2026-11-21
from: triaged
to: triaged
reason: supplier_counterparty_releases_separate_regional_capacity_commitments_from_receipts_and_revenue_without_thesis_clock_refresh
evidence: sources:S16,S17,S18,S19
-->

## 新手先讀：這篇在講什麼

### 名詞小字典

- **先進封裝**：把多顆高效能晶片以高密度方式連接與整合的製程，位在晶圓製造之後、系統組裝之前。
- **預付款**：客戶先提供資金支持建廠或未來服務；收到現金通常先形成負債，不等於當期已認列收入與獲利。
- **CHIPS 直接補助**：美國政府依 CHIPS 獎勵契約提供的專案資金；核定上限不等於一次全額入帳，仍要依契約里程碑撥付。
- **NIST（美國國家標準與技術研究院）**：美國商務部體系內執行 CHIPS 獎勵計畫的機構；本文引用的是其官方專案頁與 final-award 公告，不是 Amkor 自行編製的財報。
- **里程碑撥付**：建設、技術、生產或商業條件達成後，才可分段取得資金；「可獲最高金額」和「已收到現金」是兩個欄位。
- **合約負債（contract liability）**：客戶已付款或款項已到期、公司仍欠未來商品或服務時的負債；它不是收到現金當下就完成的收入，也不能不查條款就當成借款或免費資金。
- **備用信用狀（standby letter of credit）**：Amkor 為部分客戶預付款開立的信用支持工具；公開申報只揭露面額與關聯，不能只看到面額就假定等額現金已被凍結。
- **採購義務（purchase obligations）**：公司已承諾的資本支出、長期供應合約或其他契約支出；它和當期已付 CapEx、單一廠房預算及客戶預付款分屬不同帳。
- **FASB Topic 606（客戶合約收入準則）**：美國財務會計準則委員會對客戶合約收入的通用規範；本文只用它分清付款、履約與資產負債表呈現，不用它猜 Amkor 個別合約條款。
- **SEC（美國證券交易委員會）**：美國上市公司提交監管申報的機關；本文引用的 Amkor 投資人簡報是 Form 8-K 的附件，申報身分不會把管理目標變成已實現結果。
- **FOCoS（扇出型基板上晶片）**：以 fan-out 重布線搭配封裝基板的先進封裝家族；技術名稱相同或相鄰，不代表兩地是同一客戶產品。
- **FC BGA（覆晶球柵陣列封裝）**：以 flip-chip 方式把晶片連到球柵陣列基板的封裝家族；本文只把它當日月光公告的製程方向，不當成實際產出。
- **WUS**：日月光高雄先進 AI 封裝 hub 公告中的合作公司；共同建設公告沒有提供可歸因到任一方的產能、收入或毛利分拆。
- **資本支出（CapEx）**：公司為廠房、設備與其他長期資產投入的支出；全公司年度指引不等於單一 Arizona 專案預算。
- **已發生成本／資本化利息**：前者是會計上累積歸入工程的成本，未必等於同期付出的現金；後者是符合條件而納入資產成本的借款利息，不是另一筆可再相加的工程款。
- **受限制現金**：有用途或其他限制的現金；收到政府款項不代表已履行所有條件，也不代表可自由分配的利潤。
- **FDI（外國直接投資）／Liquidity（流動性）**：前者是韓國現金支持協議所屬投資類型，後者是季報討論現金與資金來源的章節；兩者不是同一補助計畫名稱。
- **名目產能／利用率**：名目產能是設計可處理的上限，利用率是實際使用比例；兩者還要再乘上良率，才接近可交付合格產出。
- **損平（break-even）**：某個專案或設施的收入剛好覆蓋公司所採用的成本口徑；若未說明期間、成本與 phase，就不能把它當成自由現金流轉正或投資已回收。
- **滿載（full utilization）**：設施在公司定義下接近充分使用的規劃狀態；它不是建築完工、產能上線、一次工程批次或損平的同義詞。
- **採購框架**：雙方約定未來合作方式與期間的合約骨架，不一定包含保底數量、固定價格或最低利用率。
- **區域化**：把部分產能移到接近客戶或政策需求的地區，以降低地理集中風險；它可能補充亞洲產能，也可能重新分配訂單。
- **Arizona（亞利桑那州）**：本篇 Amkor 與台積電美國先進封裝計畫所在州；地點被具名不代表廠房已完工或產能已投產。
- **Phase1／Phase2（第一期／第二期）**：同一園區分期建設的範圍；各期有自己的預算、建築、客戶資格與財務目標，不能自動共用一個日期或毛利率。
- **Campus（園區）／cleanroom（無塵室）**：前者是整體廠區範圍，後者是控制潔淨度的生產空間；平方公尺描述面積，不描述已交付的合格產品數。
- **OSAT（委外封裝與測試廠）**：替晶片公司承接封裝與測試的專業廠商。Amkor 與台灣的日月光投控都屬這一類，但美國擴產不自動等於台灣訂單流失。
- **ABF 載板**：使用薄膜絕緣材料製作細密線路的封裝基板，承接晶片與外部電路的連接；它不等於整套封裝服務。
- **CPO（共同封裝光學）**：把光學連接元件與運算或交換晶片靠近整合的方式；光引擎產線與一般先進封裝擴產必須分開辨認。
- **Youth 廠區**：景碩與 NVIDIA 原稿具名的桃園製造廠區；該廠的專用載板產能不等於景碩全公司產能。

### 三句話抓重點

- Amkor 7月與 NVIDIA 的約15億美元協議，與10月新增韓國安排分屬不同公告版本；10/21公司稱兩地協議合計30億美元，仍不是已收款或收入。Q2季報另預期2027年收到一名未具名客戶的預付款，不把兩者自動配對。[S1][S2][S17]
- Amkor 2026 年 9 月 8 日把 Arizona 兩期園區計畫投資改列約 120 億美元，Phase 2 預計 2027 年底開工、2029 年底完工；這是計畫版本，不是已花出去的錢，更不是收入或實際產出。
- 10/27 Q3 申報把 Arizona 已發生成本、尚未收到的美國 CHIPS 款及另案已收到的韓國補助分開；這讓資金狀態更清楚，仍沒有證實兩地資格、合格產出、獲利及台灣轉單。[S15](https://www.sec.gov/Archives/edgar/data/1047127/000104712726000052/amkr-20260930.htm)

### 計畫規模與現金進度分別在回答什麼

120 億美元是**整個兩期園區的計畫投資**；約 9.3 萬平方公尺是新公告的規劃無塵室空間，
不是每月晶圓數、合格封裝顆數或服務收入。就像擴大廚房，先增加的是空間與預算，還需要
設備、人員、菜單、品質驗證及真正訂單，才知道每天能穩定交付多少餐。

新稿沒有說 Phase 2 已取得客戶產品放行，也沒有把 5 月 Phase 1 的收入、毛利、損平或滿載
目標套給第二期。讀者下一步應找「哪一期實際開工／完工、哪個產品通過資格、多少合格品
被交付」，而不是把更大的預算直接當成更高獲利。若空間增加但良率、利用率或客戶放行
沒有跟上，這筆投資能否形成回報？這才是下一個需要證據的問題。

Q3 申報新增了一個容易理解的區分：工程可以已經發生成本，而政府補助還沒入帳；
同一家公司在韓國收到補助，也不能拿來填美國專案的收款欄。就像同時裝修兩間店，
必須知道哪間店、什麼款、何時收到，以及還有哪些限制，才能判斷資金是否真正到位。
下一步要追的是 Arizona 自身的撥款和付款調節，不是用全球現金餘額代替。

11月雙方公告讓「誰與誰合作、在哪裡擴產」更清楚。就像連鎖店同時替幾間工廠預留生產能力，簽約、匯款、驗收與賣出商品仍是四件事；台灣與美國都列入計畫，也不能直接判定彼此搶走訂單。[S16][S18][S19]

### 為什麼重要

市場容易把大額協議當成已認列收入，把最高補助額當成已收現金，把十年框架當成十年保底量，或把產能上線、損平與滿載壓成同一天，再把美國新增直接翻譯成台灣被取代。這篇把政府獎勵、里程碑撥付、客戶預付款、公司資本投入、建設、資格驗證、量產利用與財務歸因拆成九關，並用台美同欄位比較，讓讀者能判斷區域化究竟走到哪裡。

### 接下來怎麼追

- 追 2027 年預付款是否如期收到，以及在資產負債表、資本支出與後續收入認列中的處理方式。
- 每次更新都用 `agreement／cash receipt／credit support／balance sheet／capacity spending／performance` 六欄護照，不把金額相近的項目互相抵銷。
- 追 CHIPS 資金實際撥付與對應里程碑，不把最高 4.07 億美元核定額視為已收款。
- 以 Q3 申報的 Arizona 成本與 CHIPS 尚未收款狀態作基線，追後續具名實付與補助入帳；韓國補助另記，不互相抵銷。
- 追 Arizona 各期設施的建築完工、工具進場、製程資格、客戶產品認證、合格產出、良率與利用率，並固定每個數字所屬的 project／phase／facility 版本。
- 追 Phase 1 是否實現 5/21 公布的損平與滿載目標；另追 Phase 2 的 9/8 建設時程及是否有新的財務目標。新稿沒有重發 Phase 1 財務目標，也沒說 Phase 2 已納入，不能代填。
- 追日月光與台灣設備、材料公司是否揭露具名產品、區域訂單、稼動率與毛利，而不是只談政策方向。
- 對照 Amkor 7月、10月與 NVIDIA 11月原稿，先核總額包含哪些協議，再找付款及抵服務費條件；矽品先進封裝與景碩載板另按產品追，不拿同一客戶名字串成同一筆收入。

### 想一想

- 工程成本已入帳但補助還沒收到，是否就能斷言公司缺現金？還需要哪些付款條件與融資資料？
- 同一客戶在美國、韓國及台灣都宣布擴產，哪一份資料才能分辨是增加總需求、備援，還是訂單移轉？
- 韓國案收到補助，為什麼不能證明 Arizona 的 CHIPS 里程碑已通過？
- 客戶先付 15 億美元，為什麼不能立刻把同額金額當成 Amkor 的服務收入與獲利？
- 14.652 億美元採購義務和另一份約 15 億美元預付款協議只差 3,480 萬美元，為什麼仍不能當成同一專案的自動資金調節表？
- NIST 頁面的 17 億美元預期資本支出、舊版 70 億與新版 120 億美元園區計畫，為什麼不能相加？
- 每月 14,500 片晶圓與 370 萬顆 units 為什麼不是可以直接相除、比較或換算成營收的同一種產能？
- 美國新產能如果只是補充亞洲產能，而 AI 總需求同步成長，台灣供應鏈一定會失去訂單嗎？
- Amkor 說 2029 預估損平、2030 預估滿載，為什麼 2027／2028 的「量產」仍不能直接當成熟獲利？
- 從建廠公告走到可持續獲利，還需要哪些工程、客戶與財務證據？

## 主張與證據帳本

`證實` 只表示 Amkor 文件直接支持協議、預付款預期、合作框架與建置時程；同一批文件沒有證實量產經濟性或台灣供應鏈的訂單方向。

<!-- research_source
source_id: S1
role: company_release
publisher: Amkor Technology
title: Amkor Technology Announces Strategic Partnership with NVIDIA to Expand Advanced Packaging in the United States
published_at: 2026-07-23
captured_at: 2026-08-01
accepted_at: 2026-08-01
status: active
url: https://ir.amkor.com/news-releases/news-release-details/amkor-technology-announces-strategic-partnership-nvidia-expand
locator: 新聞稿標題與多年期協議、預付款支持段落
limitation: 公告沒有證明款項已收到、服務已交付、收入已認列或設施已量產
-->

<!-- research_source
source_id: S2
role: company_filing
publisher: Amkor Technology
title: Amkor 2026 Q2 Form 10-Q
published_at: 2026-07-28
captured_at: 2026-08-01
accepted_at: 2026-08-01
status: active
url: https://ir.amkor.com/node/24576/html
locator: customer prepayments、contract liabilities 與 capital expenditures 段落
limitation: 10-Q 該段未點名 NVIDIA，預付款、資本支出與服務收入的認列時點不同
-->

<!-- research_source
source_id: S3
role: company_release
publisher: Amkor Technology
title: TSMC and Amkor Technology Announce Long-Term Partnership
published_at: 2026-06-16
captured_at: 2026-08-01
accepted_at: 2026-08-01
status: active
url: https://ir.amkor.com/news-releases/news-release-details/tsmc-and-amkor-technology-announce-long-term-partnership
locator: 十年 Arizona advanced packaging and test services framework 段落
limitation: 框架沒有揭露最低採購量、價格、利用率、排他性、產品組合或毛利
-->

<!-- research_source
source_id: S4
role: company_release
publisher: Amkor Technology
title: Amkor Technology Breaks Ground on New Semiconductor Advanced Packaging and Test Campus in Arizona
published_at: 2025-10-06
captured_at: 2026-08-01
accepted_at: 2026-08-01
status: active
url: https://ir.amkor.com/news-releases/news-release-details/amkor-technology-breaks-ground-new-semiconductor-advanced
locator: 第一座設施 2027 年中完工與 2028 年初投產時程段落
limitation: 規劃時程不是完工、認證、良率、利用率或量產收入的完成證據
-->

<!-- research_source
source_id: S5
role: company_release
publisher: Amkor Technology
title: Amkor Technology Reports Financial Results for the Second Quarter 2026
published_at: 2026-07-27
captured_at: 2026-08-01
accepted_at: 2026-08-01
status: active
url: https://ir.amkor.com/news-releases/news-release-details/amkor-technology-reports-financial-results-second-quarter-2026
locator: Business Outlook 的 2026 全年 capital expenditures 指引
limitation: 25–30 億美元是 Amkor 全公司年度資本支出指引，沒有拆出 Arizona、設備、建築或具名供應商份額
-->

<!-- research_source
source_id: S6
role: exchange
source_kind: living_index
publisher: Taiwan Stock Exchange
title: 公開資訊觀測站公司申報查詢入口
published_at:
captured_at: 2026-08-01
accepted_at: 2026-08-01
status: active
url: https://mops.twse.com.tw/mops/web/index
locator: 台灣封測與先進封裝供應商季報、法說及重大訊息查找入口
limitation: Amkor 美國擴產與框架協議不能替代台灣供應商自己的利用率、毛利與轉單證據
-->

<!-- research_source
source_id: S7
role: company_release
source_kind: document
publisher: TSMC
title: Amkor and TSMC to Expand Partnership and Collaborate on Advanced Packaging in Arizona
published_at: 2024-10-04
captured_at: 2026-08-08
accepted_at: 2026-08-08
status: active
url: https://pr.tsmc.com/english/news/3174
locator: TSMC 自有新聞室頁面，MOU 敘述與「TSMC will contract turnkey advanced packaging and test services from Amkor in their planned facility in Peoria, Arizona」段落，另列 InFO 與 CoWoS 共同定義封裝技術
limitation: 這是雙方共同發布的 MOU 文字放在交易對手自有頻道，代表 TSMC 具名承認此合作關係，不是完全獨立的第三方揭露；MOU 也不是具約束力的最終協議，未揭露最低採購量、價格、利用率或毛利。本源為 2024 年回填的佐證，只擴充獨立來源鏈，不刷新本篇 evidence clock
-->

<!-- research_source
source_id: S8
role: regulator_or_policy
source_kind: living_index
publisher: National Institute of Standards and Technology CHIPS Program Office
independence_group: us-chips-nist
title: Amkor Technology Inc. Arizona Project Page
published_at:
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.nist.gov/chips/amkor-technology-inc-arizona-peoria
locator: 2026-08-12 觀察頁面 Project Investment、CHIPS Investment、Expected Output、Milestones 與 Project Timeline；列預期資本支出 17 億美元、最高 4.07 億美元直接補助、約每月 14,500 片晶圓與 370 萬顆 units，並明示依 construction／technology／production／commercial milestones 完成情況撥付及 2027 年底 mass production 預期
limitation: 這是沒有版本日期的動態專案頁；數字屬 CHIPS award-project 口徑與預期值，不是已撥款、實際產出、利用率、良率、收入或 Amkor 後續 70 億美元兩期園區的完整範圍
-->

<!-- research_source
source_id: S9
role: regulator_or_policy
source_kind: document
publisher: National Institute of Standards and Technology
independence_group: us-chips-nist
title: Biden-Harris Administration Announces CHIPS Incentives Award with Amkor Technology to Establish the Largest Advanced Packaging Facility in the United States
published_at: 2024-12-20
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.nist.gov/news-events/news/2024/12/biden-harris-administration-announces-chips-incentives-award-amkor
locator: final award、最高 4.07 億美元直接補助、約 20 億美元 greenfield project，以及依 construction／technology／production／commercial milestones 分段撥付段落
limitation: 這是 2024 年 final-award 公告的約數與當時專案範圍，只用來辨識 award 版本及撥付條件；不是 2026 年新政策、已收現金、最新兩期園區總投資或實際產能證據
-->

<!-- research_source
source_id: S10
role: other_primary
source_kind: document
publisher: Financial Accounting Standards Board
independence_group: fasb-topic-606
title: Accounting Standards Update 2014-09 Section A — Revenue from Contracts with Customers (Topic 606)
published_at: 2014-05-28
captured_at: 2026-08-14
accepted_at: 2026-08-14
status: active
url: https://storage.fasb.org/ASU%202014-09_Section%20A.pdf
locator: PDF p.48（印刷頁 42）paragraphs 606-10-45-1–45-4 與 PDF p.65（印刷頁 59）paragraph 606-10-55-46；付款／履約先後對 contract asset、contract liability、receivable 的呈現，以及預付款於履約時轉收入
limitation: 這是通用美國 GAAP 呈現與收入認列規範，不證明 Amkor 未來約 15 億美元協議的交易對手、實際收款、信用狀條件、履約義務、認列期間、毛利或專案用途；原始 PDF 156 頁、SHA-256 0fa5f4241d383af7a7ea1ab24b742797c598c7967b133e21e09d9c3d92166848，僅渲染並目視核對實際引用頁及相鄰頁
-->

<!-- research_source
source_id: S11
role: company_filing
source_kind: document
publisher: Amkor Technology
independence_group: amkor-investor-day-20260521
title: Amkor Investor Day Presentation furnished with Form 8-K
published_at: 2026-05-21
captured_at: 2026-08-14
accepted_at: 2026-08-14
status: active
url: https://www.sec.gov/Archives/edgar/data/1047127/000104712726000036/ex-991amkorinvestorprese.htm
locator: SEC accession 0001047127-26-000036；slide 59 將兩期 70 億美元、Phase 1／Phase 2 是否納入財務目標、Phase 1 full-scale 收入與毛利目標分欄；slide 60 將 2025–2027 invest、2028–2029 ramp、2029 estimated break-even、2030 estimated full utilization 與 2030+ leverage 分欄
limitation: 這是 Amkor 於 2026-05-21 提交 SEC 的管理階層前瞻簡報，只證明公司當時的 phase scope、目標與成熟時鐘；不證明後續工程、客戶資格、利用率、收入、毛利、損平或滿載已實現，Phase 1 full-scale 指標也不能套到 Phase 2 或整個公司
-->

<!-- research_source
source_id: S12
role: company_release
publisher: Advanced Semiconductor Engineering
independence_group: ase-wus-kaohsiung-hub-20260508
title: ASE and WUS Announce Strategic Collaboration to Build Advanced AI Packaging Hub in Kaohsiung
published_at: 2026-05-08
captured_at: 2026-08-14
accepted_at: 2026-08-14
status: active
url: https://ase.aseglobal.com/press-room/ase-and-wus-announce-strategic-expansion/
locator: Kaohsiung／Nanzih Technology Industrial Park、planned completion September 2029、over 113,000 square meters，以及 FOCoS／FC BGA advanced-packaging focus 段落
limitation: 這是日月光與 WUS 的公司規劃公告，只證明台灣端也有具名先進封裝建置方向；未揭露同一客戶、產品資格、名目或合格產出、利用率、收入、毛利、現金，也不能與 Arizona 的投資、空間、產能或日期直接加總比較
-->

<!-- research_source
source_id: S13
role: company_release
source_kind: document
publisher: Amkor Technology
independence_group: amkor.com
title: Amkor Technology Announces Phase 2 of Arizona Advanced Packaging and Test Campus; Expands Investment to $12 Billion
published_at: 2026-09-08
captured_at: 2026-10-04
accepted_at: 2026-10-04
status: active
url: https://ir.amkor.com/news-releases/news-release-details/amkor-technology-announces-phase-2-arizona-advanced-packaging
locator: 正文第1–6段的 phase2新增60,000平方公尺、campus約93,000平方公尺、planned investment約120億美元與construction late2027/completion end2029；Forward-Looking Statement Disclaimer 明示計畫性質
limitation: 只證明公司公布新範圍與目標，不證明客戶承諾已兌現、資金已撥、資本已花、完工、資格、實際產出或財務；與既有Amkor文件屬同公司消息鏈，並未更新5/21 Phase1收入毛利/損平滿載目標，或明說Phase2已納入財務目標
-->

<!-- research_source
source_id: S14
role: company_release
source_kind: living_index
publisher: Amkor Technology
independence_group: amkor.com
title: Amkor Investor Relations Press Releases
published_at:
captured_at: 2026-10-04
accepted_at: 2026-10-04
status: active
url: https://ir.amkor.com/press-releases
locator: Date/Title列表；本輪可定位9/8 Phase2公告及較早季報、合作、活動附件；從S13頁Press Releases連結解析所得
limitation: 只作未來附件查找路由，不支持公司事實或刷新主命題clock；news-releases舊路由本輪404，不把索引空白當無新消息，進入附件後須另建document source
-->

<!-- research_source
source_id: S15
role: company_filing
source_kind: document
publisher: Amkor Technology
independence_group: amkor.com
title: Form 10-Q for the quarter ended September 30 2026
published_at: 2026-10-27
captured_at: 2026-11-04
accepted_at: 2026-11-04
status: active
url: https://www.sec.gov/Archives/edgar/data/1047127/000104712726000052/amkr-20260930.htm
locator: SEC accession 0001047127-26-000052；Note 1印刷pp.9–10韓國FDI現金補助、Note 9 p.17 Arizona costs incurred、MD&A Liquidity p.30 CHIPS no funds received to date。原HTML SHA256 6082cfdf426fcbf76beea01188e5b68f086b2b9b71923bba0a3189f1ebd14258；本輪只核所引段落，不宣稱全文差異稽核
limitation: 公司自行申報的未經查核季度財報；建設累計成本不是現金實付，沒有Phase1／2拆分；CHIPS未收到款不等核定取消或違約，韓國補助不是Arizona資金。未證實工具進場、客戶資格、量產利用率、損平或台灣訂單移轉；同Amkor消息鏈不新增獨立客戶驗證
-->

<!-- research_source
source_id: S16
role: company_release
source_kind: document
publisher: NVIDIA
independence_group: nvidia-supply-capacity-agreements-2026
title: NVIDIA Expands Commitments With Supply Chain Partners to Support AI Infrastructure Buildout
published_at: 2026-11-17
captured_at: 2026-11-21
accepted_at: 2026-11-21
status: active
url: https://nvidianews.nvidia.com/news/nvidia-expands-commitments-with-supply-chain-partners-to-support-ai-infrastructure-buildout
locator: Increasing Substrate Capacity及Scaling Advanced Packaging Through Multiyear Agreements兩節；Amkor的July／October協議、SPIL的台灣整合封裝與Kinsus Youth專供範圍
limitation: 買方合作公告，描述計畫與協議，不是已付款或已驗收明細；與S17至S19同一合作安排交叉引用，保守列同一消息群，不計獨立部署或財務樣本。原HTML已保存SHA256 3bc57bbfd596b511163e7d7a160feb0933facfcaf4d703b4eefd1324db94eb65
-->

<!-- research_source
source_id: S17
role: company_release
source_kind: document
publisher: Amkor Technology
independence_group: nvidia-supply-capacity-agreements-2026
title: Amkor Technology and NVIDIA Advance Strategic Partnership for AI Infrastructure
published_at: 2026-10-21
captured_at: 2026-11-21
accepted_at: 2026-11-21
status: active
url: https://ir.amkor.com/news-releases/news-release-details/amkor-technology-and-nvidia-advance-strategic-partnership-ai
locator: 副標New $1.3 billion agreement與首兩段South Korea、Arizona and South Korea total $3 billion、prepayments；末段前瞻風險
limitation: 閱讀服務取得官方HTML正文，本地直取403，未封存原HTML；文字可定位但非完整離線證據包。公司總額與S16 nearly約數並列，不自補精度、收款或7月加10月的差額調節；兩方引述同一安排，不當第二筆獨立驗收
-->

<!-- research_source
source_id: S18
role: company_release
source_kind: document
publisher: Siliconware Precision Industries
independence_group: nvidia-supply-capacity-agreements-2026
title: SPIL and NVIDIA Announce Multi-Year Expansion to Triple Advanced Packaging Capacity
published_at: 2026-11-18
captured_at: 2026-11-21
accepted_at: 2026-11-21
status: active
url: https://www.spilglobal.com/NewsDetail/63c1aba5d14bac8c
locator: TAIPEI日期、首段及A Strategic Play段的Taiwan、bumping／assembly／testing、設施升級與自動化；文末連回S16
limitation: 本輪只接納同案台灣封裝範圍及計畫階段，不採產能倍率作跨公司比較；沒有實收、合格產出或毛利調節。原HTML已保存SHA256 31f66eb2781942c24deadf8afc93005bb2597bd0f34ae57aa140139d82ed8b2b；未讀下載PDF，不冒稱同包全文驗收
-->

<!-- research_source
source_id: S19
role: company_release
source_kind: document
publisher: Kinsus Interconnect Technology
independence_group: nvidia-supply-capacity-agreements-2026
title: Kinsus Announces more than US$1 Billion Investment From NVIDIA to Expand Advanced Substrate Capacity for AI
published_at: 2026-11-18
captured_at: 2026-11-21
accepted_at: 2026-11-21
status: active
url: https://www.kinsus.com.tw/en/news/newsroom/detail/news_category1/news_20261118
locator: Corporate News日期及首段Youth manufacturing campus、advanced packaging substrates；文末連回NVIDIA原稿
limitation: 閱讀服務可讀官方正文，本地直取401；非原HTML離線包。只用具名廠區／載板角色，不使用標題投資額作跨公司數字比較，也不由investment一詞判定股權投資、預付款已收或收入。與S16同案公告，不是獨立量產驗收
-->

<!-- research_claim
claim_id: C1
label: verified
status: active
claim: Amkor 與 NVIDIA 公布約 15 億美元多年期先進封裝與開發協議，Amkor 10-Q 另預計 2027 年從一名客戶收到約 15 億美元預付款
supporting_source_ids: S1,S2
contrary_source_ids:
as_of: 2026-08-01
basis: S1 直接揭露協議金額與用途，S2 直接揭露預計收款期間及會計脈絡
boundary: S2 該段未點名 NVIDIA，兩份文件高度相符不等於款項已收到、收入已認列或獲利已實現
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C2
label: inference
status: superseded
claim: 美國先進封裝區域化已從政策方向推進到有資金與合作框架的產能建置階段，但在 2028 年規劃投產前仍不是營運中產能
supporting_source_ids: S1,S2,S3,S4,S7
contrary_source_ids:
as_of: 2026-08-01
basis: 協議、預付款預期、十年框架與工程時程共同支持建置進度，且 S4 將投產放在未來
boundary: 這是跨文件的階段判讀，不證明工程必然如期、產能具競爭力或美國將取代亞洲
verification_needed: 工程完工、客戶認證、量產、良率、利用率、服務收入與毛利
corrected_by_claim_id: C6
resolution:
-->

<!-- research_claim
claim_id: C3
label: unverified
status: active
claim: Amkor Arizona 新產能將造成 3711 或台灣既有先進封裝供應鏈的訂單、稼動率與毛利下降
supporting_source_ids:
contrary_source_ids:
as_of: 2026-08-01
basis: 現有文件只描述 Amkor 建置與合作，沒有提供台灣 OSAT 客戶地理配置或訂單移轉資料
boundary: 不得把美國擴產直接寫成台灣流失，也不得把 Amkor 的資本支出分配給未具名設備或材料商
verification_needed: 日月光與相關台灣公司正式文件須揭露區域訂單、利用率、客戶配置與毛利變化
resolution:
-->

<!-- research_claim
claim_id: C4
label: verified
status: active
claim: Amkor 在 2026Q2 結果中預估 2026 全年資本支出約 25–30 億美元
supporting_source_ids: S5
contrary_source_ids:
as_of: 2026-07-27
basis: S5 Business Outlook 直接列出 full year 2026 capital expenditures 區間
boundary: 這是全公司前瞻指引，不是 Arizona 已完成投資、供應商採購額或台灣設備與材料公司的訂單
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C5
label: verified
status: active
claim: 截至 2026-08-12，NIST CHIPS 的 Amkor Arizona 專案頁列示最高 4.07 億美元直接補助、預期資本支出 17 億美元、約每月 14,500 片晶圓與 370 萬顆 units 的預期產出及 2027 年底量產，並明示補助依建設、技術、生產與商業里程碑完成情況撥付
supporting_source_ids: S8,S9
contrary_source_ids:
as_of: 2026-08-12
basis: S8 現行專案頁直接列示 award-project 的投資、預期產出、時程與里程碑撥付欄位；S9 final-award 公告獨立保存 4.07 億美元上限與相同四類撥付里程碑
boundary: 核定上限不是已撥款，預期產出不是實際合格產出；wafer 與 unit 是不同 reference plane，且此 award-project 口徑不能替代 Amkor 後續擴大的兩期園區範圍
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C6
label: inference
status: superseded
claim: NIST 的 CHIPS award-project 頁與 Amkor 後續 70 億美元兩期園區公告描述的是不同時間與專案範圍；前者列 17 億美元預期資本支出與 2027 年底量產，後者列兩期總投資與第一座設施 2028 年初投產，因此只能判斷區域化已進入有條件資金與建設階段，不能合併金額、產能或日期後宣稱整個園區已完成
supporting_source_ids: S3,S4,S8,S9
contrary_source_ids:
as_of: 2026-08-12
basis: correction_of:C2；S8／S9 固定 CHIPS award-project 的補助、資本支出、預期產出與里程碑口徑，S4 固定後續擴大為 70 億美元兩期園區及第一座設施時程，S3 則只固定十年採購合作框架；跨文件比較顯示原 C2 把不同 scope 壓成單一時鐘過於粗糙
boundary: 這是 project／phase／facility 版本控制的分析判讀，不主張 NIST 或 Amkor 任一方錯誤，也不證明工程必然如期、框架有保底量、美國產能具競爭力或台灣產能被取代
verification_needed: 官方文件以共同 project／phase／facility ID 調節 award scope、expanded campus、建設、工具、資格、實際產出與財務結果
correction_kind: supersedes
corrects_claim_id: C2
corrected_by_claim_id: C16
resolution: 2026-08-14 由 C16 納入 Amkor 自己的 Phase 1／2 財務範圍、2029 損平／2030 滿載時鐘與日月光高雄同時建置證據後取代；C6 的不同 project-version 邊界保留有效
-->

<!-- research_claim
claim_id: C7
label: unverified
status: active
claim: Amkor Arizona 已完成工具進場、製程資格、客戶產品認證並達到 NIST 頁面所列合格產出、良率與利用率，且已形成可歸因服務收入、毛利或台灣既有供應鏈訂單移轉
supporting_source_ids:
contrary_source_ids:
as_of: 2026-08-12
basis: S8 的數字是 expected output，S4 的日期是規劃時程，S1／S3 是合作與採購框架；現有來源沒有同一設施的工具、製程、產品資格、實際產出、利用率、良率、收入、毛利或區域替代資料
boundary: 建築完成、設備安裝、一次工程批次、客戶認證、量產、利用率與財務認列是不同交接關卡；任一前關完成都不能替後關背書
verification_needed: 需 project／phase／facility、工具與製程、客戶產品、期間、合格產出、利用率、良率、服務收入與毛利的可重算一手資料，並與台灣供應商同期間結果雙向核對
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C8
label: verified
status: active
claim: FASB Topic 606 將客戶在商品或服務移轉前支付或到期的對價呈列為合約負債，待履約時才解除負債並認列收入；Amkor 截至 2026-06-30 的合約負債為 3.930 億美元，其中短期部分 9,310 萬美元，其餘預計 2.846 億美元於 1–5 年、1,530 萬美元於 5–10 年認列，2026 上半年由期初合約負債認列的收入為 2,780 萬美元
supporting_source_ids: S2,S10
contrary_source_ids:
as_of: 2026-08-14
basis: S10 固定付款、履約與資產負債表呈現的一般規則；S2 直接揭露 Amkor 當期合約負債餘額、到期帶與由期初餘額認列的收入
boundary: 現有 3.930 億美元餘額不能被識別為尚待 2027 年收取的另一份約 15 億美元，預計認列期間也不是收入或毛利保證；FASB 通則不能替未知合約條款下結論
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C9
label: verified
status: active
claim: Amkor 10-Q 分開揭露兩組客戶預付款：截至 2026-06-30 預計兩年內收到約 3 億美元且收到時全數需要備用信用狀，同段另說 2026 年 7 月已收到 1 億美元並開立相關信用狀；同月公司另行簽訂一份預計 2027 年收到約 15 億美元的協議
supporting_source_ids: S2
contrary_source_ids:
as_of: 2026-08-14
basis: S2 liquidity 段落先描述約 3 億美元／兩年與 7 月 1 億美元，再以 separately 明示另一份約 15 億美元／2027 年協議
boundary: 申報沒有點名兩組交易對手，也沒有明說另一份約 15 億美元協議同樣需要備用信用狀；不得把 1 億美元已收款併入、抵減或當成 15 億美元已部分收取
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C10
label: verified
status: active
claim: Amkor 截至 2026-06-30 的表外採購義務為 14.652 億美元、其中 13.951 億美元於 12 個月內到期；2026 上半年 CapEx 為 6.884 億美元，主要聚焦先進封裝測試設備與 Arizona Facility，同期營業現金流為 3.816 億美元、投資現金流為負 10.077 億美元、融資現金流為正 9.222 億美元，公司定義的自由現金流為負 2.699 億美元
supporting_source_ids: S2
contrary_source_ids:
as_of: 2026-08-14
basis: S2 purchase obligations、capital resources、cash flows 與 non-GAAP free cash flow 調節表直接列值；本文只將千美元報告值四捨五入到百萬美元
boundary: 採購義務混合 CapEx、長期供應合約與其他承諾；上半年 CapEx 是全公司且只稱主要聚焦兩類用途，現金流也不是 Arizona 或 NVIDIA 專案分部。14.652 億美元與約 15 億美元相近不代表同一交易對手、專案或一一抵銷
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C11
label: inference
status: active
claim: 評估客戶預付款是否真正降低 Arizona 的資金風險，至少要把協議權利、現金收取、信用支持、資產負債表分類、產能支出與履約收入拆成六本帳；在共同交易對手、project／phase、期間、資產與履約義務尚未調節前，金額相近不能證明專案自籌、收入已實現或現金缺口已關閉
supporting_source_ids: S2,S10
contrary_source_ids:
as_of: 2026-08-14
basis: S2 同時存在未來協議、已收預付款與信用狀、合約負債、採購義務、CapEx、營業／投資／融資現金流；S10 又把付款、履約、合約資產／負債與應收款分開，故需逐帳橋接而不能以 headline 金額淨額化
boundary: 六本帳是研究中心的查核框架，不是 FASB 或 Amkor 宣布的固定表格；現有文件也不足以斷言未來約 15 億美元一定需要等額信用狀、一定完全用於 Arizona，或一定不足以支應建置
verification_needed: 同一協議的實際收款、信用狀與擔保條件、資產負債表分類、project／phase／asset-class 支出、履約義務、收入、成本、毛利與現金調節
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C12
label: verified
status: active
claim: Amkor 於 2026-05-21 提交 SEC 的投資人簡報把 Arizona 規劃拆為 2025–2027 投資、2028–2029 爬坡、2029 預估損平與 2030 預估滿載；同一簡報把 Phase 1 納入財務目標、把 Phase 2 排除在現行財務目標之外並說其時程由客戶承諾驅動
supporting_source_ids: S11
contrary_source_ids:
as_of: 2026-08-14
basis: S11 SEC filing index 固定文件日期與申報身分，slides 59–60 直接列 phase inclusion、customer-commitment timing 及 invest／ramp／break-even／full-utilization 時鐘
boundary: 證實的是 Amkor 管理階層目標與分期口徑，不是日期已達成；損平未揭露完整成本定義，滿載也未提供同產品名目產能、合格產出、良率或利用率分母
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C13
label: verified
status: active
claim: Amkor 同一份簡報將 Phase 1 full-scale 的前瞻指標列為約 10 億美元 revenue contribution、超過 30% gross margin 與 75 萬平方英尺 cleanroom，並將兩期總投資列為 70 億美元
supporting_source_ids: S11
contrary_source_ids:
as_of: 2026-08-14
basis: S11 slide 59 在 Arizona Overview 與 Phase 1 at full scale 區塊直接列出上述管理目標
boundary: 約 10 億美元與超過 30% 是 Phase 1 full-scale 的公司前瞻目標，不是 2026 收入／毛利、GAAP guidance、已簽保底量或整個兩期 campus 現值；本文不相乘成毛利額，也不把 cleanroom 面積換成 wafer／unit 產能
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C14
label: verified
status: active
claim: 日月光與 WUS 於 2026-05-08 公告在高雄楠梓科技產業園區規劃先進 AI 封裝 hub，預計 2029 年 9 月完工、樓地板面積超過 11.3 萬平方公尺，並具名 FOCoS 與 FC BGA 為重點先進封裝製程
supporting_source_ids: S12
contrary_source_ids:
as_of: 2026-08-14
basis: S12 官方公告直接列地點、預計完工時間、面積與製程方向
boundary: 這是建設規劃，不是工具進場、客戶產品資格、量產、利用率、收入或毛利；公告也沒有提供可與 Amkor Phase 1 相同的 cleanroom、wafer、unit 或財務分母
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C15
label: inference
status: active
claim: Amkor Arizona 與日月光高雄的官方文件目前共同支持「兩地同時規劃新增先進封裝能力」，而不是已被量測的零和轉單；在同一客戶、產品、qualification、期間、合格產出、利用率、收入與毛利尚未對上前，既不能寫成台灣必然流失，也不能反向寫成兩地必然互補
supporting_source_ids: S11,S12
contrary_source_ids:
as_of: 2026-08-14
basis: S11 固定 Arizona 的 Phase 1／2 與 2025–2030 成熟時鐘，S12 固定高雄另一組建設與製程時鐘；兩份文件都只有各自規劃，沒有跨地區訂單流向或共同產品財務橋
boundary: 這是對證據不足與比較分母的判讀，不是市場份額、需求增量或替代率估計；兩家公司自報屬兩條公司消息鏈，不是客戶採購、實際產出或獨立營運結果
verification_needed: 同一客戶與產品在台美兩地的 qualification、訂單／出貨、名目與合格產出、利用率、良率、收入、毛利、現金及總需求變化
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C16
label: inference
status: superseded
claim: 截至 2026-08-14，美國先進封裝區域化已進入有條件政策資金、客戶承諾與 Phase 1 建設的階段，但 Amkor 自己仍把 2028–2029 列為爬坡、2029 列為預估損平、2030 列為預估滿載，Phase 2 尚未納入現行財務目標；日月光同時在高雄規劃 FOCoS／FC BGA 新能力，因此不能合併不同專案金額與日期後宣稱美國已成熟，也不能由兩地建設公告判定台灣被取代或兩地必然互補
supporting_source_ids: S3,S4,S8,S9,S11,S12
contrary_source_ids:
as_of: 2026-08-14
basis: correction_of:C6；S8／S9 固定 CHIPS award-project，S4 固定擴大 campus，S11 新增 Phase 1／2 是否納入財務目標及 invest／ramp／break-even／full-utilization 時鐘，S12 則固定台灣端同時存在的具名建設規劃；合併後 C6 的單一建置階段不足以表達財務成熟與雙地區反事實
boundary: 這是 project-version、maturity-clock 與 cross-region denominator 的整合判讀；公司前瞻目標不是達成機率，兩地建設也不是訂單流向、實際產出、利用率、收入、毛利或因果替代證據
verification_needed: NIST／Amkor 以共同 project／phase／facility 公布實際撥款、工程、工具、資格、產出、利用率、損平與滿載，並由客戶與 3711 以同產品同期間資料核對台美訂單與財務
correction_kind: supersedes
corrects_claim_id: C6
corrected_by_claim_id: C18
resolution:
-->

<!-- research_claim
claim_id: C17
label: verified
status: active
claim: Amkor 2026-09-08 公告 Phase 2 預期新增60,000平方公尺無塵室，兩期campus合計約93,000平方公尺、計畫投資約120億美元；Phase 2預計2027年底開工、2029年底完工
supporting_source_ids: S13
contrary_source_ids:
as_of: 2026-10-04
basis: S13開頭phase scope與投資段，以及施工時程段直接列示公司當時規劃
boundary: 金額為兩期園區planned investment、空間為cleanroom，不是已支出CapEx、合格產出、服務收入或補助額；日期是construction/completion，不是customer qualification、HVM、損平或滿載，沒有估算達成機率
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C18
label: inference
status: active
claim: 美國先進封裝區域化的公司計畫已由5月Phase1財務目標與客戶驅動的Phase2範圍，推進到9月明列Phase2擴建規模及2027年底至2029年底建設時程；NIST award-project、5月Phase1財務目標與9月兩期campus新版本仍須分開，沒有因此證實資金實收、客戶資格、量產經濟或台美訂單替代
supporting_source_ids: S3,S4,S8,S9,S11,S12,S13
contrary_source_ids:
as_of: 2026-10-04
basis: correction_of:C16；S13新增既有主命題中的phase scope與construction clock，讓8/14整合判讀需要版本接續；S11保留5月Phase1財務口徑，S8/S9保留award-project，S12保留台灣建設規劃。這是計畫範圍更新，不是原歷史事實被證偽
boundary: 新稿沒有把Phase1收入毛利/損平滿載目標重發給Phase2；不同版本cleanroom數值尚無同範圍調節，不能算產能增幅。S13仍是Amkor公司鏈，不是獨立客戶驗證；供應商收入及台灣轉單不因campus預算擴大而成立
verification_needed: 同一project/phase/facility的award調節、實際支出與撥款、工程/工具、客戶產品資格、合格產出、利用率、收入毛利，以及台美同產品同期間訂單共同鍵
correction_kind: supersedes
corrects_claim_id: C16
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C19
label: verified
status: active
claim: Amkor Q3 10-Q申報截至2026-09-30，Arizona Facility累計已發生成本為5.533億美元，其中包含850萬美元資本化利息
supporting_source_ids: S15
contrary_source_ids:
as_of: 2026-11-04
basis: S15 Note9印刷p.17直接列costs incurred US$553.3 million及including capitalized interest US$8.5 million；均為截至9/30累計值，非單季支出
boundary: costs incurred不是同額現金已付，利息已包含在總額內不得再加；未分Phase1／2，不將該成本除以120億美元計畫預算宣稱工程完成率，也不代表工具、客戶資格或可歸因收入
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C20
label: verified
status: active
claim: Amkor 2026-10-27提交的Q3 10-Q在Liquidity段仍列Arizona CHIPS最高4.07億美元直接補助，並明示截至該申報尚未收到這筆資金
supporting_source_ids: S15
contrary_source_ids:
as_of: 2026-11-04
basis: S15 MD&A Liquidity印刷p.30在2024年12月Direct Funding Agreement段直接寫no funds have been received to date，並保留未來數年的construction及production milestones要求
boundary: no funds received限定該CHIPS直接補助，不表示所有政府資金、稅額抵減或客戶預付款皆為零；也不等補助取消、公司違約或無法建廠，未據此估算資金缺口或融資風險
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C21
label: verified
status: active
claim: Amkor Q3 10-Q申報韓國子公司於2026年7月簽訂FDI現金支持協議，潛在補助最高1,500億韓元（公司約計1.1億美元），截至9月30日已收到150億韓元（約1,100萬美元），列為受限制現金及其他非流動負債
supporting_source_ids: S15
contrary_source_ids:
as_of: 2026-11-04
basis: S15 Note1 Grant Accounting印刷pp.9–10列KRW150 billion potential／KRW15 billion received及公司美元約數，並說明investment、employment與performance條件及會計位置
boundary: 這是韓國FDI協議，不是Arizona CHIPS補助；美元值沿用公司約數而非本輪換匯，收到款不等全部條件完成、收入或可自由分配現金。不同地點、幣別、計畫及時點不與C19工程成本相減，也不將此款歸因給具名客戶訂單
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C22
label: verified
status: active
claim: Amkor 10/21公告韓國新增13億美元安排及Arizona與韓國多年協議總計30億美元；NVIDIA 11/17將7月和10月協議合稱近30億美元並說明含預付款，用以支援Amkor兩地先進封裝擴產
supporting_source_ids: S1,S2,S16,S17
contrary_source_ids:
as_of: 2026-11-21
basis: S17副標及首兩段明列USD billion 1.3／3；S16先進封裝節明列July and October、nearly $3 billion及include prepayments；是同一Amkor協議組合的不同日期敘述，不是兩家公司財務規模比較
boundary: 公告合計不是當期已付／已收或服務收入；7月約15億與10月13億的公告值算術和約28億，不是公司30億的精確合約調節，公開稿未列總額精度與其餘組成，也未逐案對應Q2未具名客戶收款預期；不把10月總額再加到7月金額
verification_needed: Amkor正式申報的同協議明細、總額精度及包含關係，實際預付款收取、抵服務費或退還條件與收入認列
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C23
label: verified
status: active
claim: SPIL 11/18自有公告確認與NVIDIA的台灣先進封裝擴產安排，列出凸塊、組裝、測試、設施升級及自動化；NVIDIA 11/17也把此案與Amkor美韓擴產分列
supporting_source_ids: S16,S18
contrary_source_ids:
as_of: 2026-11-21
basis: S18首段及A Strategic Play逐項描述台灣計畫範圍；S16先進封裝節分開兩個合作對象，並另列更早的光引擎擴產，不能互換產品分母
boundary: 證實雙方公開的具名計畫，不是已驗收產能、現金實收、日月光收入或台美訂單移轉；本案先進封裝不能當成10月光引擎案，也不能與沒有客戶共同鍵的廠務工程公告拼接為履約
verification_needed: 同一契約、產品、廠區、日期的工具進場、客戶資格、合格產出、收款及財務歸因
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C24
label: verified
status: active
claim: 景碩11/18自有公告把NVIDIA合作連到桃園Youth廠區的先進封裝載板擴充；NVIDIA原稿限定為該廠區供NVIDIA使用的ABF載板產能，而非景碩全公司或封測服務產能
supporting_source_ids: S16,S19
contrary_source_ids:
as_of: 2026-11-21
basis: S19首段明列Youth campus及advanced packaging substrates；S16 Increasing Substrate Capacity明列ABF package substrate capacity dedicated to NVIDIA及Taoyuan地點
boundary: 同案角色核對不是已收到款、股權投資或收入分類；不採倍率或投資額排名，不連到SPHBM4、Helios或未具名台灣材料／設備商，也不推論擴產已投產
verification_needed: 完整契約的資金類型、實付與收款條件、同產品產能驗收及收入共同鍵
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C25
label: inference
status: active
claim: 同一買方同時公布美國、韓國與台灣的不同製程擴產安排，研究上應先按契約、產品與廠區拆分，再檢查訂單是否移轉；只用美國新增推台灣流失，現有資料不足
supporting_source_ids: S16,S17,S18,S19
contrary_source_ids:
as_of: 2026-11-21
basis: C22至C24核對到不同地區與製程的安排，但沒有同產品同期間的區域訂單或利用率調節；並列計畫不能決定替代或互補
boundary: 不宣稱總需求已增加、各區已互補或供應商必受惠；多家公司公告可能共用同一交易敘事，不能以篇數計獨立支持
verification_needed: 同一客戶產品的跨區資格、訂單配置、合格產出、利用率及服務毛利
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C26
label: unverified
status: active
claim: 目前仍不能把這批多年期合作承諾逐案橋接成供應商已收預付款、已驗收產能或已認列收入
supporting_source_ids: S16,S17,S18,S19
contrary_source_ids:
as_of: 2026-11-21
basis: 本輪閱讀範圍是四份官方合作原稿，不是完整契約、付款收據或逐案財報調節；其餘財務期末總額也不能代填本案
boundary: 缺乏本輪可驗證的共同鍵，不代表款項未發生或未來一定不能履約；同網站取件失敗與閱讀服務成功各自保留，不宣稱已取得全部原件
verification_needed: 每案契約主體、產品／廠區、日期、資金分類、實收、抵扣或退還、交付與收入的可回查調節
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

## 為何值得進佇列

美國先進封裝區域化不再只有政策口號：Amkor 與 NVIDIA 7 月 23 日公布約 15 億美元多年期
先進封裝與開發協議，TSMC 與 Amkor 也已建立十年 Arizona 採購框架；NIST 的 CHIPS 專案頁
則把政策補助、預期產出與里程碑撥付寫成可追蹤欄位。這是有資金來源、有建設時程的訊號，
仍不是已完成資格、穩定量產或能歸因獲利的美國供應鏈。真正要研究的是每一筆錢與每一個
產能數字走到哪個交接關卡，而不是先預設美國或台灣誰贏。

## 先把區域化拆成九個交接關卡

「宣布建廠」到「形成可持續財務結果」不是一個事件。以下九關刻意把政府、公司、工程、
客戶與會計的責任分開；前一關通過，只代表可以開始驗證下一關。

| 關卡 | 要回答的問題 | 本篇目前的證據 | 尚缺的完成證據 |
|---|---|---|---|
| 1. 政策獎勵與專案範圍 | 哪個 project／phase／facility 可獲多少支持？ | CHIPS final award 與現行專案頁列最高 4.07 億美元直接補助 | 可追溯的專案版本、契約範圍與後續修訂 |
| 2. 里程碑撥付 | 補助是核定、可請領，還是已收到？ | NIST列里程碑；10/27 Q3申報明示CHIPS款尚未收到（C20） | 各期已達里程碑、請領、核准與後續現金收到額 |
| 3. 專案資本結構 | 政府、客戶與公司各自提供哪一筆錢？ | 有 CHIPS 上限、約 15 億美元客戶預付款預期與公司級 CapEx 指引 | 同一專案的政府補助、預付款、自有資金、債務與稅務抵減調節表 |
| 4. 土地與建築完成 | 哪一期、哪一棟、何時可交付工具安裝？ | 舊版第一座設施預計2027年中完成；9/8新增Phase2預計2027年底開工、2029年底完工 | 各期工程完工、驗收、供電／水／無塵室 ready 與實際日期 |
| 5. 工具進場與製程 enablement | 設備是否安裝、連線並能跑指定封裝流程？ | 尚無同一 facility 的完整公開證據 | 具名工具、move-in、hook-up、工程批次與製程整合結果 |
| 6. 製程資格 | 製程是否達到良率、可靠度與重複性門檻？ | NIST 只把 technology milestone 列為撥付類別 | 固定產品／製程、樣本、良率、可靠度、失效與放行標準 |
| 7. 客戶產品資格 | NVIDIA、TSMC 或其他客戶是否核准具名產品？ | 有多年期協議與十年採購框架 | 產品／封裝身分、qualification 完成、變更核准與量產 release |
| 8. 量產、產出與利用 | 設施是否真的持續產出合格品並被使用？ | NIST 列預期產出與 2027 年底量產，Amkor 擴大版列第一座設施 2028 年初投產 | 實際 start、期間產出、良率、利用率、產品組合與持續交付 |
| 9. 財務與區域替代 | 產能如何轉成收入、毛利、現金，亞洲是否被替代？ | 尚無同一 facility 的可歸因財務或台灣轉單資料 | 服務收入、成本、毛利、現金與台美同期間訂單／利用率雙向核對 |

這九關不是預測分數，而是證據路由。CHIPS 文件把第 1、2 關變得更具體，Amkor 文件支援
第 3、4 關的規劃；第 5 至第 9 關仍不能用協議金額或預期產出代填。

## Q3 新進度 要把工程成本和兩地補助分開

**證實的是申報內容，不是所有建廠關卡完成。** 10/27提交的Q3季報提供以下三個不同口徑：

| 項目 | 時點與金額 | 可以回答什麼 | 不能替代什麼 |
|---|---|---|---|
| Arizona建設已發生成本 | 截至9/30累計5.533億美元，已含850萬美元資本化利息 | 工程成本累計入帳值（C19） | 現金實付、Phase分拆或工程完成率 |
| 美國CHIPS直接補助 | 10/27申報仍說最高4.07億美元但尚未收款 | 核定上限與實收不是一件事（C20） | 補助取消、違約或資金缺口判定 |
| 韓國FDI補助 | 截至9/30已收到150億韓元，約1,100萬美元 | 另一協議的受限制收款及負債（C21） | Arizona撥款、收入或不附條件資金 |

來源為[Amkor Q3 10-Q](https://www.sec.gov/Archives/edgar/data/1047127/000104712726000052/amkr-20260930.htm)的Note1、Note9及Liquidity。金額是公司申報的會計／收款數字，不是抽樣統計；本文沒有估計標準誤或達成機率。韓國美元約數沿用原文，沒有用今日匯率改算。

**推論：** 建設投入與資金入帳會有不同時鐘，不能靠兩個相近金額自動連成資金調節表。
**待驗證：** Arizona各期實際付款、補助里程碑、工具進場、產品放行、穩定產出與現金回收。
本次只補財務／撥款狀態分支，保留C18主命題的10/4證據時鐘；不宣稱美國新增已造成台灣轉單。

## 同一買方的跨區擴產 要先對契約再看現金

**兩方都具名，先證明合作範圍。** NVIDIA 11/17原稿與供應商自己的公告可以互相核對角色：Amkor是美國及韓國先進封裝，矽品是台灣先進封裝，景碩是桃園Youth廠區的載板。它們不是同一個產品分母，不能用金額或擴產倍率排名。[S16][S17][S18][S19]

**Amkor總額要保留版本。** 10/21公司公告韓國新增13億美元，並稱美韓多年協議合計30億美元；11/17買方稱7月與10月協議「近30億美元」、其中包括預付款。7月約15億加10月13億的公告約數合計約28億，不能自行猜測其餘組成或把約數補成精確調節。更不能再把7月數字加到已含7月的總額上。[C22]

**同一篇公告裡，也有不同的產線。** 矽品此次稿件涉及凸塊、組裝、測試與廠務升級，不是把10月光引擎案換個標題；景碩稿件的investment用語，也沒有自行說明股權、預付款或服務收入如何入帳。正文只接受具名角色，不把英文「投資」直接譯成某一會計科目。[C23][C24]

**接下來找同案的交接單。** 先核契約總額與包含關係，再逐案對實付／實收、可退還或抵服務費條件、客戶驗收及收入。若美國與亞洲都擴產，仍要有同產品訂單和利用率才能判斷替代或互補；宣布擴產不能預先回答這個問題。[C25][C26]

這次接受的是四份合作公告的有界核對；同案雙方引述保守歸同一消息群，不是四次獨立驗收。Amkor及景碩正文經閱讀服務可讀，但本地取件分別403及401；不將節錄冒稱原件離線證據包。主命題C18與其10/4時鐘維持不變。

## 四種錢不能放進同一個加總

| 金流 | 誰付給誰 | 本篇可確認的口徑 | 不能直接推論 |
|---|---|---|---|
| CHIPS 直接補助 | 美國政府 → Amkor 專案 | 最高 4.07 億美元，依里程碑撥付 | 已全數收到、已成營收，或可任意用於新版120億美元兩期園區 |
| 客戶預付款 | 客戶 → Amkor | 約 15 億美元，10-Q 預計 2027 年收到；收到時通常先進 contract liability 脈絡 | 同額服務已交付、當期收入與獲利已完成 |
| 公司資本支出 | Amkor → 建築、設備及其他資產供應方 | 2026 全公司：第二季預估 25–30 億美元，第三季改為約 25 億美元 [S5][S15] | 全部都在 Arizona、全是設備，或可分配給任何未具名台灣供應商 |
| 封裝測試服務收入 | 客戶 → Amkor，對應已履約服務 | 本批文件沒有 Arizona facility 的可歸因金額 | 用補助、預付款、CapEx 或十年期直接代替收入與毛利 |

另外，9/8 新版約120億美元（舊版70億美元）是兩期園區的**計畫投資總額**，不是第五種當期現金流，也不是在上述四筆
金額之外可以再次相加的收入。研究時至少要保留 `amount／payer／recipient／project／phase／
period／accounting treatment` 七個欄位。

## 15 億美元預付款不是免息營收：用六本帳拆開資金、義務與產能

先看一個最容易造成錯覺的畫面：Amkor 預計 2027 年收到的客戶預付款約 **15 億美元**，
截至 2026 年 6 月底的表外採購義務又是 **14.652 億美元**。兩者只差 3,480 萬美元，但這個
相近不能拿來做減法，因為申報沒有把它們標成同一交易對手、同一 project／phase、同一期間
或同一履約義務；採購義務本身還混合資本支出、長期供應合約與其他契約承諾。

同一份 10-Q 另有兩組容易被誤併的預付款。公司先說，預計兩年內收到約 3 億美元，這組款項
在收到時全數需要備用信用狀；7 月已收到其中 1 億美元並開立相關信用狀。下一句再用
`separately` 描述另一份預計 2027 年收到約 15 億美元的協議。文件沒有說後一份也需要信用狀，
所以不能把前一組的條件複製過去，也不能把已收的 1 億美元當成 15 億美元已先到帳。

| 帳本 | 本篇現在能填什麼 | 下一個必須取得的欄位 | 讀錯時會出現的假結論 |
|---|---|---|---|
| 1. 協議權利帳 | 已簽多年期協議，另有 2027 年約 15 億美元預期收款 | 交易對手、條件、取消／退款、履約義務與付款節點 | 「簽約金額就是無條件現金」 |
| 2. 現金收取帳 | 約 3 億美元／兩年披露的同段另列 7 月已收 1 億美元 | 每筆 value date、payer、用途限制及後續收款 | 「1 億美元就是 15 億美元首期款」 |
| 3. 信用支持帳 | 3 億美元這組收到時需備用信用狀，7 月 1 億美元已配發相關信用狀 | 受益人、到期、費用、擔保品、觸發與可動用現金限制 | 「信用狀面額必然等於凍結現金」或「完全沒有附帶義務」 |
| 4. 資產負債表帳 | 6 月底合約負債 3.930 億美元；短期 9,310 萬美元 | 未來 15 億美元實收後的科目、流動性與合約別 roll-forward | 「收到預付款當期就全額變收入」 |
| 5. 產能支出帳 | 採購義務 14.652 億美元；H1 CapEx 6.884 億美元，主要聚焦先進封裝測試設備與 Arizona | project／phase／facility、資產類別、下單／交貨／驗收／付款 | 「採購承諾等於已付 Arizona CapEx」 |
| 6. 履約與經濟帳 | H1 由期初合約負債認列收入 2,780 萬美元；尚無新設施可歸因毛利 | 服務移轉、產品資格、利用率、收入、成本、毛利、OCF 與回款 | 「合約負債下降多少，專案就賺多少」 |

FASB Topic 606 提供的是方向，不是本案答案：若客戶在商品或服務移轉前付款或款項到期，
公司呈列合約負債；等履約、把商品或服務移轉後，才解除相應負債並認列收入。Amkor 的現有
3.930 億美元合約負債正好示範「收錢」與「認列」可以跨很多年：扣除短期部分後，公司預計
2.846 億美元在 1–5 年、1,530 萬美元在 5–10 年認列。但這些既有餘額不能倒推成尚待 2027 年
收取的那筆 15 億美元，也不能預告未來合約會用完全相同的分類與速度。

### 現金流也要分三個方向

Amkor 2026 上半年營業現金流為正 3.816 億美元，投資現金流為負 10.077 億美元，融資現金流
為正 9.222 億美元；公司自己的調節表列 CapEx 現金支付 6.884 億美元、資產出售與補助流入
3,699 萬美元，自由現金流為負 2.699 億美元。這不是 Arizona 單一專案的現金缺口估計，卻能
說明「有客戶預付款」和「公司不再需要營運現金、借款或其他融資」不是同一句話。公司也明列
資本支出來源可包含營業現金、既有現金與短期投資、信用額度及新增債務或股權融資。

### 多方小作文：可以寫到哪裡

較強的多方版本不是「15 億美元等於免費營收」，而是：若 2027 年款項依約收到、沒有超出預期
的信用支持或用途限制，建築與工具支出又按 project／phase 對上，客戶資格與利用率最後讓合約
負債轉成具毛利的服務收入，預付款就可能降低建置期外部融資需求與需求不確定性。要升格，至少
要同時看到收款、資產負債表 roll-forward、設施進度、量產放行、收入、毛利與現金轉換。

### 空方小作文：可以寫到哪裡

較強的空方版本也不是「有合約負債所以交易一定不好」，而是：若收款延後或附帶的退款、信用
支持與里程碑條件高於市場想像，採購承諾與 CapEx 又先於資金到位，工程超支、資格或利用率落後
就可能讓收入認列拉長、融資需求上升，最後壓縮專案現金與毛利。信用狀的費用、擔保與現金限制
尚未披露，現階段不能先寫成等額凍結現金，也不能寫成零成本保障。

| 共同裁決欄位 | 多方要看到 | 空方要看到 | 目前狀態 |
|---|---|---|---|
| 收款品質 | 2027 年準時實收、條件與用途清楚 | 延後、退款／取消條件或用途限制擴大 | 待揭露 |
| 信用支持 | 面額、費用、擔保及期限可管理 | 信用支持或受限資金侵蝕可用現金 | 15 億美元協議條件未知 |
| 支出配對 | 同 project／phase 的承諾、到貨、驗收與付款可調節 | 承諾與現金支出早於收款、成本超支 | 只有公司級數字 |
| 履約轉換 | 資格、利用率、收入與毛利按計畫成熟 | 認證／利用落後，合約負債長期不轉或低毛利 | 新設施尚未量產 |
| 現金閉環 | OCF 與客戶資金支應建置且融資依賴可控 | 投資現金流缺口與債務／股權需求擴大 | 尚無專案級橋接 |

### 分母、誤差與限制

本節是 `N=1` 家發行人的一份 2026Q2 10-Q，加上一條 FASB Topic 606 準則消息鏈；不是美國
OSAT、預付款協議或先進封裝專案的統計樣本。金額均為申報值，本文只把千美元四捨五入到
百萬美元；3,480 萬美元差額是兩個 headline 的確定性相減，不是可比性證明，也沒有 sampling
SE／t。Python `Decimal` 與 `awk` 兩條獨立路徑都重算出合約負債三段合計 3.930 億美元、
公司 FCF 負 2.6986 億美元及 headline 機械差額 3,480 萬美元；算術相符仍不改變分母不可比。
FASB PDF 共 156 頁，原檔 SHA-256 為
`0fa5f4241d383af7a7ea1ab24b742797c598c7967b133e21e09d9c3d92166848`；本輪只渲染實際引用頁
及相鄰頁並目視核對。沒有共同 contract／project／asset／performance key，就不計算預付款覆蓋率、
專案資金缺口、收入轉換率或台灣供應商份額。

## 為什麼會看見 17 億、約 20 億、70 億與 120 億美元

| 文件版本 | 它描述的範圍 | 金額與時程 | 正確讀法 |
|---|---|---|---|
| 2024 CHIPS final award 公告 | 當時的 greenfield award 專案 | 約 20 億美元專案、最高 4.07 億美元直接補助 | 固定 award 決策與撥付機制，不是後來所有擴建的永久總額 |
| 2026-08-12 觀察的 NIST 專案頁 | 現行頁面所列 award-project 欄位 | 預期 CapEx 17 億美元、2027 年底量產、兩種預期產出 | 頁面沒有版本日期；應保存 capture，不能假定等於整個擴大園區 |
| 2025 Amkor 擴建公告 | 擴大後兩期 Arizona campus | 計畫總投資 70 億美元；第一座設施預計 2027 年中完成、2028 年初投產 | 是更大 campus 的公司規劃，不是 award 已同步改成 70 億美元，也不是已完成支出 |
| 2026-09-08 Amkor Phase 2 公告 | 新版兩期campus及Phase2擴建 | 計畫總投資約120億美元；Phase2預計2027年底開工、2029年底完工 | 更新公司計畫版本，不回寫舊award、舊財務目標或已實現支出；完工不等於產品放行 |

這些數字是不同時間與範圍的紀錄，不是四筆可以相加的資金。現有文件沒有一張
官方 reconciliation 表，因此本篇以120億美元標示新的campus計畫、保留舊版，而不把17、20、70、120億美元
相加。若未來 NIST 或 Amkor 用共同 project／phase／facility ID 發布調節表，再更新版本關係。

### 10/4 修正紀錄：更新的是計畫版本，不是量產進度

原 C16 以 8/14 當時已讀的5月簡報，將 Phase 1 建設與財務成熟時鐘整合成主命題。此次讀到
[Amkor 9/8 Phase 2 正式公告](https://ir.amkor.com/news-releases/news-release-details/amkor-technology-announces-phase-2-arizona-advanced-packaging)，
明列第二期規模與建設時程，因此以 C17 登錄公司計畫、C18 接續 C16。C12/C13 的5月歷史
證實保留原日期；這不是把舊文件判錯，也不是宣稱量產或財務門檻已跨過。

新稿的 Phase 1 規劃無塵室為33,000平方公尺、Phase 2 新增60,000平方公尺、campus合計
約93,000平方公尺。5月簡報另列 Phase 1 full-scale 的75萬平方英尺；文件未提供兩版空間
範圍調節，不能換算後就宣稱縮減、擴產倍數或產出增幅。面積是空間分母，不是晶圓或合格品。

本輪新增文件數為1、發行人為1家，仍屬既有Amkor公司鏈，不是新增獨立客戶、工程批次或
統計樣本；不計算成長率、達成機率或sampling SE/t。只有主命題中的計畫範圍取得新證據，
撥款、預付款、實際產出、財務與台灣轉單的個別claim及圖譜期限均不因此一併刷新。

## 產能數字至少有五個分母

- **園區／期別／設施**：整個 campus、phase 1、phase 2 或第一座 facility 不是同一範圍。
- **空間**：無塵室面積表示可容納製程的物理空間，不等於工具已進場或產線可用。
- **晶圓**：每月晶圓數需要固定晶圓尺寸、進站／出站定義、封裝流程與產品組合。
- **封裝 units**：單位數還取決於每片晶圓的 die 數、封裝內 chiplet 數、產品大小與報廢。
- **合格產出與利用**：名目或預期產能還要經過利用率、良率、客戶放行與期間，才能接近可交付量。

NIST 頁面同時列約每月 14,500 片晶圓與 370 萬顆 units，是兩個不同 reference plane。
沒有產品組合、每片可用 die、每個 package 的 die／chiplet 數、良率及利用率，就不能把兩者
直接相除成「每片晶圓固定產出」，更不能乘上臆測單價換算營收。概念上可把
`合格產出 ≈ 名目產能 × 利用率 × 良率` 當檢查表，但混合產品線仍需逐產品計算。

## 產能上線、損平與滿載不是同一天：用雙地區成熟度護照拆零和敘事

Amkor 於 2026 年 5 月提交 SEC 的投資人簡報，提供了一條比「2028 投產」更完整的公司時鐘。
它不是把開幕日畫成終點，而是把建設、資格、利用與財務成熟分成至少三段：

| Amkor 自訂階段 | 公司簡報列示 | 正確讀法 | 仍不能宣稱 |
|---|---|---|---|
| Invest | 2025–2027：construction、capacity online、qualification、utilization building | 建築、產能可用、資格與初期利用仍在同一投資期逐關發生 | 2027 年底已滿載、已損平，或所有產品已獲客戶放行 |
| Ramp | 2028–2029：utilization、mix、productivity compound | 產能上線後仍要靠使用率、產品組合與生產力把固定成本吸收 | 「有量產」就等於穩定毛利，或 headline 產能就是合格出貨 |
| Leverage | 2030 以後：sustained utilization and absorption | 公司規劃以持續利用、較高價值組合與自動化形成營運槓桿 | 目標必然達成，或 2030 前沒有收入與毛利貢獻 |

同一張**5月歷史簡報**另把 **2029** 標為預估損平、**2030** 標為預估滿載；當時Phase 1納入財務目標，
Phase 2 尚未納入，時程由客戶承諾驅動。Phase 1 在 full-scale 欄位的前瞻目標是約 10 億美元
收入貢獻、超過 30% 毛利率與 75 萬平方英尺無塵室，兩期總投資則是 70 億美元。這些數字的
共同主詞不是「Amkor 現在」，而是「Phase 1 達到 full scale 時」；因此不能拿來填 2026 年
收入、把 75 萬平方英尺換成 NIST 的 wafer／unit，或替 Phase 2 背書。9/8新稿更新campus
預算及第二期建設時鐘，但未重發上述財務目標；未取得新財務版本前，只能保留5月目標的日期與範圍。

台灣端也不是靜止的反事實。日月光與 WUS 於 2026 年 5 月公告高雄楠梓的先進 AI 封裝 hub，
規劃 2029 年 9 月完工、樓地板面積超過 11.3 萬平方公尺，並具名 FOCoS 與 FC BGA。這只能
證明 3711 仍在台灣規劃新增能力，不能證明工具已進場、客戶已 qualification、產能會滿載，
更不能把一般樓地板面積與 Amkor 的 cleanroom 面積比較。兩家公司同時建設，讓「美國新增＝
台灣減少」不再是可由建廠公告單獨推出的結論；但它也沒有證明需求一定足以讓兩地都獲利。

### 跨地區比較要帶十欄成熟度護照

| 欄位 | Arizona 要填 | 台灣要填 | 沒對上時的處理 |
|---|---|---|---|
| 1. 公司／site／phase | Amkor、Arizona、Phase 1 或 2 | 日月光、具名高雄廠區／建物 | 不把 campus、phase 與單棟設施混用 |
| 2. 製程／產品 | 2.5D 與具名封裝、客戶產品 | FOCoS／FC BGA 與具名客戶產品 | 技術家族相鄰不等於同一可轉移產品 |
| 3. qualification | 製程與客戶產品放行日期 | 同產品在台灣的放行與變更狀態 | 合作框架、動土與工具進場都不能代填 |
| 4. 期間 | 月／季／年及首次可比期 | 完全相同期間 | 不用一地未來目標對另一地當期實績 |
| 5. 產能 reference plane | cleanroom、wafer、unit 或工具小時 | 同一種分母 | 面積、晶圓、封裝顆數與設備時數不互換 |
| 6. 合格產出 | 投入、良率、good output | 同產品投入、良率、good output | headline nameplate 不當成可交付量 |
| 7. 利用與產品組合 | utilization、mix、持續期間 | 同口徑 utilization、mix | 平均利用率不替高階產品線背書 |
| 8. 訂單流向 | 新增、轉入或客戶指定的量 | 同客戶轉出、保留或新增的量 | 沒有 from／to 與產品鍵就不叫轉單 |
| 9. 財務 | 可歸因收入、成本、毛利與現金 | 同期間同口徑財務 | 損平目標、公司毛利與專案毛利不混用 |
| 10. 需求反事實 | 客戶總需求與區域化需求 | 台灣既有及新增需求 | 總需求成長時，份額不變也可能兩地都增 |

### 多方小作文：可以寫到哪裡

較強的多方版本是：客戶承諾若能讓 Phase 1 依序完成 qualification、建立利用率並在 2029／
2030 接近公司規劃的損平與滿載，同時 AI 總需求讓日月光高雄新設施也取得具名產品、合格產出
與可持續毛利，區域化可能擴大整體可服務市場與備援價值，而非只搬動固定的一塊訂單。成立前
必須同時看到台美兩地的同產品需求、資格、利用、收入、毛利與現金，不能用兩份建廠公告代替。

### 空方小作文：可以寫到哪裡

較強的空方版本是：若 Arizona 同一客戶產品完成量產 release、利用率與收入上升，台灣同產品
訂單、利用率或毛利在相同期間可辨識地下滑，且總需求不足以解釋差異，才有可檢驗的替代路徑。
另一種空方是 Arizona 自身資格或利用落後，使 2029 損平與 2030 滿載延後；這會傷害 Amkor
專案經濟，卻仍不自動等於台灣取得同額訂單，兩條因果要分開驗證。

### 分母、誤差與限制

本節的觀察母體是 N＝2 家 OSAT、N＝2 條公司一手消息鏈：一份 Amkor 提交 SEC 的管理階層
簡報與一份日月光／WUS 聯合公告。它們不是兩座已營運工廠、兩筆客戶訂單或可代表全球 OSAT
的統計樣本；管理目標與建設規劃沒有 sampling SE／t，也沒有公開達成機率。本節不計算跨公司
投資總額、面積比、產能比、替代率或市場份額，因為 project／phase、一般樓地板／cleanroom、
產品與 reference plane 均不一致。真實 customer-product qualification、台美合格產出、利用率、
訂單流向、專案收入、毛利與現金的共同觀測 N＝0，所以結論只到「零和與互補都尚未被證明」。

## 事件、會計與產能時鐘

| 時點／文件 | 已驗證 | 不能外推的結論 |
|---|---|---|
| 2026-07-23 NVIDIA–Amkor | 新聞稿標題為 15 億美元多年期 advanced packaging and development agreement；正文說 NVIDIA 將提供預付款支持美國產能擴充 | NVIDIA 已付款、Amkor 已收款，或 15 億美元已成收入／獲利 |
| 2026-07-28 Amkor 10-Q | 公司預計 2027 年從一名客戶收到約 15 億美元預付款；結合 7/23 公告判斷兩者高度相符，但 10-Q 該段未點名 NVIDIA | 把 7 月已收到的另一筆 1 億美元客戶預付款混入本案，或把未來收款當成已履約收入 |
| CHIPS award-project | NIST 列最高 4.07 億美元、四類撥付里程碑、預期產出與 2027 年底量產 | 補助已全數撥付、預期產出已達成，或頁面範圍等於後來兩期 campus |
| 2026-06-16 TSMC–Amkor | 雙方簽十年框架，由 TSMC 向 Amkor 採購 Arizona advanced packaging／test services | 保底採購量、價格、利用率、排他性、產品組合或毛利 |
| 舊版 campus 時鐘 | 2025公告規劃第一座設施2027年中完工、2028年初投產，兩期園區70億美元 | 不可當成9/8新版總預算，也不代表已營運 |
| 2026-09-08 Phase 2 | 新版兩期campus計畫120億美元；Phase2預計2027年底開工、2029年底完工 | 不是已完成支出、Phase2已量產、原Phase1損平/滿載已達成或台灣訂單流失 |

## 新手最常混淆的六件事

1. **核定補助不等於收到補助**：先找里程碑、請領、核准與 cash receipt。
2. **收到預付款不等於賺到收入**：先看履約義務、contract liability 與收入認列期間。
3. **公司 CapEx 不等於單一專案 CapEx**：要有 project／phase／asset-class 調節。
4. **建築完成不等於產線量產**：工具、製程、客戶產品與可靠度資格都還在後面。
5. **預期產出不等於實際利用率**：要同時看期間、產品組合、良率與客戶放行。
6. **美國新增不等於台灣減少**：需求總量、雙區備援、客戶配置與台灣既有稼動率才決定替代或互補。

## 在研究中心裡接著怎麼學

- 先讀「AI CapEx 到供應商財務七關」，學會把買方資本承諾、付款、資產上線、使用與現金回收分開。
- 再用本篇九關把同一方法套到一個具名區域產能專案，加入政府補助、客戶預付款、資格與 project-version 控制。
- 最後讀「國巨 Q2 財務材料性」，練習只有在產品、期間、分母與公司財務同時對上時，才把產業題材歸因到供應商。

## 來源與證據邊界

- [NVIDIA–Amkor 多年期協議](https://ir.amkor.com/news-releases/news-release-details/amkor-technology-announces-strategic-partnership-nvidia-expand)（2026-07-23）。
- [Amkor 2026Q2 Form 10-Q](https://ir.amkor.com/node/24576/html)（2026-07-28；預付款與資本支出段落）。
- [TSMC–Amkor 十年合作框架](https://ir.amkor.com/news-releases/news-release-details/tsmc-and-amkor-technology-announce-long-term-partnership)（2026-06-16）。
- [Amkor Arizona 園區動土與時程](https://ir.amkor.com/news-releases/news-release-details/amkor-technology-breaks-ground-new-semiconductor-advanced)（2025-10-06）。
- [Amkor 2026Q2 結果](https://ir.amkor.com/news-releases/news-release-details/amkor-technology-reports-financial-results-second-quarter-2026)（2026-07-27）。
- [NIST CHIPS Amkor Arizona 現行專案頁](https://www.nist.gov/chips/amkor-technology-inc-arizona-peoria)（2026-08-12 capture；頁面無版本日期）。
- [NIST CHIPS final-award 公告](https://www.nist.gov/news-events/news/2024/12/biden-harris-administration-announces-chips-incentives-award-amkor)（2024-12-20）。
- [FASB Topic 606 Section A](https://storage.fasb.org/ASU%202014-09_Section%20A.pdf)（付款／履約先後、合約資產／負債與應收款呈現；通用準則，不是 Amkor 個別合約條款）。
- [Amkor 2026 Investor Day 簡報（SEC Exhibit 99.1）](https://www.sec.gov/Archives/edgar/data/1047127/000104712726000036/ex-991amkorinvestorprese.htm)（2026-05-21；Phase 1／2、損平與滿載為公司前瞻目標）。
- [日月光—WUS 高雄先進 AI 封裝 hub 公告](https://ase.aseglobal.com/press-room/ase-and-wus-announce-strategic-expansion/)（2026-05-08；建設與製程規劃，不是已量產實績）。
- [Amkor Phase 2 與120億美元新版園區計畫](https://ir.amkor.com/news-releases/news-release-details/amkor-technology-announces-phase-2-arizona-advanced-packaging)（2026-09-08；計畫、空間與建設時程，不是實際產出或財務目標更新）。
- [Amkor Q3 Form 10-Q](https://www.sec.gov/Archives/edgar/data/1047127/000104712726000052/amkr-20260930.htm)（2026-10-27；截至9/30建設成本與韓國補助、申報時CHIPS尚未收款，三種口徑分開）。

Amkor 10-Q 把客戶預付款放在 contract liabilities／standby letters of credit 的脈絡；收到
現金與認列封裝服務收入並非同一件事。公司同時警告，新產能的時程、成本、規格與效益都
可能不如預期，而且其封測業務通常沒有重大 backlog、客戶通常不承諾未來顯著採購量。
NIST 現行頁與 Amkor 擴建公告的金額、產出與日期則保留為不同 project-version，不用其中
一份抹掉另一份，也不把它們相加。
本輪沒有一致預期、估值或台灣 OSAT 客戶地理配置資料，因此不宣稱區域化已反映或必然造成
3711 訂單流失。

## 投資判讀框架

- **第一層 KPI**：award scope、實際撥款、客戶預付款與 project／phase／facility 資本調節。
- **第二層 KPI**：建築 ready、工具 move-in、製程資格、客戶產品 qualification 與量產 release。
- **第三層 KPI**：同一期間的合格產出、良率、利用率、服務收入、毛利與現金；產能上線、損平與滿載分別留日期。
- **區域替代 KPI**：台美同產品／客戶／期間的訂單、利用率與毛利，而不是兩地各自一個 headline。
- **常見假訊號**：把補助上限當已撥款、預付款當收入、十年框架當保底量、不同版本 CapEx 相加、把投產當滿載，或把新增美國產能直接寫成台灣訂單流失。
- **最關鍵分歧**：AI 需求能否讓美國與亞洲產能同時成長；現有公司文件顯示兩地都在規劃新增能力，尚未證明互補或 replace Asia。

## 影響路由

<!-- impact
group_id: packtest
stock_ids: 3711
direction: mixed
hypothesis_refs: 3711:H1,3711:H2
note_action: review_due
action_due: 2026-11-14
rationale: CHIPS award、Amkor 資金與成熟時鐘把美國先進封裝推進到有條件資金與建置；日月光高雄公告證明台灣也在規劃 FOCoS／FC BGA 新能力，仍需依九關核對區域客戶配置、合格產出、利用率與毛利
evidence_boundary: Amkor 的協議與新廠不證實日月光取得或失去訂單，也不證實台灣產能利用率方向
-->

<!-- impact
group_id: semiequip
stock_ids:
direction: uncertain
hypothesis_refs:
note_action: watch
action_due: 2026-09-15
rationale: 2026 年 25–30 億美元全公司 Amkor capex 與 Arizona 建置形成設備研究路由，需先看到 facility、工具 move-in、採購商與機型的一手揭露
evidence_boundary: Amkor 未在這批文件點名 universe 設備供應商，capex 也包含建築與其他項目
-->

<!-- impact
group_id: material
stock_ids:
direction: uncertain
hypothesis_refs:
note_action: watch
action_due: 2026-09-15
rationale: 美國在地封裝若量產將需要製程材料認證與雙區變更管理，但目前證據只到 award、建置與合作框架
evidence_boundary: 來源未點名 universe 材料商、料號、認證進度或區域採購份額
-->

## 持續驗證清單

topic 的主命題先由 C16 接續 C6，本輪再由 C18 吸收9/8新Phase2範圍與建設時鐘；
`review_due` 為2026-10-31。這不是工具、資格、實際產出或財務缺口補齊。T1 的
MOPS watch source 無法直接觀察 Amkor／CHIPS 專案，T2 又依賴已被 C6 取代的粗粒度 C2；
兩者先保留歷史後退役。2026-08-14 的新 phase／成熟時鐘命中 T3，原訂隔日的台灣端季度
回查也完成 T4；兩者同樣保留後退役，由 T5 在 2026-09-15 固定美國實際進度、T6 在
2026-11-14 固定台美雙地區證據接續。本輪T5命中phase scope後保留退役，由T7接續；
另新增可實際定位附件的Amkor Press Releases入口S14，避免僅NIST頁漏掉公司擴建。
T6未到期且沒有台灣轉單新證據，只因引用的C16已被接續而保留退役，由T8原樣保留
11/14期限與原trigger/invalidation；不計作本輪已完成回查或新支持。

<!-- monitoring_item
monitor_id: T1
status: retired
claim_ids: C1,C2,C4
metric: 預付款、Arizona 工程與量產時程
source_ids: S1,S2,S4,S5
watch_source_ids: S6
frequency: event_driven
next_check: 2026-08-08
trigger: Amkor 更新預付款收取、廠房完工、設備安裝、客戶認證或投產時程
invalidation: 預付款或工程延後、成本超支，或 2028 年投產規劃撤回
retired_at: 2026-08-12
retirement_reason: MOPS 不能直接觀察 Amkor／NIST 的 project scope、撥款與工程狀態；2026-08-08 到期回查已留下 no_new_evidence，後續由 T3 以 NIST 現行專案頁接續並保留版本差異
-->

<!-- monitoring_item
monitor_id: T2
status: retired
claim_ids: C2,C3,C4
metric: 採購框架轉單與台灣供應鏈利用率及毛利
source_ids: S2,S3,S5,S6
watch_source_ids: S6
frequency: quarterly
next_check: 2026-08-15
trigger: TSMC、Amkor 或台灣公司揭露實際產品、最低量、區域訂單、利用率與毛利
invalidation: 框架未轉成量產服務，或台灣產能與毛利同步維持強勁而沒有訂單移轉證據
retired_at: 2026-08-12
retirement_reason: T2 依賴已被 C6 取代的單一產能時鐘 C2；原訂 2026-08-15 的台灣公司檢查期限不延後，由 T4 依九關與雙向財務證據接續
-->

<!-- monitoring_item
monitor_id: T3
status: retired
claim_ids: C1,C4,C5,C6,C7
metric: CHIPS award-project、擴大 campus、預付款、實際撥款及九關建設到財務進度
source_ids: S1,S2,S4,S5,S8,S9
watch_source_ids: S8
frequency: event_driven
frequency_detail: 每月保存 NIST 專案頁欄位，事件發生時同步回查 Amkor filing／IR；所有變動固定 project／phase／facility 與頁面 capture
next_check: 2026-09-15
trigger: NIST 或 Amkor 首次更新實際補助撥付、project scope、設施完工、工具進場、製程／客戶資格、實際量產產出、利用率或可歸因財務
invalidation: award 條件、投資範圍或時程被正式修改，預付款／工程延後，或實際產出、利用率與財務結果不支持現行建置階段判讀
retired_at: 2026-08-14
retirement_reason: S11 首次把 Phase 1／2 是否納入財務目標及 2025–2030 invest／ramp／break-even／full-utilization 時鐘拆開，命中 project scope 更新 trigger；歷史問題保留，由 T5 加入新 claims／sources 後接續實際里程碑
-->

<!-- monitoring_item
monitor_id: T4
status: retired
claim_ids: C3,C6,C7
metric: 美國區域化是否形成台灣先進封裝、設備與材料公司的具名訂單移轉及財務影響
source_ids: S3,S4,S6,S8
watch_source_ids: S6
frequency: quarterly
frequency_detail: 以 MOPS 公司 filing／法說為台灣端 living index，只有和美國 project／phase／facility、產品與期間雙向對上才升格
next_check: 2026-08-15
trigger: TSMC、Amkor 或台灣公司首次揭露實際產品、qualification、最低量、區域訂單、利用率、毛利或現金，足以跨公司核對替代或互補
invalidation: 框架未轉成量產服務，台灣產能與毛利維持強勁而無轉單證據，或公司只提供一般 AI／先進封裝敘事，區域替代主張維持未證
retired_at: 2026-08-14
retirement_reason: 原訂 2026-08-15 的季度回查提前完成；S12 只新增台灣具名建設規劃、沒有同產品轉單或財務影響，歷史問題保留，由 T6 以雙地區十欄成熟度護照接續
-->

<!-- monitoring_item
monitor_id: T5
status: retired
claim_ids: C1,C4,C5,C7,C12,C13,C16
metric: CHIPS award-project、Phase 1／2、預付款、實際撥款及建設到損平／滿載的可重算進度
source_ids: S1,S2,S4,S5,S8,S9,S11
watch_source_ids: S8
frequency: event_driven
frequency_detail: 每月保存 NIST 專案頁欄位，事件發生時同步回查 Amkor filing／IR；所有變動固定 project／phase／facility、actual／target 與頁面 capture
next_check: 2026-09-15
trigger: NIST 或 Amkor 首次更新實際補助撥付、phase scope、設施完工、工具進場、製程／客戶資格、實際量產產出、利用率、損平、滿載或可歸因財務
invalidation: award 條件、Phase 1／2、投資或成熟時鐘被正式修改，預付款／工程延後，或實際產出、利用率、損平與財務結果不支持現行規劃
retired_at: 2026-10-04
retirement_reason: S13命中phase scope更新且C18接續C16；保留原T5全部監測契約和原到期日，以T7加入新版本基線及Amkor公告索引接續，不將計畫升級為實際量產或財務
-->

<!-- monitoring_item
monitor_id: T6
status: retired
claim_ids: C3,C7,C14,C15,C16
metric: 美國與台灣先進封裝是否形成同產品具名訂單移轉、互補產出及財務影響
source_ids: S3,S4,S6,S8,S11,S12
watch_source_ids: S6
frequency: quarterly
frequency_detail: 以 MOPS 公司 filing／法說為台灣端 living index，只有台美 project／phase／facility、產品、qualification、期間、reference plane 與財務雙向對上才升格
next_check: 2026-11-14
trigger: Amkor、客戶或台灣公司首次揭露同一產品的 qualification、區域訂單、合格產出、利用率、毛利或現金，足以跨公司核對替代或互補
invalidation: 框架未轉成量產服務，台灣產能與毛利維持強勁而無轉單證據，或兩地只提供建設／一般 AI 敘事，零和與互補均維持未證
retired_at: 2026-10-04
retirement_reason: 所引用C16已由C18接續，T8只接續主張引用，保留原11/14期限與原metric/trigger/invalidation/frequency；本輪未完成台灣公司同產品財務回查，不計新增支持
-->

<!-- monitoring_item
monitor_id: T7
status: active
claim_ids: C1,C4,C5,C7,C12,C13,C17,C18
metric: CHIPS award-project、Phase 1／2、預付款、實際撥款及建設到損平／滿載的可重算進度
source_ids: S1,S2,S4,S5,S8,S9,S11,S13
watch_source_ids: S8,S14
frequency: event_driven
frequency_detail: 每月保存NIST專案頁，並循Amkor Press Releases取得實際公告/filing附件；固定project/phase/facility、actual/target及版本，新附件另建document source
next_check: 2026-10-31
trigger: NIST 或 Amkor 首次更新實際補助撥付、phase scope、設施完工、工具進場、製程／客戶資格、實際量產產出、利用率、損平、滿載或可歸因財務
invalidation: award 條件、Phase 1／2、投資或成熟時鐘被正式修改，預付款／工程延後，或實際產出、利用率、損平與財務結果不支持現行規劃
-->

<!-- monitoring_item
monitor_id: T8
status: active
claim_ids: C3,C7,C14,C15,C18
metric: 美國與台灣先進封裝是否形成同產品具名訂單移轉、互補產出及財務影響
source_ids: S3,S4,S6,S8,S11,S12
watch_source_ids: S6
frequency: quarterly
frequency_detail: 以 MOPS 公司 filing／法說為台灣端 living index，只有台美 project／phase／facility、產品、qualification、期間、reference plane 與財務雙向對上才升格
next_check: 2026-11-14
trigger: Amkor、客戶或台灣公司首次揭露同一產品的 qualification、區域訂單、合格產出、利用率、毛利或現金，足以跨公司核對替代或互補
invalidation: 框架未轉成量產服務，台灣產能與毛利維持強勁而無轉單證據，或兩地只提供建設／一般 AI 敘事，零和與互補均維持未證
-->

<!-- monitoring_item
monitor_id: T9
status: active
claim_ids: C19,C20,C21
metric: Arizona已發生成本與現金實付、CHIPS實收，以及韓國FDI受限制現金的各案調節
source_ids: S15
watch_source_ids: S8,S14
frequency: monthly
frequency_detail: 每月查NIST專案頁與Amkor實際申報／公告，按國家、協議、期別與會計欄位分開；新季度附件公布時提前
next_check: 2026-11-30
trigger: 正式文件提供Arizona成本至付款調節、CHIPS實際撥款，或韓國補助後續收款、限制解除與條件履行資料
invalidation: 公司更正累計工程成本或收款／會計分類，補助條件變更、回收或實際付款不能依同案同期間核對
-->

<!-- monitoring_item
monitor_id: T10
status: active
claim_ids: C22,C25,C26
metric: Amkor與NVIDIA美韓協議總額、包含關係及承諾到收款履約調節
source_ids: S1,S2,S16,S17
watch_source_ids: S14
frequency: monthly
frequency_detail: 11/30先查Amkor後續申報及具名合作原件；若提前公布同案總額調節、收款或條件則立即重審，不以活動或重述舊稿代替
next_check: 2026-11-30
trigger: Amkor正式文件釐清7月與10月協議總額及包含關係，或揭露同協議實收、抵服務費／退還條件、產品驗收與收入認列調節
invalidation: 協議範圍、總額、地區、付款或履約條件遭更正、取消或延期，或新資料顯示既有總額被重複計入
-->

## 下一個可證明／否定的節點

- 2027 年 Amkor 是否如期收到約 15 億美元，並在財報中清楚呈現負債、抵扣／收入認列與資本支出去向。
- NIST 是否揭露最高 4.07 億美元中的實際撥款、所達里程碑與對應 project／phase／facility，而不是只保留核定上限。
- 第一座 Arizona 設施是否於 2027 年中完工、工具進場並在後續完成製程與客戶資格；建築 ready 不能替量產背書。
- NIST 的 2027 年底與 Amkor 的 2028 年初時程能否由共同專案版本調節；若不能，研究中心持續並列而不擇一。
- TSMC–Amkor 是否披露實際封裝技術、產品資格、最低量、價格、合格產出或利用率；框架本身不夠。
- 日月光及台灣先進封裝設備／材料公司是否揭露美國或台灣的新增訂單、產能利用率與毛利，而非只談政策方向。
- Amkor Phase 1 是否實現5月的2029損平、2030滿載目標；Phase 2是否依9/8版在2027年底開工、2029年底完工，何時另行公布具名產品資格與財務目標。
- 若 Arizona 良率／成本不具競爭力，或 AI 需求讓台灣產能同步維持高稼動，不能再使用「美國擴產＝台灣流失」的單向敘事。

## 12 月 28 日｜重新查核與判斷邊界

Amkor 第三季 10-Q 已把 2026 全公司資本支出預估從第二季的 25–30 億美元收窄為約 25 億美元；截至 9 月底九個月實際為 12.368 億美元。亞利桑那第二期另預計 2027 年底開工、2029 年底完工。（S15、S13、S17、S5）

全年預估與九個月實績的差額不是亞利桑那未付工程款。與 NVIDIA 的 30 億美元多年協議涵蓋美韓，也不能當作單一廠區的實收款或收入。

**下一步**：下一份 Amkor 申報查分地區實收、合約負債與施工進度；若延後、退回或未取得產品資格，推遲轉收入時點，不推論台灣訂單被替代。

<!-- research_claim
claim_id: C27
label: inference
status: active
claim: Amkor 第三季 10-Q 已把 2026 全公司資本支出預估從第二季的 25–30 億美元收窄為約 25 億美元；截至 9 月底九個月實際為 12.368 億美元。亞利桑那第二期另預計 2027 年底開工、2029 年底完工。
supporting_source_ids: S15,S13,S17,S5
contrary_source_ids:
as_of: 2026-12-28
basis: S15 印刷第 32 頁，MD&A／Capital Resources 首三段；S13 首段新增無塵室面積、Construction of phase 2 段；S17 首段 Arizona and South Korea 的多年協議總額；S5 Full year 2026 capital expenditures
boundary: 全年預估與九個月實績的差額不是亞利桑那未付工程款。與 NVIDIA 的 30 億美元多年協議涵蓋美韓，也不能當作單一廠區的實收款或收入。
verification_needed: 下一份 Amkor 申報查分地區實收、合約負債與施工進度；若延後、退回或未取得產品資格，推遲轉收入時點，不推論台灣訂單被替代。
resolution:
-->

<!-- transition
date: 2026-12-28
from: triaged
to: triaged
reason: check_scope_and_limits_of_C27_without_extending_core_clock
evidence: sources:S15,S13,S17,S5
-->
