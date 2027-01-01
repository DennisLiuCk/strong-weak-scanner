# AI 機櫃做出來，不等於客戶已上線：用六個關卡讀懂 AMD Helios

<!-- research_topic
topic_id: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER
schema_version: 3
status: triaged
priority: p1
captured_at: 2026-08-02
source_published_at: 2026-07-23
last_reviewed_at: 2026-08-12
review_due: 2026-08-15
source_type: mixed
publisher: AMD / Microsoft
publisher_domain: amd.com
canonical_url: https://ir.amd.com/news-events/press-releases/detail/1294/aai-2026-amd-delivers-full-stack-compute-for-the-agentic-ai-era
source_chain_id: amd-microsoft-helios-20260720-0723
stock_ids: 2356,3037,3189,3231,3693,3711,6239,6669,8046
group_ids: packtest,pcb,serverodm
trigger_type: product_ramp_and_named_deployment
evidence_role: candidate_source
route: market_issue_watch
thesis_claim_id: C11
base_confidence: medium
confidence_basis: Microsoft 與 AMD 對 2026-07-20 同一合作事件做雙方一手確認；AMD 現行產品頁與 OCP 的 Open Rack Wide 文件再把 reference design、品牌系統化、整櫃責任與客戶部署分開，但部署節點仍多為 AMD 或合作方的前瞻時程，且沒有完整 OEM 資格矩陣、客戶機群分母或台灣公司訂單與財務證據
cross_company_numbers: false
-->

<!-- transition
date: 2026-08-02
from: initial
to: inbox
reason: recent_primary_source_market_scan
evidence: source_chain:amd-microsoft-helios-20260720-0723
-->

<!-- transition
date: 2026-08-02
from: inbox
to: triaged
reason: named_deployment_ladder_separated_from_taiwan_order_mapping
evidence: sources:S1,S2,S3,S4,S5
-->
<!-- transition
date: 2026-08-08
from: triaged
to: triaged
reason: editorial_glossary_for_repeated_terms_no_conclusion_change
evidence: editorial:readability
-->

<!-- transition
date: 2026-08-09
from: triaged
to: triaged
reason: editorial_plain_language_wave6_compute_interconnect_learning_no_conclusion_change
evidence: editorial:plain_language_wave6
-->

<!-- transition
date: 2026-08-10
from: triaged
to: triaged
reason: editorial_plain_language_wave97_helios_six_stage_five_customer_timeline_and_six_gate_ladder
evidence: editorial:reader_layer_only_no_claim_source_monitor_or_impact_change
-->

<!-- transition
date: 2026-08-12
from: triaged
to: triaged
reason: corrected_production_reading_with_reference_design_and_integrated_rack_contract
evidence: sources:S12,S13,S14,S15
-->

<!-- transition
date: 2026-08-12
from: triaged
to: triaged
reason: added_configuration_passport_change_triggered_regression_and_company_stage_refinement_no_thesis_change
evidence: sources:S16,S17,S18,S19,S20,S21
-->

<!-- transition
date: 2026-08-14
from: triaged
to: triaged
reason: added_orw_base_versus_meta_mechanical_qualification_passport_no_thesis_change
evidence: sources:S22,S23,S24
-->

<!-- transition
date: 2026-09-07
from: triaged
to: triaged
reason: separated_humain_mi355x_live_announcement_from_mi400_plan_without_refreshing_helios_thesis_clock
evidence: sources:S25
-->

<!-- transition
date: 2026-10-17
from: triaged
to: triaged
reason: added_issuer_reported_initial_helios_operation_and_wiwynn_demo_without_refreshing_thesis_clock
evidence: sources:S26,S27
-->

<!-- transition
date: 2026-11-04
from: triaged
to: triaged
reason: added_q3_workload_statement_and_filed_helios_responsibility_boundary_without_refreshing_thesis_clock
evidence: sources:S28,S29
-->

<!-- transition
date: 2026-11-18
from: triaged
to: triaged
reason: added_microsoft_cluster_engineering_and_versioned_availability_boundary_without_refreshing_thesis_clock
evidence: sources:S30,S31
-->

<!-- transition
date: 2026-11-21
from: triaged
to: triaged
reason: added_named_dell_integration_and_product_scoped_shipping_language_without_refreshing_thesis_clock
evidence: sources:S32,S33
-->

<!-- research_source
source_id: S34
role: company_release
source_kind: document
publisher: AMD and Arista
title: Powering Next-Gen AI Clusters High-Performance Networking with AMD and Arista version1.0
published_at: 2026-11-10
captured_at: 2026-11-23
accepted_at: 2026-11-23
status: active
url: https://docs.amd.com/api/khub/documents/5svVJKgHvyQcE2iFkT0AfA/content
locator: PDF第8–9頁，已渲染7–9頁；3841612 bytes SHA256 41add38599d95b8cf131624a9d2885232ee9dc0641a31ce1fd7d8301e7c2b02e；官方文件頁https://docs.amd.com/v/u/en-US/Powering_Next-Gen_AI_Clusters_High-Performance_Networking_with_AMD_and_Arista_WP-73780 列Release_Date2026-11-10與Version1.0
limitation: PDF僅標November2026，日期取自官方metadata；標題WP-73780與metadata Document_ID WP37380差異照錄。第8頁的production說法與既有客戶試機說法缺共同配置及資訊截點，不直接推成全球未部署或反證；同協作文件保守歸AMD消息鏈
independence_group: amd
-->

<!-- research_claim
claim_id: C38
label: verified
status: active
claim: AMD與Arista的11月白皮書在Helios網路章描述AMD實驗室bring-up與測試，第8頁稱尚未production deployment，第9頁仍以將驗證描述網路配置工作
supporting_source_ids: S34
contrary_source_ids:
as_of: 2026-11-10
basis: 核對第8頁首段與第9頁Figure12後段，將文件自述階段與實際驗收分開
boundary: 只確認文件說法；與AMD先前客戶運行公告尚缺同客戶、配置及資料截點，不裁決其原因，不refute既有issuer claim，也不證明T11完整條件已成
verification_needed:
resolution:
-->

<!-- monitoring_item
monitor_id: T16
status: active
claim_ids: C38
metric: AMD與Arista白皮書的資料截點、網路配置及正式客戶部署狀態是否可與AMD客戶運行說法對接
source_ids: S34,S28
watch_source_ids: S6,S12
frequency: event_driven
frequency_detail: 11/30是新辨識文件差異後的一週補件日，非公司承諾；正式釐清或新版先出即查
next_check: 2026-11-30
trigger: 官方釐清兩份說法的資訊截點、客戶及配置差異，或新版白皮書與同品牌系統驗收資料提供可對接結果
invalidation: 官方更正已運行說法、撤回測試結果或明確相同配置仍未通過時，按受影響主張追加修正；缺公開資料不自行判反證
-->

<!-- transition
date: 2026-11-23
from: triaged
to: triaged
reason: retained_amd_arista_lab_validation_scope_and_unresolved_production_wording_without_refuting_customer_workload_claims_or_refreshing_thesis_clock
evidence: sources:S34
-->

<!-- research_source
source_id: S35
role: company_release
source_kind: document
publisher: AMD
title: Microsoft Running Workload Validation with AMD Helios Rackscale Solution
published_at: 2026-11-23
captured_at: 2026-11-28
accepted_at: 2026-11-28
status: active
url: https://newsroom.amd.com/news/microsoft-running-workload-validation-amd-helios-rackscale-solution/
locator: Published日期、圖片說明及正文首兩段；原始HTML 95543 bytes SHA256 995057caa7abe84a7175646fa4f0f8595af22df1f90a412a3fc2a339ddef0016
limitation: AMD發布且轉述Microsoft，不是Microsoft另行發布的驗收報告；只有秋季收貨與未具名研究實驗室，缺品牌型號、版本化配置、明確收貨日期與驗收範圍，規模部署仍是計畫
independence_group: amd
-->

<!-- research_claim
claim_id: C39
label: verified
status: active
claim: AMD 11/23稿稱Microsoft在秋季收到首台Helios，於研究實驗室進行初期工作負載驗證
supporting_source_ids: S35
contrary_source_ids:
as_of: 2026-11-23
basis: 正文首段將收貨及初期工作負載明確置於validation testing；後段規模部署使用plans與expected
boundary: 只確認AMD說法，不計為獨立客戶驗收；收貨不等於驗收完成，亦未滿足T14同品牌配置、場站、日期及驗收範圍的共同條件，不證明Azure正式開放或台廠收入
verification_needed:
resolution:
-->

<!-- transition
date: 2026-11-28
from: triaged
to: triaged
reason: added_amd_reported_microsoft_lab_receipt_and_early_validation_without_customer_acceptance_or_thesis_clock_refresh
evidence: sources:S35
-->

<!-- research_source
source_id: S36
role: company_release
source_kind: document
publisher: AMD
title: AMD and HPE Accelerate AI Deployment and Enterprise Modernization for Customers
published_at: 2026-12-02
captured_at: 2026-12-02
accepted_at: 2026-12-02
status: active
url: https://ir.amd.com/news-events/press-releases/detail/1308/amd-and-hpe-accelerate-ai-deployment-and-enterprise-modernization-for-customers
locator: HPE ships AMD Helios段落、AMD Helios AI Rack by HPE品牌名稱及Lisa Su引言；原始HTML SHA256 b218292aeea77017f6cfa3d2e77297546ea982ee1a6230ba55322bf10d53fa6d
limitation: 發布方的品牌出貨陳述，未列客戶、場站、配置版本、數量或收入；與HPE同日合作稿保守視為同一消息鏈，不算獨立客戶驗收
independence_group: amd-hpe-20261202
-->

<!-- research_source
source_id: S37
role: company_release
source_kind: document
publisher: HPE
title: HPE and AMD accelerate open at-scale AI infrastructure solutions
published_at: 2026-12-02
captured_at: 2026-12-02
accepted_at: 2026-12-02
status: active
url: https://www.hpe.com/us/en/newsroom/press-release/2026/12/hpe-and-amd-accelerate-open-at-scale-ai-infrastructure-solutions.html
locator: AMD Helios AI Rack by HPE、Accelerating AI transformation with validated designs及Availability段落；以當日可回查網頁正文核對，未取得可重算雜湊的本機原檔
limitation: 與AMD同日合作稿屬同一消息鏈；validated design可用不是客戶具名驗收，且同篇其他產品功能多在2027年供應，不能共用today狀態
independence_group: amd-hpe-20261202
-->

<!-- research_claim
claim_id: C40
label: verified
status: active
claim: AMD與HPE在12/2合作公告明確將出貨動詞對到AMD Helios AI Rack by HPE品牌系統
supporting_source_ids: S36,S37
contrary_source_ids:
as_of: 2026-12-02
basis: AMD正文稱HPE是最新出貨Helios的OEM，兩稿列具名品牌並引用HPE為首批出貨OEM之一；只確認發布方的出貨陳述
boundary: 滿足T6具名品牌與出貨的OR分支，不代表客戶驗收、Azure可用區域、Anthropic同配置交付或台灣供應商收入；兩稿不是兩個獨立驗收來源
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C41
label: verified
status: active
claim: HPE將搭配QFX5252的Helios品牌驗證設計列為12/2已可用，另把同篇多項非Helios產品或功能排在2027年
supporting_source_ids: S37
contrary_source_ids:
as_of: 2026-12-02
basis: 核對具名設計的scale-up QFX5252與scale-out QFX5250分工及Availability清單，逐項對回產品而不把整篇視為同時交付
boundary: 公告未提供可重現的完整配置版本、測項原始結果或具名客戶驗收；同篇Helion是另一平台，不能把其2027年時程當Helios延誤或出貨證據
verification_needed:
resolution:
-->

<!-- transition
date: 2026-12-02
from: triaged
to: triaged
reason: added_hpe_named_shipping_and_staged_availability_without_customer_acceptance_or_thesis_clock_refresh
evidence: sources:S36,S37
-->

<!-- research_source
source_id: S39
role: company_release
source_kind: living_index
publisher: AMD
title: Helios Rackscale Solution：同頁的每顆記憶體頻寬與托盤配置
published_at:
captured_at: 2026-12-21
accepted_at: 2026-12-21
status: active
url: https://www.amd.com/en/products/rackscale-solutions/helios.html
locator: Rackscale Solution Specs 的 Per GPU memory bandwidth、Compute Tray 中 AMD Instinct GPU 段、MI455X 常見問答；12/21 原頁 SHA256 55761c5e56b8625ef870a53139c1ad24da6f7a75f8a3cde9a36325dfe4a6cdf7
limitation: 沿用 S12 官網，同次捕捉已見兩種寫法；不可認定某日改版、其中一段誤植，或把差值解讀為實際降速
independence_group: amd
-->

<!-- research_source
source_id: S40
role: company_release
source_kind: living_index
publisher: AMD
title: AMD Instinct MI455X GPUs
published_at:
captured_at: 2026-12-21
accepted_at: 2026-12-21
status: active
url: https://www.amd.com/en/products/accelerators/instinct/mi400/mi455x.html
locator: GPU Memory 下 Dedicated Memory Size、Type、Stacks of Memory、Peak Memory Bandwidth；原頁 SHA256 85e1913ae818275595cb77b677988d2c70a761af5120825bb473a5bedf50f889
limitation: 每顆產品標稱容量、堆疊數及峰值；非特定機架可用容量、持續頻寬、出貨組合或客戶採購量
independence_group: amd
-->

<!-- research_source
source_id: S41
role: company_release
source_kind: living_index
publisher: AMD
title: AMD Instinct MI450X GPUs
published_at:
captured_at: 2026-12-21
accepted_at: 2026-12-21
status: active
url: https://www.amd.com/en/products/accelerators/instinct/mi400/mi450x.html
locator: GPU Memory 下 Dedicated Memory Size、Type、Stacks of Memory、Peak Memory Bandwidth；原頁 SHA256 96fe3e51a90ed7487418672d577056f25a03e8f1454d580977035d89d654a433
limitation: 每顆產品標稱容量、堆疊數及峰值；非特定機架可用容量、持續頻寬、出貨組合或客戶採購量
independence_group: amd
-->

<!-- research_source
source_id: S42
role: company_release
source_kind: document
publisher: Oracle
title: Oracle Cloud Infrastructure and AMD Helios Build an Open Foundation for AI at Scale
published_at: 2026-10-27
captured_at: 2026-12-21
accepted_at: 2026-12-21
status: active
url: https://blogs.oracle.com/cloud-infrastructure/amd-helios-oci-ai-infrastructure
locator: 日期及 AMD Helios brings the AI system together at rack scale 開頭段落，四卡托盤、整櫃顆數與容量上限
limitation: 原生取件403，經閱讀服務取得官方正文。Oracle 介紹架構，未將數字連到 AMD 初始運行名單中的特定場站、批次或收貨，不作獨立驗收證明
independence_group: oracle
-->

<!-- research_claim
claim_id: C43
label: verified
status: active
claim: AMD 兩款加速器的規格頁皆列每顆尖峰頻寬 23.3 TB/s；MI455X 為 432 GB、12 組記憶體堆疊，MI450X 為 288 GB、8 組，皆為 HBM4
supporting_source_ids: S40,S41
contrary_source_ids:
as_of: 2026-12-21
basis: 同日逐欄核 GPU Memory，同廠、同為每顆規格；容量、堆疊數及每秒資料量各自比較
boundary: 同一發行人兩款型號，不是獨立量測；沒有同條件測試、持續效能或實際供貨占比
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C44
label: verified
status: active
claim: AMD 的 Helios 同頁規格表與 MI455X 問答出現 23.3 TB/s，計算托盤段並列兩款型號並寫每顆 19.6 TB/s
supporting_source_ids: S39
contrary_source_ids:
as_of: 2026-12-21
basis: 同一份網頁原件逐段核對，兩處都是每顆文字，不是將整櫃量與單顆量相減
boundary: 只證實表述不一致；未核定是否屬組態、測試條件或文件版本不同，不選值、不平均、不推定實際效能變化
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C45
label: verified
status: active
claim: Oracle 架構文以 18 個四卡計算托盤、72 顆 MI455X 描述一櫃 Helios，HBM4 容量上限為 31 TB
supporting_source_ids: S42
contrary_source_ids:
as_of: 2026-10-27
basis: 18 × 4 ＝ 72，原文指完整一櫃且用上限語氣
boundary: Oracle 文中架構不是 AMD 10/12 所述初始裝機的交貨清單，未提供相同批次或驗收
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C46
label: inference
status: active
claim: 若只替換型號並假設一櫃 72 顆全同款，兩種標稱容量加總會是 31,104 GB 與 20,736 GB；只知道機架名不足以估算實配容量
supporting_source_ids: S39,S40,S41,S42
contrary_source_ids:
as_of: 2026-12-21
basis: 以 AMD 參考架構的顆數分別乘 432 與 288；Oracle 用前一型號舉例，沒有拿第二種假設冒充其實際配置
boundary: 純情境算術，不把 GB 加總當可用容量、把 Oracle 上限當獨立測試，或從容量推導記憶體廠收入
verification_needed: 需要同一客戶、型號、數量及場站驗收清單，混裝或實際顆數不同則按原件重算
resolution:
-->

<!-- monitoring_item
monitor_id: T17
status: active
claim_ids: C43,C44,C46
metric: AMD 每顆頻寬的同頁差異是否獲得型號、修訂版與測試條件的逐項說明
source_ids: S39,S40,S41
watch_source_ids: S39,S40,S41
frequency: weekly
next_check: 2026-12-28
trigger: AMD 發布更正或同版條件表，能區分每顆峰值與托盤工作點，或逐項改寫原來不一致的兩段
invalidation: 若有原廠更正則保存新舊欄位並按型號縮窄；單段消失不證明誤植，未取得客戶驗收仍不能支持 T14
-->

<!-- research_source
source_id: S43
role: company_filing
source_kind: document
publisher: Anthropic PBC
title: Form 424B4 — AMD Agreement and Hardware Supply Agreement with AMD
published_at: 2026-11-19
captured_at: 2026-12-27
accepted_at: 2026-12-27
status: active
url: https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm
locator: SEC 0001628280-26-074944；搜 AMD Agreement 與 p.180 的 Under the Hardware Supply Agreement with AMD，對照價格與融資條件、初始容量支出、增購及終止條款。
limitation: 發行人對合約的摘要，不是廠商訂單、場站驗收、現金支出明細或 AMD 已認列收入。
independence_group: anthropic
-->

<!-- research_claim
claim_id: C47
label: verified
status: active
claim: Anthropic 7 月簽下 MI450 系列 Helios 框架，承諾在 2027 曆年取得首批算力；可向核准廠商買系統或經第三方取得使用權。部署提案的價格、融資、採購與容量等條件須滿足或獲 Anthropic 豁免。
supporting_source_ids: S43
contrary_source_ids:
as_of: 2026-11-19
basis: 同申報 AMD Agreement 與合約義務段；買方除 AMD 重大違約未補正外不可自行取消。無固定期限，雙方履約且訂購容量全數交付後 12 個月自動終止。
boundary: 有條件不等於可隨意取消，取得算力不一定是直接買機櫃；未識別供應商、場站與驗收。
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C48
label: verified
status: active
claim: 合約沒有固定承諾金額。僅在首批承諾容量全數取得的假設下，Anthropic 估計合約期間合計支出超過 200 億美元，未列入該頁前述合約義務表。
supporting_source_ids: S43
contrary_source_ids:
as_of: 2026-11-19
basis: 美元、整個合約期、僅首批全數取得情境；另有潛在增購安排，股權承諾另列。
boundary: 不是下限保證、2027 年度預算、已付款、AMD 營收或台廠訂單；不能與股權投資相加。
verification_needed:
resolution:
-->

## 新手先讀：這篇在講什麼

### 1 月 1 日｜有機櫃在跑，為什麼還說第四季目標沒過？

先問「誰交了什麼給誰」。假設車廠說新車已出貨，車隊也說在試車，還缺什麼？要對上車型、交付批次與日期，才知道試的是不是這一款。

**證實**：[AMD 在 10 月](https://newsroom.amd.com/news/ocp-2026-amd-ceo-lisa-su-keynote-takeaways/)提到 OpenAI 等客戶已有初始系統運行；[12 月的公告](https://ir.amd.com/news-events/press-releases/detail/1308/amd-and-hpe-accelerate-ai-deployment-and-enterprise-modernization-for-customers)則確認 HPE 已出貨。品牌出貨這一關已過，不能因雲端區域還沒核清就把整個下半年判為落空。[C29、C31、C40]

**推論**：兩件事可以同時為真，但未必是同一台機器。看 [OpenAI 的 12 月軟體測試](https://openai.com/index/voyager/)，就會發現文中用來實測的是 MI355X；提到 MI455X 時，談的是訓練模型為它寫程式。寫給某款晶片的程式，不能證明客戶已用那款機櫃跑服務。[C49]

**待驗證**：截至 12 月 31 日，所查文件仍無法把 OpenAI、具名品牌機櫃和運行日期或部署範圍連起來。按事前規則，第四季這項時程判定未達；這不代表機器沒運行，也不是公司宣布延期。下次若只看到出貨量，請先問：哪個客戶、哪個機型、何時上線？若後來取得有日期的紀錄，再分列當時能知道的事與事後證明的事。

### 12 月 27 日｜買一整櫃，還是租到同樣的算力？

**證實**：[Anthropic 的申報文件](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm)說明，買方可以買機櫃，也可以透過服務商使用。買方承諾在 2027 年取得首批算力，卻沒有約定固定美元金額。只有首批全數取得時，買方才估計整段合約支出會超過 200 億美元。[C47、C48]

**推論**：這像自購貨車和向車隊租運力。貨都能送到，但付款對象和時間不同。把首批算力的整期支出、合作上限 2 GW、最高 50 億美元的股權投資放在一起，算不出 AMD 當季收入或台廠分單。[C5、C47、C48]

**待驗證**：如果是服務商先買設備，誰會留下收貨紀錄？先找採購方和場站，再核對上電、客戶驗收和供應商認列期間。AMD 說已有工作負載運行，不等於 Anthropic 已驗收首批容量。[C31、T15]

### 12 月 21 日｜兩櫃都叫 Helios，記憶體就一樣多嗎？

**證實**：先看容量，再看頻寬。容量像倉庫能放多少貨，頻寬像每秒能搬多少貨。AMD 兩款晶片的規格頁列出相同的尖峰頻寬，但每顆容量分別是 432 GB 和 288 GB。[C43]

**推論**：Oracle 介紹的設計是 18 個托盤，每盤 4 顆 MI455X，合計 72 顆。用這個顆數試算：全配 MI455X 是 72 × 432 ＝ 31,104 GB；假設改成全配 MI450X，就是 72 × 288 ＝ 20,736 GB。後一個是比較用的假設，並非 Oracle 說它買了這一櫃。[C45][C46]

**待驗證**：原廠機架頁一處寫每顆 23.3 TB/s，托盤段卻寫 19.6 TB/s。遇到這個差異，你會先問哪一款、哪個版本，還是直接挑最大的？T17 會追原廠更正及工作條件，T14 另查客戶驗收。兩個數字先保留，不能拿來宣稱機器變慢或賣得更多。[C44]

**12/14補讀10月原稿：量產是階段詞，不是收入表。** [營邦10/23法說摘要](https://www.aicipc.com/resources-detail/20261023/)
已自述Helios平台進入量產階段，不能仍只用6月展示概括公司說法；但沒有對上AIC自有品牌型號、
客戶驗收分母或Helios財務。[S38/C42]

讀者可問：說的是平台量產，還是公司已交付特定型號？
客戶收了多少、公司認了多少收入？這需要同產品及期間原件，不能用整體AI成長代答。
這是新辨識的舊來源，不是12月新量產事件；12/21補同型號交付與財務，T5/T12原門檻及主命題時鐘不動。

**12/2 補充：這次「已出貨」對上了具名品牌，但仍不是客戶驗收單。** AMD 與 HPE 同日公告把出貨寫到 **AMD Helios AI Rack by HPE**；HPE 也把對應網路驗證設計列為當日可用。這比只有藍圖或品牌預告多走一步，卻仍缺客戶、場站、配置版本與驗收結果。同篇另有 2027 年才供應的產品，不能把整篇都讀成現在可用。[S36][S37][C40][C41]

**11/28 補充：收貨不是驗收，試跑不是正式服務。** AMD 新稿把 Microsoft 的進度寫到秋季收貨及研究實驗室初期驗證；仍缺同一品牌配置、具名場站與驗收結果。這是有用的新細節，但不是另一份客戶獨立確認，也不能把緯穎接成供貨商。[S35][C39]

**11/23 補充：同品牌的不同網路配置，進度不能互借。** AMD 與 Arista 的新白皮書仍在談實驗室網路驗證，與既有 AMD 客戶試機敘述必須並列核對。尚不清楚兩份文件的配置與資訊截點是否一致，不能直接說出貨公告被推翻，也不能把其他配置的進度移過來。[S34][C38]

**11/21 補充：品牌方案已具名，交付結果仍要另外查。** Dell 已公開自家 Helios 方案與部署維護分工；Supermicro 同篇的「已出貨」則指新一代處理器伺服器，不能直接移到 Helios。讀新聞先把動詞對回產品，再問客戶何時收到。[S32][S33][C36][C37]

**11/18 補充：流程公開，不等於結果公開。** Microsoft 新文說明 Helios 的配置基準、整群測試與修復後重驗；這能幫助我們知道該問什麼，但還不是具名場站的驗收報告或雲端可用區域。[S30][C34]

**11 月的新進度：** AMD 11/3 財報稿稱 Anthropic、Meta、Microsoft、OpenAI 與 OCI 正在首批 Helios 上跑模型與工作負載；相較 10/12 初始系統名單，新列了 Anthropic。這仍是同一供應商的陳述，不是五份獨立客戶驗收，也不等於雲端客戶已能購買服務。[S26][S28][C31]

11/4 季報另界定 AMD 供應部分產品、但不出售完整 Helios 機櫃；整櫃交付與產品收入仍須分開追。[S29][C32]

### 名詞小字典

- **首批容量**：分批取得算力時的第一批，不含之後可選擇追加的部分，也不能直接當成整份合作的上限。
- **MI450X**：Helios 可搭配的另一款加速器，名稱只差一個數字，記憶體容量就不同。
- **GB／TB／TB/s**：前兩項是資料容量單位，最後一項表示每秒可傳輸的資料量。
- **QFX5252／QFX5250**：HPE在這份公告中分別指定用於機櫃內擴展與機櫃間、前端及儲存連線的網路設備型號；型號讓責任較清楚，但不是完整版本與測試通過紀錄。[S37]
- **Dell PowerRack**：Dell 文中承擔網路與儲存的機架方案名稱；品牌名稱本身不是 Helios 客戶驗收結果。[S32]
- **Helion**：Supermicro 同篇公告中的另一個機架平台，偏重處理器運算及部署彈性；名稱只差一個字母，也不能與 Helios 共用出貨判定。[S33]
- **EPYC／Pensando**：AMD 的伺服器處理器與網路產品家族名稱；出現在 Helios 組成表可協助分工，不能只靠家族名判定固定料號、版本或整櫃資格。[S27]
- **MI355X／MI400／MI450**：本文出現的 AMD Instinct 產品型號或系列名稱；先辨識是哪一代、哪一個具名系統，再讀出貨及上線進度，不能只因品牌相同就共用驗收結果。[S12][S25]
- **機架級系統（Rack-scale）**：把運算晶片、網路、電力、散熱與軟體整合成一整櫃交付；它比單顆晶片更接近可用設備，但不代表客戶已正式上線。
- **燒機（Burn-in）**：讓整套設備持續承受工作負載，找出短時間開機不容易出現的故障；方法已寫清楚，不等於某批設備已通過。[S30]
- **參考設計（Reference design）**：平台方公開的整體藍圖與共同介面，讓製造夥伴能做自己的品牌系統；藍圖本身不一定是平台方直接出售的成品。
- **品牌系統**：整機廠依參考設計選定零件、韌體與製造版本後，以自己的產品名稱交付；它仍要另做資格驗證與客戶驗收。
- **開放式寬機架（Open Rack Wide／ORW）**：為高密度人工智慧設備設計的雙寬機架標準，提供較高功率、液冷、較寬托盤與共同機械介面。
- **第三代開放式機架（Open Rack v3／ORV3）**：Open Compute Project 的第三代機架規格家族；它與較寬的 ORW 都提供共同機械與設施介面，但不是同一份完整產品資格。
- **運算托盤（Compute tray）**：可抽換的運算模組，通常承載主機處理器、加速器、記憶體與網路介面；一個托盤合格不等於整櫃合格。
- **交換托盤（Switch tray）**：承載機架內高速交換晶片與管理元件，讓多個運算托盤互相傳資料。
- **機架內擴充（Scale-up）**：讓同一台或同一機架內的多顆加速器像更大的共同運算單元一樣協作。
- **跨機架擴充（Scale-out）**：用網路把多個機架或伺服器連成更大的叢集；機架內外的頻寬、延遲與故障責任不同。
- **電力架與垂直匯流排（Power shelf／busbar）**：集中轉換、監控並沿機架分配電力的模組與導體；有電不等於每個托盤在負載變化下都穩定。
- **液冷分歧管與快接（Cooling manifold／quick disconnect）**：把冷卻液分送到運算與交換托盤，並允許維修時快速接合或分離的管路介面。
- **機架管理控制器（BMC／rack manager）**：監控電力、溫度、風扇、漏液與硬體狀態，並執行啟停、告警、更新或隔離等低階管理工作。
- **軟體堆疊（Software stack）**：讓驅動、運算函式庫、框架與機群管理共同操作硬體；硬體能開機不等於工作負載已可持續運行。
- **ROCm**：AMD 的開放式人工智慧運算軟體平台，涵蓋驅動、函式庫與開發工具；軟體名稱出現在方案中不等於特定版本已通過整櫃驗證。
- **Redfish**：DMTF 定義的硬體管理資料模型與介面，可描述系統、盤點、更新與遙測；能讀到資料不等於數值已校正或系統已驗收。
- **可維修性與生命週期控制（Serviceability／lifecycle control）**：設備能否快速定位故障、抽換模組、更新版本、復原並持續管理整個機群的能力。
- **開始生產（Production）**：製造端已進入生產階段；這比只有設計圖更前進，但不等於產品已送到客戶手上。
- **實際出貨（Shipment）**：產品真正離開供應端並交付客戶；預告未來會出貨，不等於已發生出貨。
- **收貨（Accepting delivery）**：設備已被接收；這個用語本身沒有保證客戶完成全部測試或簽署驗收，不能把「收到」翻成「驗收通過」。[S35]
- **客戶測試與驗證（Validation）**：客戶仍在確認系統能否穩定執行自己的工作；開始測試不等於已通過、採購或部署。
- **正式上線（Online）**：系統已接通並投入運行；本文來源中的預計上線，不等於截至資料日已上線，也不自動代表已對外商用或已有收入。
- **部署（Deployment）**：把設備放進實際環境、接好並開始使用的過程；可以是一小批，也可以是後續擴張，必須看日期、範圍與容量。
- **雲端產品規格（SKU）**：雲端客戶可以選購或使用的具體產品配置；被預告的規格不等於已普遍開放使用。
- **即將推出（Upcoming）**：產品已被預告，但尚未證明進入測試開放或正式推出。
- **測試開放（Preview）**：產品開放給部分使用者測試；仍可能限制區域、名額、功能與服務承諾。
- **正式推出（Launched／GA）**：產品已進入正式供應狀態；仍要另外看可用區域、使用量與收入。
- **可用區域**：雲端產品實際在哪些資料中心區域可選用；公布型號但沒有區域，仍不能證明客戶可以立即使用。
- **利用率**：設備真正被工作負載使用的程度；設備已安裝，不等於一直在有效運轉。
- **吉瓦（GW）**：十億瓦，本文用來描述大型人工智慧基礎設施的電力規模；它是容量尺度，不是設備台數或採購金額。
- **最高可達（Up to）**：合作或容量的上限，不是目前已啟用、已採購或最後一定會達到的數量。
- **具名客戶**：公開文件直接點名的客戶；被點名比匿名市場傳聞更具體，但仍要分清預告、測試與實際使用。
- **生態系夥伴**：公開參與設計、製造、封裝或材料供應的公司；被列名只能證明合作角色，不能自動推成新增訂單、收入或毛利。
- **Helios**：AMD 的機架級人工智慧系統平台名稱，也就是本文追蹤的整櫃系統。
- **MI455X**：AMD 的 Instinct 加速器型號，是 Helios 裡執行人工智慧運算的核心晶片。
- **ND MI455X v7**：微軟 Azure 雲端虛擬機器的規格名稱；它是一個雲端產品型號，不是硬體出貨數量。
- **高架扇出橋接（EFB）**：用橋接結構連接同一封裝內多顆晶片的先進封裝路徑；合作文件出現此技術，不代表封裝商已有可辨識訂單。
- **2.5D 封裝**：把多顆晶片放在中介層或橋接結構上互連的封裝方式；具備技術能力不等於已進入具名產品量產。
- **客製晶片（ASIC）**：為特定客戶或任務設計的晶片；雲端客戶可能同時採用客製晶片與外部加速平台。
- **多架構共存**：同一客戶同時使用不同供應商或自研晶片；單一平台上線不等於其他架構被完全取代。
- **整機代工（ODM）**：把伺服器或機架系統設計、組裝並交付客戶的製造角色；合作列名不等於已取得新增份額。
- **機構件**：承載並固定機架、運算托盤與其他零件的結構；參與設計不等於量產數量或收入已確定。
- **載板**：承接晶片封裝內部電性連接與支撐的基礎材料；廣泛 AMD 合作不等於 Helios 專屬訂單。
- **資格認證（Qualification）**：客戶或平台確認產品符合規格與可靠度要求的過程；參與認證不等於已通過或已量產。
- **規格（Specification）**：把適用範圍、要求與介面寫成可核對文件；符合一份基礎規格，只回答該文件範圍內的要求。
- **文件版本（V1.0.0／V1.0.1）**：同一規格名稱的明確修訂身分；測試結果與主張都要綁回實際使用的版本。
- **千牛頓（kN）**：力的單位，1 kN＝1,000 N；它不是公斤，也不能在不知道支點分布時直接當成單點地板反力。
- **NIST**：美國國家標準暨技術研究院；本文只引用其 SI 單位換算，不用它替任何機架或產品背書。
- **UL 認證**：依適用安全標準與認證程序完成的正式結果；規格要求未來在設計驗證階段做認證，不等於產品已取得認證。
- **額定載重（Payload rating）**：指定機架配置可承接的安裝物質量上限；要先看是否包含機架本體、支撐件與附件，不能直接當成地板單點受力。
- **載重分布與重心**：同樣總質量放在不同高度、前後位置或支點上，會產生不同變形、輪載與傾倒風險；總重量相同不代表機械條件相同。
- **移動穩定（Relocation stability）**：機架在場內搬動或傾斜時不傾倒的能力；空櫃與滿載櫃的最壞情境可能不同，要分開測。
- **靜態穩定（Static stability）**：機架定位後受到傾斜或水平外力時仍不傾倒的能力；它不是載重額度，也不能替代運輸測試。
- **裝箱穩定（Crated-rack stability）**：機架連同運輸包裝成為另一個受測物後的抗傾倒條件；包裝通過不等於拆箱後或移動中的機架通過。
- **工程驗證／設計驗證（EVT／DVT）**：先以工程樣品找設計問題，再以較固定版本做正式設計驗證或認證的階段；進入某階段不等於測試已通過。
- **配置身分證（Configuration passport）**：本文給「硬體、韌體、軟體、網路、電力、冷卻、場站與測試條件版本清單」的白話名稱；它讓測試結果能對回真正受測的那一櫃。
- **工廠盤點檔（Factory inventory）**：機櫃離廠時記錄托盤、交換器、電力架、序號與數量的清單；名稱相同但盤點不同，不能直接共用結果。
- **物料清單（BOM）**：製造某個品牌型號所需的硬體零件與版本清單；參考設計不等於每家整機廠採用相同物料。
- **軟體物料清單（SBOM）**：列出韌體或軟體元件與目標版本的清單；本文引用的 NVIDIA 範例用它核對應更新到哪個版本，不代表所有業者都用同一格式。
- **黃金配置（Golden configuration）**：已經測過並被允許複製部署的基準版本；只有名稱相同、版本不同的機櫃不能自動繼承它的資格。
- **回歸測試（Regression test）**：硬體、韌體、線纜或其他關鍵配置改變後，重跑受影響測項，確認原本通過的功能沒有退步。
- **變更控制（Change control）**：記錄誰改了什麼、為什麼改、影響哪些測項，以及是否要回退或重新簽核的管理方法。
- **機櫃啟用（Rack bring-up）**：機櫃抵達場站後，依序盤點、供電、設定、更新、連線、測試並交接的過程；成功開機只是其中一步。
- **生產交接（Production handover）**：工程團隊把已驗證的配置、測試結果、告警基準、維護方法與簽核交給日常營運團隊；交接完成仍不等於已有大量利用率或財務貢獻。
- **COMPUTEX（台北國際電腦展）**：業者展示新產品、設計與合作的展會；展位能運作或新聞稿預告量產，不等於客戶已驗收、出貨或形成收入。
- **以 Helios 為基礎（Helios-based）**：系統以 Helios 架構為基礎，但不必然代表每個零件都只供 Helios 使用。
- **Helios 專屬（Helios-specific）**：文件明確把產品或出貨限定到 Helios；一般 AMD 合作不能自動改寫成專屬供應。
- **可辨識收入**：公司財報或說明能把收入與具名產品、客戶或業務分部合理連結，而不是只看產業總需求。
- **日月光／矽品／力成（ASE／SPIL／PTI）**：三家台灣封裝測試業者的中英文名稱；被 AMD 文件列為合作角色，仍不等於已有 Helios 訂單或財務貢獻。
- **現金流足跡**：訂單與收入最後是否轉成現金，並能在存貨、應收帳款或營業現金流看到合理變化。
- **Data Center（資料中心）分部**：AMD 按業務管理的財務分類，合計多類資料中心產品；不是單一 Helios 機櫃或 MI450 的產品帳。

### 三句話抓重點

- 一套整櫃架構可以先是公開藍圖，再由製造夥伴做成品牌系統；12/2已有HPE具名品牌出貨公告，但發布方說已出貨仍不等於客戶已完成驗收。[C40]
- 一整櫃還要讓運算、兩類網路、供電、液冷、控制軟體與維修共同通過；結果只屬於受測版本，關鍵配置改變後還要判斷哪些測項必須重跑。
- 台灣公司被列為生態系夥伴，只能證明合作角色；還要看到具名產品、量產出貨、可辨識收入與現金流足跡，才能談公司受惠。

### 為什麼重要

把人工智慧機櫃想成一棟要交付的建築：參考設計像共同藍圖，整機廠把它做成品牌系統才像
承包商蓋出建物；出貨是送到現場，整櫃資格與客戶驗收像驗屋，正式上線才像住戶真的入住。
合作名單只表示參與工程，還不是每家公司已經收款。這篇因此把藍圖、品牌系統、整櫃驗證、
客戶採用與公司財務分開，避免把前一層的進度直接當成下一層已完成。

### 接下來怎麼追

- HPE已出現具名品牌出貨公告；下一步要把同一配置接到客戶收貨、場站及驗收範圍，其他品牌則各自追蹤，不能共用進度。[C40][C41]
- 要求具名整機廠公開品牌型號、配置身分證，以及運算、網路、供電、液冷和維修共同通過的驗收與變更後重驗範圍。
- 機械資料要再拆成介面版本、載重構成、重心與支點、空櫃／滿載／裝箱試件、搬運路徑、地板反力及場站簽核，不能只收一個最大公斤數。
- 再看各客戶是否由產品預告或測試，前進到可用區域、正式上線與可描述的部署範圍。
- 最後查台灣公司自己的季報、法說與重大訊息，是否同時出現具名產品、量產出貨及財務足跡。

### 想一想

- 同一篇公告同時有「現在可用」和「明年供應」，你能逐項指出各自修飾哪一種產品嗎？
- 設備已送到實驗室，還缺哪些資料，才能說客戶已驗收、雲端服務已開放？
- 如果工廠已能生產，但客戶仍在測試，哪一個部署關卡尚未完成？
- 如果平台方只提供藍圖，誰要把零件做成可出貨的品牌系統，並對整櫃結果負責？
- 如果一份文件只證明托盤能裝進共同介面，為什麼還不能說整櫃一定承得住、搬得動或進得了機房？
- 產品頁只寫「即將推出」，和「已可使用」之間還差哪些證據？
- 一家公司被列為合作夥伴後，還要看到哪些公司級資料，才能把「參與」升級成「受惠」？
- 當客戶同時使用不同運算架構時，單一平台上線是否一定代表整體支出增加？

## 先看一整櫃有哪些共同責任

機架級系統不是把很多加速器塞進同一個外殼。運算、資料移動、電力、液冷、控制與維修都要
共享同一個機械和版本邊界；任何一層失效，都可能讓整櫃降速、停機或無法交付。

| 本文八條責任線 | 它負責什麼 | 本輪可確認的 Helios 設計 | 整櫃要驗收什麼 | 不能直接推成 |
| --- | --- | --- | --- | --- |
| 1. 機架與共同介面 | 固定寬度、托盤、電力、冷卻與抽換介面 | 採 Open Rack Wide 雙寬參考設計 [S12][S14] | 品牌系統的尺寸、承重、接點、安裝與機房相容 | 採用標準就已取得 OCP 認證或客戶驗收 |
| 2. 運算托盤 | 承載主機處理器、加速器、記憶體與網路介面 | AMD 公開 CPU、GPU、AI NIC 與 DPU 的托盤角色 [S12] | 型號、版本、功耗、熱、資料正確性與可抽換性 | 元件規格可用就代表整個托盤或整櫃合格 |
| 3. 機架內交換 | 讓多顆加速器在同一機架內高頻寬協作 | 交換托盤與 scale-up cartridges 使用 UALink over Ethernet [S12] | 拓撲、頻寬、壅塞、錯誤恢復與多托盤壓力 | 峰值頻寬等於工作負載長時間有效效能 |
| 4. 跨機架與前端網路 | 把機架接成叢集，並處理儲存、安全與用戶流量 | AI NIC 負責 scale-out，DPU 卸載網路、儲存與安全 [S12] | 跨機架流量、故障隔離、重試、儲存和前端服務 | 機架內網路通過就等於整個資料中心可用 |
| 5. 集中供電 | 轉換、監控並把電送到每個托盤 | Power shelf 經垂直匯流排管理與分配整櫃電力 [S12] | 穩態與突波負載、保護、備援、遙測與維修隔離 | 電力架存在就代表機房供電、備援與效率都完成 |
| 6. 液冷迴路 | 把冷卻液送到運算與交換托盤並帶走熱 | Cooling manifold 透過快接向托盤分配冷卻液 [S12] | 流量、壓差、溫度、漏液、材料相容與單托盤隔離 | 接上水管就代表散熱容量、可靠度與維修都通過 |
| 7. 控制與軟體 | 啟動硬體、執行工作負載並管理整個機群 | BMC 管理交換托盤，ROCm 支援框架、觀測與生命週期 [S12] | 驅動、韌體、函式庫、框架、遙測、更新與復原 | 硬體開機或單次跑分等於生產工作負載穩定 |
| 8. 可維修與營運 | 在不中斷整個機群下定位、抽換與恢復故障模組 | 模組化托盤及整合電力、冷卻、網路連接主打低干擾更換 [S12][S13] | 故障定位、抽換時間、備品、版本控制與復原後重驗 | 設計宣稱可維修就等於客戶現場達成可用率 |

八條責任線只是把整櫃驗收拆成可查問題，不是固定上下游、產品規格比較或供應商排名。AMD 頁面
上的效能與頻寬數字屬公司設計值；本文不用它們證明客戶實測、競品高低或台灣公司收入。

## 相容不等於可搬、可落地：六張機械資格護照

**第一張只回答「裝不裝得進去」。** OCP 的 ORW Base Specification V1.0.0 把自己定位為
共同硬體介面的最低要求；第 4.2 節更明文不規定外部深度、高度、底座幾何或最大載重。載重配置、
包裝、運輸物流、機架移動與基礎設施限制都留給個別實作處理 [S22]。因此「符合 ORW Base」
可以支持托盤、導軌、匯流排與附件對到共同介面，卻不能單獨支持某一品牌機架的承重、搬運、
包裝或機房進場資格。

**第二張才開始回答「特定實作承多少」。** Meta 的 ORW Design Specification V1.0.1 是一個
個別實作，不是 ORW Base 的通用載重保證。它要求含允許支撐／補強件的 frame 最低額定載重為
4,700 kg，而且不把機架 frame 自身質量算入這個 payload；但匯流排、IT gear、層架、交叉撐、
分歧管、canister chassis、線纜、門板、側板與其他附件都要占用額度。文件還提醒，載重能力會受
設備重量分布、交叉撐數量與位置、包裝及測試要求影響，沒有交叉撐的 frame 載重並未由 Meta
評估，特定配置仍須另行驗證 [S23]。所以看到 4,700 kg，先問「哪一版 frame、用了哪些補強、
內含哪些附件、重量放在哪裡」，不能把數字貼到所有 ORW 或 Helios 系統上。

| 六張機械資格護照 | 受測物／狀態 | 本輪規範能確認 | 品牌系統仍要交付 | 不能跨帳推成 |
| --- | --- | --- | --- | --- |
| 1. 共同介面 | ORW frame 與托盤、導軌、匯流排、附件的接點 | Base 固定關鍵尺寸與公差 [S22] | 品牌型號的介面版本、尺寸報告與互裝結果 | 介面相容等於載重、運輸或客戶驗收通過 |
| 2. 結構載重 | 固定補強與完整安裝物的特定 frame 配置 | Meta 實作要求最低 4,700 kg payload；frame 自重不計、所有安裝物占額度 [S23] | BOM 質量表、位置、重心、補強、支點、變形與安全係數 | Meta 實作額度等於所有 ORW／Helios 機架額度 |
| 3. 移動穩定 | 滿載櫃與空櫃兩種 relocation 試件 | Meta 實作要求兩者分別符合 10° 傾斜不傾倒 [S23] | 輪組或搬運器、坡道／門檻、速度、方向、路徑與通過結果 | 滿載通過就代表空櫃也通過，或靜止承重就代表搬得動 |
| 4. 靜態穩定 | 定位後的滿載櫃 | Meta 實作要求符合 10° 傾斜或 250 N 推力條件 [S23] | 受力方向、高度、leveler／anchor 狀態、最壞重心與正式報告 | 250 N 是 payload、輪載、地板載重或運輸衝擊 |
| 5. 裝箱運輸 | rack 與 shipping crate 組成的最壞情境試件 | Meta 實作列 17° 前／後／側裝箱穩定條件 [S23] | 包材版本、固定點、總包裝質量、衝擊／振動與到貨檢查 | 17° 比 10° 大，所以拆箱、移動與營運狀態一定更安全 |
| 6. 場站交接 | 實際機架、搬運路徑與機房支承面 | Base 只提醒 infrastructure constraints 會改變 footprint、height 與 packaged weight [S22] | 月台、門、電梯、坡道、轉彎、地板集中／滾動反力、定位與 site sign-off | 機架實驗室通過等於每個資料中心都可進場與落地 |

Meta 同一張環境測試表還把 preliminary EVT 與 formal UL certification DVT 分開：relocation
要測滿載與空櫃，static stability 測滿載，crated-rack stability 又換成裝箱後最壞情境 [S23]。
這些角度與推力不是一條可以互相比大小的排名；試件、支承面、受力方向與失效模式不同，17°
裝箱條件不能替 10° 空櫃／滿載 relocation 背書，進入 DVT 也不能改寫成已取得認證。

### 兩個單位換算，只用來防止把公斤、牛頓與地板反力混成一帳

NIST 的 SI 指南給定標準自由落體加速度 9.80665 m/s²，且 1 kgf＝9.80665 N [S24]。若只做
量綱教學，Meta 的 4,700 kg payload 在標準重力下對應
`4,700 × 9.80665 = 46,091.255 N ≈ 46.1 kN` 的 payload 自身標準重量；250 N 水平推力則約為
`250 ÷ 9.80665 = 25.4929 kgf ≈ 25.5 kgf`。前者仍不含 frame 自重，後者只是力的另一種表示，
絕不是「只能承 25.5 kg」。實際地板、輪子、leveler 或 anchor 各自承受多少，還要加回 frame、
包裝與搬運器質量，再用真正的重心、支點幾何、加速度與路徑求反力；不能把 46.1 kN 平均除以
一個想像中的四個腳，就宣稱場站已通過。

這是 `N=1` 份 Meta 實作規範的確定性單位換算，不是機架樣本或破壞試驗；沒有 sampling SE／t。
Python `Decimal` 與 `awk` 兩條獨立路徑均重算為 46.091255 kN 與 25.4929053244 kgf。算術一致
只證明換算可重現，不消除品牌配置、材料、補強、載重分布、測試、運輸與場站的不確定性，
因此不進跨產品 comparison ledger。

### 多空小作文要共用同一份機械資料包

- **多方可寫到哪裡**：若具名品牌機架能在固定配置下交付介面、結構、滿載／空櫃移動、
  裝箱運輸與場站通過資料，價值可能由鈑金製造延伸到結構設計、補強、包裝、搬運工具、路徑／
  地板工程與驗證服務；能重複交付證據包的整合商，比只有展會展示更接近可規模部署。
- **空方可寫到哪裡**：開放介面也可能擴大合格供應商，補強與附件會吃掉 payload 並增加包裝
  與運輸負擔，舊機房的門、電梯、坡道或支承面可能成為部署瓶頸。4,700 kg 是 Meta 特定實作
  的規範值，不是 Helios 成品、AIC 機架或客戶場站的通過結果，更不是出貨、收入或毛利分母。
- **共同裁決資料**：品牌 SKU／revision、frame 與完整安裝物質量、逐項 payload ledger、載重
  位置與重心、補強與支點、空櫃／滿載／裝箱試件、方法與 pass／fail、原始報告、運輸路徑與
  地板反力、site acceptance、設計變更後重驗、實際出貨及公司財務。少任何一層，就停在該層。

## 再分清參考設計、品牌系統與客戶機群

**本輪修正：** 原判讀把 AMD 所稱「已進入生產」寫成已跨過只有參考設計的階段；2026-08-12
接受的 AMD 現行常見問答卻明確說 Helios 是提供給 OEM／ODM 的參考設計，不是 AMD 直接出售的產品。
目前較精確的讀法是「參考設計與合作製造已前進」，但品牌型號、整櫃資格、客戶交付與機群仍要分開。

| 本文五種交付物 | 誰要交付 | 必須固定什麼 | 本輪證據 | 不能直接推成 |
| --- | --- | --- | --- | --- |
| 1. 開放標準與參考設計 | 標準組織與平台設計方 | 機架介面、元件角色、網路、電力、液冷與軟體藍圖 | OCP 已列 ORW 規格；AMD 把 Helios 定義為 ORW 參考設計 [S12][S14] | 市場上已有可採購的單一 AMD 成品 |
| 2. 整機廠品牌系統 | OEM／ODM 與供應鏈 | 品牌型號、BOM、板卡、托盤、韌體、冷卻與製造版本 | Dell 11/16 已具名 Helios 品牌方案與整合責任；仍未在該文交付完整 BOM、版本及客戶驗收資料 [S32] | 所有夥伴使用同一配置、已量產或已有訂單 |
| 3. 整櫃資格與驗收資料包 | 整機廠、平台方與客戶工程團隊 | 八條責任線的測試條件、版本、結果、變更與回退 | 目前沒有捕捉到一套具名品牌系統的完整公開資料包 | 單一托盤、網路、電力或液冷測試能替整櫃背書 |
| 4. 出貨與現場接收 | 製造商、物流、資料中心與客戶 | 序號、數量、日期、場址、安裝、機房介面與接收結果 | AMD 10/12 稱交付與部署進行中，並稱四家初始系統已安裝運行；未列固定品牌配置、數量或客戶接收文件 [S26] | 供應商進度自述等於每家客戶獨立驗收 |
| 5. 生產機群與財務 | 客戶營運、平台與供應商財務團隊 | 上線規模、工作負載、可用率、重複出貨、收入、毛利與現金流 | 初始運行與驗證進度已有 AMD 自述；規模、利用率及台灣公司財務仍未證 [S26] | 合作名單、容量上限或單次上線等於持續獲利 |

這五種交付物可以由不同公司負責，也可能部分並行；它們不是一條所有系統必然同速通過的直線。
參考設計的價值是讓介面與責任更容易共用，不是把資格、互通、量產與客戶營運自動完成。

## 同一型號還要有一張配置身分證

**先固定你測的是哪一櫃。** 同一個平台名稱可以有不同托盤數、硬體修訂、韌體、網路拓撲、
電力與冷卻條件。NVIDIA 的機櫃啟用清單是一個具體例子：它先匯入工廠盤點檔，核對運算托盤、
交換托盤與電力架數量，再記錄序號、網路與設定；這不是 Helios 已通過的證據，只示範如何避免
把「同名機櫃」誤當成「同一配置」[S16]。

**再把測試結果綁到同一版本。** 盤點硬體只回答「有什麼」，還要用 BOM／SBOM、目前與目標
韌體、軟體映像、網路設定、場站輸入及測試條件回答「用哪個版本、在哪種環境通過」。DMTF
Redfish 把軟硬體盤點與更新服務、遙測服務做成不同的機器可讀資源，能協助記錄與觀察；資料模型
存在本身卻不等於感測器已校正、門檻合理或整櫃已驗收 [S18]。

**任何關鍵變更都要決定重跑哪些測試。** NVIDIA 要求初次安裝、韌體升級，以及托盤、交換器、
線纜等維修替換後重新啟動並驗證服務、連線、交換網路與點對點拓撲；Google 的 ORV3 實作規格
也要求以共同決定的最壞情境測試、審查資料並記錄設計變更 [S17][S19]。這些是競品與通用機架的
方法證據，不是 Helios、任何品牌型號或台灣公司的資格結果。

| 本文六個配置欄位 | 要留下什麼 | 它防止哪種誤讀 | 變更後先問什麼 |
| --- | --- | --- | --- |
| 1. 工廠硬體與盤點 | 品牌型號、托盤／交換器／電力架數量、料號、序號、硬體修訂 | 同型號就一定同 BOM | 零件、數量或修訂是否改變，影響哪條責任線？ |
| 2. 韌體、軟體與 SBOM | 每個元件目前／目標韌體、作業系統、驅動、函式庫、管理映像 | 更新一個元件不會影響其他層 | 相容矩陣、更新順序、回退與穩定測試要不要重跑？ |
| 3. 網路、拓撲與設定 | 位址、命名、機架內外連線、線纜、設定檔與修改紀錄 | 連得上就代表拓撲和效能都正確 | 路徑、頻寬、錯誤恢復與點對點拓撲是否仍一致？ |
| 4. 電力、冷卻與場站輸入 | 供電、備援、冷卻水溫／流量／壓力、環境與機房介面 | 工廠測過就能直接搬到任何機房 | 場站條件是否仍在資格包絡內，需不需要重做熱與功率測試？ |
| 5. 工作負載、條件與基準 | 測試版本、負載、持續時間、通過門檻、效能／熱／功率／穩定基準 | 單次開機或峰值跑分等於長期可用 | 原測試是否涵蓋這次變更與最壞情境？ |
| 6. 簽核、交接與變更紀錄 | 技術／客戶簽核、未解問題、監測基準、維護計畫、改版與重驗範圍 | 文件交付就等於生產機群已穩定 | 誰核准變更、誰驗證、誰接手營運，結果綁到哪一版？ |

這張表是本文依 NVIDIA、DMTF 與 Google／OCP 文件整理的研究框架，不是宣稱業界已有唯一標準
「配置身分證」。它的用途是讓讀者能追問一個結果到底屬於哪一套硬體、軟體與場站版本，而不是
替尚未公開的 Helios 品牌系統補出測試資料。

## 先把六個部署關卡排成順序

一套機架級系統可以「已經做得出來」，卻還沒有真正送到客戶、通過測試或投入使用。先把
六個關卡排好，後面看到任何公司或客戶動詞時，才知道它回答的是哪一題。

| 本文六個關卡 | 白話意思 | 可接受的證據 | 本篇目前到哪裡 | 不能直接推成 |
| --- | --- | --- | --- | --- |
| 1. 方案成形 | 整櫃架構、主要元件與合作角色已被公開 | 具名參考設計、標準、元件表與合作文件 | AMD 公開 Helios 架構並明示它是供 OEM／ODM 使用的參考設計 [S12] | 市場上已有可採購的單一 AMD 成品或所有夥伴配置相同 |
| 2. 開始生產 | 製造端把參考設計做成可重複組裝的系統 | 整機廠品牌型號、BOM、版本與製造狀態 | AMD 曾稱平台 now in production，但現行常見問答仍把它定義為參考設計 [S4][S12] | 品牌系統已出貨、整櫃已驗收或已有收入 |
| 3. 實際出貨 | 產品真的離開供應端並交到客戶 | 已發生的出貨日期、客戶與範圍 | AMD 10/12 稱交付與部署正在進行；未列每家品牌型號、日期或數量 [S26] | 每家出貨分母已確定或台廠已認列收入 |
| 4. 客戶測試與產品開放 | 客戶測試自己的工作，或雲端規格開始可用 | 驗證完成、測試開放、正式推出與可用區域 | AMD 稱工作負載驗證進行中，含 Meta 的初始系統已運行；Azure 正式開放仍須另查 [S26] | 已通過驗證、已普遍可用或已有利用率 |
| 5. 初始系統上線 | 客戶把系統接通並投入運行 | 客戶或供應商確認已運行與部署範圍 | AMD 10/12 列名 OpenAI、Meta、Microsoft、Oracle 的初始系統已安裝並運行 [S26] | 四家已獨立驗收、已規模部署、已對外商用或已有收入 |
| 6. 規模部署與財務轉換 | 小批上線持續擴張，並落到供應商財務 | 已部署容量、重複出貨、收入、毛利與現金流 | 只有廣義容量目標與未來首批規劃 [S3][S5] | 容量上限已落地或台灣公司已受惠 |

這六關是本文整理資訊的閱讀順序，不是所有平台都會依同一節奏前進，也不是公司排名、
訂單推估或投資建議。

## 9/7 案例補充：同一家公司的兩代產品，不能共用「已上線」

8/31 AMD、Cisco、HUMAIN 的聯合公告，正好示範為什麼讀標題還不夠：[S25][C27]

| 公告中的產品 | 公告說到哪一步 | 不可借用的進度 |
| --- | --- | --- |
| MI355X | 公司表示已在沙烏地阿拉伯投入運行、服務 HUMAIN 客戶 | 不等於 MI400、MI450 或 Helios 也已上線 |
| MI400 系列 | 後續部署計畫預計 2027 年開始、下半年起有容量上線 | 不是當下已驗收的設備、已實現容量或台灣供應商收入 |

**證實**的是聯合公告的產品身分與已發生／前瞻語氣；不是我們取得了機群原始紀錄。
**推論**是追蹤部署前必須鎖定「產品代別＋品牌系統＋場站＋日期」，不能把同一品牌的舊代
實績挪給新代。[C28] **待驗證**的仍是具名 MI400／Helios 系統的實際交付、驗收與財務。
本輪不新增 HUMAIN→Helios 公司線，也不延後 C11 主命題的原到期日。

新手可以問自己三件事：標題的 AMD Instinct 到底是哪一代？文中動詞是「已運行」還是
「預計」？下次能否取得相同型號與場站的客戶確認，而非另一份轉載？T13 將在 9/30
回查；若計畫明確取消／延後或產品改版，就保留舊紀錄、另開版本，不偷換原驗證對象。

## 10 月初始系統運行和展會整合要分開讀

**證實：** AMD 10/12 的 OCP 演講摘要稱，OpenAI、Meta、Microsoft、Oracle 已有初始 Helios 系統安裝並運行，交付、部署與工作負載驗證正在進行。[S26][C29] 這修正了只停留在「未來出貨／上線規劃」的讀法，但公告沒有列每家系統的品牌型號、場站、數量或驗收結果。

緯穎同日的展會公告則列出 Helios 的 ORW 架構、MI450 系列、EPYC、Pensando 與 ROCm 整合角色。[S27][C30] 這是具名整合展示，不能把 AMD 所列客戶直接接成緯穎的客戶，也不能把同文另一平台的試產進度移給 Helios。

**推論：** 「能在客戶端運行」回答是否開始實作；「完成驗收」回答固定版本是否符合約定；「正式可用」回答外部使用者是否能買到服務。三題需要不同的證據。**待驗證：** 同一品牌型號與場站的客戶確認、測試結果、部署分母，以及台灣供應商同期間的出貨和財務。

新手接下來可以問：四家公司被點名，為何仍只有一條 AMD 消息鏈？如果只有一小批試用機，和雲端產品正式開放差在哪裡？下一份文件能否對上相同配置、客戶與日期，而不只再列一次合作名單？新 T14 追這條橋接；主命題 C11 的原到期日不因新聞發布而延後。

## 11 月新手補充 誰在跑工作 誰在賣整櫃

**證實的是 AMD 的新說法，不是每家客戶都完成驗收。** AMD 11/3 財報稿把 Anthropic
加入首批 Helios 已跑模型與工作負載的具名名單；其餘為 Meta、Microsoft、OpenAI 與 OCI。
相較 10 月的四家初始系統，這是新的公開描述，但仍沒有各家品牌型號、配置版本、場站與
驗收分母。[S28][C31]

11/4 的季度申報進一步說清責任：AMD 開發並授權 Helios 設計、供應部分產品，卻不製造或
出售完整機櫃；其他元件由客戶及製造夥伴向第三方採購。供貨問題是文件列出的可能風險，
不是已發生延誤的公告。[S29][C32]

| 讀到的詞 | 白話意思 | 還不能代替什麼 |
|---|---|---|
| running workloads | 有系統正在執行工作 | 固定配置已驗收，或外部客戶已可購買的 GA 服務 |
| design and license | 提供設計並授權別人實作 | AMD 自己出售每一套完整機櫃 |
| Data Center 分部收入 | 多類資料中心產品合計 | MI450、Helios 或某家台灣供應商的專屬收入 |

例如截至 2026/9/26 的三個月，AMD Data Center 分部淨收入為 **8,546 百萬美元**；這個
口徑含多類產品，不是 Helios 的財務分子。[S29][C33] **推論：** 把平台進度接回供應商時，
應先對上同一配置與交付，再找同期間收入，而不是直接分配分部總額。

想一想：如果 AMD 已賣出元件，但整機廠還沒完成客戶驗收，哪兩家公司的認列時點可能
不同？下一份文件應找誰？目前繼續等待具名系統的客戶確認與供應商財務，不據此提高
主命題可信度或作投資判斷；新增追蹤 T15 專看 Anthropic 的同配置橋接。

## 微軟如何把機櫃測成可用服務

**配置要能重現，修復後也要再測。** Microsoft 11/13 的工程說明要求固定軟硬體基準，讓相連機櫃在負載下共同驗證；修好的節點先隔離重驗，再回到備援池。這解釋了為何「開機成功」還不是交付終點。[S30][C34]

**不同產品的開放狀態不能借用。** 11/17 更新的活動文分開寫 HDv2 測試開放、MI300X 正式供應與 MI455X 尚待推出；不能把前兩者的進度貼到 Helios。[S31][C35]

想一想：若只有測試方法、沒有同配置的日期、場站與通過結果，你能確認的是工程責任，還是客戶已可使用？接下來追同一產品的結果與區域，不從流程描述推估台灣供應商收入。

## 品牌整合與已出貨要對回同一產品

**品牌方案讓責任更具體。** Dell 11/16 公開自家 Helios 機架方案，搭配 PowerRack 負責網路與儲存，並由 Dell 提供部署及後續維護服務。這讓我們能追問「整體整合由誰負責」，但該文沒有具名客戶的交付日期、場站或驗收結果。[S32][C36]

**標題的動詞不能套用全篇產品。** Supermicro 11/11 公告的已出貨對象是 H15 伺服器組合；Helios 與另一個 Helion 平台在後文另述為合作推向市場。這份文件不能單獨證明 Helios 已出貨，也不是 Helios 沒有出貨的反證。[S33][C37]

把這兩份文件放回六個關卡，新增的是品牌與整合責任的線索。客戶交付仍須對上同一產品、配置、日期與範圍；台廠收入則再多一層公司財務證據。想一想：如果同一篇公告同時談三種產品，哪些字能決定「已出貨」到底修飾誰？下一步先找具名系統的交付原件，不用另一產品的進度補答案。

## HPE的新進度：品牌出貨與分批供應分開看

**證實的是公告所述的具名品牌出貨。** 12/2 AMD與HPE把出貨對到AMD Helios AI Rack by HPE，讓品牌出貨這一關有了新依據。這是合作雙方對同一事件的陳述，不能算作兩份獨立客戶驗收，更不能替Anthropic或Azure的部署補上缺漏。[S36][S37][C40]

**已可用的設計，不等於同篇所有功能都已交付。** HPE把機櫃內擴展網路配置列為QFX5252搭配AMD Vulcano網卡，機櫃間、前端與儲存網路則使用QFX5250；Availability清單將搭配QFX5252的Helios驗證設計列為當日可用。相鄰的儲存增強功能與其他平台另有2027年時程，必須逐項閱讀。這份分工仍不是帶完整版本、通過測項與客戶簽核的配置身分證。[S37][C41]

**待驗證的是同配置的交付結果與財務歸屬。** 接下來追同一品牌的客戶收貨、場站、配置版本及驗收範圍；台灣公司還須另外提供具名產品與同期間財務證據。這次補件不改寫主命題C11的證據日期，也不提高其可信度。想一想：若整機廠宣布出貨，但客戶尚未公開驗收，你能確認哪一關、又必須保留哪一關？

## 主張與證據帳本

<!-- research_source
source_id: S38
role: company_release
source_kind: document
publisher: AIC
title: AIC營邦法說會揭示2027年展望，多元事業同步推進，成長動能持續增強
published_at: 2026-10-23
captured_at: 2026-12-14
accepted_at: 2026-12-14
status: active
url: https://www.aicipc.com/resources-detail/20261023/
locator: 公司原HTML SHA256 05c41cb4d02806534d1e10e99176c99491100f312d1f2872b64cfe8816f35f68；正文首段、CSP及產能段全文
limitation: 新辨識舊公司摘要，非12月新事件；未核相連完整法說及財務，平台量產說法缺自有型號/驗收/出貨分母，不以AI Storage另業務替Helios補證
independence_group: aic
-->
<!-- research_claim
claim_id: C42
label: verified
status: active
claim: AIC在10/23法說摘要的CSP段自述AMD Helios機架級平台進入量產階段
supporting_source_ids: S38
contrary_source_ids:
as_of: 2026-10-23
basis: 公司正文首段與CSP小節兩處對應Helios，階段說法超過6月展示，但不由此判定已交付多少完整機架
boundary: 未列自有品牌型號版本、具名客戶驗收或Helios財務；T5量產AND財務、T12品牌型號版本AND後續證據仍未閉合，不推台廠收入或刷新全篇時計
verification_needed: 同品牌型號版本、客戶交付驗收分母與可辨財務
-->
<!-- transition
date: 2026-12-14
from: triaged
to: triaged
reason: identify_older_aic_platform_production_statement_without_branded_delivery_financial_or_thesis_clock_upgrade
evidence: sources:S38
-->

<!-- research_source
source_id: S1
role: other_primary
source_kind: document
publisher: Microsoft
title: Microsoft expands Azure AI and HPC infrastructure with AMD
published_at: 2026-07-20
captured_at: 2026-08-02
accepted_at: 2026-08-02
status: active
url: https://blogs.microsoft.com/blog/2026/07/20/microsoft-expands-azure-ai-and-hpc-infrastructure-with-amd/
locator: 開頭 infrastructure strategy、three upcoming Azure offerings 與 Production-scale AI inference — ND MI455X v7 段落
limitation: Microsoft 把 ND MI455X v7 稱為 upcoming offering，未提供 GA 日期、可用區域、部署數量或台灣供應商；同文並稱 Azure 同時採用自研 purpose-built silicon
independence_group: amd-microsoft-20260720
-->

<!-- research_source
source_id: S2
role: company_release
source_kind: document
publisher: AMD
title: Microsoft to Deploy Next-Gen AMD Instinct and AMD EPYC Processors as the Companies Expand Their Long-Term Strategic Partnership
published_at: 2026-07-20
captured_at: 2026-08-02
accepted_at: 2026-08-02
status: active
url: https://ir.amd.com/news-events/press-releases/detail/1291/microsoft-to-deploy-next-gen-amd-instinct-and-amd-epyc-processors-as-the-companies-expand-their-long-term-strategic-partnership
locator: News Highlights、Microsoft will deploy Helios 與 AMD will begin shipping Helios to customers including Microsoft in 2H 2026 段落；Cautionary Statement
limitation: 2026 下半年出貨與產品時程是 AMD 的前瞻性陳述，不是已完成出貨、Azure GA、收入或毛利
independence_group: amd-microsoft-20260720
-->

<!-- research_source
source_id: S3
role: company_release
source_kind: document
publisher: AMD
title: AMD and Anthropic Announce Strategic Partnership to Deploy Up to 2 Gigawatts of AMD Instinct MI450 Series GPUs
published_at: 2026-07-22
captured_at: 2026-08-02
accepted_at: 2026-08-02
status: active
url: https://ir.amd.com/news-events/press-releases/detail/1292/amd-and-anthropic-announce-strategic-partnership-to-deploy-up-to-2-gigawatts-of-amd-instinct-mi450-series-gpus
locator: News Highlights 與首段的 up to 2 GW、first gigawatt beginning in 1H 2027；另見最高 50 億美元股權投資段落
limitation: up to 2 GW 是合作上限且首個 GW 尚待未來部署；最高 50 億美元是 AMD 對 Anthropic 的股權投資承諾，不能與設備採購額混為一談
independence_group: amd
-->

<!-- research_source
source_id: S4
role: company_release
source_kind: document
publisher: AMD
title: AAI 2026: AMD Delivers Full-Stack Compute for the Agentic AI Era
published_at: 2026-07-23
captured_at: 2026-08-02
accepted_at: 2026-08-02
status: active
url: https://ir.amd.com/news-events/press-releases/detail/1294/aai-2026-amd-delivers-full-stack-compute-for-the-agentic-ai-era
locator: Helios now in production 段落；AMD Helios 與 partner deployment bullets，特別是 OpenAI Q4 online、Meta testing and validating
limitation: in production 是 AMD 對平台製造階段的敘述；客戶節點仍包含預期上線與驗證，且 AMD 的效能／經濟性數字屬自家測試，本文不據此做跨公司排名
independence_group: amd
-->

<!-- research_source
source_id: S5
role: company_release
source_kind: document
publisher: AMD
title: AMD Announces More Than $10 Billion in Taiwan Ecosystem Investments to Accelerate AI Infrastructure
published_at: 2026-05-21
captured_at: 2026-08-02
accepted_at: 2026-08-02
status: active
url: https://ir.amd.com/news-events/press-releases/detail/1286/amd-announces-more-than-10-billion-in-taiwan-ecosystem-investments-to-accelerate-ai-infrastructure
locator: News Summary 的 multi-gigawatt deployments beginning 2H 2026、EFB ecosystem development、Panel-based innovation with PTI、Ecosystem Accelerates AMD Helios Deployment，以及 Unimicron／AIC／Nan Ya PCB／Kinsus 引言
limitation: 2H26 multi-GW 是 AMD 未分配到具名客戶的前瞻平台目標；超過 100 億美元是廣泛台灣生態系總投資敘述，未分配到個別公司；所有列名都沒有訂單、數量、ASP、收入或毛利，且載板三家公司未被寫成 Helios-specific
independence_group: amd
-->

<!-- research_source
source_id: S6
role: company_release
source_kind: living_index
publisher: AMD
title: AMD Investor Relations Press Releases
published_at:
captured_at: 2026-08-02
accepted_at: 2026-08-02
status: active
url: https://ir.amd.com/news-events/press-releases
locator: 截至 2026-08-02，首頁可見 07-20 Microsoft、07-22 Anthropic 與 07-23 AAI 2026 公告，供後續查找新的 Helios 出貨、客戶或財務附件
limitation: 索引會持續變動且沒有單一發布日；只能作為未來重查入口，新公告必須另建 document source 才能更新 claim
independence_group: amd
-->

<!-- research_source
source_id: S7
role: other_primary
source_kind: living_index
publisher: Microsoft Azure
title: Azure Updates
published_at:
captured_at: 2026-08-02
accepted_at: 2026-08-02
status: active
url: https://azure.microsoft.com/en-us/updates/
locator: 截至 2026-08-02，頁面提供 In development、In preview、Launched 狀態定義；當日未取得可定位的 ND MI455X v7 獨立更新項目
limitation: 此頁由動態篩選產生且會持續改變；當日沒看到項目不是不存在的證明，未來命中須另存正式更新頁
independence_group: microsoft-azure
-->

<!-- research_source
source_id: S8
role: exchange
source_kind: living_index
publisher: Taiwan Stock Exchange
title: 公開資訊觀測站公司申報查詢入口
published_at:
captured_at: 2026-08-02
accepted_at: 2026-08-02
status: active
url: https://mops.twse.com.tw/mops/web/index
locator: 截至 2026-08-02，作為 2356、3037、3189、3231、3693、3711、6239、6669、8046 季報、法說及重大訊息的後續查找入口
limitation: 入口會持續更新且沒有單一發布日；產業公告不能替代各公司自己的產品、訂單與財務附件
independence_group: twse-mops
-->

<!-- research_source
source_id: S9
role: other_primary
source_kind: living_index
publisher: OpenAI
title: OpenAI News
published_at:
captured_at: 2026-08-02
accepted_at: 2026-08-02
status: active
url: https://openai.com/news/
locator: 截至 2026-08-02 的官方 News 索引，作為 OpenAI 自有 Helios 上線、基礎設施或時程更新的後續查找入口
limitation: 動態索引沒有單一發布日且目前不等於 OpenAI 已確認 Helios online；命中後須另建可定位 document source
independence_group: openai
-->

<!-- research_source
source_id: S10
role: other_primary
source_kind: living_index
publisher: Meta
title: Meta Newsroom
published_at:
captured_at: 2026-08-02
accepted_at: 2026-08-02
status: active
url: https://about.fb.com/news/
locator: 截至 2026-08-02 的官方 Newsroom 索引，作為 Meta 自有 Helios validation、部署或取消更新的後續查找入口
limitation: 動態索引沒有單一發布日且目前不等於 Meta 已完成 Helios validation 或部署；命中後須另建可定位 document source
independence_group: meta
-->

<!-- research_source
source_id: S11
role: other_primary
source_kind: living_index
publisher: Anthropic
title: Anthropic Newsroom
published_at:
captured_at: 2026-08-02
accepted_at: 2026-08-02
status: active
url: https://www.anthropic.com/news
locator: 截至 2026-08-02 的官方 Newsroom 索引，作為 Anthropic 自有 Helios 首個 GW、時程、縮量或取消更新的後續查找入口
limitation: 動態索引沒有單一發布日且目前不等於 Anthropic 已開始部署；命中後須另建可定位 document source
independence_group: anthropic
-->

<!-- research_source
source_id: S12
role: company_release
source_kind: living_index
publisher: AMD
title: AMD Helios Rackscale Solution
published_at:
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.amd.com/en/products/rackscale-solutions/helios.html
locator: 現行常見問答明示 Helios is a reference design and not a product for sale，並稱藍圖供 OEM／ODM 打造品牌系統；System Architecture、Rack Scale Networking、Power and Cooling、Software and Lifecycle Management 段落分列 compute tray、switch tray、scale-up／scale-out、power shelf／busbar、cooling manifold／quick disconnect、BMC、ROCm、serviceability 與 lifecycle control
limitation: AMD 的現行產品頁會持續改變；設計架構、行銷值與夥伴時程不是獨立的品牌系統資格、實際出貨、客戶機群或財務證據，後續實質改版須另做 capture
independence_group: amd
-->

<!-- research_source
source_id: S13
role: company_release
source_kind: document
publisher: AMD
title: AMD Showcases “Helios” Rack-Scale Platform Built on the Open Compute Project Open Rack for AI Introduced by Meta
published_at: 2025-10-14
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://newsroom.amd.com/news/amd-showcases-helios-rack-scale-platform-built-o/
locator: News Highlights 與正文把展示品稱為 static display／reference design，並說明 Open Rack Wide、scale-up／scale-out、雙寬配置、quick-disconnect liquid cooling、power、serviceability 與 lifecycle management
limitation: 這是 AMD 對靜態展示與參考平台的公司公告，不是具名 OEM 品牌型號、完整 BOM、整櫃資格、實際出貨或客戶部署證據
independence_group: amd
-->

<!-- research_source
source_id: S14
role: standard
source_kind: living_index
publisher: Open Compute Project
title: Open Rack Specs and Designs
published_at:
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.opencompute.org/wiki/Open_Rack/SpecsAndDesigns
locator: 現行索引列出 APR26 的 Open Rack Wide Base Specification 1.0 與 Meta Open Rack Wide Design Specification 1.0，並把一致介面及 infrastructure creator／IT gear builder 文件層分開
limitation: 規格索引與版本存在不證明 Helios 或任一 OEM 品牌系統已符合規格、取得資格、量產、出貨或部署
independence_group: open-compute-project
-->

<!-- research_source
source_id: S15
role: standard
source_kind: document
publisher: Open Compute Project Foundation
title: Delivering an Open Data Center Ecosystem for AI
published_at: 2026-04-29
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.opencompute.org/blog/delivering-an-open-data-center-ecosystem-for-ai
locator: 正文把人工智慧資料中心的 IT 與 physical facilities 放在同一生態系，並列 Open Rack Wide、power distribution、telemetry／management 與 AI cluster connectivity 等共同責任
limitation: OCP 的生態系範圍不是 Helios 品牌產品資格、供應量、客戶驗收、部署或財務歸因證據
independence_group: open-compute-project
-->

<!-- research_source
source_id: S16
role: other_primary
source_kind: living_index
publisher: NVIDIA
title: Deployment Summary & Validation Checklist
published_at:
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://docs.nvidia.com/mission-control/docs/rack-bring-up-install/2.0.0/deployment-summary-validation-checklist.html
locator: Factory Rack Inventory File、Firmware Validation、Network Documentation、Configuration Backup & Recovery、Performance and Stress Test、Documentation and Handover 段落；核對托盤／電力架數量、SBOM 目標版本、硬體修訂、設定、全負載熱功率穩定、簽核與交接
limitation: 這是 NVIDIA Mission Control 對 GB200／GB300 機櫃啟用的具體實作清單，不是 Helios 的固定 BOM、資格標準、測試結果、客戶驗收或部署證據
independence_group: nvidia
-->

<!-- research_source
source_id: S17
role: other_primary
source_kind: living_index
publisher: NVIDIA
title: Rack Reboot Sequence
published_at:
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://docs.nvidia.com/dgx/dgxgb200-user-guide/rack-reboot-sequence.html
locator: Cold Rack Reboot Sequence 的適用情境與 Post-reboot verification；初次安裝、韌體升級、完整機櫃診斷前，以及更換托盤、交換器、trunk 或線纜後，核對服務、連線、fabric state 與 P2P topology
limitation: 這是 NVIDIA DGX GB200 機櫃程序，不是 Helios 必須採用的步驟，也不證明 Helios 品牌系統已重驗、通過、出貨或上線
independence_group: nvidia
-->

<!-- research_source
source_id: S18
role: standard
source_kind: living_index
publisher: DMTF
title: Redfish Schema Index
published_at:
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://redfish.dmtf.org/redfish/schema_index
locator: TelemetryService 與 UpdateService schema 摘要；前者收集／回報 metric data，後者連結 firmware／software inventory 並提供更新方法
limitation: Redfish 資料模型只支持機器可讀盤點、更新與遙測的能力邊界，不保證感測器校正、量測不確定度、告警門檻、整櫃資格、場站驗收或長期可用率
independence_group: dmtf
-->

<!-- research_source
source_id: S19
role: standard
source_kind: document
publisher: Google / Open Compute Project
title: Google Implementation Open Rack v3 Specification
published_at: 2022-09-23
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.opencompute.org/documents/google-implementation-orv3-spec-1-pdf
locator: p.19 Testing；要求機架對文件要求與額外設計功能進行測試、共同制定最壞情境配置、審查測試資料並記錄設計變更
limitation: 這是 Google 的 ORV3 實作要求與較早期機架方法，不是 Helios／ORW 全系統規格、品牌系統資格、液冷與工作負載完整矩陣、客戶驗收或財務證據
independence_group: google-open-compute-project
-->

<!-- research_source
source_id: S20
role: company_release
source_kind: document
publisher: Wiwynn
title: Wiwynn Advances Datacenter Design at COMPUTEX 2026 with High-Power and Optical Interconnect
published_at: 2026-05-26
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.wiwynn.com/zh/news/wiwynn-advances-datacenter-design-at-computex-2026-with-high-power-and-optical-interconnect
locator: AMD Helios Rack-scale Solution 段落；緯穎稱以 OCP ORv3／ORW、MI400、EPYC、Pensando 與 ROCm 展示方案，並自述身為 ODM 夥伴將平台從參考設計推進至量產
limitation: 這是展會前公司自述的整合能力與前瞻量產路徑，沒有品牌型號、固定 BOM／版本、整櫃 qualification、具名客戶、實際出貨數量、收入、毛利或現金流分母
independence_group: wiwynn
-->

<!-- research_source
source_id: S21
role: company_release
source_kind: document
publisher: AIC
title: AIC Showcases Next-Generation AI Infrastructure at COMPUTEX 2026
published_at: 2026-06-01
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.aicipc.com/resources-detail/358/
locator: AMD Helios 段落；AIC 表示負責關鍵機械架構，並邀請參觀者於展位觀看 Helios in action
limitation: 公司頁只支持機構整合角色與展示，沒有品牌 SKU、完整 BOM／版本、資格矩陣、具名客戶、量產出貨、收入、毛利或現金流證據
independence_group: aic
-->

<!-- research_source
source_id: S22
role: standard
source_kind: document
publisher: Open Compute Project
title: Open Rack Wide (ORW) Base Specification V1.0.0
published_at: 2026-04-28
captured_at: 2026-08-14
accepted_at: 2026-08-14
status: active
url: https://www.opencompute.org/documents/open-rack-wide-orw-base-specification-v1-0-0-final-pdf
locator: p.9 §4.1 Description 與 §4.2 Mechanical Requirements；Base 固定共同硬體關鍵尺寸／公差，明文不規定外部深度、高度、底座幾何或最大載重，並把 payload configuration、packaging、shipping／logistics、rack movement 與 infrastructure constraints 留給個別實作
limitation: 這是 ORW frame 的最低共同介面規格，不是 Meta 或 Helios 品牌機架的實作設計、載重額度、測試結果、認證、運輸資料、場站驗收或財務證據；官方站點本輪拒絕直接 PDF 下載與視覺截圖，locator 依官方搜尋索引的逐頁全文核對
independence_group: open-compute-project-orw
-->

<!-- research_source
source_id: S23
role: standard
source_kind: document
publisher: Meta / Open Compute Project
title: Open Rack Wide (ORW) Meta Design Specification V1.0.1
published_at: 2026-05-05
captured_at: 2026-08-14
accepted_at: 2026-08-14
status: active
url: https://www.opencompute.org/documents/open-rack-wide-orw-meta-design-specification-v1-0-1-final-pdf
locator: p.8 Overview；p.10 §4.3 Payload Rating；p.25 environmental test table 的 Relocation stability、Static stability 與 Stability test for crated rack；含 4,700 kg minimum、計入附件、無 cross-bracing 未評估、10°／250 N／17° 及 EVT／DVT 邊界
limitation: 這是 Meta 對 ORW Base 的特定 frame 實作要求與測試計畫，不是所有 ORW 或 Helios 品牌機架的共同額定值，也不是任何具名產品已完成測試、UL 認證、運輸、site acceptance、量產或財務轉換的結果；官方站點本輪拒絕直接 PDF 下載與視覺截圖，locator 依官方搜尋索引的逐頁全文核對
independence_group: open-compute-project-orw
-->

<!-- research_source
source_id: S24
role: standard
source_kind: living_index
publisher: U.S. National Institute of Standards and Technology
title: NIST Guide to the SI, Appendix B.8 — Factors for Units Listed Alphabetically
published_at:
captured_at: 2026-08-14
accepted_at: 2026-08-14
status: active
url: https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8
locator: acceleration of free fall, standard (g_n)＝9.80665 m/s²；另以 NIST Guide Chapter 5 的 1 kgf＝9.80665 N 交叉核對
limitation: 只提供 SI 單位與標準重力換算，不指定機架額定載重、局部重力、支承反力、動態載荷、試驗方法、通過條件或產品資格
independence_group: nist-si-metrology
-->

<!-- research_source
source_id: S25
role: company_release
source_kind: document
publisher: AMD / Cisco / HUMAIN
title: AMD, Cisco and HUMAIN Expand Saudi Arabia’s AI Infrastructure as AMD Instinct Systems Go Live
published_at: 2026-08-31
captured_at: 2026-09-07
accepted_at: 2026-09-07
status: active
url: https://ir.amd.com/news-events/press-releases/detail/1298/amd-cisco-and-humain-expand-saudi-arabias-ai-infrastructure-as-amd-instinct-systems-go-live
locator: News Highlights、首段及Expanding on this foundation段；已運行MI355X與後續MI400 Series計畫分開，後者預計2027開始部署並在下半年起上線
limitation: 聯合新聞稿是一條消息鏈，不因三家公司名稱或轉載而成三份獨立驗收；沒有機群原始遙測、具名Helios品牌SKU、台灣供應商交付或財務分母，規劃不是實績
independence_group: amd-cisco-humain-joint-announcement-20260831
-->

<!-- research_claim
claim_id: C1
label: inference
status: superseded
claim: Helios 已跨過只有參考設計的研究階段，進入具名生產與部署階梯；但 production、2026 下半年 shipment、未具名客戶的 multi-GW deployment 目標、Azure upcoming SKU、OpenAI 第四季 online、Meta validation 與 Anthropic 2027 上半年首個 GW 是七個不同完成度，不能合併成已全面部署
supporting_source_ids: S1,S2,S3,S4,S5
contrary_source_ids:
as_of: 2026-08-02
basis: S4 直接稱 Helios now in production；S1／S2 是同一 Microsoft 合作事件的雙方一手確認，S3 至 S5 是 AMD 主導的其他客戶、平台與生態系文件，合計足以把研究問題從是否存在移到各階段是否兌現，但不構成完全獨立的客戶交叉驗證
boundary: 這是產品與客戶里程碑的階段推論；S5 的 multi-GW 是未分配到具名客戶的廣義前瞻目標，不證明目前容量、每個客戶已驗收、AMD 已認列收入、Helios 取得排他份額或台灣夥伴已有新訂單
verification_needed: AMD 實際出貨公告、Azure SKU 狀態與區域、客戶上線確認及公司財務揭露
correction_kind:
corrects_claim_id:
corrected_by_claim_id: C11
resolution:
-->

<!-- research_claim
claim_id: C2
label: verified
status: active
claim: AMD 在 2026-07-23 正式將 Helios 描述為 now in production
supporting_source_ids: S4
contrary_source_ids:
as_of: 2026-08-02
basis: S4 新聞稿首段直接使用 now in production 描述 Helios
boundary: 只證實 AMD 做出平台生產階段的正式敘述，不等於客戶已收到、驗收、上線或帶來可辨識收入
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C3
label: verified
status: active
claim: AMD 表示將於 2026 下半年開始向包括 Microsoft 在內的客戶出貨 Helios；Microsoft 則把 Helios 驅動的 ND MI455X v7 列為 upcoming Azure offering
supporting_source_ids: S1,S2
contrary_source_ids:
as_of: 2026-08-02
basis: S2 直接給出 begin shipping in the second half of 2026，S1 直接把 ND MI455X v7 放在 three upcoming Azure offerings
boundary: 這證實兩家公司當時公布的未來時程與產品定位，不證明已出貨、已 GA、可用區域或利用率
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C4
label: verified
status: active
claim: AMD 表示 OpenAI 預期自 2026 年第四季開始讓 Helios online；Meta 當時則仍在實驗室測試與驗證 Helios workloads
supporting_source_ids: S4
contrary_source_ids:
as_of: 2026-08-02
basis: S4 的 partner deployment bullets 分別使用 expects to bring Helios online beginning in Q4 2026 與 begun testing and validating workloads
boundary: OpenAI 是未來預期、Meta 是驗證狀態；兩者都不能寫成截至 2026-08-02 已完成大規模部署
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C5
label: verified
status: active
claim: AMD 與 Anthropic 公布最高 2 GW 的 Helios 合作，首個 GW 預計在 2027 年上半年開始部署；AMD 另承諾未來最高 50 億美元股權投資
supporting_source_ids: S3
contrary_source_ids:
as_of: 2026-08-02
basis: S3 的 News Highlights、首段與投資段落直接分開揭露部署上限、首批時程及股權投資
boundary: up to 是上限而非已部署容量；股權投資不是 Anthropic 向 AMD 採購設備的金額，也不證明收入認列
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C6
label: verified
status: active
claim: AMD 的台灣生態系公告列名 ASE／SPIL／PTI 參與 EFB／2.5D 封裝，Wiwynn／Wistron／Inventec 協助打造 Helios-based systems，AIC 參與 Helios 機架與 compute-tray 機構設計，並列名 Unimicron／Nan Ya PCB／Kinsus 支援載板或先進封裝
supporting_source_ids: S5
contrary_source_ids:
as_of: 2026-08-02
basis: S5 的 EFB、PTI、Helios deployment 段落及四家公司引言直接列出上述公司與合作角色
boundary: 列名只證實合作角色；三家載板公司的文字是廣泛 AMD packaging 支援，不是 Helios-specific，所有列名都不證實新訂單、分配份額、出貨量、ASP、收入、毛利或現金流
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C7
label: verified
status: active
claim: Microsoft 明確表示 Azure AI 基礎設施同時使用 AMD 等外部創新者與自家 purpose-built silicon and systems
supporting_source_ids: S1
contrary_source_ids:
as_of: 2026-08-02
basis: S1 開頭直接描述 Azure 以異質平台同時採用產業夥伴與自研晶片／系統
boundary: 這支持多架構共存的反方路徑，但沒有披露 Helios、自研晶片或其他 GPU 的份額，因此不能判斷誰將取代誰
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C8
label: unverified
status: active
claim: 緯穎、緯創、英業達、營邦、日月光／矽品、力成、欣興、南電與景碩已因 Helios 取得可量化新增訂單、收入或獲利
supporting_source_ids:
contrary_source_ids:
as_of: 2026-08-02
basis: S5 只有生態系投資、技術與合作角色，且載板列名不是 Helios-specific；S1 至 S4 也沒有提供台灣公司的訂單及財務資料
boundary: 此主張不得放入正式公司筆記、估值或 H# 終態，也不能用產業總投資或 GW 上限補洞
verification_needed: 各公司一手季報、法說或重大訊息須把具名產品與客戶階段連到出貨、收入、毛利、存貨或營業現金流
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C9
label: verified
status: active
claim: AMD 在 2026-05-21 表示 Helios on track for multi-gigawatt deployments beginning 2026 下半年，並稱生態系夥伴支援同期部署
supporting_source_ids: S5
contrary_source_ids:
as_of: 2026-05-21
basis: S5 News Summary 直接使用 multi-gigawatt deployments beginning 2H 2026，正文另稱生態系支援 Helios 在 2026 下半年部署
boundary: 這只證實 AMD 當時提出廣義平台目標；沒有具名客戶容量、已部署證據或台灣公司分配，不能與 Anthropic 2027 上半年首個 GW 合併或視為矛盾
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
claim: AMD 現行常見問答明確把 Helios 定義為參考設計而非 AMD 直接出售的產品，並說該藍圖供 OEM／ODM 打造自己的品牌系統；同頁對夥伴系統的 2026 下半年 volume deployment 仍使用預期語氣
supporting_source_ids: S12
contrary_source_ids:
as_of: 2026-08-12
basis: S12 常見問答直接分開 reference design、not a product for sale、OEM／ODM branded systems 與 expected volume deployments in 2H 2026
boundary: 只證實 AMD 現行定義與前瞻時程；不證明哪一個品牌型號已固定 BOM、通過整櫃資格、出貨、被客戶驗收或形成生產機群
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
claim: Helios 已從靜態展示與參考平台前進到 AMD 所稱的 production 及夥伴品牌系統化階段，但 AMD 仍把 Helios 定義為參考設計；因此研究必須分開藍圖、OEM／ODM 品牌系統、整櫃資格、實際出貨、客戶生產機群與財務轉換，不能再把 production 寫成已跨過參考設計或視為 AMD 成品已交付
supporting_source_ids: S2,S4,S12,S13,S14
contrary_source_ids:
as_of: 2026-08-12
basis: correction_of:C1; S13 保存 2025 年 static display／reference design 起點，S4 記錄 AMD 2026 年 production 用語，S12 的現行常見問答仍把 Helios 定義為非出售品的參考設計並交由 OEM／ODM 品牌化，S14 則顯示 ORW 標準與製造者文件層本來就分開
boundary: 這是產品交付物與責任邊界的階段推論；不證明任何具名品牌系統已完成、AMD production 用語為假、2026 下半年出貨已發生、客戶機群已運行或台灣公司已有訂單與財務貢獻
verification_needed: 具名 OEM／ODM 品牌型號、固定 BOM／版本、整櫃資格資料、實際出貨與 site acceptance、客戶 production-fleet 及供應商財務文件
correction_kind: supersedes
corrects_claim_id: C1
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C12
label: verified
status: active
claim: AMD 現行 Helios 頁面把整櫃責任分成 compute tray、switch tray、scale-up／scale-out 網路、power shelf／busbar、cooling manifold／quick disconnect、BMC、ROCm 軟體與 serviceability／lifecycle control
supporting_source_ids: S12
contrary_source_ids:
as_of: 2026-08-12
basis: S12 的系統架構、網路、電力與散熱、軟體與生命週期管理段落逐項描述上述模組和責任
boundary: 這是 AMD 公開的參考設計組成，不是任一 OEM 實際 BOM、OCP 認證、測試結果、客戶驗收、可用率或競品比較
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C13
label: inference
status: active
claim: 一套可交付的 Helios 品牌系統必須在同一版本邊界內共同驗證運算、機架內外資料移動、電力、液冷、控制軟體與可維修性；任何單一元件或子系統通過，都不能替整櫃資格與場站驗收背書
supporting_source_ids: S12,S13,S14,S15
contrary_source_ids:
as_of: 2026-08-12
basis: S12 與 S13 把八類責任放在同一參考平台，S14 將共同介面與建置角色分層，S15 又把 IT、物理設施、電力、遙測與叢集連線放進同一資料中心生態系；這些一手架構足以支持整合資格問題，但未提供 Helios 完整測試矩陣
boundary: 這是系統工程證據要求，不代表存在單一公開的固定測試標準，也不證明任何品牌系統已通過或每個責任都由同一家公司承擔
verification_needed: 具名品牌系統的配置清單、整櫃 test matrix、pass／fail 原始結果、變更控制、機房介面與客戶 site-acceptance 文件
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C14
label: unverified
status: active
claim: 已有具名 OEM／ODM Helios 品牌系統公開完整 BOM 與版本邊界，並同時提供整櫃資格、現場驗收與生產機群證據
supporting_source_ids:
contrary_source_ids:
as_of: 2026-08-12
basis: S12 至 S15 能建立參考設計、標準與整櫃責任，但本輪沒有捕捉到具名品牌系統把 BOM、整合測試、site acceptance 與 production fleet 串成同一條可核對證據鏈
boundary: 未驗證不等於不存在；只表示截至本輪接受的一手文件，不能把平台頁、標準索引、合作列名或前瞻部署時程改寫成完整交付證據
verification_needed: OEM／ODM 正式產品頁與 datasheet、固定 BOM／韌體／軟體版本、整櫃 qualification report、客戶 site acceptance 及 production-fleet 文件
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C15
label: verified
status: active
claim: NVIDIA 的機櫃啟用清單先以工廠盤點檔核對運算托盤、交換托盤與電力架數量，再把目前與 SBOM 目標韌體、硬體修訂、網路與設定、全負載效能／熱／功率／長時間穩定、簽核及營運交接串成同一份部署紀錄
supporting_source_ids: S16
contrary_source_ids:
as_of: 2026-08-12
basis: S16 的 inventory、firmware、network、configuration、performance／stress、sign-off 與 handover 清單逐項列出上述資料與驗證步驟
boundary: 這是 NVIDIA GB200／GB300 的具體流程範例，不是 Helios 的標準、測試結果、合格門檻或任何台灣公司的交付證據
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C16
label: verified
status: active
claim: NVIDIA 的 DGX GB200 程序要求在初次安裝、韌體升級，以及托盤、交換器、trunk 或線纜維修替換後做冷重啟，並在重啟後核對服務、連線、fabric state 與點對點拓撲
supporting_source_ids: S17
contrary_source_ids:
as_of: 2026-08-12
basis: S17 明列 cold rack reboot 的適用情境與 post-reboot verification 項目
boundary: 只證實 NVIDIA 的變更後重驗程序，不代表 Helios 採用相同步驟，也不證明任何平台已通過回歸測試或生產驗收
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C17
label: verified
status: active
claim: Google 的 ORV3 實作規格要求機架對文件要求與額外設計功能進行測試，測試配置要共同制定以涵蓋最壞情境，並審查測試資料及記錄設計變更
supporting_source_ids: S19
contrary_source_ids:
as_of: 2026-08-12
basis: S19 p.19 Testing 直接列出 requirements coverage、collaborative worst-case configuration、data review 與 documented design changes
boundary: 這是較早期 ORV3 實作的機架測試方法，不是 Helios／ORW 完整資格標準，也不支持任何品牌系統已通過或已量產
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C18
label: verified
status: active
claim: DMTF Redfish schema 把 firmware／software inventory 與更新方法放在 UpdateService，把 metric data 的收集與回報放在 TelemetryService，因此盤點／版本控制與運行觀測是可分開記錄的機器可讀責任
supporting_source_ids: S18
contrary_source_ids:
as_of: 2026-08-12
basis: S18 的 UpdateService 與 TelemetryService schema 摘要直接描述兩類資源
boundary: 資料模型存在不等於感測器已校正、量測可追溯、門檻正確、整櫃已驗收或長期穩定
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C19
label: verified
status: active
claim: 緯穎在 2026-05-26 官方展會公告展示以 OCP ORv3／ORW、AMD MI400、EPYC、Pensando 與 ROCm 為基礎的 Helios 機架級方案，並自述身為 ODM 夥伴將平台從參考設計推進至量產
supporting_source_ids: S20
contrary_source_ids:
as_of: 2026-05-26
basis: S20 的 AMD Helios Rack-scale Solution 段落直接列出展示組成與 ODM 角色敘述
boundary: 這把緯穎從平台方生態系列名提升為公司自有的具名整合與前瞻量產路徑證據；仍沒有品牌型號、固定 BOM、整櫃資格、具名客戶、已發生出貨或可辨識財務結果
verification_needed: 緯穎正式產品頁／datasheet、版本化 BOM、qualification、客戶或實際出貨文件及季報／法說財務分母
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C20
label: verified
status: active
claim: AIC 在 2026-06-01 官方展會公告表示負責 Helios 的關鍵機械架構，並於 COMPUTEX 展位展示可運作的 Helios 方案
supporting_source_ids: S21
contrary_source_ids:
as_of: 2026-06-01
basis: S21 的 Helios 段落直接描述 AIC 的 mechanical architecture responsibility 與 Helios in action 展示
boundary: 這把營邦從 AMD 單方合作列名提升為公司自有的具名機構整合與展示證據；沒有品牌 SKU、完整 BOM、整櫃資格、客戶驗收、量產出貨或財務分母
verification_needed: AIC 正式產品文件、配置清單、qualification、出貨與季報／法說資料
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C21
label: inference
status: active
claim: 可信的整櫃資格結果需要綁定一套可辨識的配置基準，包括工廠硬體、韌體與軟體、網路設定、電力與冷卻場站輸入、測試條件、簽核與交接；關鍵元件或版本改變後，還要依影響範圍重跑回歸測試，不能只沿用同一平台或型號名稱下的舊結果
supporting_source_ids: S12,S16,S17,S18,S19
contrary_source_ids:
as_of: 2026-08-12
basis: S12 建立 Helios 多子系統與生命週期責任；S16 示範 inventory、SBOM、設定、場站測試與交接紀錄；S17 示範變更後重啟及連線／拓撲重驗；S18 支持盤點、更新與遙測的機器可讀分工；S19 支持最壞情境測試與設計變更紀錄
boundary: 「配置身分證」是本文整理出的研究框架，不是宣稱存在同名強制標準；NVIDIA、DMTF 與 Google／OCP 證據不能替 Helios、OEM／ODM 品牌系統或台灣公司證明資格、出貨、部署、收入或獲利
verification_needed: 具名 Helios 品牌型號的版本化配置清單、change／retest matrix、原始 pass／fail、site acceptance、production handover 與客戶機群資料
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C22
label: verified
status: active
claim: OCP ORW Base Specification V1.0.0 固定整合 IT gear、導軌、匯流排與附件所需的關鍵 frame 介面，但明文不規定外部深度、高度、底座幾何或最大 payload；包裝、運輸物流、機架移動與基礎設施限制屬個別實作責任
supporting_source_ids: S22
contrary_source_ids:
as_of: 2026-04-28
basis: S22 p.9 §4.1／§4.2 逐項區分 critical interface 與 no prescribed requirements，並列出 implementation 應考慮的 payload、packaging、shipping、movement 與 infrastructure factors
boundary: 只證實 Base 規格自己的 scope；不代表共同介面不重要，也不證明任何 Meta／Helios 品牌機架的尺寸、載重、搬運、運輸、場站或客戶資格
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C23
label: verified
status: active
claim: Meta ORW Design Specification V1.0.1 要求含允許補強件的 frame 最低 payload rating 為 4,700 kg；此額度不含 frame 自身質量，但所有已安裝匯流排、IT gear、層架、交叉撐、分歧管、canister、線纜、門板、側板與附件都要計入，且無 cross-bracing 的 frame 載重未由 Meta 評估
supporting_source_ids: S23
contrary_source_ids:
as_of: 2026-05-05
basis: S23 p.10 §4.3 直接列出 4,700 kg minimum、frame mass exclusion、installed-item inclusions、重量分布／補強等影響因素及 no-cross-bracing 未評估警語
boundary: 這是 Meta 的特定 ORW frame 實作要求，不是 ORW Base 通用保證、Helios 品牌機架規格、地板單點／輪載、動態搬運、試驗結果、認證或財務證據
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C24
label: verified
status: active
claim: Meta ORW 實作把 relocation、static 與 crated-rack stability 分成不同試件與條件：relocation 要分別測滿載及空櫃的 10° 傾斜，static stability 以滿載櫃符合 10° 傾斜或 250 N 推力，裝箱機架則在前／後／側最壞情境符合 17°，並把 preliminary EVT 與 formal UL certification DVT 分開
supporting_source_ids: S23
contrary_source_ids:
as_of: 2026-05-05
basis: S23 p.25 environmental test table 逐列給出三種 stability 名稱、受測狀態、角度／推力與 EVT／DVT 階段
boundary: 這些是 Meta 設計規格的要求與階段，不是公開 pass report；三列因試件與目的不同不能以角度大小互排強弱，也不證明 Helios、AIC 或任一客戶場站已完成測試或 UL 認證
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C25
label: inference
status: active
claim: 可信的 Helios 品牌系統機械資格需要把 ORW 介面版本、frame／完整安裝物質量、逐項 payload、載重位置與重心、補強與支點、空櫃／滿載／裝箱試件、測試方法與結果、運輸路徑、地板反力、場站簽核及變更後重驗綁到同一品牌 SKU 與 revision；只有 ORW 相容或一個最大公斤數不能替這份資料包背書
supporting_source_ids: S12,S22,S23
contrary_source_ids:
as_of: 2026-08-14
basis: S12 把 Helios 定義為交由 OEM／ODM 品牌化的 ORW 參考設計；S22 明示 Base 不包外形、載重、物流、移動與基礎設施實作；S23 又顯示 payload 受配置／補強影響，並按滿載、空櫃與裝箱狀態分測，因此必須保留同版 mechanical evidence boundary
boundary: 「六張機械資格護照」是研究中心整理出的證據框架，不是 OCP、Meta 或 AMD 同名強制標準；目前沒有具名 Helios 品牌 SKU 的完整機械資料包、site acceptance、出貨或公司財務
verification_needed: OEM／ODM 品牌 datasheet 與 BOM 質量表、CAD／重心／支點、正式 structural／relocation／static／shipping 報告、路徑與地板反力、site sign-off、change／retest matrix、出貨及財務揭露
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C26
label: inference
status: active
claim: 若只依 NIST 標準重力做確定性單位換算，Meta 的 4,700 kg payload 自身標準重量為 46,091.255 N（46.091255 kN），而 250 N 約為 25.4929053244 kgf；前者不含 frame 自重，後者是水平力的等值表示，兩者都不能直接當成地板各支點反力、動態載荷或 Helios 產品規格
supporting_source_ids: S23,S24
contrary_source_ids:
as_of: 2026-08-14
basis: 依 S24 的 g_n＝9.80665 m/s² 與 1 kgf＝9.80665 N，Python Decimal 與 awk 兩路獨立重算 4,700×g_n 與 250／g_n，結果一致；S23 固定 payload exclusion 與 250 N 所屬 static stability 條件
boundary: 這是 N=1 規範工作點的量綱教材，沒有 sampling SE／t；未加入 frame、包裝、搬運器、局部重力、加速度、重心、支點幾何或安全係數，也不是試驗觀測、A／B comparison、產品資格、訂單或財務證據
verification_needed: 具名品牌機架的總質量、載重／重心圖、輪組與支點、加速度／路徑、支承反力原始計算、測試不確定度及場站 pass／fail
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C27
label: verified
status: active
claim: AMD／Cisco／HUMAIN的8/31聯合公告將已服務客戶的MI355X部署與後續MI400系列計畫分開；後者預計2027年開始部署並於下半年起有容量上線，不是公告日已上線的產品
supporting_source_ids: S25
contrary_source_ids:
as_of: 2026-08-31
basis: 同一公告首段直接指定已live的是MI355X，後續段落對MI400使用plan與expected時程；逐段核對型號及動詞，不將品牌標題當作產品身分
boundary: 證實的是公司公告內容，不是獨立場站驗收或production trace；一條聯合消息鏈，沒有具名Helios品牌SKU、交付數量或台灣收入，不能用MI355X更新C11的Helios證據時鐘
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C28
label: inference
status: active
claim: 判讀Helios部署必須先固定產品代別、品牌系統、場站及日期；MI355X的已運行公告不能代填MI400或Helios的交付與驗收，MI400系列名稱也不能直接替代具名Helios品牌SKU
supporting_source_ids: S12,S25
contrary_source_ids:
as_of: 2026-09-07
basis: S12把Helios定義為OEM／ODM品牌化的參考設計，S25把當期MI355X與後續MI400計畫分開；因此需要產品身分共同鍵才能把不同文件中的進度接起來
boundary: 這是研究中心的證據連接規則，不是AMD官方同名標準，也不是新產品延誤、取消、技術失敗或台灣公司受惠的判定；單一公告不提供獨立部署樣本，SE／t不適用
verification_needed: 相同代別、品牌SKU、場站、日期的供應商交付與客戶驗收，另以同期間具名公司財務文件建立收入橋接
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_source
source_id: S26
role: company_release
source_kind: document
publisher: AMD
title: OCP 2026 AMD CEO Lisa Su Keynote Takeaways
published_at: 2026-10-12
captured_at: 2026-10-17
accepted_at: 2026-10-17
status: active
url: https://newsroom.amd.com/news/ocp-2026-amd-ceo-lisa-su-keynote-takeaways/
locator: Helios production、customer deliveries/deployments/workload validations underway 段，及 initial systems installed and running at OpenAI, Meta, Microsoft, Oracle 段
limitation: AMD 單方演講摘要，不是四家客戶各自驗收；未列品牌 SKU、配置版本、場站、容量、個別運行日期、GA、利用率或台灣供應商財務；另列 Helion 未來計畫不與 Helios 共用進度
independence_group: amd
-->

<!-- research_source
source_id: S27
role: company_release
source_kind: document
publisher: Wiwynn
title: Wiwynn Showcases Next-Gen AI Platforms, Thermal Engineering, and Optical Interconnect Technologies at 2026 OCP Global Summit
published_at: 2026-10-12
captured_at: 2026-10-17
accepted_at: 2026-10-17
status: active
url: https://www.wiwynn.com/news/wiwynn-showcases-next-gen-ai-platforms-thermal-engineering-and-optical-interconnect-technologies-at-2026-ocp-global-summit
locator: 正文日期 October 12 與 Helios 段；ORW、MI450 Series、6th Gen EPYC、Pensando、ROCm；頁面更新標記 October 13
limitation: 公司展會整合自述，無正式品牌 SKU、固定 BOM、客戶驗收、出貨或財務分母；同文 Vera Rubin pilot build 屬別的平台，不能移植到 Helios；不是 S26 客戶名單的供貨橋接
independence_group: wiwynn
-->

<!-- research_claim
claim_id: C29
label: verified
status: active
claim: AMD 2026-10-12 公告稱 OpenAI、Meta、Microsoft、Oracle 已有初始 Helios 系統安裝並運行，且客戶交付、部署與工作負載驗證正在進行
supporting_source_ids: S26
contrary_source_ids:
as_of: 2026-10-12
basis: 公告對 initial systems 使用已安裝且運行的語氣，對交付與驗證使用進行中；逐段區別 Helios 與另一 Helion 未來計畫
boundary: 只證實 AMD 的具名自述；四個名稱仍是一條供應商消息鏈，不是四個獨立驗收樣本，沒有固定品牌配置、個別日期、場站、容量、GA、利用率或台灣供應商收入；不能判定所有驗證已完成
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C30
label: verified
status: active
claim: 緯穎 2026-10-12 OCP 展會公告直接描述 Helios 的 ORW 架構與 MI450、EPYC、Pensando、ROCm 整合角色
supporting_source_ids: S27
contrary_source_ids:
as_of: 2026-10-12
basis: Helios 專段列出平台及主要元件，證實具名整合展示而非由一般 AI 需求推估角色
boundary: 展示與整合能力不是品牌 SKU 定版、整櫃資格或客戶出貨；不能把 AMD 四家初始系統接成緯穎供貨，也不能用同文 Vera Rubin 試產或整家公司營收替代 Helios 財務
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_source
source_id: S28
role: company_release
source_kind: document
publisher: AMD
title: AMD Reports Third Quarter 2026 Financial Results — Form 8-K Exhibit 99.1
published_at: 2026-11-03
captured_at: 2026-11-04
accepted_at: 2026-11-04
status: active
url: https://ir.amd.com/financial-information/sec-filings/content/0000002488-26-000188/q32026991.htm
locator: Recent Highlights 首項，Anthropic、Meta、Microsoft、OpenAI、OCI 正在首批 Helios 跑 models and workloads 段
limitation: 同一 AMD 發行人陳述，不是五份客戶驗收；未列各家品牌 SKU、配置版本、場站、運行日、部署容量或 GA；Recent Highlights 的公告日不可倒填成每家系統的季度末運行日
independence_group: amd
-->

<!-- research_source
source_id: S29
role: company_filing
source_kind: document
publisher: AMD
title: AMD Form 10-Q for the quarter ended September 26 2026
published_at: 2026-11-04
captured_at: 2026-11-04
accepted_at: 2026-11-04
status: active
url: https://ir.amd.com/financial-information/sec-filings/content/0000002488-26-000191/amd-20260926.htm
locator: HTML Note 4 Segment Reporting 印刷頁 11–12 的產品範圍與 three months ended September 26 2026 表；Risk Factors 印刷頁 40 以 The increased frequency of product transitions 開頭的 Helios 段
limitation: 未經審計期中申報；分部不是產品分拆，沒有 MI450／Helios 專屬收入；風險段說明角色與可能風險，不證明任何具名客戶已延誤或台灣供應商已取得訂單；與 AMD 新聞稿同一來源群
independence_group: amd
-->

<!-- research_claim
claim_id: C31
label: verified
status: active
claim: AMD 2026-11-03 財報稿稱 Anthropic、Meta、Microsoft、OpenAI 與 OCI 正在首批 Helios 機櫃執行模型及工作負載；相較 S26 的四家名單，本次新列 Anthropic
supporting_source_ids: S26,S28
contrary_source_ids:
as_of: 2026-11-03
basis: 逐名對照 10/12 公告與 11/3 Recent Highlights；兩份皆由 AMD 發行，新增的是具名陳述，不把名稱數當獨立驗收樣本
boundary: 不證明 Anthropic 原首個 GW 已部署，不知道各家品牌配置、場站、實際日期與規模；不能判為五家全數驗收完成、GA 或台灣供應商出貨，亦不以公告日期替代事件發生日
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C32
label: verified
status: active
claim: AMD 2026-11-04 季度申報明示其開發並授權 Helios 設計、供應部分產品但不製造或出售完整 Helios 機櫃；客戶及製造夥伴另向第三方取得部分網路、記憶體、電源、冷卻與機構等元件
supporting_source_ids: S29
contrary_source_ids:
as_of: 2026-11-04
basis: Risk Factors 的 Helios 段直接界定 AMD 與客戶／製造夥伴的角色，並說明第三方元件供應問題可能影響製造、交付與部署
boundary: 風險揭露不是已發生短缺或延誤的判定；不提供逐家台廠、訂單、資格、收入歸屬或個別合約責任，也不代表 AMD 不供應任何網路產品
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C33
label: verified
status: active
claim: AMD 季報揭露截至 2026-09-26 三個月 Data Center 分部淨收入為 8546 百萬美元，分部含 AI 加速器、伺服器 CPU 及其他資料中心產品，並非 Helios 專屬收入
supporting_source_ids: S29
contrary_source_ids:
as_of: 2026-11-04
basis: Note 4 定義分部產品範圍；同表區分 three months 與 nine months，採前者 Data Center net revenue 8546，單位 In millions 美元
boundary: 單一發行人單季申報量不是統計抽樣，SE／t 不適用；不把整個分部、毛利、現金流或其他公司數字按比例分配到 MI450、Helios 或台灣供應商，也不作跨公司排名
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_source
source_id: S30
role: company_release
source_kind: document
publisher: Microsoft
title: From Silicon to Service Bringing AMD Helios to Azure version 1.0
published_at: 2026-11-13
captured_at: 2026-11-18
accepted_at: 2026-11-18
status: active
url: https://techcommunity.microsoft.com/blog/AzureHighPerformanceComputingBlog/from-silicon-to-service-bringing-amd-helios%E2%84%A2-to-azure/4573029
locator: Datacenter requirements、Establish a repeatable software foundation、Burn-In及Exercise recovery段；頁尾Updated Nov 13 2026及Version 1.0；原HTML 557324 bytes，SHA256 2b80d9ed56b51c12362444092b4722cb64a5c2c2984a219408db94572179d8e2
limitation: Microsoft自述工程方法，不是同一初始Helios配置的具名場站結果、產品GA或區域清單；流程段的production語態不提供完成日期與驗收分母；未採用規格數字或效能推算
independence_group: microsoft
-->

<!-- research_source
source_id: S31
role: company_release
source_kind: document
publisher: Microsoft
title: Visit Azure and AMD at Microsoft Ignite and SC26 version 2.0
published_at: 2026-11-17
captured_at: 2026-11-18
accepted_at: 2026-11-18
status: active
url: https://techcommunity.microsoft.com/blog/azureinfrastructureblog/visit-azure-and-amd-at-microsoft-ignite-and-sc26/4570345
locator: 首段及HDv2、MI300X、MI455X各節；首發Nov 12 2026，頁尾更新Nov 17 2026、Version 2.0，本筆日期指已讀修訂版；HTML 529776 bytes，SHA256 6faf3153829e5d9006dd1e3e60b913bd8d3e7f2f4d3648090a69933979ec43fe
limitation: 僅接受三產品的明示狀態區分，不由其他產品的preview或GA推得ND MI455X v7開放；未取得Azure Updates完整動態資料集，不宣稱已完整排除其他新公告；與S30同一Microsoft來源群
independence_group: microsoft
-->

<!-- research_claim
claim_id: C34
label: verified
status: active
claim: Microsoft 的 Helios 工程文描述版本化基準、連接機櫃共同負載測試及修復節點重驗後回備援池的程序
supporting_source_ids: S30
contrary_source_ids:
as_of: 2026-11-13
basis: 逐節核對配置、燒機與維修程序；直接確認官方描述的責任範圍
boundary: 方法不是具名場站已通過的結果；沒有型號版本與實際驗收共同鍵，不裁決T14完成，不推GA、可用區域或台廠財務
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C35
label: verified
status: active
claim: Microsoft 11/17修訂活動文把HDv2的preview、MI300X的GA與MI455X的coming狀態分開
supporting_source_ids: S31
contrary_source_ids:
as_of: 2026-11-17
basis: 核對首段與三個產品專節；版本2.0的更新日不同於11/12首發日
boundary: 只確認這份修訂文的產品狀態，不是全站公告普查；尚不足T6的ND MI455X v7開放且區域分支，也不是官方取消或延後的證據
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_source
source_id: S32
role: company_release
source_kind: document
publisher: Dell Technologies
title: Dell與AMD的SC26品牌方案及整合服務公告
published_at: 2026-11-16
captured_at: 2026-11-21
accepted_at: 2026-11-21
status: active
url: https://www.dell.com/en-us/blog/dell-technologies-and-amd-offer-more-ways-to-deploy-ai-from-first-node-to-full-rack/
locator: 署名Varun Chhabra及November 16日期；Frontier performance章的Helios方案、PowerRack及部署維護服務段；原HTML 590257 bytes，SHA256 d3bd768cd8e238d979649c17eedd90e79eab05defa2d4960466e4168084a0043
limitation: 官方行銷公告支持具名方案與服務責任，不提供客戶交付日期、場站驗收或完整BOM版本；validated用語不是公開測試報告；未採效能數字，不移植前段其他伺服器配置或財務結論
independence_group: dell
-->

<!-- research_source
source_id: S33
role: company_release
source_kind: document
publisher: Super Micro Computer
title: Supermicro 11月11日H15出貨與Helios平台分段公告
published_at: 2026-11-11
captured_at: 2026-11-21
accepted_at: 2026-11-21
status: active
url: https://ir.supermicro.com/news/news-details/2026/Supermicro-Now-Shipping-Next-Generation-Servers-Powered-by-6th-Gen-AMD-EPYC-9006-Series-CPUs-for-Cloud-HPC-and-Agentic-AI-Workloads/default.aspx
locator: 開頭H15已出貨段、產品組合段及Next-generation rack-scale data center solutions章；原HTML 75922 bytes，SHA256 74aff33d2cbd9864fc67e5c41628e04753c049ec6b5d905b91c55c015bab0b88
limitation: 已出貨動詞有H15產品範圍，Helios與Helion另述合作推向市場；未據此判定Helios實際未出貨或延期，亦未採效能、客戶數與財務推算；轉載同稿不增加獨立來源群
independence_group: supermicro
-->

<!-- research_claim
claim_id: C36
label: verified
status: active
claim: Dell 11/16公開自家Helios機架方案，搭配PowerRack的網路與儲存，並由Dell提供端到端部署及生命週期服務
supporting_source_ids: S32
contrary_source_ids:
as_of: 2026-11-16
basis: 直接核對Helios專節的具名方案、網路儲存及服務分工，與同文其他CPU伺服器及MI350P方案分開
boundary: 品牌方案和服務責任不等已交付、具名場站驗收或台廠財務；官方validated字樣不是公開的同配置測試結果，T6與T14完整條件仍未閉合
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C37
label: verified
status: active
claim: Supermicro 11/11公告將已出貨陳述限定於H15伺服器組合，另段描述與AMD合作把Helios及Helion機架方案推向市場
supporting_source_ids: S33
contrary_source_ids:
as_of: 2026-11-11
basis: 逐段對照已出貨句的H15主詞與後段Helios／Helion描述，不以同文共現轉移產品階段
boundary: 只確認本文件的陳述範圍，不證明Helios未出貨、取消或延後；不能把H15出貨當T6品牌Helios交付，也不替代T14同配置場站結果
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

## 再把各組公開節點放回自己的時間線

原始文件與 10 月更新中的動詞、時程與容量數字，分別來自平台方及不同客戶。正確讀法不是
把所有節點排成一條直線，而是先問「這是誰的時間線」，再檢查下一個可驗收結果。

| 各自的時間線 | 已公開到哪一步 | 時間或上限 | 下一個可驗收節點 | 不能混成 |
| --- | --- | --- | --- | --- |
| 1. AMD 整體平台 | AMD 10/12 稱交付、部署與工作負載驗證進行中，並列四家初始系統已運行；平台仍屬夥伴品牌系統化路徑 [S12][S26] | 未提供每家場站日期、完整配置及部署容量 | 具名品牌型號、完整配置、整櫃資格、客戶接收與部署容量 | AMD 已出售單一 Helios 成品、所有客戶都已部署或台灣公司已有分配 |
| 2. Microsoft／Azure | AMD 11/23 稱秋季已收貨並在研究實驗室執行初期驗證 [S35] | 沒有具名場站、確切收貨日或配置版本 | 客戶獨立確認、同配置驗收、Azure 正式推出與可用區域 | 收貨等於驗收、雲端規格已可使用或已有收入 |
| 3. OpenAI | AMD 10/12 稱初始 Helios 系統已安裝並運行 [S26] | 原第四季計畫已有供應商進度自述 | 客戶確認、固定配置、個別日期與部署分母 | 已獨立驗收、規模部署或已對外商用 |
| 4. Meta | AMD 10/12 稱初始 Helios 系統已運行，工作負載驗證仍在進行 [S26] | 沒有公開驗證完成日期 | 品牌配置、客戶確認與驗證結果 | 已通過全部驗證或已有採購量 |
| 5. Anthropic | 公布未來合作上限與首批部署規劃 [S3] | 最高 2 GW；首個 GW 預計 2027 上半年開始 | 首批實際部署日期、容量與後續擴張 | 2 GW 已全部啟用或 AMD 已認列收入 |
| 6. Oracle | AMD 10/12 稱初始系統已運行；Oracle 10/27 解說一種 72 顆 MI455X 架構 [S26][C45] | 未把架構對到該批裝機 | 同案品牌、場站、配置版本與驗收文件 | Oracle 全面開放或台灣供應商出貨已證實 |

本文沒有用上述數字做跨公司排名；2 GW、第一個 GW 與最高 50 億美元分別是容量上限、
首批部署節點與股權投資，定義不同，不能相加或互相比較。

## 反方路徑與失效條件

- **不同架構同時存在**：Microsoft 表示 Azure 同時採用外部方案與自研晶片；Helios 成為
  可部署選項，不等於排他標準，也可能只是既有人工智慧支出的份額重新分配。
- **製造與軟體仍可能卡住**：時程、第三方製造、記憶體與載板供應、良率、軟體相容及客戶
  訂單都有不確定性；開始生產仍可能與大規模、可靠部署有距離。
- **參考設計不等於可採購成品**：Helios 藍圖仍要由 OEM／ODM 固定品牌型號、BOM、韌體、
  軟體與冷卻配置；沒有具名品牌系統與整櫃資料包，就不能把 AMD 的 production 用語改寫成
  一套已由 AMD 直接出售、完成資格或交付的成品。
- **客戶節點可能停滯**：如果客戶錯過自己公布的期限，官方撤回測試，或改採其他平台，
  都會削弱「部署持續前進」的推論；單純沒有新公告只代表證據變舊，不直接視為失敗。
- **公司財務不一定轉換**：若台灣公司後續仍只談合作名單，沒有產品、出貨、毛利或現金流
  足跡，就應維持公司映射為待驗證，不能用平台進度替代公司證據。

## 來源與證據邊界

### 同品牌不同文件的進度差異

**先問它測的是哪套網路。** AMD 文件頁標示 11/10 發布的 AMD／Arista 白皮書，第 8–9 頁寫 Helios 網路仍在 AMD 實驗室測試，並使用尚未投入正式運作與後續將驗證的語氣。[S34][C38] 這是新找到的舊文件，不是 11/23 新發生的部署變化。

**目前不能把差異硬解釋掉。** 既有 AMD 財報的具名客戶運行說法仍保留。[S28] 白皮書未提供足以與它對接的資料截點、同一客戶及配置識別；可能涉及範圍或編輯時差，但原因仍待驗證。T16 追正式釐清或改版，T11 仍追同品牌配置與變更後重驗結果。

- [AMD／Arista 網路白皮書](https://docs.amd.com/api/khub/documents/5svVJKgHvyQcE2iFkT0AfA/content)（S34；第 8–9 頁，網路實驗室階段與未解範圍差異）。

- [Dell 的 SC26 品牌整合公告](https://www.dell.com/en-us/blog/dell-technologies-and-amd-offer-more-ways-to-deploy-ai-from-first-node-to-full-rack/)（S32；具名方案及服務分工，不是客戶交付報告）。
- [Supermicro 的 H15 出貨公告](https://ir.supermicro.com/news/news-details/2026/Supermicro-Now-Shipping-Next-Generation-Servers-Powered-by-6th-Gen-AMD-EPYC-9006-Series-CPUs-for-Cloud-HPC-and-Agentic-AI-Workloads/default.aspx)（S33；H15 與後段 Helios／Helion 的動詞分開）。
- [AMD 11/3 財報稿](https://ir.amd.com/financial-information/sec-filings/content/0000002488-26-000188/q32026991.htm)（S28；具名工作負載陳述，不是客戶驗收）。
- [AMD 11/4 季度申報](https://ir.amd.com/financial-information/sec-filings/content/0000002488-26-000191/amd-20260926.htm)（S29；整櫃責任、分部範圍與可能風險分開判讀）。
- [AMD：OCP 2026 演講摘要](https://newsroom.amd.com/news/ocp-2026-amd-ceo-lisa-su-keynote-takeaways/)（S26；四家初始系統運行是 AMD 自述，不是四份客戶驗收）。
- [緯穎：OCP 2026 平台與整合展示](https://www.wiwynn.com/news/wiwynn-showcases-next-gen-ai-platforms-thermal-engineering-and-optical-interconnect-technologies-at-2026-ocp-global-summit)（S27；Helios 與另一平台的試產段落分開）。
- [Microsoft：Azure 與 AMD 基礎設施擴展](https://blogs.microsoft.com/blog/2026/07/20/microsoft-expands-azure-ai-and-hpc-infrastructure-with-amd/)（S1）。
- [AMD／Microsoft：Helios 2026 下半年出貨規劃](https://ir.amd.com/news-events/press-releases/detail/1291/microsoft-to-deploy-next-gen-amd-instinct-and-amd-epyc-processors-as-the-companies-expand-their-long-term-strategic-partnership)（S2）。
- [AMD／Anthropic：最高 2 GW 與首個 GW 時程](https://ir.amd.com/news-events/press-releases/detail/1292/amd-and-anthropic-announce-strategic-partnership-to-deploy-up-to-2-gigawatts-of-amd-instinct-mi450-series-gpus)（S3）。
- [AMD AAI 2026：production、OpenAI 與 Meta 階段](https://ir.amd.com/news-events/press-releases/detail/1294/aai-2026-amd-delivers-full-stack-compute-for-the-agentic-ai-era)（S4）。
- [AMD 台灣生態系：封裝與 ODM 合作名單](https://ir.amd.com/news-events/press-releases/detail/1286/amd-announces-more-than-10-billion-in-taiwan-ecosystem-investments-to-accelerate-ai-infrastructure)（S5）。
- [AMD Helios 現行頁：參考設計、品牌系統與整櫃組成](https://www.amd.com/en/products/rackscale-solutions/helios.html)（S12）。
- [AMD OCP 公告：靜態展示、ORW 與服務性](https://newsroom.amd.com/news/amd-showcases-helios-rack-scale-platform-built-o/)（S13）。
- [OCP：Open Rack Specs and Designs](https://www.opencompute.org/wiki/Open_Rack/SpecsAndDesigns)（S14）。
- [OCP：人工智慧資料中心開放生態系](https://www.opencompute.org/blog/delivering-an-open-data-center-ecosystem-for-ai)（S15）。
- [NVIDIA：機櫃啟用、驗證與交接清單](https://docs.nvidia.com/mission-control/docs/rack-bring-up-install/2.0.0/deployment-summary-validation-checklist.html)（S16）。
- [NVIDIA：機櫃變更後的冷重啟與重驗程序](https://docs.nvidia.com/dgx/dgxgb200-user-guide/rack-reboot-sequence.html)（S17）。
- [DMTF：Redfish 盤點、更新與遙測 schema 索引](https://redfish.dmtf.org/redfish/schema_index)（S18）。
- [Google／OCP：ORV3 實作規格的最壞情境測試與變更紀錄](https://www.opencompute.org/documents/google-implementation-orv3-spec-1-pdf)（S19）。
- [緯穎：COMPUTEX 2026 Helios 展示與 ODM 量產路徑自述](https://www.wiwynn.com/zh/news/wiwynn-advances-datacenter-design-at-computex-2026-with-high-power-and-optical-interconnect)（S20）。
- [AIC：COMPUTEX 2026 Helios 機械架構角色與展示](https://www.aicipc.com/resources-detail/358/)（S21）。
- [OCP：ORW Base Specification V1.0.0](https://www.opencompute.org/documents/open-rack-wide-orw-base-specification-v1-0-0-final-pdf)（S22；共同介面與實作邊界）。
- [Meta／OCP：ORW Meta Design Specification V1.0.1](https://www.opencompute.org/documents/open-rack-wide-orw-meta-design-specification-v1-0-1-final-pdf)（S23；載重與三種 stability 試件）。
- [NIST：SI 單位換算](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8)（S24；標準重力 9.80665 m/s²）。
- [AMD／Cisco／HUMAIN：MI355X 已運行、MI400 為後續計畫](https://ir.amd.com/news-events/press-releases/detail/1298/amd-cisco-and-humain-expand-saudi-arabias-ai-infrastructure-as-amd-instinct-systems-go-live)（S25；一條聯合消息鏈，非Helios驗收報告）。
- 未來重查使用 [AMD IR](https://ir.amd.com/news-events/press-releases)（S6）、[Azure Updates](https://azure.microsoft.com/en-us/updates/)（S7）、[MOPS](https://mops.twse.com.tw/mops/web/index)（S8），以及 [OpenAI](https://openai.com/news/)（S9）、[Meta](https://about.fb.com/news/)（S10）、[Anthropic](https://www.anthropic.com/news)（S11）官方索引；新附件出現時必須另建 document source。

## 最後用六關把平台進度接回台灣公司

平台前進與公司受惠是兩條不同的證據鏈。參考設計還要先由整機廠固定品牌系統，再從公開
列名逐關確認角色、專屬產品、量產出貨、財務與現金流；中間任何一關缺資料，就停在那一關。

| 本文六關 | 要回答的問題 | 現有資料能確認 | 下一份公司證據 | 不能外推 |
| --- | --- | --- | --- | --- |
| 1. 公開列名 | 公司是否被平台方直接點名 | AMD 列名整機、機構、封裝與載板夥伴 [S5] | 可重查的官方合作文件 | 被列名就有新增訂單 |
| 2. 具體角色 | 公司負責整機、機構、封裝還是載板 | 各家公司角色可分到三個族群 | 公司自己的產品與責任說明 | 同族群所有公司都參與 |
| 3. 平台專屬產品 | 產品是否明確只用在 Helios 或 MI450 系列 | 緯穎與 AIC 公司頁直接連到 Helios 方案／機構角色；尚無可採購品牌 SKU 與固定 BOM [S20][S21] | 具名料號、版本清單、平台資格與雙方可核對文件 | 展示一套方案就是標準化商品或客戶訂單 |
| 4. 驗證與量產出貨 | 具名產品是否通過驗證並持續出貨 | 緯穎自述往量產推進，AIC10/23另自述平台進量產；仍缺同品牌qualification、客戶驗收與出貨分母 [S20][S21][S38] | 驗證完成、出貨數量、客戶邊界、產能與交付時程 | 平台階段詞等於特定品牌已交付、高利用率或獲利 |
| 5. 可辨識財務結果 | 出貨是否落到收入與毛利 | 本輪來源沒有可歸因的公司財務數字 | 季報、法說中的產品收入、毛利或分部資料 | 產業容量上限等於公司營收 |
| 6. 現金流與重複訂單 | 收入是否收得到現金並持續發生 | 本輪來源沒有訂單、存貨或現金流轉換證據 | 應收帳款、存貨、營業現金流與後續訂單 | 一次列名等於長期獲利 |

- **整機與機構**：6669 緯穎已有公司自有文件展示 Helios 方案並描述從參考設計推進量產，
  因此可放到第 3 關與第 4 關入口；3693營邦已有機械架構與展示文件，10/23另自述平台進量產，
  但仍缺同一品牌SKU、固定版本、完整資格、客戶出貨與財務分母，不直接通過第4關 [S20][S21][S38]。
  3231 緯創與 2356 英業達本輪仍只有 AMD 列名，停在第 2 關 [S5]。
- **封裝測試**：3711 日月光投控所含日月光／矽品與 6239 力成被列名參與高架扇出橋接與
  2.5D 技術合作，目前先停在第 2 關，仍要追具名產品資格與量產。
- **載板**：3037 欣興、8046 南電、3189 景碩被列名支援載板或先進封裝成長，但原文沒有
  寫成 Helios 專屬，也沒有訂單，目前只建立較寬的 AMD 載板追蹤路由。
- 散熱、電源與其他族群在這批來源沒有具名公司；本文不因機架級系統需要相關零組件，就
  自動推成受惠。

<!-- impact
group_id: serverodm
stock_ids: 2356,3231,3693,6669
direction: uncertain
hypothesis_refs:
note_action: watch
action_due: 2026-08-15
rationale: AMD 直接列名 Inventec、Wistron、Wiwynn 與 AIC；緯穎公司頁再提供 Helios 整合與前瞻量產路徑，AIC 公司頁再提供機構角色與展示，值得追版本化產品、資格、已發生出貨與營運資金
evidence_boundary: 生態系列名、展會展示與前瞻量產路徑不等於固定 SKU、整櫃資格、具名客戶、新增訂單、分配份額、收入、毛利或現金流
-->

<!-- impact
group_id: packtest
stock_ids: 3711,6239
direction: uncertain
hypothesis_refs:
note_action: watch
action_due: 2026-08-15
rationale: AMD 直接列名 ASE／SPIL 與 PTI 的 EFB／2.5D 技術開發或資格認證角色，值得追量產與財務轉換
evidence_boundary: 技術合作與資格認證不等於 Helios 專屬訂單、產能利用、收入或獲利
-->

<!-- impact
group_id: pcb
stock_ids: 3037,3189,8046
direction: uncertain
hypothesis_refs:
note_action: watch
action_due: 2026-08-15
rationale: AMD 直接列名 Unimicron、Nan Ya PCB 與 Kinsus 支援載板或 advanced-packaging growth，值得追產品資格、出貨與財務轉換
evidence_boundary: 三家公司列名不是 Helios-specific；廣泛 AMD 載板合作不等於 Helios 新訂單、分配份額、收入、毛利或現金流
-->

## 持續驗證帳本

<!-- monitoring_item
monitor_id: T1
status: retired
retired_at: 2026-08-12
retirement_reason: C1 已由 C11 修正為參考設計、品牌系統、整櫃資格與客戶部署分層；原 shipment／multi-GW／Azure trigger 由 T6 接續，不覆寫 2026-08-09 的 no_new_evidence review
claim_ids: C1,C3,C9
metric: Helios 由 production 進入實際出貨、廣義 multi-GW deployment，以及 Azure ND MI455X v7 的產品狀態與可用區域
source_ids: S1,S2,S4,S5
watch_source_ids: S6,S7
frequency: weekly
next_check: 2026-08-09
trigger: AMD 以新文件確認已開始出貨或 multi-GW deployment 並提供客戶／容量邊界，或 Azure 將 ND MI455X v7 列為 preview／launched 並公布區域
invalidation: AMD 或 Microsoft 官方延後／取消 2026 下半年出貨或部署，Azure 撤回產品；若截至 2026-12-31 仍無實際出貨／部署確認且 Azure 維持 upcoming，也判定原 2H26 時程未兌現
-->

<!-- monitoring_item
monitor_id: T2
status: retired
retired_at: 2026-08-12
retirement_reason: C1 已由 C11 取代；OpenAI 原時程與失效條件不變，由 T7 接續並加入 AMD 現行 Helios 頁的定義邊界
claim_ids: C1,C4
metric: OpenAI 是否在 2026 年第四季把 Helios 接通並投入運行
source_ids: S4
watch_source_ids: S6,S9
frequency: monthly
next_check: 2026-09-01
trigger: OpenAI 自有文件或 AMD 新文件確認 Helios 已 online，並提供投入運行日期或部署範圍
invalidation: OpenAI 或 AMD 官方延後／取消原時程；若截至 2026-12-31 仍無 online 確認，也判定原第四季時程未兌現
-->

<!-- monitoring_item
monitor_id: T3
status: retired
retired_at: 2026-08-12
retirement_reason: C1 已由 C11 取代；Meta validation 原 trigger 由 T8 接續，單純沒有新公告仍不視為失敗
claim_ids: C1,C4
metric: Meta Helios workloads 由 testing／validation 進入通過驗證或實際部署
source_ids: S4
watch_source_ids: S6,S10
frequency: monthly
next_check: 2026-09-01
trigger: Meta 自有文件或 AMD 新文件確認 validation 完成、開始部署，並提供產品或部署範圍
invalidation: Meta 或 AMD 官方表示 Helios validation 失敗、取消、改採其他平台或不再推進；單純沒有新公告只觸發 freshness downgrade，不視為反證
-->

<!-- monitoring_item
monitor_id: T4
status: retired
retired_at: 2026-08-12
retirement_reason: C1 已由 C11 取代；Anthropic 首個 GW 與最高 2 GW 的原時程由 T9 接續
claim_ids: C1,C5
metric: Anthropic 首個 GW 是否在 2027 年上半年開始部署，以及最高 2 GW 是否縮減
source_ids: S3
watch_source_ids: S6,S11
frequency: monthly
next_check: 2026-09-01
trigger: Anthropic 自有文件或 AMD 新文件確認首批部署開始，並提供日期、容量或後續擴張
invalidation: Anthropic 或 AMD 官方延後至 2027 下半年以後、取消或縮減原合作；若截至 2027-06-30 仍未開始首個 GW，也判定原時程未兌現
-->

<!-- monitoring_item
monitor_id: T5
status: active
claim_ids: C6,C8
metric: 台灣 ODM、機構、封裝與載板夥伴的具名產品、出貨、收入、毛利、存貨與營業現金流
source_ids: S5
watch_source_ids: S8
frequency: quarterly
next_check: 2026-08-15
trigger: 台灣公司一手文件把 Helios／MI450 系列、EFB、機構或載板角色連到量產、可辨識收入與獲利或現金流
invalidation: 公司明示合作／資格取消、沒有相關訂單或不再參與，或具名產品的可定位分部資料直接顯示零收入／無重大財務貢獻；只有未見新揭露時維持 C8 待驗證
-->

<!-- monitoring_item
monitor_id: T6
status: active
claim_ids: C3,C9,C11
metric: Helios 夥伴品牌系統是否由 production／前瞻時程進入實際出貨、廣義 multi-GW deployment，以及 Azure ND MI455X v7 的產品狀態與可用區域
source_ids: S1,S2,S4,S5,S12
watch_source_ids: S6,S7,S12
frequency: weekly
next_check: 2026-08-19
trigger: AMD 或具名 OEM／ODM 公開品牌型號並確認已出貨或 multi-GW deployment 的客戶／容量邊界，或 Azure 將 ND MI455X v7 列為 preview／launched 並公布區域
invalidation: AMD、OEM／ODM 或 Microsoft 官方延後／取消 2026 下半年出貨或部署，Azure 撤回產品；若截至 2026-12-31 仍無品牌系統實際出貨／部署確認且 Azure 維持 upcoming，也判定原 2H26 時程未兌現
-->

<!-- monitoring_item
monitor_id: T7
status: active
claim_ids: C4,C11
metric: OpenAI 是否在 2026 年第四季把具名 Helios-based 品牌系統接通並投入運行
source_ids: S4,S12
watch_source_ids: S6,S9,S12
frequency: monthly
next_check: 2026-09-01
trigger: OpenAI 自有文件或 AMD 新文件確認具名 Helios-based 系統已 online，並提供投入運行日期或部署範圍
invalidation: OpenAI 或 AMD 官方延後／取消原時程；若截至 2026-12-31 仍無 online 確認，也判定原第四季時程未兌現
-->

<!-- monitoring_item
monitor_id: T8
status: active
claim_ids: C4,C11
metric: Meta Helios workloads 是否由 testing／validation 進入通過整櫃驗證或實際部署
source_ids: S4,S12
watch_source_ids: S6,S10,S12
frequency: monthly
next_check: 2026-09-01
trigger: Meta 自有文件或 AMD 新文件確認具名品牌系統 validation 完成、開始部署，並提供配置或部署範圍
invalidation: Meta 或 AMD 官方表示 Helios validation 失敗、取消、改採其他平台或不再推進；單純沒有新公告只觸發 freshness downgrade，不視為反證
-->

<!-- monitoring_item
monitor_id: T9
status: active
claim_ids: C5,C11
metric: Anthropic 首個 GW 是否由具名 Helios-based 品牌系統在 2027 年上半年開始部署，以及最高 2 GW 是否縮減
source_ids: S3,S12
watch_source_ids: S6,S11,S12
frequency: monthly
next_check: 2026-09-01
trigger: Anthropic 自有文件或 AMD 新文件確認首批具名系統部署開始，並提供日期、容量或後續擴張
invalidation: Anthropic 或 AMD 官方延後至 2027 下半年以後、取消或縮減原合作；若截至 2027-06-30 仍未開始首個 GW，也判定原時程未兌現
-->

<!-- monitoring_item
monitor_id: T10
status: active
claim_ids: C10,C12,C13,C14
metric: 是否出現具名 OEM／ODM Helios 品牌系統，並公開固定 BOM／版本與運算、網路、電力、液冷、控制軟體、可維修性的整櫃資格及場站驗收證據
source_ids: S12,S13,S14,S15
watch_source_ids: S6,S12,S14
frequency: monthly
next_check: 2026-09-12
trigger: OEM／ODM 正式產品文件公開品牌型號與配置邊界，且平台方、製造商或客戶提供可定位的整櫃 test matrix、qualification、site acceptance 或 production-fleet 結果
invalidation: AMD 或具名 OEM／ODM 明示取消 Helios 品牌系統、撤回相容宣稱或整櫃資格失敗；只有沒有公開完整資料時維持 C14 待驗證
-->

<!-- monitoring_item
monitor_id: T11
status: active
claim_ids: C15,C16,C17,C18,C21
metric: 是否出現具名 Helios 品牌系統的配置身分證與 change／retest matrix，把硬體、韌體軟體、網路、電力冷卻場站、測試條件及簽核交接綁到同一版本
source_ids: S12,S16,S17,S18,S19
watch_source_ids: S6,S12,S16,S17,S18
frequency: monthly
next_check: 2026-09-12
trigger: AMD、OEM／ODM 或客戶公開版本化 hardware／software inventory、場站輸入、測試條件與變更後重驗結果，並能定位到同一 Helios 品牌型號
invalidation: 具名 Helios 品牌系統公開文件明示關鍵配置變更可無條件沿用原資格，或實際 change／retest matrix 與本文六欄框架存在可核對的相反責任邊界；只有沒有公開資料時維持 C21 系統工程推論
-->

<!-- monitoring_item
monitor_id: T12
status: active
claim_ids: C8,C19,C20
metric: 緯穎與 AIC 是否由 Helios 展示／角色／前瞻量產路徑進入品牌 SKU、固定 BOM、整櫃 qualification、已發生出貨與可辨識財務
source_ids: S20,S21
watch_source_ids: S8,S20,S21
frequency: quarterly
next_check: 2026-08-15
trigger: 任一公司正式產品、法說、季報或重大訊息公開 Helios 品牌型號與版本，並提供 qualification、客戶／出貨分母或可定位的收入、毛利與現金流
invalidation: 公司明示取消 Helios 計畫、未取得資格、沒有出貨或沒有財務貢獻；單純展會後未再揭露只維持現有階段並觸發 freshness downgrade
-->

<!-- monitoring_item
monitor_id: T13
status: active
claim_ids: C27,C28
metric: HUMAIN後續MI400部署是否公布具名品牌SKU、場站與日期，並與既有MI355X實績及Helios身分分開
source_ids: S12,S25
watch_source_ids: S6,S12
frequency: monthly
next_check: 2026-09-30
trigger: AMD或具名客戶的新文件把MI400品牌系統、場站、日期、實際交付及驗收接成同一對象；若宣稱Helios則需另有明示身分橋接，不以系列或品牌相同代替
invalidation: 官方明確取消或延後原2027年部署／下半年上線計畫，或截至2027-12-31仍未開始所述上線；產品或場站變更另留版本，不用MI355X或其他客戶的進度替代，僅未查得新公告不當成失敗
-->

<!-- monitoring_item
monitor_id: T14
status: active
claim_ids: C29,C30
metric: AMD 所列四家初始 Helios 系統是否取得同品牌配置與場站的客戶確認，以及緯穎具名系統與出貨是否能接上
source_ids: S26,S27
watch_source_ids: S6,S7,S9,S10,S27
frequency: weekly
next_check: 2026-10-23
trigger: 客戶或具名整機廠公布與初始 Helios 系統可對上的品牌型號、配置版本、場站、日期及驗收範圍；公司受惠另須同期間交付與財務橋接
invalidation: AMD 或被列名客戶更正初始系統未運行、取消或撤回具名配置；只未公開細節不當成失敗，別的平台或新版本不能替代原對象
-->

## 下一個可證明／否定的節點

<!-- monitoring_item
monitor_id: T15
status: active
claim_ids: C31,C32,C33
metric: Anthropic 首批 Helios 工作負載陳述能否接上同一品牌配置、場站、交付驗收與產品財務範圍
source_ids: S28,S29
watch_source_ids: S6,S11,S12
frequency: weekly
next_check: 2026-11-11
trigger: Anthropic 或具名整機廠公開品牌型號、配置版本、場站及已發生交付／驗收範圍，且明示與 AMD 所述首批 Helios 為同一對象；財務判讀另須同期間可定位的產品收入
invalidation: AMD 或 Anthropic 更正未執行所述工作負載、撤回具名配置或取消計畫；只有未公開細節不視為反證，其他平台或其他客戶不能替代
-->

11/4 新增的季度文件只補首批工作負載陳述、整櫃責任與分部口徑，沒有把原部署門檻判為
完成。T15 在 11/11 按週頻回查 Anthropic 的同配置證據；原 T5–T14 的有效工作日仍由
回查帳本接續。主命題 C11、原始到期日與可信度時鐘均不變。

10/17 本輪回查後，新增 T14 的下一節點是 2026-10-23：客戶或整機廠能否把初始運行
對到同一品牌配置、場站及驗收範圍？原有 T5–T13 的有效工作日須讀 append-only
monitor review 帳本，不能把原始 8、9 月 next_check 誤當最新安排，也不能改寫它們。
查無新證據、取件失敗與未達門檻須分別記錄，不刷新主命題的 evidence clock。
本輪新增的初始運行旁支證據沒有重驗 C11，故主命題仍保留原日期與到期降級。
台灣公司專屬結論依各公司下一份季報與正式筆記為準，不把平台進度當成供貨或財務事實。

<!-- transition
date: 2026-12-21
from: triaged
to: triaged
reason: keep_helios_capacity_scenarios_apart_from_unresolved_per_gpu_bandwidth_without_thesis_clock_refresh
evidence: sources:S39,S40,S41,S42
-->

<!-- transition
date: 2026-12-27
from: triaged
to: triaged
reason: separate_capacity_commitment_from_conditional_spend_without_thesis_clock_refresh
evidence: sources:S43
-->

<!-- research_source
source_id: S44
role: company_release
source_kind: document
publisher: OpenAI
title: Introducing OpenAI Voyager
published_at: 2026-12-21
captured_at: 2027-01-01
accepted_at: 2027-01-01
status: active
url: https://openai.com/index/voyager/
locator: 02 Kernel optimization，Unlocking next-generation GPU performance through software 之 Kimi K3.1-Pro 實驗與末段。日期取自 OpenAI News 同名 Release 索引。
limitation: 限這份軟體測試的硬體說明；沒有把開發目標當作測試機型或客戶部署文件，不引述跨平台效能比較。
independence_group: openai
-->

<!-- research_claim
claim_id: C49
label: verified
status: active
claim: OpenAI 在 Voyager 的 Kimi K3.1-Pro 實驗中列出的 AMD 平台是 MI355X，MI455X 則出現在訓練下一代模型撰寫運算核心程式的說明。
supporting_source_ids: S44
contrary_source_ids:
as_of: 2026-12-21
basis: 同一小節分別核對實驗配置及末段的開發目標。前者列每台伺服器八顆 MI355X，後者沒有給出 MI455X 品牌機櫃配置。
boundary: 不能證明或排除其他實驗室已上線；不作為 C29 的第二份獨立運行確認，也不支持台廠供應或收入。
verification_needed:
resolution:
-->

<!-- transition
date: 2027-01-01
from: triaged
to: triaged
reason: separate_software_target_from_customer_system_at_q4_deadline
evidence: sources:S44
-->
