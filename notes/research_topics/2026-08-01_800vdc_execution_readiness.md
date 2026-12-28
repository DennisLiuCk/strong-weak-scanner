# 800VDC 從路線圖走到量產要跨七關：2026 已到設計與驗證，full-scale 仍待 2027

<!-- research_source
source_id: S27
role: regulator_or_policy
source_kind: document
publisher: ERCOT
title: M-A121026-01兩份大型負載與社區影響報告發布通知
published_at: 2026-12-10
captured_at: 2026-12-12
accepted_at: 2026-12-12
status: active
url: https://www.ercot.com/services/comm/mkt_notices/M-A121026-01
locator: NOTICE DATE、LONG DESCRIPTION與個案通知／12月17日會議段；官方網頁閱讀服務取得全文，本地直接取件403
limitation: 只接受正式通知的發布與程序事實；沒有原HTML或報告PDF位元組SHA，未完成報告PDF視覺驗證，不採報告統計或個案結果，不把閱讀服務文字當原PDF封存
independence_group: ercot
-->

<!-- research_source
source_id: S28
role: company_release
source_kind: document
publisher: LITE-ON公司託管LSEG StreetEvents逐字稿
title: LITE-ON 2026年第三季法說逐字稿800V問答
published_at: 2026-10-30
captured_at: 2026-12-12
accepted_at: 2026-12-12
status: active
url: https://www.liteon.com/upload/media/ir/conference/2026/Presentation/2301-TW_Transcript_2026-10-30.pdf
locator: 第5–6頁Anson Chiu問答；引用頁6及前後頁已渲染，第5–6頁目視對讀；218001 bytes SHA256 5f5f50bfcaff4e76e86b73c47aa0580f8a600ea253381626ec7af780f2f5eae2
limitation: 公司網站公開的管理層原話轉錄，未以音訊驗字，非客戶獨立確認；發布日沿用具名法說日期，不把本輪取得當新送樣日
independence_group: liteon
-->

<!-- research_claim
claim_id: C32
label: verified
status: active
claim: ERCOT 12/10正式通知宣布Batch Zero資格核驗與資料中心社區影響兩份報告已發布，並另列個案通知及12/17會議時程
supporting_source_ids: S27
contrary_source_ids:
as_of: 2026-12-10
basis: 通知的發布事實與個案通知流程分開；T7原trigger的正式報告公布OR分支命中，不要求也不聲稱全部其他分支完成
boundary: 不等每個專案合格、已通知、QSA通過、通電或800V採用；未採報告統計與具名專案結果，舊C30/C31的11/5目標保留為歷史，不算反證
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C33
label: verified
status: active
claim: 光寶10/30法說管理層稱800V首批樣品已於8月底寄出，11月第二批當時仍預計；兩批分別面向產品資格與系統整合資格，2027Q1出貨仍取決驗證與客戶部署
supporting_source_ids: S28
contrary_source_ids:
as_of: 2026-10-30
basis: 同包PDF第5–6頁依發言人及時態對讀；只核管理層公開說法，不把預計時點推成後來已完成
boundary: 非同型號買方驗收、場址部署或收入證據，不命中T5原驗收條件；第二批實際寄送與驗證結果仍待後續原件，不新增台廠財務歸因
verification_needed:
resolution:
-->

<!-- research_topic
topic_id: MI-2026-08-01-800VDC-EXECUTION-READINESS
schema_version: 3
status: triaged
priority: p1
captured_at: 2026-08-01
source_published_at: 2025-05-20
last_reviewed_at: 2026-08-12
review_due: 2026-09-12
source_type: mixed
publisher_domain: nvidia.com
canonical_url: https://developer.nvidia.com/blog/nvidia-800-v-hvdc-architecture-will-power-the-next-generation-of-ai-factories/
source_chain_id: nvidia-800v-ecosystem-update-20260731
stock_ids: 2301,2308,8255
group_ids: power,powersupply,thermal
trigger_type: architecture_update_and_validation
evidence_role: candidate_source
route: market_issue_watch
thesis_claim_id: C13
base_confidence: medium
confidence_basis: NVIDIA、OCP、UL、元件商與台灣供應商一手資料可把架構、設施、介面、安全、子系統資格與商業節點拆成七關；但 full-scale 客戶驗收、現場運行分母與可辨識財務貢獻仍未證實
cross_company_numbers: false
schema_migrated_at: 2026-08-02
-->

<!-- transition
date: 2026-08-01
from: initial
to: inbox
reason: primary_source_architecture_and_company_stage_scan
evidence: source_chain:nvidia-800v-ecosystem-update-20260731
-->
<!-- transition
date: 2026-08-01
from: inbox
to: triaged
reason: separated_800v_validation_from_50v_shipments_and_2027_full_scale_timing
evidence: sources:S1,S2,S3,S4,S5
-->

<!-- research_source
source_id: S1
role: company_release
publisher: NVIDIA
title: 800V HVDC architecture 技術文章
published_at: 2025-05-20
captured_at: 2026-08-01
accepted_at: 2026-08-01
status: active
url: https://developer.nvidia.com/blog/nvidia-800-v-hvdc-architecture-will-power-the-next-generation-of-ai-factories/
locator: 1MW racks、2027 Kyber 與 full-scale production 段落
limitation: 效率與 TCO 數字是架構目標，未提供客戶營運實績或量產數量
-->

<!-- research_source
source_id: S2
role: company_release
publisher: NVIDIA
title: GTC Taipei 800V power rack 與 hybrid bridge 更新
published_at: 2026-06-01
captured_at: 2026-08-01
accepted_at: 2026-08-01
status: active
url: https://blogs.nvidia.com/blog/nvidia-gtc-taipei-computex-2026-news/
locator: 800VDC power rack 與 hybrid AC bridge 段落
limitation: 參考設計與生態系列名不等於資料中心全面部署或供應商訂單
-->

<!-- research_source
source_id: S3
role: company_release
publisher: Delta Electronics
title: 台達電 GTC 800VDC 系統展示
published_at: 2026-03-16
captured_at: 2026-08-01
accepted_at: 2026-08-01
status: active
url: https://www.delta-americas.com/en-US/news/40116
locator: 660kW power rack、480kW BBU 與 2.4MW CDU 展示規格
limitation: 展示規格與公司效能主張不證實客戶驗收、量產數量、收入或毛利
-->

<!-- research_source
source_id: S4
role: company_release
publisher: LITEON Technology
title: 光寶科 2026Q1 結果與電源產品時程
published_at: 2026-04-29
captured_at: 2026-08-01
accepted_at: 2026-08-01
status: active
url: https://www.liteon.com/en/news/press-center/content/quarterly-first-eps-2026
locator: 50V power rack、110kW power shelf 與 800V validation 段落
limitation: 公司時程不等於驗證完成、量產出貨或客戶採購承諾
-->

<!-- research_source
source_id: S5
role: company_release
publisher: LITEON Technology
title: 光寶科 2026 年 6 月營收
published_at: 2026-07-09
captured_at: 2026-08-01
accepted_at: 2026-08-01
status: active
url: https://www.liteon.com/en/news/press-center/content/liteon-monthly-sales-june-2026
locator: Cloud and AIoT 營收占比與成長段落
limitation: 月營收沒有拆出 800V 產品，不能把整體 Cloud and AIoT 成長歸因於 800V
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
locator: 2026-08-01 以台灣電源供應商代號重查重大訊息、法說與季度財報的入口
limitation: 查詢入口會持續更新；入口本身不證明 800V 驗證、量產、訂單或財務貢獻
-->

<!-- research_source
source_id: S7
role: standard
source_kind: document
publisher: Open Compute Project
title: DCF Power Distribution LVDC White Paper Version 1.0
published_at: 2026-03-30
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.opencompute.org/documents/dcf-power-distribution-lvdc-white-paper-version-1-0-final-pdf-1
locator: pp.14–26 的 IT rack progression 與三階段 transition；pp.26、48 的 redundancy 與 interoperable voltage band；pp.134–147 的 standardization、commissioning 與 training
limitation: OCP 白皮書是共同架構方法與待完成工作，不是 800VDC 量產規格、通過報告、客戶部署清單或供應商財務證據
independence_group: open-compute-project
-->

<!-- research_source
source_id: S8
role: standard
source_kind: document
publisher: UL Solutions
title: UL Solutions and the Open Compute Project to Help Advance Safety and Scalability in New AI Data Center Innovations
published_at: 2026-01-13
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.ul.com/news/ul-solutions-and-open-compute-project-help-advance-safety-and-scalability-new-ai-data-center
locator: standards gap、codes and standards workstream、workforce training、commissioning practices 與 component／system scope 段落
limitation: 這是標準與安全工作啟動公告，不是新版標準已發布、監管核准完成、任何資料中心已通過 commissioning 或元件已取得認證
independence_group: ul-solutions
-->

<!-- research_source
source_id: S9
role: company_release
source_kind: document
publisher: NVIDIA
title: BESS Self-Qualification Guidelines v1.0
published_at: 2026-05-28
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://docs.nvidia.com/dsx/facilities-infra/bess/overview
locator: Qualification Workflow、Submission Expectation 與 Qualification Boundary；明示 passing qualification does not imply site-level stability
limitation: 規範只涵蓋 BESS 在 AC terminals／PCS boundary 的自我資格流程，不是整套 800VDC 配電、power rack、BBU 或資料中心的驗收結果
independence_group: nvidia
-->

<!-- research_source
source_id: S10
role: competitor_primary
source_kind: document
publisher: onsemi
title: The Emerging Way to Conquer Power Challenges in AI Data Centers
published_at: 2026-07-14
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.onsemi.com/company/newsroom/featured-stories/data-center/the-emerging-way-to-conquer-power-challenges-in-ai-data-centers
locator: Key Takeaways 的 SST early commercialization、800V HVDC evaluation 與 later-this-decade timing
limitation: 供應商技術文章描述自家產品定位與產業方向，不是 hyperscaler 驗收、production rack deployment、跨廠市場份額或台灣公司財務證據
independence_group: onsemi
-->

<!-- research_source
source_id: S11
role: company_release
source_kind: document
publisher: Delta Electronics
title: Delta Electronics and X LABS Sign Technology Partnership MOU to Power Next-Gen AI Data Centers
published_at: 2026-07-14
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.delta-americas.com/en-us/news/delta-electronics-americas-and-x-labs-sign-technology-partnership-mou-to-power-next-gen-ai-data-centers
locator: MOU、expected deployment of 100MW of SST、800VDC grid-to-rack capability 與 moves from MOU to deployment 段落
limitation: 100MW 是公司公告中的 MOU 規劃量，不是已部署抽樣觀測、具約束力採購、客戶驗收、已出貨容量、收入或毛利；不適用抽樣 SE
independence_group: delta-electronics
-->

<!-- research_source
source_id: S12
role: standard
source_kind: living_index
publisher: Open Compute Project
title: Power Distribution Sub-Project
published_at:
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.opencompute.org/community/power-distribution
locator: 2026-08-12 顯示 LVDC、interoperability、safety、operation、protection、energy storage 與後續 work products 的持續更新入口
limitation: 專案頁只用來發現後續白皮書、specification 與 workstream 更新；頁面存在不代表工作已完成或產品已通過驗收
independence_group: open-compute-project
-->

<!-- research_source
source_id: S13
role: company_release
source_kind: living_index
publisher: NVIDIA
title: NVIDIA 800 VDC Architecture
published_at:
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.nvidia.com/en-au/data-center/technologies/800-vdc-architecture/
locator: 2026-08-12 的 architecture overview、gradual AC-to-800VDC transition、partner list 與後續文件入口
limitation: 平台索引與夥伴名單只能用來發現新文件；不能證明合作深度、qualification、部署、供應份額或收入
independence_group: nvidia
-->

<!-- research_source
source_id: S14
role: standard
source_kind: document
publisher: Open Compute Project
title: Open Data center Spec Version 0.5.0
published_at: 2026-02-25
captured_at: 2026-08-14
accepted_at: 2026-08-14
status: active
url: https://www.opencompute.org/documents/open-data-center-spec-version-0-5-0-pdf
locator: 官方 26 頁 PDF p.9 的 power architecture 表；同頁分列 4 feeds with independent UPS／3+1 與 2N connection，並分別列出 750kW／1MW minimum row-level power 及約 6MW／12MW minimum data-hall power；已由瀏覽器 PDF viewer 逐頁目視核對
limitation: 這是 OCP Next-Generation ML Infrastructure Design Principles 的特定設計表，不是 N+1、3+1、2N 或 critical IT capacity 的跨場站通用定義，也不是 as-built 單線圖、故障測試、實際負載、能源效率或客戶驗收結果；官方端點對命令列直取回應 403，故本輪不宣稱本地檔案 SHA
independence_group: open-compute-project
-->

<!-- research_source
source_id: S15
role: regulator_or_policy
source_kind: document
publisher: U.S. Department of Energy Federal Energy Management Program
title: Best Practices Guide for Energy-Efficient Data Center Design
published_at: 2024-07-26
captured_at: 2026-08-14
accepted_at: 2026-08-14
status: active
url: https://www.energy.gov/sites/default/files/2024-07/best-practice-guide-data-center-design.pdf
locator: 官方 48 頁 PDF，SHA-256 f4db5c015154933482e84f1946dcafc297d8ad526db90d2985df35232d8ab0c2；PDF p.38（印刷 p.29）§8.1 定義 PUE 為年度 total facility energy／IT equipment energy，說明單位為 annual kWh、只衡量 supporting infrastructure efficiency；實際引用頁及前後頁 PDF pp.37–39 已逐頁渲染核對
limitation: DOE 文件提供年度能源計量方法與邊界，不提供任一 800VDC 場站的 installed capacity、critical IT capacity、冗餘拓撲、瞬時 peak power、IT 工作產出、commissioning、成本或財務結果；本文教材的 PUE 1.25 不是 DOE 建議值
independence_group: us-doe-femp
-->

<!-- research_source
source_id: S16
role: company_release
source_kind: document
publisher: NVIDIA
title: Why Scaling AI Compute Performance Requires a New Power Architecture
published_at: 2026-08-11
captured_at: 2026-08-23
accepted_at: 2026-08-23
status: active
url: https://blogs.nvidia.com/blog/800-vdc-power-architecture-ai-factory/
locator: Existing Facilities Don't Have to Wait 與 A Roadmap for Every Stage of Growth；分列 2026H2 hybrid power rack、2027 row power center 及較後期 facility-scale DC power block
limitation: arriving／expected availability 是 NVIDIA 供貨與架構路線圖，不是具名場站已安裝、commissioning、production volume、供應商收入或毛利；80+ 生態系公司也不提供個別供應深度
independence_group: nvidia
-->

<!-- research_source
source_id: S17
role: company_release
source_kind: document
publisher: NVIDIA
title: DSX Facilities Infrastructure Reference Design Overview
published_at: 2026-08-19
captured_at: 2026-08-23
accepted_at: 2026-08-23
status: active
url: https://docs.nvidia.com/dsx/facilities-infra/reference-design-overview
locator: NVIDIA DSX Facilities Infrastructure Design Guide v2.0；Grid Substation、Dry Coolers、BESS & Backup Generation、Central Utility Building 與 250 MW / 96 SU Example Site Figures
limitation: 這是 250MW-class IT load 的 sizing reference 與 campus context，不是圖示場址或任何具名客戶的 as-built 配置；實際容量與布局逐案不同，也未提供 800V production BOM、驗收、部署量或財務歸因
independence_group: nvidia
-->

<!-- research_source
source_id: S18
role: regulator_or_policy
source_kind: document
publisher: ERCOT
title: ERCOT Updates: PUC Open Meeting — Batch Zero Verification and Audit Process
published_at: 2026-08-20
captured_at: 2026-08-23
accepted_at: 2026-08-23
status: active
url: https://www.ercot.com/files/docs/2026/08/20/Batch-Zero-Verification-and-Audit-PUCT-Presentation.pdf
locator: 官方 13 頁 PDF；pp.2、5–7 的 classification／QSA／dynamic-model／energization 邊界，pp.10–12 的 verification 時程、資格要求與 supporting documents
limitation: ERCOT 特定 Batch Zero 流程不能直接外推所有電網；pause 不等於取消，約 18% 只代表 290 份 dynamic model 的首輪可接受比例、不是最終通過率；官方端點阻擋本機與 in-app browser 下載，故只依 ERCOT 官方逐頁擷取與官方索引核對，不宣稱本地 SHA 或 PDF 視覺渲染
independence_group: ercot
-->

<!-- research_source
source_id: S19
role: regulator_or_policy
source_kind: document
publisher: ERCOT
title: Data Centers Interim Charge
published_at: 2026-08-19
captured_at: 2026-08-23
accepted_at: 2026-08-23
status: active
url: https://www.ercot.com/files/docs/2026/08/19/ERCOTPanel1DataCenters.pdf
locator: 官方 5 頁 PDF；p.2 的 Batch Study 年度 MW allocation／Load Commissioning Plan，p.3 的 2026-07-28 preliminary Batch Zero eligibility 與 final-determination note
limitation: 約 205GW 是 Large Load 依既有研究取得的 preliminary eligibility，不是只屬 data center、不是 final inclusion、allocated／authorized／energized capacity、IT load 或供應商 TAM；與 S18 同屬 ERCOT 制度消息鏈，官方端點阻擋本機與 in-app browser 下載，故不宣稱本地 SHA 或 PDF 視覺渲染
independence_group: ercot
-->

<!-- research_source
source_id: S20
role: regulator_or_policy
source_kind: living_index
publisher: ERCOT
title: Large Load Integration
published_at:
captured_at: 2026-08-23
accepted_at: 2026-08-23
status: active
url: https://www.ercot.com/services/rq/large-load-integration
locator: 2026-08-23 的大型負載整合流程、Batch Zero 表單與後續文件重查入口
limitation: 持續更新入口只供發現後續 classification、LCP、QSA、energization 與 meter 證據；頁面存在本身不證明任何專案推進或容量實現
independence_group: ercot
-->

<!-- research_claim
claim_id: C1
label: verified
status: active
claim: NVIDIA 仍把 1MW 以上機櫃與 800VDC full-scale production 錨定於 2027 Kyber 世代
supporting_source_ids: S1
contrary_source_ids:
as_of: 2026-07-31
basis: NVIDIA 更新後的技術文章直接提供架構定位與量產時鐘
boundary: 這是平台商路線圖，不是已完成的客戶驗收、部署量或營收
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C2
label: verified
status: active
claim: 台達電已展示 800VDC power rack、BBU 與 CDU 系統規格
supporting_source_ids: S3
contrary_source_ids:
as_of: 2026-03-16
basis: 公司官方展示公告列出系統與功率規格
boundary: 證實的是展示內容，不代表客戶訂單、量產、利用率或財務貢獻
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C3
label: verified
status: active
claim: 光寶科表示 50V power rack 已量產、110kW power shelf 已出貨，而 800V power rack 預計在 2026 下半年進入驗證
supporting_source_ids: S4
contrary_source_ids:
as_of: 2026-04-29
basis: 公司季度結果直接區分量產、出貨與待驗證三個產品階段
boundary: 50V 出貨不可改寫成 800V 出貨，預計驗證也不等於驗證完成
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C4
label: inference
status: superseded
claim: 2026 年較合理的基準情境是 800VDC 從參考設計與展示走向驗證的過渡期，而非全面商用年
supporting_source_ids: S1,S2,S3,S4
contrary_source_ids:
as_of: 2026-07-31
basis: 平台量產時鐘仍在 2027，供應商證據分別停在展示、過渡產品量產與 800V 驗證
boundary: 沒有全產業客戶驗收、部署數、出貨占比或供應商收入資料可估計轉換速度
verification_needed:
resolution:
correction_kind:
corrects_claim_id:
corrected_by_claim_id: C13
-->

<!-- research_claim
claim_id: C5
label: unverified
status: active
claim: 台達電、光寶科或其他台灣供應商已由 800VDC 取得可量化的大規模訂單與獲利
supporting_source_ids:
contrary_source_ids:
as_of: 2026-08-01
basis: 現有來源是架構、展示、驗證時程與未拆分的 Cloud and AIoT 營收
boundary: 不建立 800V 客戶、出貨量、收入占比、市占、毛利或朋程供應關係
verification_needed: 需平台客戶驗收與台灣公司法說或財報雙向核對產品、數量及財務貢獻
resolution:
-->

<!-- research_claim
claim_id: C6
label: verified
status: active
claim: 光寶科 2026 年 6 月 Cloud and AIoT 營收年增逾 80%、占營收 56%，成長驅動包含高階伺服器電源與 BBU
supporting_source_ids: S5
contrary_source_ids:
as_of: 2026-07-09
basis: S5 直接揭露事業占比、年增幅與高階資料中心伺服器電源及 BBU 需求背景
boundary: 公司沒有把 Cloud and AIoT 增量拆為 800V 產品收入，不能以此證明 800V 已出貨或貢獻獲利
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C7
label: verified
status: active
claim: OCP 將資料中心 LVDC 轉換拆為三個設施階段：先由 DC 供應 IT racks 與選配 cooling，再擴到完整 IT module，最後才是資料中心所有設備的 full DC distribution
supporting_source_ids: S7
contrary_source_ids:
as_of: 2026-03-30
basis: S7 pp.20–26 逐段定義 Stage 1、Stage 2 與 Stage 3 的供電邊界
boundary: 這是架構方法，不代表任一資料中心已走完三階段，也不規定所有業者必須選相同 isolation、SST 或 AC／DC 混合路徑
verification_needed:
resolution:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
-->

<!-- research_claim
claim_id: C8
label: verified
status: active
claim: OCP 指出 DC distribution 不能沿用 UPS maintenance bypass 的既有做法，需在 power block 或 distribution 層補 redundancy；長距離配電還要處理 line inductance 與 AI cyclic load 對介面的影響
supporting_source_ids: S7
contrary_source_ids:
as_of: 2026-03-30
basis: S7 p.26 的 redundancy 段落與 p.48 的 interoperable voltage band proposal 直接列出兩類系統約束
boundary: 白皮書沒有提供共同 production design、故障率、維修時間或已通過的跨廠 voltage band 實績
verification_needed:
resolution:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
-->

<!-- research_claim
claim_id: C9
label: verified
status: active
claim: UL Solutions 與 OCP 已啟動高壓 DC 的 codes and standards gap analysis，範圍包含 switchgear、panelboards、busbars、cables 與 overcurrent protection，並把 standards revision、workforce training 與 commissioning practices 列為規模部署前置工作
supporting_source_ids: S8
contrary_source_ids:
as_of: 2026-01-13
basis: S8 直接說明 workstream、受影響 component／system 類別與待建立的實務能力
boundary: 啟動工作不等於缺口已關閉、標準已修訂、地方主管機關已核准或現場人員已完成訓練
verification_needed:
resolution:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
-->

<!-- research_claim
claim_id: C10
label: verified
status: active
claim: NVIDIA 的 BESS 指引要求 partner-run tests、submission evidence 與 owner review，且明示通過 BESS qualification 不代表 site-level stability
supporting_source_ids: S9
contrary_source_ids:
as_of: 2026-05-28
basis: S9 的 qualification workflow、submission expectation 與 boundary note 直接區分子系統資格和場站整合
boundary: BESS 是相鄰子系統範例；不能把其測試表直接冒充 800VDC power rack、BBU、配電或整座資料中心的共同驗收規格
verification_needed:
resolution:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
-->

<!-- research_claim
claim_id: C11
label: verified
status: active
claim: 台達電與 X LABS 於 2026-07-14 簽署 MOU，框架包含預期部署 100MW 台達 SST，並把 SST 與 800VDC 描述為 grid-to-rack 能力
supporting_source_ids: S11
contrary_source_ids:
as_of: 2026-07-14
basis: S11 的標題、MOU 條款描述與 expected deployment 段落直接支持合作階段與公司規劃量
boundary: MOU 與 expected deployment 不等於具約束力訂單、已完成 deployment、800VDC rack 驗收、100MW 已出貨或台達已認列收入／毛利；100MW 為單一公告目標，無抽樣 SE
verification_needed:
resolution:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
-->

<!-- research_claim
claim_id: C12
label: verified
status: active
claim: onsemi 於 2026-07-14 將 SST 定位為 early commercialization，並描述 hyperscaler 與 infrastructure providers 正在評估 later-this-decade 的 800V HVDC 轉換
supporting_source_ids: S10
contrary_source_ids:
as_of: 2026-07-14
basis: S10 Key Takeaways 直接使用 early commercialization、evaluate 與 later this decade 的階段語言
boundary: 這是供應商產業觀察與產品定位，不是全市場採用率、具名客戶 qualification、production deployment 或收入證據
verification_needed:
resolution:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
-->

<!-- research_claim
claim_id: C13
label: inference
status: active
claim: 800VDC 的 execution readiness 應拆成架構時鐘、設施邊界、介面與冗餘、安全標準、子系統資格、場站驗收、量產與財務七關；2026 的證據已從展示前進到標準工作、資格框架與規劃部署，但仍不足以改寫成 full-scale 商用年
supporting_source_ids: S1,S2,S7,S8,S9,S10,S11
contrary_source_ids:
as_of: 2026-08-12
basis: correction_of:C4；NVIDIA 提供 2027 平台時鐘，OCP／UL 拆出設施與標準缺口，NVIDIA BESS 顯示子系統與場站邊界，onsemi 與台達資料把商業階段分別停在 early commercialization 與 MOU planned deployment
boundary: 七關是研究端的證據分類，不是任何一家機構發布的單一認證流程；沒有完成場站 commissioning、客戶 acceptance、production volume、收入與毛利分母可估計轉換速度
verification_needed:
resolution:
correction_kind: supersedes
corrects_claim_id: C4
corrected_by_claim_id:
-->

<!-- research_claim
claim_id: C14
label: verified
status: active
claim: OCP Open Data center Spec v0.5.0 的同一 power-architecture 表把 4 路獨立 UPS 支援的 3+1 與另一欄 2N connection 分開，並分別列出每列最低 750kW／1MW 及資料廳最低約 6MW／12MW 的設計數值
supporting_source_ids: S14
contrary_source_ids:
as_of: 2026-02-25
basis: S14 PDF p.9 的表格逐欄直接列出 feed redundancy、row-level power、facility-to-load architecture 與 minimum data-hall power
boundary: 這只證實一份 OCP 設計文件中的兩欄條件與數值，不定義所有場站的 N、N+1、3+1 或 2N，也不能從 12MW headline 判定 installed、fault-tolerant critical、實際 IT 負載、能源或已部署容量
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C15
label: verified
status: active
claim: DOE FEMP 2024 指南把 PUE 定義為資料中心年度 total facility energy 除以年度 IT equipment energy，使用 annual kWh，並明示 PUE 只描述 supporting infrastructure efficiency、不是整座資料中心的 overall efficiency
supporting_source_ids: S15
contrary_source_ids:
as_of: 2024-07-26
basis: S15 PDF p.38（印刷 p.29）§8.1 直接給出公式、年度量測理由與適用邊界
boundary: 年度能源比不能單獨推出瞬時 facility input、peak demand、installed capacity、critical IT capacity、N+1／2N 拓撲、IT 工作效率或商業利用率；不同 meter boundary 與期間的 PUE 也不能直接比較
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C16
label: inference
status: active
claim: 場站容量判讀應把 installed／nameplate capacity、設計故障後仍可承載的 critical IT capacity、實際 IT load，以及期間 facility／IT energy 與 PUE 分成四本帳；本文固定 200kW 模組時，假想 5+1 N+1 的 installed／critical 為 1.2／1.0MW，假想雙完整路徑 2N 為 2.0／1.0MW，同為 0.8MW 期間平均 IT load 時 critical utilization 都是 80%，但 installed utilization 分別為 66.7%／40%；另以 365 天 IT energy 7,008MWh、facility energy 8,760MWh 得 PUE 1.25 與 supporting energy 1,752MWh，直接用 installed÷PUE 卻得到 0.96／1.60MW，兩者都不是 1.0MW critical capacity
supporting_source_ids: S7,S14,S15
contrary_source_ids:
as_of: 2026-08-14
basis: S7／S14 顯示 facility transition 與 redundancy 必須連同特定 topology／design basis 閱讀，S15 固定年度能源分子分母；Python Fraction 與獨立 awk 均重算容量、兩種 utilization、annual energy、PUE、supporting energy 及錯誤 installed÷PUE 結果
boundary: 這是 N=2 個假想冗餘設計加 N=1 個假想 365 天 meter case 的確定性教材，不是抽樣、OCP reference design、DOE benchmark 或 800VDC 場站測試；200kW、5+1、雙路 2N、0.8MW、1.25 與 8,760 小時均非標準預設，沒有 sampling SE／t、peak distribution、derating、維修併發、故障率、PUE 實測、IT work、rack、site、客戶、部署、收入或公司效果
verification_needed: 同一具名場站與版本的 single-line diagram、reference boundary、N 的負載定義、模組 rating／derating、設計故障與維修情境、installed／critical capacity、同步 IT／non-IT power trace、meter map、PUE 期間與原始能源讀數、commissioning pass／fail、可用工作量及財務共同鍵
resolution:
-->

<!-- research_claim
claim_id: C17
label: verified
status: active
claim: NVIDIA 2026-08-11 路線圖把 800VDC 部署分成三種 on-ramp：預定 2026H2 可裝入既有 AC 設施、在列內送 800V 到運算機櫃的 hybrid power rack；預期 2027 提供、以 overhead 800V busway 支援最高 2MW／row 的 row power center；以及未給明確供貨日、面向未來新設施的 facility-scale DC power block
supporting_source_ids: S16
contrary_source_ids:
as_of: 2026-08-23
basis: S16 的 Existing Facilities 與 Roadmap 兩節直接分開三種設施邊界與時間語言
boundary: 2026H2 與 2027 都是 NVIDIA 的 arriving／expected availability，不是已部署或穩定量產觀測；2MW／row 是 up to 設計能力、N＝1 條公司路線圖，沒有抽樣 SE／t、具名客戶、commissioning、出貨分母或財務貢獻
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C18
label: verified
status: active
claim: NVIDIA DSX Facilities Infrastructure Design Guide v2.0 的參考園區仍同時使用 100kV 以上 utility input、34.5kV campus backbone、4.16kV chiller bus 與 480V pumps／coolers／controls，並要求 BESS 適用性與容量逐案評估
supporting_source_ids: S17
contrary_source_ids:
as_of: 2026-08-23
basis: S17 的 Grid Substation、Dry Coolers、BESS 與 Central Utility Building 欄位直接列出各責任域及電壓
boundary: 這只證實一份 NVIDIA sizing reference 的多電壓設施樹，不是 as-built 場站、跨市場採用率或未來 native 800V 設施的唯一拓撲；100kV+、34.5kV、4.16kV、480V 是同一參考設計的確定性欄位，沒有抽樣 SE／t
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C19
label: inference
status: active
claim: 判讀「800V 已採用」時至少要同時記錄 conversion boundary 與 deployment boundary；現有證據只足以分開既有 AC 建築中的列內 800V、整列 800V busway 與更後期 facility-scale DC power block，不能用單一採用年份或單一 800V 標籤代表整座園區所有設備都已轉為 800V
supporting_source_ids: S7,S16,S17
contrary_source_ids:
as_of: 2026-08-23
basis: S16 把三種 on-ramp 分開，S17 顯示現行 DSX 參考園區仍是多電壓責任域，S7 又把 LVDC facility transition 拆成三種改動範圍
boundary: 這是研究端跨 NVIDIA 與 OCP 架構文件建立的分類，不是標準定義、採用率統計或場站驗收；S16／S17 同屬 NVIDIA 消息鏈，仍缺具名 as-built 場站、production volume、客戶 acceptance 與公司財務共同鍵
verification_needed: 同一具名場站版本的 grid-to-rack single-line、AC／DC conversion boundary、各電壓域、實際部署日、commissioning、運行分母及供應商出貨財務
resolution:
-->

<!-- research_claim
claim_id: C20
label: verified
status: active
claim: ERCOT 於 2026-08-19 報告截至 2026-07-28 約 205GW 的 Large Load 依既有研究初步具備 Batch Zero inclusion 資格，並明示仍要審查全部 application materials、之後才作 final inclusion determination
supporting_source_ids: S19
contrary_source_ids:
as_of: 2026-08-19
basis: S19 PDF p.3 的 headline、資料日期與 NOTE 直接固定 preliminary eligibility 及待完成的 final determination
boundary: 205GW 不是全為 data center，也不是已分配年度 MW、QSA、通電核准、已通電或實際 IT load；這是 ERCOT 目前申請母體的狀態 census，不是隨機樣本，沒有 sampling SE／t，也不能當成 GPU、機櫃或台灣供應商 TAM
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C21
label: verified
status: active
claim: ERCOT 說明大型負載在 applicable QSA 內是通電前置條件，但 QSA inclusion 本身不授權 energization；2026-08-03 起對 75MW 以上 data center／crypto 的通電核准暫停，等待 Batch Zero eligibility verification 完成
supporting_source_ids: S18
contrary_source_ids:
as_of: 2026-08-20
basis: S18 PDF pp.5、7 分別直接寫出 QSA prerequisite／non-authorization 與 energization pause 的適用範圍
boundary: pause 是等待核驗，不是所有專案取消；QSA 仍是實質穩定度關卡，但不能跨寫成 final classification、approval to energize、實際 meter load、資料中心完工或供應商收入
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C22
label: inference
status: active
claim: 判讀大型 AI 負載是否實現時，至少要分開保存 request、preliminary eligibility／classification、適用專案的 Batch Study 年度 MW allocation／LCP、QSA inclusion、approval to energize 與 actual metered load 六個狀態欄；Batch Study／LCP 與 QSA 依專案分類可能分支，不能把六欄冒充所有案件的固定線性流程
supporting_source_ids: S18,S19
contrary_source_ids:
as_of: 2026-08-23
basis: S19 分開 preliminary eligibility、Batch Study allocation 與 LCP，S18 又明確區分 classification、QSA prerequisite、energization approval 及尚未 energize 的負載；六欄是研究中心依兩份制度文件建立的可追溯護照
boundary: 這不是 ERCOT 發布的單一六步認證，也不能外推其他 ISO／市場；只有通電核准與後續實際 meter 才分別支持獲准取電與已實現負載，仍不能直接換算 facility／IT capacity、rack、chip、BOM、供應商收入或毛利
verification_needed: 同一具名專案與版本的 classification path、年度 LCP allocation、QSA、approval、meter 時序，再接 facility／IT boundary、PUE、架構 BOM、vendor 與財務共同鍵
resolution:
-->

<!-- research_claim
claim_id: C23
label: unverified
status: active
claim: ERCOT 約 205GW preliminary eligible Large Load 或某期 QSA scope 已可視為實際通電的 AI data-center load，並可直接換算 GPU、機櫃與台灣供應商收入
supporting_source_ids:
contrary_source_ids: S18,S19
as_of: 2026-08-23
basis: S19 明示 205GW 只到 preliminary eligibility，S18 明示 QSA inclusion 不授權通電；現有來源也沒有 facility／IT、硬體、供應商與財務共同鍵
boundary: 不把 queue、eligible、classified、allocated、QSA、authorized、metered、IT capacity 與 supplier financial attribution 混成一個 demand 數字，也不因進度未知就反向宣稱所有申請都是假的
verification_needed: 同案 final classification、LCP／allocation、QSA、approval to energize、actual meter，另需 facility-to-IT／PUE、rack／chip 架構、BOM／vendor、shipment、revenue、cost 與 margin 對帳
resolution:
-->

<!-- research_claim
claim_id: C24
label: verified
status: active
claim: ERCOT 已審查 290 份大型負載 dynamic model，約 18% 在 first review 即可接受；其餘有 deficiency notice 與相同 24 天 cure window，因此 18% 只能描述首輪接受、不能改寫為最終 Batch Zero 通過率或 82% 永久失敗率
supporting_source_ids: S18
contrary_source_ids:
as_of: 2026-08-20
basis: S18 PDF p.6 在同一頁並列 290、approximately 18% acceptable on first review 與 24-day cure standard
boundary: N=290 是當時已審查 dynamic models 的狀態母體，不是隨機專案樣本；model 也不等於 site、data center、最終 inclusion、通電或財務觀測，約數沒有原始分子且不估 sampling SE／t
verification_needed:
resolution:
-->

<!-- monitoring_item
monitor_id: T1
status: retired
claim_ids: C1,C4
metric: 800VDC 客戶驗證、資料中心部署與 2027 full-scale production 時程
source_ids: S1,S2
watch_source_ids: S6
frequency: monthly
frequency_detail: 每月平台更新與重大產品發布
next_check: 2026-08-08
trigger: NVIDIA 或客戶首次揭露通過驗收、部署機櫃數、功率規模或正式量產日期
invalidation: 若 2027 時程延後或客戶持續只採 hybrid bridge，快速全面切換假說失效
retired_at: 2026-08-12
retirement_reason: 2026-08-08 no_new_evidence 回查已保留；C4 的展示到驗證粗階梯由 C13 七關框架取代，後續由 T3 以平台與 OCP living index 接續且不改寫原檢查結果
-->

<!-- monitoring_item
monitor_id: T2
status: active
claim_ids: C2,C3,C5,C6
metric: 台灣電源供應商 800V 產品的驗證、出貨、收入占比與毛利
source_ids: S3,S4,S5
watch_source_ids: S6
frequency: quarterly
frequency_detail: 每季法說、財報與月營收後複核
next_check: 2026-10-31
trigger: 公司首次明確區分 800V 客戶驗證、量產數量及財務貢獻
invalidation: 若成長只來自 50V 或其他 Cloud and AIoT 產品，800V 個股受惠映射維持未證
-->

<!-- monitoring_item
monitor_id: T3
status: active
claim_ids: C1,C7,C8,C9,C10,C11,C12,C13
metric: 800VDC 七關中的 architecture timing、facility boundary、interoperability／redundancy、standards、subsystem qualification、site acceptance 與 production deployment
source_ids: S1,S2,S7,S8,S9,S10,S11
watch_source_ids: S12,S13
frequency: monthly
frequency_detail: 每月回查 OCP Power Distribution 與 NVIDIA 800VDC 文件；出現新 specification、qualification packet、commissioning result 或 production deployment 時提前重審
next_check: 2026-09-12
trigger: 平台或場站公開同一版本的介面、冗餘、標準符合、子系統測試、commissioning、客戶驗收、部署容量與正式量產日期
invalidation: 2027 時程延後、標準與 commissioning 缺口未關閉、MOU 未轉部署，或 50／54V hybrid bridge 長期吸收需求，則全面切換假說下修
-->

<!-- monitoring_item
monitor_id: T4
status: active
claim_ids: C20,C21,C22,C23,C24
metric: 大型負載由 request／preliminary eligibility 走到 allocation、QSA、通電核准與 actual metered load 的同案實現狀態
source_ids: S18,S19
watch_source_ids: S20
frequency: event_driven
frequency_detail: 2026-08-31 conditional classification、2026-12-10 verification report 與 2026-12-17 PUCT meeting 為已公告節點；其間 ERCOT 若發布 final classification、LCP／allocation、QSA、approval 或 meter 證據即提前回查
next_check: 2026-09-12
trigger: 同一具名專案公開 final classification path、年度 MW／LCP、QSA、approval to energize 與 actual meter 中任一新欄，並可與既有欄位用相同 project key 串接
invalidation: ERCOT 若更改 Batch Zero 分類、QSA、verification、energization pause 的適用範圍或時程，六欄護照須依新制度重畫，不能沿用舊順序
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
reason: editorial_plain_language_wave5_power_system_learning_no_conclusion_change
evidence: editorial:plain_language_wave5
-->

<!-- transition
date: 2026-08-12
from: triaged
to: triaged
reason: superseded_demo_to_validation_thesis_with_seven_gate_execution_readiness_framework
evidence: sources:S7,S8,S9,S10,S11
-->
<!-- transition
date: 2026-08-14
from: triaged
to: triaged
reason: separated_installed_critical_actual_load_and_annual_pue_ledgers_without_thesis_or_clock_refresh
evidence: sources:S7,S14,S15
-->
<!-- transition
date: 2026-08-23
from: triaged
to: triaged
reason: separated_hybrid_row_and_facility_scale_800v_onramps_without_thesis_or_clock_refresh
evidence: sources:S16,S17
-->
<!-- transition
date: 2026-08-23
from: triaged
to: triaged
reason: added_large_load_request_eligibility_qsa_energization_and_metered_load_gates_without_thesis_clock_refresh
evidence: sources:S18,S19
-->

<!-- research_source
source_id: S30
role: regulator_or_policy
source_kind: document
publisher: ERCOT
title: Batch Zero Verification Results and Study Schedule — PUC Open Meeting
published_at: 2026-12-17
captured_at: 2026-12-19
accepted_at: 2026-12-19
status: active
url: https://www.ercot.com/files/docs/2026/12/17/ERCOT_Batch_Zero_Verification_PUC_OM_2026-12-17.pdf
locator: 印刷頁3 updated classification lists、頁7 Ownership changes、頁8 study start cases 與 TSP/DSP deadline；限官方簡報可定位的文字與日程欄
limitation: 原檔直取403且未取得頁圖或離線SHA；不用圖表中的專案數、MW、比例。會議材料不是監管裁定，排程不是事後完成紀錄，也不代表公眾可讀受限模型
independence_group: ercot
-->

<!-- research_claim
claim_id: C35
label: verified
status: active
claim: ERCOT 12/17 會議簡報稱輸電服務商於12/16收到更新分類名單；整筆負載轉讓可持續辦理且新舊業主均須聲明。研究起始模型排定2027年1/15–22供市場參與者在受限區取得，1/29為輸配電服務商通報減量、撤回或負載組成變更的期限
supporting_source_ids: S30
contrary_source_ids:
as_of: 2026-12-17
basis: 依簡報頁3、7、8分列已通知的對象、業主變更程序及未來兩項排程；1/29不是業主轉讓截止日
boundary: 只核對簡報明文；不能推定任何具名案獲配年度電力、通電、選用800VDC，或監管機構已批准調整時限
verification_needed:
resolution:
-->

## 新手先讀：這篇在講什麼

### 12 月 19 日｜換了業主，電網就多了一座機房嗎？

**證實**：德州電網營運機構 ERCOT 把首批大型用電申請稱為 Batch Zero。12 月 17 日的會議簡報說，輸電服務商已收到更新的分類名單，整筆用電負載還能轉讓給新業主。明年 1 月 15–22 日排的是給市場參與者看研究模型；1 月 29 日是減量、撤回和組成變更的通報期限。[C35]

**推論**：想像同一間店換了招牌。把兩個名字各算一家，就會高估用電需求。先找能跨名單追蹤的專案編號，再看核准容量，最後才讀電表。模型用來試算電網能否承受負載，不是電費帳單。

**待驗證**：下一版名單少一筆，是撤案、改名，還是移轉？T4 要用同一案號找核准或實際用電；若改了分類規則，先重畫流程。T7 另查正式問卷修訂，不把研究時程當成新核驗結果，更不能據此替電源供應商算訂單。

### 名詞小字典

- **PSU（電源供應器）**：把輸入電源轉換成設備所需電力；額定功率不是實際出貨數量。
- **ASIC（特定用途晶片）**：針對指定任務設計的晶片；配套電源不能直接當成所有AI平台共用產品。
- **Prototype（原型）**：供測試、整合或評估的產品階段；出貨展望不等於已交付、客戶驗收或量產。

- **RFI（Request for Information，資料要求）**：電網營運方要求申請者補交資料的程序；個案有自己的截止日，收到或回覆 RFI 都不等於獲准通電。
- **800VDC**：以約 800 伏特直流電在資料中心傳送電力，目的是降低超高功率機櫃的電流、線材與轉換損耗。
- **Power rack**：集中把資料中心電力轉換、分配給多個運算機櫃的電源系統，不等於伺服器本身。
- **BBU**：電池備援單元，停電或負載突升時短暫供電，避免高功率 AI 機櫃中斷。
- **CDU（冷卻液分配單元）**：把冷卻液送往機櫃、帶走熱量的設備；展示功率不等於已有客戶大量部署。
- **GTC**：NVIDIA 舉辦的開發者與產業活動。展會公開的架構或展示規格，仍需客戶驗收與量產資料才能確認商業進度。
- **Kyber**：NVIDIA 公開路線圖中預計於 2027 導入的高功率機櫃世代；路線圖上有名稱，不等於目前已大量出貨。
- **驗證**：客戶測試產品是否符合規格與可靠度；開始驗證不等於驗證完成或已大量出貨。
- **Cloud and AIoT**：光寶科揭露的雲端運算與人工智慧物聯網營收分類；它包含多種產品，不能直接當成 800V 收入。
- **LVDC**：低壓直流配電。OCP 本文把它界定為不高於 1,500VDC 的系統範圍；名稱中的「低壓」是工程分類，不表示可以像低壓電子產品一樣徒手維修。
- **SST（固態變壓器）**：用功率半導體、磁性元件與數位控制轉換電壓的系統。它可能減少轉換級數，但仍要通過保護、冗餘、熱、控制與場站測試。
- **Interoperability（互通）**：不同供應商設備在同一電壓範圍、保護邏輯與控制契約下可共同運作；插頭接得上只是起點。
- **Redundancy（冗餘）**：某一路設備故障或維修時，其他路徑仍能維持服務。改成 DC 後，既有 UPS maintenance bypass 不一定能原樣沿用。
- **N／N+1／2N**：N 是承擔指定設計負載所需的設備或路徑；N+1 多一個指定單元，2N 則有兩套可各自承擔該負載的完整路徑。字母只在故障、維修與 reference boundary 都說清楚後才有容量意義。
- **Installed／nameplate capacity（裝置／銘牌容量）**：把已安裝設備在指定額定條件下的容量加總；它包含備援與待命路徑，不等於故障後仍可承載的 IT 負載。
- **Critical IT capacity（關鍵 IT 可承載容量）**：在明列的設計故障、維修、降額與環境條件下，場站仍承諾供給 IT 的容量；它不是把全部銘牌 MW 相加。
- **Actual IT load（實際 IT 負載）**：IT 設備在指定時刻或期間真正取用的功率。平均、峰值與百分位是不同時間口徑，不能只寫一個 MW。
- **kW／MW 與 kWh／MWh**：前者是某時刻或短窗口的功率，後者是功率隨時間累積的能源；容量比較不能把 MW 與年度 MWh 混成同一分母。
- **PUE（Power Usage Effectiveness）**：同一 meter boundary 與期間內，total facility energy 除以 IT equipment energy；年度 PUE 是能源比，不是 installed MW 的折減係數，也不是 IT 工作效率。
- **DOE FEMP**：美國能源部 Federal Energy Management Program；本文引用其資料中心節能設計指南來固定 PUE 的年度能源口徑，不把政府指南當成 800V 場站驗收。
- **Open Data center Spec v0.5.0**：OCP 的 Next-Generation ML Infrastructure Design Principles 文件版本；本文只引用 p.9 的特定設計表，版本號不表示所有資料中心都採同一拓撲。
- **Sampling SE／t**：用來表達抽樣點估計誤差與相對零值強度的統計量；本文是假想拓撲的確定性算術，沒有可估的抽樣 SE 或 t 值。
- **Commissioning（場站試運轉／驗收）**：設備安裝完成後，以實際接線、控制、保護、負載與異常情境確認整個場站可安全運作。
- **AHJ（主管機關）**：對當地電氣、消防與建築安全具有核准權的機關或人員；平台商的技術資格不能取代 AHJ 核准。
- **MOU（合作備忘錄）**：記錄合作方向與預期範圍，通常比產品展示更接近商業執行，但仍不等於具約束力訂單、完成部署或收入。
- **BESS（電池儲能系統）**：位在場站或電網端、由電池、雙向轉換、控制與保護組成的儲能資產；它與機櫃內 BBU 的位置、時間尺度和驗收邊界不同。
- **Stage（階段）**：OCP 用來區分資料中心哪些區域改採直流的架構範圍，不是產品認證分數。
- **HVDC（高壓直流）**：在本文指約 800V 的直流配電架構；不同機構的電壓分類語境可能不同，不能只看縮寫判定適用標準。
- **DSX**：NVIDIA 用來串接運算、電力、冷卻與場站設計的參考架構；它提供規劃共同語言，不等於圖中的場站已實際建成。
- **Facilities（設施）**：本文指建築與園區層的電力、冷卻、備援及控制，不是單一 power rack 或伺服器產品。
- **v1.0／v2.0（文件版本）**：表示文件已形成可引用的版本基線；版本變大不代表涵蓋所有子系統，也不代表任何產品或場站已通過要求。
- **ERCOT**：管理德州主要電網可靠度與市場運作的獨立系統營運機構；本文只把其大型負載流程當成一個具體案例，不視為全球共通規則。
- **Large Load（大型負載）**：ERCOT 在 Batch Zero 語境中指 75MW 以上負載；它可以涵蓋資料中心、加密貨幣設施或其他大型用電者，不能把總數全標成 AI data center。
- **Batch Zero**：ERCOT 依 PGRR 145 對符合條件的大型負載進行的一次性過渡研究；初步具備 inclusion 資格不等於最後納入、分到容量或獲准通電。
- **Batch Study**：把一批大型負載放在共同電網限制下研究，產出逐案逐年的 MW allocation、財務承諾與輸電升級方案；是否適用及路徑取決於專案分類。
- **QSA（Quarterly Stability Assessment）**：檢查新發電與大型負載加入後電網是否穩定的季度評估。大型負載需進入適用 QSA 才能通電，但進入 QSA 本身仍不是通電許可。
- **LCP（Load Commissioning Plan）**：把 Batch Study 對特定專案的逐年 MW allocation 正式化的負載投運計畫；它仍不是實際 meter 讀值。
- **Approval to energize（通電核准）**：電網營運端允許專案開始取電的獨立狀態；排隊、初步資格、LCP 或 QSA 都不能代替它。
- **Actual metered load（實際計量負載）**：專案通電後在指定 meter、時刻或期間真正取用的電力；它仍不等於 IT 負載，還要扣回 facility boundary 與 PUE 等口徑。

### 三句話抓重點

- NVIDIA 仍把 800VDC full-scale production 放在 2027；OCP 則把設施轉換拆成三階段，說明「支援 800V」不是一個單點開關。
- 德州電網營運商 ERCOT 12/17 列明核驗報告已在 12/10 提交。這不等於機房送電，更不證明它使用 800 V 直流供電。[S30]
- 真正需要等待的是同一場站的介面、冗餘、安全、commissioning、客戶驗收與 production volume，再由供應商文件對上收入與毛利。

### 為什麼重要

800VDC 可能改變資料中心從配電、電源轉換到備援與散熱的價值分配，但它同時跨越設施端、機櫃端、地方法規與維修流程。若只看某顆元件或某次展示，會漏掉「設備各自可用、接在一起卻不穩」的系統風險，也容易把 2027 的架構方向提前當成 2026 的訂單與獲利。

### 接下來怎麼追

- 追 OCP 是否把白皮書推進成固定版本的 voltage band、interoperability、redundancy、protection 與 commissioning 契約。
- 追同一大型負載專案是否從 request／preliminary eligibility 前進到 LCP／allocation、QSA、approval to energize 與 actual meter，而不是只加總 queue headline。
- 先查 2027 年 1 月研究模型和負載變更，再以同一場址核對接電與機櫃驗收。若專案撤回，就移出部署清單。[S30]
- 追具名場站是否把 installed／critical／actual load 與年度 PUE 分成四本帳，公開 single-line、失效假設、同步功率序列與 meter boundary。
- 追平台或客戶是否公布同一場站的子系統資格、現場驗收、部署容量、故障／維修結果與正式量產日期。
- 追台達電的 MOU 是否轉為實際部署與出貨，並追光寶科是否揭露 800V 驗證結果；兩家公司都要再對上收入與毛利分母。

### 想一想

- 一個 BESS 或 power rack 通過自己的測試，為什麼仍不能證明整座資料中心穩定？
- 為什麼 205GW 的 preliminary eligible Large Load 不能直接除以單櫃 MW，換算成 GPU、機櫃或供應商營收？
- 若 50V 過渡產品持續成長，但互通標準或地方 commissioning 延後，供應商短期收入與長期技術方向可能如何分化？
- MOU 從「規劃 100MW」走到「已交付 100MW」，中間至少還缺哪些可核對文件？
- 問卷的 N/A 是不適用、還沒決定，還是在等第三方？如果原因不同，能否一律當成沒有需求？

## 12月12日補充：報告發布、送樣與客戶驗收分開

**證實**：[ERCOT 12/10正式通知](https://www.ercot.com/services/comm/mkt_notices/M-A121026-01)
說明Batch Zero資格核驗與資料中心社區影響兩份報告已發布。這補足T7的「正式報告公布」
分支；不是T4要求的具名專案通電或電表紀錄。通知另預期12/14前完成個別結果通知，
並安排12/17會議說明；這些是當時的程序時程，尚非每個案已完成通知。

本輪只採通知的發布與程序內容：報告PDF直接取件被拒，沒有採用其中統計、重建表格或
宣稱已完成原PDF圖核。12/18回查公開結果及會議文件，不進受限制區域。

**證實的是管理層當時說法**：光寶在[10/30法說逐字稿第5–6頁](https://www.liteon.com/upload/media/ir/conference/2026/Presentation/2301-TW_Transcript_2026-10-30.pdf)
稱首批800V樣品已於8月底寄出，11月第二批當時仍是預計；第一批對應產品資格，第二批
對應系統整合資格。2027第一季出貨仍以驗證通過與客戶部署為條件，不因現在已到12月
就把當時預期改寫成第二批已完成或客戶已驗收。

新手可以用三張收據理解：**送樣**證明樣品寄出，**資格驗證**檢查產品或系統是否符合
要求，**客戶驗收**才是具名配置被買方接受；後面還有交貨及收入。本文取得的是公司託管
逐字稿、不是買方驗收單，也未聽原始音訊。這份10月文件是本輪新取得的舊證據，不是12月新事件。

想一想：報告發布是否表示每個專案都合格？產品通過測試是否等於整座機房可用？
如果只有「預計下季出貨」，還缺哪一份客戶文件？接下來追同型號、同版本、同場址的
驗收與部署，再問收入，不把電源產品放進同一籃子推受惠。

## 先用七關看懂：800VDC 何時才算真的走到量產

這七關是研究中心把多份一手文件合併後建立的證據分類，不是 NVIDIA、OCP 或 UL 發布的一套
單一認證。每關都回答不同問題，也不能用後一關的宣傳語倒推前一關已完成。

| 關卡 | 要回答的問題 | 目前可見證據 | 還缺什麼才前進 |
|---|---|---|---|
| 1. 架構與時鐘 | 為何要從 50／54V 走向高壓 DC，平台何時需要它？ | NVIDIA 把 1MW 以上 rack 與 2027 Kyber／full-scale production 連在一起 | 固定平台版本、production date 與實際部署分母 |
| 2. 設施轉換邊界 | 只改 IT rack、連 cooling 一起改，還是整座場站改 DC？ | OCP 定義 Stage 1、2、3；NVIDIA 提供 hybrid AC／800V bridge | 具名場站選定的 stage、isolation、SST／converter 與責任邊界 |
| 3. 介面、冗餘與維修 | 長距離配電、負載擺動、故障與維修時如何保持服務？ | OCP 指出 line inductance、cyclic AI load 與 maintenance bypass 替代問題 | 固定 voltage band、fault matrix、redundancy topology、維修程序及通過結果 |
| 4. 安全、標準與人員 | 設備如何符合地方電氣／消防要求，誰能安全施工與維修？ | UL／OCP 已啟動 codes and standards gap analysis、training 與 commissioning 工作 | 新版標準、AHJ 採納、訓練資格、現場安全測試與核准紀錄 |
| 5. 子系統資格 | BESS、power rack、BBU、保護與控制是否各自按固定邊界通過？ | NVIDIA BESS v1.0 示範 evidence packet、test、owner review 與明確排除範圍 | 800V 各子系統的固定版本、原始測試、pass／fail、變更控制與多來源重現 |
| 6. 場站 commissioning 與客戶驗收 | 子系統接在一起後，實際負載、保護、控制與公用電網是否仍穩定？ | 台達已有展示，台達／X LABS 又進入 MOU 規劃部署 | as-built 模型、現場全負載／故障測試、客戶 acceptance、運行時數與缺陷處置 |
| 7. 量產與財務歸因 | 規劃如何變成可重複交付、production volume 與供應商損益？ | 光寶 50V 已量產但 800V 原定 2026H2 驗證；台達 MOU 規劃量仍未交付 | 具名產品、出貨期間／數量、收入、成本、毛利與現金流的買賣雙向對帳 |

## 8 月新路線圖：同樣叫 800V，邊界其實分三層

先問「800V 從哪裡開始、到哪裡結束」，會比只問採用年份更接近真實工程。NVIDIA 8 月 11 日
把路徑拆成三個 on-ramp；8 月 19 日 DSX v2.0 的參考園區又顯示，AI 工廠上游電力與冷卻仍由
多個電壓域共同工作。兩份資料應這樣合讀，而不是把三個時間點壓成一次全場切換：

| 路徑／證據 | 800V 的實際邊界 | 時間語言 | 能證明什麼 | 仍不能證明什麼 |
|---|---|---|---|---|
| Hybrid 800V power rack | 既有建築維持 AC；在列內轉成 800V 送到運算機櫃 | 預定 2026H2 arriving | 既有機房有不改建築電力系統的升級入口 | 已安裝、通過 commissioning、穩定量產或供應商獲利 |
| Row power center | 以 overhead 800V busway 供應完整機櫃列，公告能力最高 2MW／row | 預期 2027 availability | 800V 邊界可由單一 power rack 擴到整列 | 整座園區、冷卻與所有輔助設備都改成 800V |
| Facility-scale DC power block | 從 grid 端直接轉成 800V，供新設施採更原生的 DC 架構 | 定位為 decade ahead，未給供貨日 | 平台商已畫出更後期的設施級方向 | 已有具名 as-built 場站、production volume 或客戶驗收 |
| DSX v2.0 參考園區 | utility input 100kV+、campus backbone 34.5kV、chiller 4.16kV、pumps／coolers／controls 480V | 2026-08-19 參考設計 | 一座 AI 工廠可以同時保留多個電壓與責任域 | 未來 native 800V 設施只能照此拓撲，或圖中容量已實際部署 |

因此，多方可以說 2026 的 hybrid 入口降低既有機房導入摩擦、2027 又有擴到整列的路徑；空方
也可以說分階段導入延長 AC 資產壽命，設施級 DC 仍沒有明確供貨日。兩方都不能跳到「整座 AI
工廠已全面 800V」或「台灣供應商已認列獲利」。下一份真正會改變判讀的證據，必須把同一具名
場站的 single-line、conversion boundary、各電壓域、commissioning、運行分母與供應商出貨財務
用同一版本鍵對起來。

## 為何值得持續追

真正的研究問題不是「800V 比 54V 新」，而是架構、場站與公司三種時鐘何時對齊。NVIDIA
7 月 31 日更新技術文章後，仍把 1MW 以上機櫃與 full-scale production 錨定在 2027 Kyber；
OCP 3 月白皮書則顯示 voltage band、redundancy、standardization 與 commissioning 還在共同
建模。7 月的新證據把台達從純展示推到 MOU planned deployment，把 SST 描述為 early
commercialization，但都沒有穿過第 6、7 關。因此 2026 仍較像 execution readiness 過渡年，
不是已全面商用的證據。

## 證據現在落在哪一關

| 層級 | 一手來源明講的事實 | 不能外推的結論 |
|---|---|---|
| 架構路線圖 | NVIDIA 表示 800VDC 用來支援 1MW 以上機櫃，full-scale production 將與 2027 Kyber 同步；頁面於 2026-07-31 更新合作夥伴與命名 | 2026 已大規模建置、效率／TCO 目標已由客戶實績驗證 |
| 設施過渡 | NVIDIA 2026 GTC Taipei 說明 hybrid AC／800V bridge；OCP 又分成只供 IT rack、IT module 連 cooling、以及 full DC facility 三階段 | 所有資料中心會一次由 50／54V 切換為 800V，或三階段有固定唯一順序 |
| 介面與冗餘 | OCP 指出 DC maintenance bypass、power-block redundancy、長距離 line inductance 與 cyclic AI load 都要重新處理 | 已有共同 production voltage band、故障選擇性、維修程序或 field reliability |
| 安全與核准 | UL／OCP workstream 盤點 switchgear、panelboard、busbar、cable 與 overcurrent protection 的標準缺口，並要求 training／commissioning | 標準修訂完成、全球法規一致、AHJ 已核准任何具名場站 |
| 子系統資格 | NVIDIA BESS v1.0 要求 partner-run tests、submission evidence 與 owner review，並明示通過不等於 site stability | BESS 規範就是整套 800VDC rack／facility 的共同資格，或任一具名場站已通過 |
| 系統展示 | 台達電在 GTC 展示 660kW power rack、480kW BBU 與 2.4MW CDU；98% 等數字是公司展示規格 | 客戶訂單、量產數量、利用率、收入或毛利 |
| 規劃部署 | 台達與 X LABS 簽署 MOU，公告的框架包含預期部署 100MW SST，並把 SST／800VDC 連到 grid-to-rack | 100MW 已成為具約束力訂單、已交付、通過 800V rack 驗收或認列財務；100MW 是單一公司規劃值，無抽樣 SE |
| 公司產品節點 | 光寶科 4 月表示 50V power rack 已量產、110kW power shelf 已出貨；800V power rack 預計 2026H2 進入驗證 | 把 50V 出貨改寫成 800V 出貨，或把驗證改寫成量產 |
| 需求背景 | 光寶科 7 月公告 6 月 Cloud & AIoT 營收年增逾 80%、占營收 56%，驅動力包含高階伺服器電源與 BBU | 該增量由 800V 產品貢獻；公司未作此拆分 |

## OCP 的三階段不是「成熟度排名」，而是改動範圍

- **Stage 1：DC 先供 IT racks。** 其他設備仍可使用 AC，cooling 是否一起轉換也是選項；最接近現有設施的漸進式改法。
- **Stage 2：整個 IT module 使用 DC。** 除 IT racks 外，CDU 與網路等模組也納入，但建築基礎設施仍跑 AC。
- **Stage 3：資料中心全面 LVDC。** 從中壓端到全部設備都改用 DC，是改動最廣的終局架構。

這三段描述「哪裡改成 DC」，不是「產品已通過第幾級認證」。同一 Stage 1 仍可能因 isolation
位置、電壓範圍、保護、能量儲存或維修程序不同而需要重新驗收；Stage 3 也不天然比 hybrid
方案更適合每一座既有場站。

## 申請的 GW 不是已通電的 GW：先拆 ERCOT 六個狀態欄

800V 七關回答「電力進入場站後，架構、設備與商業交付是否成熟」；在它們之前，還有一個更
上游的問題：這座大型負載到底有沒有從電網端取得可實現的容量。以下六欄是研究中心用 ERCOT
Batch Zero 案例建立的**併網實現護照**，不是第八個 800V 技術關卡，也不是 ERCOT 發布的六步
認證。不同 classification path 可能讓 Batch Study／LCP 與 QSA 分支，不能硬畫成每案都按同一
順序通過的直線。

ERCOT 8 月 19 日文件寫的是：截至 7 月 28 日，約 205GW 的 **Large Load** 依既有研究初步具備
Batch Zero inclusion 資格；同一頁也明示仍要審查全部申請材料，之後才決定哪些負載最後納入。
[S19] 因此這不是「205GW 資料中心已獲准通電」，更不是 205GW IT load。母體還包含不同類型
Large Load，且 eligible、included、allocated、authorized 與 metered 各是不同狀態。

| 六個獨立狀態欄 | 它真正回答什麼 | 至少要保存什麼 | 不能冒充什麼 |
|---|---|---|---|
| 1. Request | 開發商向電網提出多少負載需求？ | project key、地點、MW、提出日、重複／替代申請關係 | 已有可用電力、已下硬體訂單 |
| 2. Preliminary eligibility／classification | 既有研究、dynamic model 與規則是否讓專案取得初步資格；最後被分為哪條處理路徑？ | 規則版本、base／studied／not qualified、conditional／final、爭議與補件 | final inclusion、年度容量或通電 |
| 3. Batch Study allocation／LCP（適用案型） | 可靠度約束下，專案在哪一年可取得多少 MW？ | 2028–2032 等逐年 MW、LCP 版本、成本／財務承諾、輸電升級依賴 | QSA、通電核准或實際用電 |
| 4. QSA inclusion（適用案型／季度） | 該季度把負載加入模型後，電網穩定度是否可接受？ | QSA 日期、專案／MW、模型版本、限制與待辦 | approval to energize；ERCOT 明說不能單靠 QSA 授權 |
| 5. Approval to energize | 電網營運端是否正式允許專案開始取電？ | 核准機關、日期、條件、初始上限、telemetry／model 狀態 | 已達公告 MW、穩定營運或 IT 容量 |
| 6. Actual metered load | 通電後真正取用多少電？ | meter ID／boundary、時間序列、平均／峰值／percentile、缺值與限制 | facility 內的 IT load、rack／GPU 數、BOM 或供應商財務 |

### 9/9 核驗已開始：每個案子的補件期限各自計時

**收到資料要求，代表進入查核，不代表已通電。** ERCOT 9/9 公告已開始對多數有條件
列入 Batch Zero 的大型負載發出資料要求（RFI），其餘會持續發到月底。每案的輸電業者、
用電申請人及適用的配電業者，要各自提交負責的答案、附件與公證聲明。[S21]

**期限從每案發出日算，不是從新聞日一起倒數。** 初次完整回覆限發出後 10 個工作日；
用電申請人可以申請最多 5 個工作日延長，但不是自動取得 15 日。追加問題另訂期限。
未及時完整回覆或未滿足核驗要求，會被排除；完成核驗才有納入資格。[S21]

**下一步追案件結果，不把行政進展換算成容量。** 想一想：你讀到的日期是公告日、該案
收件日，還是核驗結果日？先取得同案 RFI 發出日與結果，再接前述分類、配額、QSA、
通電許可和電表。這份新公告沒有提供具名專案已通電或已採用 800V 的證據；C13 與舊圖譜
的到期狀態不因此延後。

### 11/5 補件更新：空白答案不只有一種意思

**證實：核驗前進到第二輪，但不是個案已通過。** ERCOT 11/5 的
[核驗更新](https://www.ercot.com/files/docs/2026/11/05/ERCOT-Verification-RFI-Update.pdf)
第 2 頁說明正在核對第一輪資料並發出針對性的追加問題，第二輪回覆期限為 5 個工作日；
希望在 11 月完成核驗，以便 12/10 提交報告。這不是把 9 月第一輪的 10 日規則改成 5 日，
也不是所有案件從公告日同時起算。[S24；C30]

**證實：N/A 不一定是「不適用」。** 同日的
[社區影響初步摘要](https://www.ercot.com/files/docs/2026/11/05/Community-Impact-RFI-PUC-Update.pdf)
第 4–6 頁區分：設計不適用、專案還沒走到決策階段、決策取決於尚未選定或簽約的第三方，
以及其他原因；其中也指出多個專案尚未決定最終冷卻配置。文件明示仍屬初步結果，
分析未完成，最終報告目標也是 12/10。[S25；C31]

**推論：讀缺值要先問原因，再判斷能否估需求。** 「尚未決定」不是零需求，卻也不能填入
某家冷卻或電源廠的訂單。想一想：一座申請中的資料中心尚未選定設備，什麼新文件才能把
架構需求連到具名型號？先等設計、供應商與驗收資料對得上，不用問卷空白替公司畫受惠線。

**待驗證：同一專案後續結果。** 台灣 12/11 是下一個報告補查日，不是通電承諾日。
兩份簡報都未讓本輪取得可串接的具名專案分類、配額、QSA、通電核准或電表新欄位；
T4 的原條件、C13 主命題與舊部署線的證據期限維持不變。

### QSA 是必要條件，不是通電許可

ERCOT 8 月 20 日簡報一方面說，大型負載必須進入適用的 QSA 才能 energize；另一方面又逐字
劃清「進入 QSA 本身不授權通電」。同一份簡報也把 8 月 3 日起對 75MW 以上 data center／crypto
的通電核准暫停，限定為等待 Batch Zero eligibility verification 完成。[S18] 這兩句必須一起讀：
QSA 不是沒意義的 paperwork，它是電網穩定度的必要關卡；但把 QSA 名單改寫成「已通電專案」
仍然跨掉了獨立核准欄。反過來，pause 也只是待核驗，不等於所有專案已取消。

資格核驗看的也不只是開發商填一個 MW。ERCOT 列出的材料可包含 CIAC／financial security、
long-lead equipment、notice to proceed、end-use customer confirmation、site approvals、具約束力的
總包與變電站承包合約、site control，部分案件還可能做 site inspection。[S18] 這些證據能提高專案
「正在執行」的可信度，但仍要回到 final classification、適用的 allocation／QSA、通電核准與 meter。

### 18% 是首輪接受，不是最終通過率

ERCOT 同頁報告已審查 290 份大型負載 dynamic model，其中約 18% 在 **first review** 即可接受；
若有 deficiency，開發商仍有相同 24 天 cure window。[S18] 正確標題只能寫「首輪模型接受率約
18%」。不能把其餘部分寫成永久失敗，也不能把 18% 寫成 final Batch Zero inclusion、專案通電率
或資料中心完工率；一個 model 也不必然等於一座 site。

這是 N=290 份當時已審查模型的狀態母體，不是從全球資料中心隨機抽樣；18% 又是近似值、沒有
原始分子，因此不另估 sampling SE／t。兩份固定來源都是 ERCOT 同一制度消息鏈，不是兩個獨立
市場案例。具名專案從 final classification 一路到 actual meter、IT boundary、硬體 BOM 與供應商
財務的完整共同觀測仍為 N=0。

### 多空小作文要共用六欄併網實現護照

**多方可以寫到哪裡：** raw request 若進一步通過文件核驗，並能在同一 project key 下看到 final
classification、適用的逐年 LCP allocation／QSA、通電核准，最後出現持續的 actual meter，需求就
比單純 queue 更接近可交付。若 site control、長交期設備、NTP、end-use customer、承包合約與
financial security 也能雙向核對，專案執行可信度會再提高。

**空方可以寫到哪裡：** preliminary eligible 母體仍可能因材料、模型、分類、可靠度、輸電工程、
財務承諾或時程而縮減與遞延；沒有 approval 與 meter，就不能把 205GW 當成已實現負載。但證據
不足也不等於能宣稱所有申請都是重複、虛假或終將取消；那同樣需要逐案 project key 與處置結果。

**共同裁決點：** 先逐欄保存狀態與日期，再用同案 ID 去重；只有通電核准可支持「獲准取電」，
actual meter 才支持「已實現電網負載」。要從 meter 再走到 800V、IT capacity、rack／chip 與台灣
供應商收入，還要補 facility-to-IT boundary／PUE、架構版本、BOM／vendor、shipment、revenue、
cost 與 margin。任何一個 headline GW 都不能跳完這兩段橋。

## 同樣寫 1MW，為什麼 installed、critical、actual 與 PUE 是四本帳

場站新聞常把「裝了多少 MW」、「故障後能供多少 MW」、「現在用了多少 MW」和「一年用了多少
MWh」塞進同一段。它們其實回答四個不同問題：installed／nameplate capacity 是設備加總，
critical IT capacity 是在指定失效情境下仍可承載的 IT 容量，actual IT load 是某時刻或期間真的
取用多少，PUE 則是同一期間兩顆能源表的比值。任何一項都不能只靠另一項換算。

OCP Open Data center Spec v0.5.0 提供一個很實用的反例：同一張表把 4 路獨立 UPS 的 3+1 與
另一欄 2N connection 分開，row-level minimum 分別寫 750kW 與 1MW，minimum data-hall power
又分別寫約 6MW 與 12MW。[S14] 這只能說明該設計表的兩欄條件不同；它不是「2N 一律等於
12MW」的定義，更不能告訴讀者 12MW 是設備銘牌加總、故障後承載量、實際負載或已部署容量。

### 先固定失效情境，再算 installed 與 critical

以下固定每個模組 200kW，不考慮降額、共因故障與同時維修，只用 N=2 個純假想拓撲教分母：

- **5+1 的 N+1：**承擔設計負載需要 5 個模組，另裝 1 個備援；假設任一模組不可用時，剩下 5 個仍可供電。
- **雙完整路徑的 2N：**A、B 各有 5 個模組，每一路都能獨立承擔設計負載；假設其中一整條路徑不可用。

| 四本帳中的容量項 | 假想 5+1 N+1 | 假想雙路 2N | 正確讀法 |
|---|---:|---:|---|
| Installed／nameplate | 6×200 = 1.20MW | 2×5×200 = 2.00MW | 實際裝了多少額定設備，含備援 |
| Critical IT capacity | 5×200 = 1.00MW | 1×5×200 = 1.00MW | 指定單元／整路失效後仍能承載多少 |
| 期間平均 actual IT load | 0.80MW | 0.80MW | 這一期間 IT 真正平均取用多少；不是 peak |
| Actual ÷ critical | 0.80÷1.00 = 80.0% | 0.80÷1.00 = 80.0% | 對可承載 IT 容量的平均使用比 |
| Actual ÷ installed | 0.80÷1.20 = 66.7% | 0.80÷2.00 = 40.0% | 對全部銘牌設備的平均使用比；分母含不同備援量 |

所以「2N 裝了 2MW」不表示它能在設計失效後額外承載 2MW IT；這個例子裡，它和 N+1 都只
承諾 1MW critical capacity。反過來，兩案都有 80% critical utilization，也不表示設備利用率
相同：若分母改成 installed，數字立刻變成 66.7% 與 40.0%。比較利用率前必須先問分母。

### PUE 是年度能源比，不是容量折扣

DOE FEMP 的 2024 指南把 PUE 定義為年度 total facility energy 除以年度 IT equipment energy，
並明說它只衡量 supporting infrastructure efficiency，不是整座資料中心的 overall efficiency；
年度量測能納入 cooling 條件與動態 IT load 的變化。[S15] 因此 PUE 需要 kWh／MWh 能源表與
共同期間，不能直接拿銘牌 MW 相除。

另設 N=1 個純假想 365 天 meter case：期間平均 IT load 為 0.80MW、平均 total facility
power 為 1.00MW，兩顆表完整涵蓋同一 8,760 小時：

```text
IT energy          = 0.80MW × 8,760h = 7,008MWh
Facility energy    = 1.00MW × 8,760h = 8,760MWh
Supporting energy  = 8,760 − 7,008   = 1,752MWh
PUE                = 8,760 ÷ 7,008   = 1.25
```

1,752MWh 相當於 IT energy 的 25.0%，卻只占 total facility energy 的 20.0%；連「支援耗能
占比」都要先說分母。更重要的是，若誤把 PUE 當容量折扣，前述 N+1 的 1.20÷1.25 會得到
0.96MW，2N 的 2.00÷1.25 會得到 1.60MW；兩個答案都不是已由拓撲與失效假設算出的
1.00MW critical capacity。這個反例直接證明 installed MW ÷ PUE 沒有 critical-capacity 語意。

年度 PUE 也不提供瞬時 peak facility input、哪一條備援路徑在線、IT 做了多少有效工作，或
同一小時的 cooling 與 compute 關係。要回答那些問題，還要同步功率序列、meter map、工作量、
環境與故障狀態；不能把一個年度 ratio 當成全場站數位分身。

Python Fraction 與獨立 awk 浮點路徑均重算出 N+1／2N 的 installed utilization
66.666667%／40.000000%、critical utilization 均為 80.000000%，年度 IT／facility／supporting
energy 為 7,008／8,760／1,752MWh、PUE 1.250000，以及錯誤的 installed÷PUE
0.960000／1.600000MW。這是固定整數與有理數的確定性展開，不是兩座場站實驗或抽樣估計，
沒有 sampling SE／t、peak distribution、derating、maintenance overlap、failure rate、IT work、
commissioning、成本或財務效果。

### 多空小作文要共用十欄設施容量—能源護照

| 十欄設施容量—能源護照 | 至少保存什麼 | 少了最容易被誤寫成 |
|---|---|---|
| 1. 場站、版本與 reference boundary | site／data hall／row／rack、single-line revision、容量從哪個輸入端算到哪個 IT 端 | 不同邊界的 MW 可以相加 |
| 2. 單位與時間口徑 | kW／MW、kWh／MWh、瞬時／平均／peak／percentile、期間起訖與時區 | 年度 MWh 就是可承載 MW |
| 3. Topology 與 N 定義 | N+1／3+1／2N、N 代表模組／feed／UPS／generator／path，正常如何分攤負載 | 寫了 2N 就知道容量 |
| 4. 失效與維修假設 | 單模組、整路、共因、同時維修、切換時間、允許中斷與 safe state | 冗餘銘牌自動等於可用容量 |
| 5. Rating 與 derating | 每模組額定、溫度／海拔／功率因數／老化降額、可用數量與變更控制 | Datasheet maximum 可全時加總 |
| 6. Installed／nameplate capacity | 逐設備加總、在役／待命／未啟用狀態及計算式 | 公告 MW 已可供客戶使用 |
| 7. Critical IT capacity | 指定失效與維修情境後仍能送到 IT reference point 的容量及 pass／fail | Installed、contracted 與 critical 是同一數 |
| 8. Actual IT load | 同步原始功率序列、平均／peak／percentile、負載品質、IT 工作量與可用性 | 一次 peak 或平均值就是利用率全貌 |
| 9. Facility energy 與 PUE | facility／IT meter IDs、涵蓋設備、校正、缺值、同一期間能源分子分母及不確定度 | PUE 可把 MW 換成 critical capacity |
| 10. 驗收與商業交接 | fault／maintenance commissioning、客戶 acceptance、運行時數、可服務工作量、計費、收入與成本共同鍵 | 工程設計容量已等於部署與獲利 |

**多方小作文可以寫到哪裡：** 若同一 as-built 版本在設計故障與維修情境下反覆維持明列的
critical IT capacity，實際 load distribution 有合理餘量，年度 meter data 又顯示 PUE 與 supporting
energy 改善，且 commissioning、可服務工作量、客戶 acceptance 與供應商出貨財務都能用共同鍵
對上，才可說容量、效率與商業交付正在同時成熟。

**空方小作文可以寫到哪裡：** 若新聞只給「12MW、2N、PUE 1.2」三個 headline，沒有 reference
boundary、N 定義、installed／critical bridge、實際 load trace、meter map 與 fault test，數字可能
分別來自設備銘牌、設計上限與另一期間的能源比；即使每個數字各自正確，拼在一起仍可能是錯的。

兩方必須共用同一份護照。正的容量裕量與低 PUE 仍只回答場站工程的一部分；沒有 IT 工作分母、
deployment、availability、計費、收入與毛利共同鍵，不能把 MW 或 PUE 改寫成台達、光寶、朋程
或任何台灣公司的可辨識財務受惠。

## 為什麼子系統通過，還不等於場站穩定

NVIDIA BESS 指引是一個很好的邊界教材：它要求供應商交測試與模型資料，但明確把 site
transformer、switchgear、relay、generator 與 campus control 排除在 BESS qualification 之外，
也直接說通過資格不代表 site-level stability。這不是拿 BESS 規範替 800V rack 背書，而是提醒
讀者：每份 pass report 都要先問「測試邊界畫在哪裡、誰負責邊界外整合」。

套回 800VDC，power rack、BBU、CBU、SST、CDU、保護器與控制器可以各自有漂亮數字，卻仍可能
在長距離線路、負載突升、故障清除或維修切換時互相影響。只有 as-built 場站在共同版本與實際
負載下完成 commissioning，才能跨過第 6 關。

## 公司公告要放回正確抽屜

| 公告用語 | 能證明什麼 | 仍不能證明什麼 |
|---|---|---|
| 生態系列名 | 公司被平台列入合作範圍 | 供應品項、份額、資格、訂單與獲利 |
| Reference design／展示 | 指定 topology 或設備在供應商條件下可以運作 | 客戶接受、跨廠互通、field reliability 或 production volume |
| Validation scheduled／in validation | 有預定或進行中的測試節點 | 已通過、何時量產、合格率與收入 |
| MOU／expected deployment | 合作方向、角色與規劃量更具體 | 具約束力採購、施工完成、customer acceptance、交付與收入 |
| Mass production／shipment | 指定產品開始量產或交付 | 一定是 800V、客戶已上線、收入占比或毛利改善 |
| 營收分類成長 | 公司某事業群需求正在變化 | 增量由單一 800V 產品造成，或可直接套上市占 |

## 12月16日補充：資格核驗完成，為何仍要等同案通電證據

**先問通過的是哪一關。** 12/10的Batch Zero正式報告文字說明，核驗針對各納入路徑查場址、長交期設備與財務保證等條件；已先行通電者不在本次核驗母體。社區影響問卷又是另一項工作，不能拿其冷卻答案代替資格通過。[S29]

**個案通知與研究時程分開。** 已登錄S27稱淘汰在書面通知時生效，並規劃2027/1啟動批次研究；這不是所有專案已收到通知、已分配電力或已通電。報告不公開受保護的個案資訊，本輪仍無具名專案鍵串接T4六欄，原條件保持待驗。[S27][S29]

給新手的重點：RFI是補件問卷；「核驗合格」回答是否符合該納入路徑，電網研究、核准與電表才回答後續不同問題。想一想：若只看到資格總數，能知道哪家客戶何時開始用電嗎？12/18會後補程序、原件與同案欄位，不把研究工作日當主管機關承諾，也不移動台灣電源公司的營收判斷。[S27][S29]

本輪直接取PDF仍為403，閱讀服務可讀§1.2、§4.1等文字，但未回傳可目視頁圖；因此只採上述文字程序，不採表中專案數、MW或比例，也不冒稱原PDF已封存。

<!-- research_source
source_id: S29
role: regulator_or_policy
source_kind: document
publisher: ERCOT
title: Batch Zero Eligibility Verification and Audit Report
published_at: 2026-12-10
captured_at: 2026-12-16
accepted_at: 2026-12-16
status: active
url: https://www.ercot.com/files/docs/2026/12/10/Batch_Zero_Verification_and_Audit_Report_2026-12-10-.pdf
locator: 印刷頁2–4的§1.2核驗範圍與RFI分界，以及印刷頁14–15的§4.1說明；閱讀服務文字取得，不以印刷頁冒稱PDF實體頁
limitation: 本地403，未取得原PDF SHA或可目視截圖；不採表格數量、MW與比例，也不將節錄視為完整離線包。只接受可定位文字，報告不披露Protected Information，無具名個案通電或台廠財務
independence_group: ercot
-->

<!-- research_claim
claim_id: C34
label: verified
status: active
claim: ERCOT 12/10報告把已初始通電而不納入本次核驗者、其餘路徑的資格補件及另行社區影響RFI分開，並列場址控制、長交期設備與財務保證等常見核驗問題
supporting_source_ids: S29
contrary_source_ids:
as_of: 2026-12-10
basis: §1.2及§4.1的直接文字，未採表格數字
boundary: 不由資格總表推具名專案核准、電表或800V產品採用；直接PDF取件與視覺核對未完成，T4共同專案鍵仍缺
verification_needed:
-->

## 來源與證據邊界

- [NVIDIA 800VDC 技術文章](https://developer.nvidia.com/blog/nvidia-800-v-hvdc-architecture-will-power-the-next-generation-of-ai-factories/)（2025-05-20；2026-07-31 更新）。
- [NVIDIA GTC Taipei／COMPUTEX 2026 更新](https://blogs.nvidia.com/blog/nvidia-gtc-taipei-computex-2026-news/)（800V 段落為 2026-06-01）。
- [台達電 GTC 系統展示](https://www.delta-americas.com/en-US/news/40116)（2026-03-16）。
- [光寶科 2026Q1 結果與產品時程](https://www.liteon.com/en/news/press-center/content/quarterly-first-eps-2026)（2026-04-29）。
- [光寶科 2026 年 6 月營收](https://www.liteon.com/en/news/press-center/content/liteon-monthly-sales-june-2026)（2026-07-09）。
- [OCP DCF Power Distribution LVDC White Paper v1.0](https://www.opencompute.org/documents/dcf-power-distribution-lvdc-white-paper-version-1-0-final-pdf-1)（2026-03-30；架構、介面、冗餘、標準與 commissioning）。
- [UL Solutions／OCP 高壓 DC 安全與標準工作](https://www.ul.com/news/ul-solutions-and-open-compute-project-help-advance-safety-and-scalability-new-ai-data-center)（2026-01-13）。
- [NVIDIA BESS Self-Qualification Guidelines v1.0](https://docs.nvidia.com/dsx/facilities-infra/bess/overview)（2026-05-28；只作子系統與場站邊界教材）。
- [onsemi：SST early commercialization 與 800V evaluation](https://www.onsemi.com/company/newsroom/featured-stories/data-center/the-emerging-way-to-conquer-power-challenges-in-ai-data-centers)（2026-07-14）。
- [台達電／X LABS SST 與 800VDC MOU](https://www.delta-americas.com/en-us/news/delta-electronics-americas-and-x-labs-sign-technology-partnership-mou-to-power-next-gen-ai-data-centers)（2026-07-14）。
- [OCP Power Distribution 持續更新入口](https://www.opencompute.org/community/power-distribution)與 [NVIDIA 800VDC architecture 持續更新入口](https://www.nvidia.com/en-au/data-center/technologies/800-vdc-architecture/)（2026-08-12 捕捉，只供後續重查）。
- [OCP Open Data center Spec v0.5.0](https://www.opencompute.org/documents/open-data-center-spec-version-0-5-0-pdf)（2026-02-25；PDF p.9 的 3+1／2N、row-level 與 data-hall power 特定設計表，不是通用容量換算式）。
- [DOE FEMP：Best Practices Guide for Energy-Efficient Data Center Design](https://www.energy.gov/sites/default/files/2024-07/best-practice-guide-data-center-design.pdf)（2024-07-26；PDF p.38／印刷 p.29 的年度 PUE 定義與適用邊界）。
- [NVIDIA：Why Scaling AI Compute Performance Requires a New Power Architecture](https://blogs.nvidia.com/blog/800-vdc-power-architecture-ai-factory/)（2026-08-11；分開 2026H2 hybrid power rack、2027 row power center 與較後期 DC power block）。
- [NVIDIA DSX Facilities Infrastructure Reference Design Overview v2.0](https://docs.nvidia.com/dsx/facilities-infra/reference-design-overview)（2026-08-19；100kV+／34.5kV／4.16kV／480V 多電壓參考園區與 sizing boundary）。
- [ERCOT：Batch Zero Verification and Audit Process](https://www.ercot.com/files/docs/2026/08/20/Batch-Zero-Verification-and-Audit-PUCT-Presentation.pdf)（2026-08-20；PDF pp.2、5–7、10–12 的 classification、QSA、energization、model cure 與 supporting-document 邊界）。
- [ERCOT：Data Centers Interim Charge](https://www.ercot.com/files/docs/2026/08/19/ERCOTPanel1DataCenters.pdf)（2026-08-19；PDF pp.2–3 的 Batch Study／LCP 與約 205GW preliminary Large Load eligibility）。
- [ERCOT Large Load Integration 持續更新入口](https://www.ercot.com/services/rq/large-load-integration)（2026-08-23 捕捉，只供後續重查 classification、LCP、QSA、energization 與 meter 證據）。

NVIDIA 列名 Delta、LITEON 只證實生態系參與。對 2301 而言，10/30 新稿把 800VDC 原型出貨列入第四季展望，但未補齊客戶驗收與量產財務；
對 2308 而言，證據已由展示增加到 MOU planned deployment，但仍沒有完成部署與財務分母；
對 8255 而言，本輪來源仍未點名。NVIDIA 的效率、減銅、維護與 TCO 數字屬架構模型／目標，
並非第三方場站實績。OCP、UL 與 BESS 文件也各有不同邊界，不能多數決成「已驗收」；OCP 的
3+1／2N 設計表與 DOE 的年度 PUE 方法更不能拼成 installed-to-critical 容量公式。本輪沒有
一致預期、估值或即時持倉資料，因此不宣稱市場尚未反映、已充分定價或應採取任何股票動作。
ERCOT 兩份固定 PDF 又同屬單一制度消息鏈；官方端點阻擋本機與 in-app browser 下載，本輪依
ERCOT 官方逐頁擷取及官方索引交叉核對，不宣稱本地檔案 SHA 或 PDF 視覺渲染。

## 新手最常混淆的十二件事

1. **800V 是電壓名稱，不是完成狀態。** 同樣標示 800V 的元件、rack 與 facility 可能處在完全不同的資格階段。
2. **OCP Stage 1–3 是改動範圍，不是認證等級。** Stage 1 也要完成自己的安全、介面與場站驗收。
3. **通過子系統 qualification 不等於 site stability。** 先畫測試邊界，再看誰負責邊界外設備。
4. **MOU 比 logo 具體，但仍不是出貨。** 規劃容量要再對上合約、施工、驗收與交付。
5. **50V 量產不能搬到 800V。** 同一家公司、同一客戶或同一事業群也不能跨產品偷換階段。
6. **標準工作啟動不等於標準缺口關閉。** 還要看 revision、地方採納、訓練與 commissioning。
7. **產業方向不能直接分配給台股。** 必須以買方與供應商文件對上具名產品、期間、數量、收入與毛利。
8. **Installed MW 不等於 critical IT MW。** 前者含備援與待命容量，後者必須先固定 design fault、maintenance、derating 與 reference boundary。
9. **PUE 不是容量折扣。** 年度 kWh／kWh 不能把 nameplate MW 換成 fault-tolerant MW，也不能代替 peak power 或 IT work efficiency。
10. **Eligible／requested GW 不等於 authorized／energized GW。** 初步資格、final inclusion、年度 allocation、QSA、核准與 meter 必須逐欄保存。
11. **QSA 是前置關卡，不是通電許可。** 進入穩定度評估能代表流程前進，但 ERCOT 明示仍需獨立 energization approval。
12. **18% 是模型首輪接受，不是最終通過率。** 其餘 model 仍有 cure window，也不能把 model 直接當作 site 或完工專案。

## 在研究中心接著怎麼學

1. **先讀本文的七關。** 建立從架構到財務的共同尺，之後遇到任何 800V 新聞都先定位關卡。
2. **再讀「800VDC 功率半導體鏈」。** 把 SST、BBU、IBC、hot-swap 與末端供電放回電力鏈，理解 Si、SiC、GaN 並非二選一。
3. **接著讀「800VDC 保護責任層」。** 追 interlock、接地、fault clearing 與 hot-swap 為何不能由一顆保險絲包辦。
4. **再看「AI 功率緩衝」與「SiC 到 AI BBU／PSU 七關資格鏈」。** 分清時間尺度、子系統測試與元件到整機的證據交接。
5. **最後進入機櫃控制、EMC 與液冷。** 這些文章處理設備接在一起後的 action contract、電磁干擾與 cooling responsibility。

這是學習順序，不是供應鏈受惠排序，也不表示各站已由同一客戶、同一平台或同一 production
BOM 串起。任何公司結論仍需回到各自正式筆記、買方文件與財務分母。

## 投資判讀框架

- **架構 KPI**：2027 平台時鐘、具名 facility stage、isolation／SST 路徑與固定 voltage band。
- **電網實現 KPI**：同案 request 去重、final classification、適用的 LCP／逐年 allocation、QSA、approval to energize 與 actual meter；路徑可分支，不以 queue GW 代替實現量。
- **工程 KPI**：reference boundary、installed-to-critical capacity bridge、actual load distribution、年度 meter／PUE contract、redundancy topology、fault matrix、子系統 pass／fail、跨廠互通、as-built commissioning 與運行時數。
- **商業 KPI**：MOU 轉合約、施工與 acceptance，接著才是 production volume、出貨、收入、毛利與現金。
- **常見假訊號**：合作夥伴 logo、展場 demo、效率目標、MOU 規劃量、preliminary eligible／QSA headline、模型首輪接受率，或把 50V 過渡產品出貨當成 800V 出貨。
- **最關鍵分歧**：價值是否由單顆 PSU 擴大到 power rack、保護、備援、控制與 cooling 的可重複交付；若只增加研發與資本投入，卻沒有通過第 6、7 關，題材不能升格成公司獲利。

## 影響路由

<!-- impact
group_id: powersupply
stock_ids: 2301,2308
direction: mixed
hypothesis_refs: 2301:H1,2308:H1
note_action: review_due
action_due: 2026-08-08
rationale: 2301 已有 50V 量產與 800V 驗證時程，2308 有 800V 系統級展示，下一步需用公司 IR 區分驗證、量產、收入與毛利
evidence_boundary: NVIDIA 生態系名單與公司展示不證實新增訂單、出貨占比、市占或獲利
-->

<!-- impact
group_id: power
stock_ids: 8255
direction: uncertain
hypothesis_refs: 8255:H1,8255:H2
note_action: review_due
action_due: 2026-08-08
rationale: 既有 H1 與 H2 直接主張切入 800V HVDC 與 TOLT／QDPAK 量產，應用下一份公司文件核對客戶驗證與量產節點
evidence_boundary: 本批 NVIDIA、台達電與光寶科來源均未點名朋程，不構成朋程供應關係或營收證據
-->

<!-- impact
group_id: thermal
stock_ids:
direction: uncertain
hypothesis_refs:
note_action: watch
action_due: 2026-08-08
rationale: 台達電把 800V power rack、BBU 與 MW 級 CDU 整合展示，顯示電源與液冷可能成為共同系統設計問題
evidence_boundary: 來源未點名 universe 內其他散熱廠，也未證實 800V 對散熱內容量或毛利的淨增量
-->

## 下一個可證明／否定的節點

- 光寶科 2026H2 是否正式揭露 800V 驗證結果、客戶採用、量產日與收入占比；驗證延後即為最直接反證。
- 台達電是否把展示規格推進到客戶量產、實際交付與可辨識的電源／散熱財務貢獻。
- 朋程是否以一手文件證實 800V HVDC 客戶、封裝料號、驗證完成與量產，而不是只保留研究假說。
- 安全、介面與維修標準若延誤，或客戶延長 50／54V 過渡期，2027 full-scale 時程需下修。
- ERCOT 2026-08-31 conditional classification 與 2026-12-10 verification report 是否讓同案由 preliminary eligibility 前進到 final path；沒有 LCP／QSA／approval／meter 共同鍵時，不把 queue GW 改寫成已通電 AI demand。
- 具名場站是否公開同版 single-line、N 定義、installed／critical capacity、實際 load trace、facility／IT meter map、PUE 期間與 fault／maintenance commissioning；只有 MW 與 PUE headline 不算填滿。
- 若只有合作名單、展場規格或股價反應而沒有公司級收入／毛利證據，維持 `watch`，不得升格。

<!-- research_source
source_id: S21
role: regulator_or_policy
source_kind: document
publisher: ERCOT
title: M-A090926-01 Issuance of Batch Zero Verification Requests for Information
published_at: 2026-09-09
captured_at: 2026-09-13
accepted_at: 2026-09-13
status: active
url: https://www.ercot.com/services/comm/mkt_notices/M-A090926-01
locator: LONG DESCRIPTION的已開始／持續至月底、逐案RFI、各方文件責任、10 Business Days／可申請最多5 Business Days延長、追加RFI與未滿足則排除段；state/community impacts另發RFI
limitation: 程序公告不是同案final classification、年度MW、QSA、通電核准或actual meter；沒有逐案發出日，不能推共同deadline；9/11 guide v1.1附件未完整取得，不引用其內容
independence_group: ercot
-->

<!-- research_claim
claim_id: C25
label: verified
status: active
claim: ERCOT 9/9已開始對多數conditional Batch Zero大型負載發逐案核驗RFI；首輪須於發出後10個工作日內完整回覆，ILLE可申請最多5個工作日延長，追加RFI另定期限，未及時完整回覆或未滿足核驗會被排除
supporting_source_ids: S21
contrary_source_ids:
as_of: 2026-09-09
basis: S21逐項明列發出進度、按案責任、首次和追加期限及納入必要條件
boundary: 僅支持核驗程序啟動；不代表具名專案final inclusion、allocated MW、QSA、approval、meter、800V採用或台灣供應商財務，也不是10加5的自動寬限
verification_needed:
resolution:
-->

<!-- transition
date: 2026-09-13
from: triaged
to: triaged
reason: add_ercot_batch_zero_rfi_case_specific_deadlines_without_claiming_energization
evidence: sources:S21
-->

## 10月31日新手更新：同一份財報，也要分產品與時間

**一份好財報，不代表每項新產品都已量產。** [光寶10/30官方稿](https://www.liteon.com/en/news/press-center/content/quarterly-third-eps-2026)
在第四季展望中，把部分電源產品列為量產驅動，800VDC電源機櫃則列為本季開始原型出貨。
這證實公司公布了這項展望，不是證實第四季計畫已完成；也不能把其他產品的量產狀態搬到800VDC。

原型（prototype）是供測試、整合或評估的產品階段，不等於客戶驗收。量產（volume production）
是進入重複製造的階段，實際交付數量仍要另查。PSU是電源供應器；BBU是電池備援單元；
ASIC是針對指定任務設計的晶片。不同產品即使都服務AI，仍須各自核對型號與階段。

| 原稿範圍 | 期間與口徑 | 能回答什麼／不能回答什麼 |
|---|---|---|
| 800VDC Power Rack | Q4展望：原型出貨 | 有具體產品時程；不是已完成客戶驗收、量產數量或收入 |
| 8.5kW ASIC PSU、BBU、VR 110kW、Helios 42吋Power Shelves | Q4展望：量產驅動 | 是其他具名產品的展望；功率規格與尺寸不是出貨數量 |
| cloud computing-related收入 | 2026前三季年增80% | 公司自述的大分類成長；不是單季或800VDC收入 |
| Cloud & IoT事業收入／AI-related收入 | 前者Q3年增近60%；後者今年占總收入逾30% | 期間、分類與分母不同，不互相代算，也不代表800VDC毛利 |

以上數字均為同一家公司自述，成長率以去年同期為基準；不是跨公司可比表或抽樣估計。
**推論：**讀季報先固定「產品、期間、階段、財務分母」四欄，才能判斷新架構是否真的形成業績。
**待驗證：**同一800VDC型號的原型交付、買方驗證、量產數量，以及可分辨的收入與毛利。

想一想：如果公司AI收入增加，但800VDC仍列在原型出貨展望，哪份文件才足以把兩者連起來？
若下季只有展場規格升級，能否當作客戶驗收？先追具名產品交付與驗證紀錄，再追同品同季財務；
11/10是研究補查日，不是公司承諾的驗收期限。這項更新不延長原七關主命題的證據日期。

<!-- research_source
source_id: S22
role: company_release
source_kind: document
publisher: LITEON
title: LITEON 2026 Q3 results and Q4 outlook
published_at: 2026-10-30
captured_at: 2026-10-31
accepted_at: 2026-10-31
status: active
url: https://www.liteon.com/en/news/press-center/content/quarterly-third-eps-2026
locator: 首段前三季分類、AI Infrastructure Demand段、Outlook for Q4條列1–2與OCP展示段
limitation: 公司新聞稿與管理層展望；Q4量產與原型交付不是整季完成量。Cloud computing-related、Cloud & IoT及AI-related不可互換；未揭800VDC具名客戶驗收、量產數量、收入或毛利分母
independence_group: liteon
-->

<!-- research_source
source_id: S23
role: company_release
source_kind: living_index
publisher: LITEON
title: LITEON financial press center
published_at:
captured_at: 2026-10-31
accepted_at: 2026-10-31
status: active
url: https://www.liteon.com/en/news/press-center/index/0/financial
locator: Financial列表2026/10/30 Q3結果、未來月營收與季報入口
limitation: 索引只定位文件與日期，不代替原文、客戶證據或財務歸因；與S22同一來源群
independence_group: liteon
-->

<!-- research_claim
claim_id: C26
label: verified
status: active
claim: 光寶10/30官方稿在2026Q4展望中，分列8.5kW ASIC電源供應器、BBU、下一代VR 110kW方案與Helios用42吋Power Shelves的量產驅動，以及800VDC Power Rack本季開始原型出貨的規劃
supporting_source_ids: S22
contrary_source_ids:
as_of: 2026-10-30
basis: S22 Outlook for Q4條列1–2；verified指公司如此公布而非展望已實現
boundary: 不證明800VDC量產或第四季全部計畫已完成，亦沒有同品客戶驗收、數量、收入或毛利；110kW為規格、42吋為尺寸，不是出貨數量
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C27
label: verified
status: active
claim: 光寶官方稿分別報告2026前三季cloud computing-related收入年增80%、第三季Cloud & IoT事業收入年增近60%，並表示今年AI-related收入占總收入逾30%
supporting_source_ids: S22
contrary_source_ids:
as_of: 2026-10-30
basis: S22前三季重點、Q3結果段及總經理引述分別定位期間與分類
boundary: 公司自述分類，前三季與單季不可並排排名；三個分類不是同義集合，AI占比不能轉成800VDC收入占比，也不能推出單品毛利
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C28
label: inference
status: active
claim: 讀取供應商季報應以同一產品、同一期間、同一商業階段及同一財務分母建立四欄對照，避免把廣義收入成長轉成新架構產品已量產
supporting_source_ids: S22
contrary_source_ids:
as_of: 2026-10-31
basis: S22同稿存在Q3結果、前三季分類及Q4不同產品階段，據此整理研究方法，不是公司自訂標準
boundary: 四欄是研究查核框架，不是供應商認證、客戶採用、收入歸因、股票排序或投資建議
verification_needed: 後續同品同期間客戶資格、實際量產與收入／毛利共同鍵
resolution:
-->

<!-- research_claim
claim_id: C29
label: unverified
status: active
claim: 光寶800VDC Power Rack是否完成具名客戶驗證並形成可分辨的量產出貨、收入與毛利
supporting_source_ids: S22
contrary_source_ids:
as_of: 2026-10-31
basis: 新稿只支持原型出貨展望，尚不足閉合原T2四欄條件
boundary: 未公開不等於未發生；不以展示、其他產品量產、Cloud & IoT成長或AI占比代填
verification_needed: 公司與客戶雙向核對同型號／版本、驗證完成日、量產交付量及收入和毛利口徑
resolution:
-->

<!-- monitoring_item
monitor_id: T5
status: active
claim_ids: C26,C28,C29
metric: 光寶800VDC Power Rack由Q4原型出貨展望到實際原型交付、客戶驗證與量產的具名進度
source_ids: S22
watch_source_ids: S23,S6
frequency: monthly
frequency_detail: 月營收或產品公告先核交付階段，Q4結束後再核整季完成；11月工作日不是公司承諾期限
next_check: 2026-11-10
trigger: 公司與買方文件對到同一型號、原型交付與驗證結果，並把量產展望與已完成量分開
invalidation: 公司撤回或延後原型／驗證計畫，或文件顯示產品、電壓與期間與原主張不同
-->

<!-- monitoring_item
monitor_id: T6
status: active
claim_ids: C27,C28,C29
metric: 光寶800VDC單品收入／毛利是否可由Q3及後續廣義分類中拆出
source_ids: S22
watch_source_ids: S23,S6
frequency: quarterly
frequency_detail: 下一季結果原件待公司排程；2027/02/05為研究補查日而非已確認法說日
next_check: 2027-02-05
trigger: 公司公開同品同季交付、收入及毛利分母，並與三種廣義分類對照
invalidation: 定義更改無法銜接，或後續明示800VDC未形成收入；只有公司大類成長仍未命中
-->

<!-- transition
date: 2026-10-31
from: triaged
to: triaged
reason: distinguish_liteon_q4_prototype_outlook_from_other_product_volume_drivers_and_revenue_categories
evidence: sources:S22
-->

<!-- research_source
source_id: S24
role: regulator_or_policy
source_kind: document
publisher: ERCOT
title: Batch Zero Eligibility Verification Process Update
published_at: 2026-11-05
captured_at: 2026-11-11
accepted_at: 2026-11-11
status: active
url: https://www.ercot.com/files/docs/2026/11/05/ERCOT-Verification-RFI-Update.pdf
locator: 2頁PDF第2頁，第一輪覆核、針對性第二輪RFI、5 Business Day deadline、11月完成核驗與12月10日報告段；由官方Presentations索引定位
limitation: 本機取原PDF為403，網頁讀取工具可讀2頁文字但未取得原件SHA或可目視截圖；只採程序敘述，不採人數或比例圖表。第二輪期限不覆寫9月首次RFI規則，也不是具名專案核驗結果或通電證據
independence_group: ercot
-->

<!-- research_source
source_id: S25
role: regulator_or_policy
source_kind: document
publisher: ERCOT
title: Data Center State and Community Impact RFI Preliminary Summary
published_at: 2026-11-05
captured_at: 2026-11-11
accepted_at: 2026-11-11
status: active
url: https://www.ercot.com/files/docs/2026/11/05/Community-Impact-RFI-PUC-Update.pdf
locator: 9頁PDF第2頁Executive Summary的初步結果與12月10日目標；第4頁Key insights的冷卻配置未定案；第5–6頁Full N/A answer text的原因定義
limitation: 本機取原PDF為403，網頁讀取工具可讀指定頁文字但未取得原件SHA或可目視截圖；不採統計圖表數字、比例、GW或跨頁分母。問卷初步彙整不是個案核驗通過、最終冷卻設計、設備訂單或台股財務
independence_group: ercot
-->

<!-- research_source
source_id: S26
role: regulator_or_policy
source_kind: living_index
publisher: ERCOT
title: Presentations
published_at:
captured_at: 2026-11-11
accepted_at: 2026-11-11
status: active
url: https://www.ercot.com/news/presentations
locator: 2026-11-05 PUCT Open Meeting的Batch Zero核驗與Community Impact RFI兩份公開簡報入口
limitation: 動態索引只定位日期與原件，不證明程序完成、個案核准或供應商受惠；與S24及S25同一來源群
independence_group: ercot
-->

<!-- research_claim
claim_id: C30
label: verified
status: active
claim: ERCOT在11月5日說明正核對第一輪核驗資料並發出針對性第二輪RFI，第二輪回覆期限為5個工作日，目標在11月完成核驗以於12月10日提交報告
supporting_source_ids: S24
contrary_source_ids:
as_of: 2026-11-05
basis: S24第2頁的程序、合理補件機會、第二輪期限及報告安排；verified指當日公布內容，不是目標已完成
boundary: 不把第二輪5日覆寫第一輪10日，也不以11月5日當全部個案收件日；未取得具名專案最終納入、年度MW、QSA、通電核准、電表或800V供應商財務
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C31
label: verified
status: active
claim: ERCOT同日社區影響初步摘要把N/A區分為設計不適用、尚未走到決策階段、依賴尚未選定或簽約的第三方及其他原因，並說明多個專案的最終冷卻配置尚未決定；最終報告目標為12月10日
supporting_source_ids: S25
contrary_source_ids:
as_of: 2026-11-05
basis: S25第2頁目標與初步標記、第4頁冷卻敘述、第5–6頁逐字定義；只採明確文字，不重建圖表分母或統計數字
boundary: 問卷缺值原因不是零需求、取消、具名採購或供應商資格的證明；此社區影響RFI與Batch Zero核驗是不同問題，不能互相代替通過結果
verification_needed:
resolution:
-->

<!-- monitoring_item
monitor_id: T7
status: active
claim_ids: C30,C31
metric: ERCOT第二輪核驗與社區影響初步摘要是否轉為正式報告或修訂程序，並保留兩種RFI的範圍與缺值原因
source_ids: S24,S25
watch_source_ids: S26,S20
frequency: event_driven
frequency_detail: 官方目標美國12月10日，台灣12月11日補查；若提前公布正式結果或修改期限與適用範圍則立即回查
next_check: 2026-12-11
trigger: 正式核驗或社區影響報告公布，或官方明確修訂第二輪RFI期限、適用範圍或未定案欄位定義；逐份對照版本，不將行政結果代作T4同案通電欄位
invalidation: 官方更改核驗程序、適用範圍、報告日期或N/A定義時縮窄C30或C31；若仍缺具名專案共同鍵，T4與800V商業實現保持待驗
-->

<!-- transition
date: 2026-11-11
from: triaged
to: triaged
reason: distinguish_second_round_ercot_rfi_and_unresolved_cooling_configuration_from_named_project_realization
evidence: sources:S24,S25
-->

<!-- transition
date: 2026-12-12
from: triaged
to: triaged
reason: distinguish_formal_report_issuance_and_supplier_sample_statement_from_named_acceptance
evidence: sources:S27,S28
-->

<!-- transition
date: 2026-12-16
from: triaged
to: triaged
reason: distinguish_verification_population_and_eligibility_from_named_energization_without_thesis_clock_refresh
evidence: sources:S29
-->

<!-- transition
date: 2026-12-19
from: triaged
to: triaged
reason: distinguish_owner_transfer_study_schedule_and_metered_load_without_thesis_clock_refresh
evidence: sources:S30
-->

## 12 月 28 日｜重新查核與判斷邊界

以 12 月進度取代 11 月補件狀態。ERCOT 12 月 17 日已列明核驗與稽核報告於 12 月 10 日提交，下一步是 2027 年 1 月 15–22 日向市場參與者提供研究起始模型，1 月 29 日為減量、撤回或負載組成變更通報期限。（S30、S31）

這是德州電網的大型負載審查時程，並未指定機櫃電壓。Schneider 另指出，轉換器供電的故障波形未必符合傳統測試假設。准入、保護配合與送電需分開查。

**下一步**：1 月 29 日後查 ERCOT 公開時程修訂，再核業主同址的配電圖與送電驗收。若只有電網資格或場址採用別種配電，排除該案作為 800 V 落地證據。

<!-- research_source
source_id: S31
role: company_release
source_kind: document
publisher: Schneider Electric
title: Schneider Electric｜800 VDC 規格指引
published_at: 2026-12-15
captured_at: 2026-12-28
accepted_at: 2026-12-28
status: active
url: https://blog.se.com/datacenter/2026/12/15/800-vdc-standards-specifiers-guide/
locator: Test waveforms 與系統證據要求
limitation: 這是德州電網的大型負載審查時程，並未指定機櫃電壓。Schneider 另指出，轉換器供電的故障波形未必符合傳統測試假設。准入、保護配合與送電需分開查。
independence_group: schneider-electric
-->

<!-- research_claim
claim_id: C36
label: inference
status: active
claim: 以 12 月進度取代 11 月補件狀態。ERCOT 12 月 17 日已列明核驗與稽核報告於 12 月 10 日提交，下一步是 2027 年 1 月 15–22 日向市場參與者提供研究起始模型，1 月 29 日為減量、撤回或負載組成變更通報期限。
supporting_source_ids: S30,S31
contrary_source_ids:
as_of: 2026-12-28
basis: S30 Batch Zero Schedule：Study Case posting and Large Load changes；S31 Test waveforms 與系統證據要求
boundary: 這是德州電網的大型負載審查時程，並未指定機櫃電壓。Schneider 另指出，轉換器供電的故障波形未必符合傳統測試假設。准入、保護配合與送電需分開查。
verification_needed: 1 月 29 日後查 ERCOT 公開時程修訂，再核業主同址的配電圖與送電驗收。若只有電網資格或場址採用別種配電，排除該案作為 800 V 落地證據。
resolution:
-->

<!-- transition
date: 2026-12-28
from: triaged
to: triaged
reason: check_scope_and_limits_of_C36_without_extending_core_clock
evidence: sources:S30,S31
-->
