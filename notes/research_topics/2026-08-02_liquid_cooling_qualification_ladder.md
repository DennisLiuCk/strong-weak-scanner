# 液冷設備不能只比容量：平台列名、供應準備與收入是三種不同證據

<!-- research_topic
topic_id: MI-2026-08-02-LIQUID-COOLING-QUALIFICATION-LADDER
schema_version: 3
status: triaged
priority: p1
captured_at: 2026-08-02
source_published_at: 2026-07-27
last_reviewed_at: 2026-08-14
review_due: 2026-08-16
source_type: mixed
publisher: NVIDIA
publisher_domain: marketplace.nvidia.com
canonical_url: https://marketplace.nvidia.com/en-us/enterprise/dsx-infrastructure/
source_chain_id: nvidia-liquid-cooling-marketplace-capture-20260802
stock_ids: 3017,2308,2301
group_ids: thermal,powersupply
trigger_type: qualification_and_supply_stage
evidence_role: candidate_source
route: market_issue_watch
thesis_claim_id: C21
base_confidence: medium
confidence_basis: NVIDIA 動態清單的 2026-08-02、08-09 與 08-17 快照以同一欄保存三批型號容量與供應狀態，容量保留原始 MW／kW 後可在各自同日快照內正規化比較；最新一批新增 Delta CDU3000，但供應狀態仍空白。另有 LG 與 Daikin 一手文件補充認證、合作及 PoC 階段。台達管理層已提供公司液冷產品族約占 2025 年合併營收 10% 的近似分子，但 Marketplace 沒有固定版本與完整跨廠測試協定，三家台廠的具名 CDU 客戶、出貨量、產品收入及毛利仍未證實
cross_company_numbers: true
-->

<!-- transition
date: 2026-08-02
from: initial
to: inbox
reason: captured_same_column_cdu_capacity_and_supply_status
evidence: source_chain:nvidia-liquid-cooling-marketplace-capture-20260802
-->
<!-- transition
date: 2026-08-02
from: inbox
to: triaged
reason: separated_comparable_capacity_from_qualification_supply_and_financial_maturity
evidence: sources:S1,S2,S3,S4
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
reason: weekly_monitor_trigger_lge_added_to_marketplace_without_supply_status
evidence: sources:S8
-->
<!-- transition
date: 2026-08-09
from: triaged
to: triaged
reason: editorial_plain_language_wave7_power_cooling_learning_no_conclusion_change
evidence: editorial:plain_language_wave7
-->
<!-- transition
date: 2026-08-10
from: triaged
to: triaged
reason: editorial_plain_language_wave87_capacity_maturity_evidence_ladder_no_conclusion_change
evidence: editorial:plain_language_wave87_capacity_maturity_evidence_ladder
-->
<!-- transition
date: 2026-08-12
from: triaged
to: triaged
reason: older_ocp_document_added_as_operating_envelope_and_reliability_decoder_no_thesis_clock_refresh
evidence: sources:S9
-->
<!-- transition
date: 2026-08-12
from: triaged
to: triaged
reason: added_three_performance_scorecards_and_typed_telemetry_context_no_thesis_change
evidence: sources:S9,S10
-->
<!-- transition
date: 2026-08-14
from: triaged
to: triaged
reason: added_fluid_specific_capacity_and_qualification_branch_without_thesis_clock_refresh
evidence: sources:S9,S11,S12,S13
-->
<!-- transition
date: 2026-08-14
from: triaged
to: triaged
reason: q2_financial_denominator_evidence_reframed_thesis_from_platform_listing_to_named_model_bridge
evidence: sources:S14,S15,S16,S17,S18
-->
<!-- transition
date: 2026-08-14
from: triaged
to: triaged
reason: added_flow_temperature_heat_balance_bridge_without_thesis_clock_refresh
evidence: sources:S9,S19,S20
-->
<!-- transition
date: 2026-08-17
from: triaged
to: triaged
reason: weekly_monitor_trigger_delta_cdu3000_added_without_financial_bridge
evidence: sources:S21
-->

<!-- research_source
source_id: S40
role: company_release
source_kind: document
publisher: Daikin、NTT DATA
title: NTTデータとダイキン、AIでサーバー内部の熱状態を予測しデータセンター冷却を最適化する共同検証を開始
published_at: 2026-06-29
captured_at: 2026-12-27
accepted_at: 2026-12-27
status: active
url: https://www.daikin.co.jp/press/2026/20260629
locator: 特長 1、各社の役割、今後について；HTML SHA256 75f09d233729d2a0838986b82a4f97d28ee9ed7fcb1d14430b486d04704121cf
limitation: 與 S4 英文稿同案，不計兩次；列研究方法和目標，不是驗證報告。
independence_group: daikin
-->

<!-- research_source
source_id: S41
role: company_release
source_kind: document
publisher: NTT DATA Group
title: 2026年度 第2四半期 決算説明資料
published_at: 2026-11-04
captured_at: 2026-12-27
accepted_at: 2026-12-27
status: active
url: https://www.nttdata.com/global/ja/-/media/nttdataglobal-ja/files/investors/ir_events/2026/2q/20272qpre_j01.pdf
locator: p.1 日期及 p.14 右下「国内」「冷却効率化」；PDF SHA256 b549a7bf93db6af4c7d9baacfd65ac108264495935baddcfbbe63928a912c1de
limitation: 參與方更新，仍是同一實證案；不把同頁的英國風電和備援燃料算作日本冷卻成果。
independence_group: daikin
-->

<!-- research_claim
claim_id: C51
label: verified
status: active
claim: 兩社以伺服器用電、溫度等訊號間接掌握負載並共同預測。NTT DATA 提供營運資料及評估，Daikin 負責空調熱源與液冷控制；預測準確度、節能、電費和自動化分開驗證。
supporting_source_ids: S4,S40
contrary_source_ids:
as_of: 2026-07-06
basis: 同案日英稿逐段對照分工、方法與預定評估項目。
boundary: 計畫評估不等於四項均有改善，也沒有指定台灣供應商。
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C52
label: verified
status: active
claim: NTT DATA 11 月簡報把日本資料中心冷卻專案列為自 2026 年 7 月起共同實證中。
supporting_source_ids: S41
contrary_source_ids:
as_of: 2026-11-04
basis: 核對封面與 p.14 右下國內冷卻欄，與同頁英國風力供電及備援燃料分開。
boundary: 能確認已展開，不能證明已完成、節電率、可用性、採購或商轉。
verification_needed:
resolution:
-->

## 新手先讀：這篇在講什麼

### 12 月 27 日｜預測準、少用電、少付錢，是同一件事嗎？

**證實**：[NTT DATA 和 Daikin](https://www.daikin.co.jp/press/2026/20260629) 正在日本資料中心做實驗。先從伺服器用電和溫度推估熱負載，再調整冷卻。[11 月簡報第 14 頁](https://www.nttdata.com/global/ja/-/media/nttdataglobal-ja/files/investors/ir_events/2026/2q/20272qpre_j01.pdf)確認 7 月起在驗證，沒有列出這個案子的節電成果。[C51、C52]

**推論**：想像把一部分用電移到離峰，總用電不變，帳單仍可能變便宜。反過來，能猜準下一小時的熱量，也不代表冷卻機器就能少耗電。

**待驗證**：如果下一份簡報寫「省錢」，先問兩期運算量和室外氣溫是否相近，再分開查用電度數、費率、人工介入和過熱紀錄。追到 2027 年 3 月的實證期末；FY2027 商用仍是目標。[C4、T3]

### 名詞小字典

- **熱負載**：設備運轉產生、需要由冷卻系統帶走的熱。要比較冷卻效率，先看兩次要帶走的熱是否相近。
- **D60-W／參考架構**：Daikin Applied 提供的整套冷卻設計藍圖，幫工程團隊安排設備與控制如何相接；公布藍圖不表示圖中設備已全部上市或場址已驗收。
- **RCU（Rack Containment Unit，機櫃圍護冷卻單元）**：本文 D60-W 中收集機櫃剩餘空氣熱量的設備，接到專用低溫迴路；不等於服務液冷 CDU 的高溫迴路。
- **FAQ（常見問答）**：公司整理給投資人的問題與回答。本文引用光寶指定季度的回答，不把網站其他季度內容混在一起。

- **Pecos**：美國德州的一個場址；本文指Microsoft公布的資料中心建設計畫，不能與其其他德州園區的營運成績混用。
- **Hyderabad／India South Central**：Microsoft 新印度雲端區域所在城市與區域名稱；啟用公告和分階段開放的服務要分開讀，亦不能把它的冷卻說法套到 Pecos。
- **機械冷卻**：用機械設備移走熱量的方式。公告使用這個詞，不代表已披露完整水路、設備型號或供應商。
- **取水量／冷卻用水**：場址取水可能用於冷卻與其他用途；「冷卻幾乎不用水」不能改寫成整個園區取水為零。
- **FY25／試運轉**：本文 Microsoft FY25 指截至 2025 年 6 月 30 日的會計年度；試運轉是正式營運前的調試階段，該公司地區用水用電表排除此階段。

- **液冷**：用液體把伺服器產生的熱帶走。它是一整套散熱方式，可能包含冷板、管路、泵浦、熱交換器、控制系統與機房冷卻設備，不等於只買一台 CDU。
- **CDU（Coolant Distribution Unit）**：冷卻液分配單元，透過泵浦、熱交換器與控制系統，把伺服器迴路的熱帶走。它不是 GPU 上的冷板，也不等於機房產生冷水的 chiller。
- **In-Row／In-Rack**：分別指配置在機櫃列中、機櫃內的設備形式；位置名稱不代表容量、資格或商業成熟度較高。
- **額定容量**：設備在指定測試條件下，設計上可帶走的熱量。它回答「能處理多少熱」，不回答效率、可靠度、客戶採用或公司收入。
- **MW／kW**：兆瓦／千瓦，都是功率單位；`1MW = 1000kW`。換成同一單位後只能比較數值大小，不能順便比較產品成熟度。
- **Cooling Capacity @ 4°C ATD**：NVIDIA 清單以這個欄名標示 CDU 的額定排熱能力。MW／kW 是絕對容量，不是效率或產品優劣；同欄數字可在單位換算後比較，但頁面沒有公布完整跨廠測試協定，實際水溫、流量、壓差與備援仍會改變可用能力。
- **ATD（Approach Temperature Difference）**：熱交換兩側在指定位置的溫差條件。本文只沿用 NVIDIA 欄名中的 `4°C ATD`，不自行補上頁面未公布的完整測試程序。
- **GPM／LPM**：每分鐘加侖／每分鐘公升，都是體積流量，不是散熱功率。來源若已同時列出兩種單位，研究中心保留原值與換算精度，不把四捨五入後的流量當成更精確的測量。
- **Deschutes**：OCP 的開放式高容量 CDU 專案／規格名稱。本文用其中一個 OCP 產品頁當量綱教材，不把單一列項外推成所有 CDU 的共同實測條件。
- **STULZ**：本文 S19 所列 Deschutes CDU 的設備供應商名稱。供應商出現在 OCP 產品頁不等於任一客戶已採購、完成場域驗收或產生財務貢獻。
- **PSI**：每平方英吋磅力，壓力單位。CDU 的 available pressure 要配合流量與 PQ 曲線閱讀，不能直接當成熱功率或效率。
- **kJ／kW**：kJ 是能量，kW 是每秒傳遞多少 kJ 的功率；因此 `kJ/(kg·K)` 可表示流體每公斤每升高一度所需的能量，再和質量流量及溫升相乘得到 kW。
- **Python Decimal／awk**：本文用兩個彼此獨立的算術工具重算同一公式，降低抄寫或浮點顯示錯誤；兩路一致不會補上來源缺失的流體、量測與場域條件。
- **迴路溫升（loop ΔT）**：同一條水路的回水溫度減供水溫度，表示流體沿途吸收熱量後升高多少。它和熱交換器兩側供水溫度之差 ATD 是兩個不同溫差。
- **熱平衡 `q = ṁ × cp × ΔT`**：穩態下，流體可攜帶的熱功率取決於質量流量、比熱與同一迴路的溫升。這個式子可做量綱與合理性核對，但前提是流體、量測位置、穩態與熱損失邊界都已固定。
- **L-L CDU（Liquid-to-Liquid CDU）**：兩側都以液體循環換熱的 CDU；一側接機房設施水路，另一側接伺服器冷卻水路。這個名稱說明架構，不代表已通過哪一套驗證。
- **L-A／L2A（Liquid-to-Air）**：伺服器端以液體帶熱，再把熱排到空氣側的架構。它和 L-L／L2L 是不同產品分支；公司只說「液冷產品」時，不能自行判定收入來自哪一支。
- **FWS／TCS**：FWS 是設施水系統，負責把熱送往機房冷源；TCS 是技術冷卻系統，負責把熱從伺服器帶回 CDU。兩側各自的溫度、流量與壓力都會限制實際工作點。
- **操作包絡線（Operating envelope）**：設備可安全、穩定運作的一組條件範圍，例如冷卻液種類、進水溫度、流量、壓力與負載。單一 kW 額定值只是這個範圍中的一個截面。
- **熱性能曲線（Thermal performance curve）**：在指定流體、FWS／TCS 流量與進水溫度下，把 ATD 和可帶走熱負載畫成曲線。它回答「這組熱條件可支撐多少 kW」，不是供應商總分。
- **PQ 曲線（Pressure–flow curve，壓力－流量曲線）**：把流量與壓力或壓差畫在同一張圖。CDU 的 TCS 側用它看泵浦能否克服二次水路阻力；FWS 側用它看設備會對機房一次水路形成多少阻力。
- **TCS 壓頭（TCS pressure head）**：CDU 二次側泵浦在指定流量下能提供的壓力能力。壓頭要大到克服管路、接頭、分流器與冷板的壓降，但數字較大不自動代表效率、可靠度或產品較好。
- **FWS 流動阻抗（FWS flow impedance）**：設施水流過 CDU 一次側時遇到的阻力。機房必須能供應所需溫度、流量與壓力；若設備需求超過現場水力能力，名牌容量就不一定能落地。
- **量測身分證（Typed measurement context）**：讓一筆讀值帶著「哪台設備、哪一側／哪個位置、量的是什麼、使用什麼單位」的上下文。只看數字而沒有這些欄位，可能把一次側入口和二次側回水混在一起。
- **時間戳與品質旗標（Timestamp／quality）**：時間戳說明讀值何時產生；品質旗標說明系統當下是否把讀值視為健康可用。`quality=1` 不是儀表已完成校正或產品通過資格驗證，只是資料契約中的讀值健康狀態。
- **感測值／設定值／動作請求**：感測值描述設備實際量到什麼；設定值是控制目標；動作請求則要求 BMS 執行某個控制。NVIDIA 文件要求外部請求先經安全限制判斷，不能把「收到命令」當成「設備已安全執行」。
- **DSX Exchange**：NVIDIA 用來讓建築管理系統與 IT 軟體交換設施資料、狀態與控制請求的資料契約。它規定訊息怎麼被辨識與傳遞，不取代 BMS、感測器校正、CDU 性能測試或場域驗收。
- **processArea（量測位置上下文）**：DSX metadata 用來區分同一設備內不同位置或功能的欄位；例如同一台 CDU 的一次側入口、一次側出口、二次側供水與二次側回水。它是位置標籤，不是量測結果。
- **資格驗證包（Qualification evidence packet）**：把測試對象、版本、條件、原始資料、通過／失敗結果與限制一起保存的證據集合。只有測試名稱而沒有這些內容，不能重現結果。
- **水壓與環境可靠度測試**：水壓測試檢查承壓時是否洩漏或變形；運輸衝擊、振動、溫濕度與熱循環則檢查搬運及環境變化下的耐受性。通過其中一項不等於完整系統已通過所有驗證。
- **Revision（修訂版）**：文件更新後的版本名稱。本文引用 Revision 1.0，只代表這份 OCP 方法文件的版本，不等於產品認證等級。
- **流量**：冷卻液在一定時間內通過管路的體積；常見單位是每分鐘公升。流量會影響帶熱能力，但不能單獨代表整套系統效能。
- **壓差**：冷卻液流過管路與元件前後的壓力差。壓差過大可能提高泵浦負擔，因此容量相同的設備仍可能有不同整合條件。
- **備援**：主要泵浦、電源或控制元件失效時，由另一組元件接手。額定容量沒有說明設備在故障情境下還能維持多少能力。
- **材料相容性**：冷卻液、金屬、密封件與管路長期接觸時是否會腐蝕、膨潤或產生污染。它是部署條件之一，不會由 kW 數字直接回答。
- **水基冷卻液（Water-based heat transfer fluid）**：以經處理的水為主要傳熱介質，並依指定材料、化學處理與監測條件使用。它不是「任何自來水都可直接灌入」，也不能把同一組水質門檻套到丙二醇配方。
- **PG25／PG55**：PG 是 propylene glycol，數字約指丙二醇體積百分比等級。本文的舊濃度表保留 2022 年來源，不把 `25` 或 `55` 當成所有產品都恰好等於的單點濃度；2026 年新版另有版本與代表值說明，不能混成所有產品的合格門檻。
- **COA（Certificate of Analysis，批次分析證明）**：對應特定批次冷卻液的分析文件；要與供應商、批號及交貨日一起讀。它不是整台 CDU 的效能或客戶驗收證書。
- **體積百分比（vol %）**：某成分體積占混合液總體積的比例。它和重量百分比不是同一單位，不能不經密度與定義核對就互換。
- **凝固點（Freeze point）**：流體開始結凍的溫度條件。它是配方選擇的一項邊界，不等於冷卻能力、泵浦功耗、腐蝕壽命或設備容量總分。
- **折射計（Refractometer）**：以折射特性估算丙二醇濃度的現場工具；要使用適合該流體與濃度範圍的量測設定。讀到濃度仍不代表全部抑制劑、污染與材料相容性都合格。
- **緩蝕劑／儲備鹼度（Corrosion inhibitor／reserve alkalinity）**：緩蝕劑用來降低接液金屬腐蝕；儲備鹼度描述流體抵抗酸化的緩衝能力之一。兩者都要依配方、材料與供應商程序判讀，不能看到單一數字就自行加藥。
- **抑菌狀態（Biostatic）**：流體條件能抑制微生物增長，不等於無菌。OCP 丙二醇文件只在濃度維持於指定條件時給出這項判讀，不能擴寫成所有 PG 迴路永遠不需微生物監測。
- **冷板**：貼近 GPU、CPU 或其他發熱元件，把熱傳給冷卻液的金屬元件。冷板位於伺服器端，和負責分配、換熱與控制的 CDU 不同。
- **Chiller（冰水主機）**：在設施端製造冷水或移走熱量的設備。它和 CDU 可能一起工作，但容量、控制責任與收入來源不能混成同一項產品。
- **HVAC**：建築或資料中心的暖通空調系統，涵蓋加熱、通風與空調。本文提到的是機房整體冷卻整合，不等於單一 CDU 的表現。
- **平台列名**：產品被平台清單列出，表示至少能在指定日期找到該產品資料；它不等於客戶已驗收、已下單或公司已認列收入。
- **Sample Ready／MP Ready**：NVIDIA Marketplace 的供應狀態標籤。本文保留原文，不自行把 `MP Ready` 解釋成已有大量客戶訂單，也不把 `Sample Ready` 解釋成產品不成熟。
- **平台驗證**：產品通過平台商指定測試或被列進合格清單；它降低部分技術採購風險，仍不等於客戶已下單、完成部署或供應商已認列收入。
- **NVIDIA Product Qualified**：NVIDIA Marketplace 現行 `Validation Status` 的資格標籤。它回答平台是否列為 qualified，不等於舊版 `Sample Ready／MP Ready`、客戶 site acceptance、量產或財務，跨版本前要先取得欄位 mapping。
- **Validation type**：平台列出的驗證類別。它能說明產品接受哪一類平台測試，不能代替完整測試分數、客戶現場驗收或量產訂單。
- **Supply Chain Status**：NVIDIA 清單中的供應狀態欄。本文只保存來源原文；平台沒有公布足以換算成產能、良率、交期或收入的共同尺度。
- **客戶部署**：設備進入客戶場域，完成安裝、整合並開始運作。平台列名與送樣都不能自動證明已完成部署。
- **客戶驗收**：客戶依約定條件確認設備或系統可接受。驗收比平台列名更接近商業結果，但仍須看是否產生訂單、交付與收入。
- **量產**：產品以可重複方式持續製造與交付。本文沒有各型號的產量、良率、庫存或交期資料，因此不能替公司判定量產規模。
- **財務認列**：公司依會計規則把交易記入收入、成本或獲利。產品列名、合作備忘錄與概念驗證都不能直接代替財務認列。
- **策略投資**：公司用資金取得另一家公司部分股權，以建立長期合作或能力組合。宣布投資不等於已完成交割，也不等於被投資公司的全部產品、客戶與收入已屬於投資方。
- **交割（Closing）**：交易條件完成後，股權、價款與權利義務正式移轉的時點。公告寫「交割完成後持有 25%」時，在交割前只能確認交易安排，不能先把 25% 當成已持有。
- **毛利**：收入扣除直接銷售成本後的金額或比率。即使已有收入，仍需產品別或可合理拆分的資料，才能判斷液冷產品的獲利貢獻。
- **分子／分母**：分子是要衡量的那一塊，例如液冷產品收入；分母是比較基準，例如同期間合併營收。只有分子、分母、期間與合併範圍都對齊，占比才有可查核意義。
- **產品族（Product family）**：一組相關產品的合計範圍，可能同時含冷板、風扇、泵浦、CDU 或不同 L2A／L2L 架構。產品族占比不能直接分配給其中一個型號。
- **部門代理（Segment proxy）**：公司只公布大部門數字時，用來框住題材可能落在哪個上限範圍。部門通常還包含許多非液冷產品，因此不是液冷收入分子。
- **Infrastructure（基礎設施事業）**：台達正式部門之一，範圍包含資通訊基礎設施、能源基礎設施與顯示器等多種業務。法說表示其中含液冷，但不能把整個部門都算成液冷收入。
- **DDP（Delivered Duty Paid，完稅後交貨）**：ICC Incoterms 規則下，賣方負責把貨物送到約定目的地、辦妥進口清關並承擔到該地點的成本與風險。它是交貨責任，不是產品毛利率；管理層若說 DDP 改變報表毛利呈現，仍要和產品售價、成本及淨利分開讀。
- **PoC（Proof of Concept，概念驗證）**：在真實或接近真實的環境做小規模試行，用來確認方案可行。**PoC 進行中不等於已交付節電、成本或可靠度數字**，本文多處出現的 PoC 都停在這個階段。
- **MOU（合作備忘錄）**：合作方對預計合作範圍的書面表達。它不是已完成產品、採購合約、出貨或收入證據。
- **Portfolio（產品組合）**：一家公司或合作案規劃涵蓋的一組產品。範圍可大於單一型號，不能拿整組規劃覆蓋某台設備的額定數字。
- **AVC／奇鋐（3017）**：AVC 是 Asia Vital Components 的縮寫；本文用公司官網的 `TSE: 3017` 完成名稱映射。這只確認公司身分，不證明具名客戶或收入。
- **Delta／台達電（2308）與 LITEON／光寶科（2301）**：本文以英文公司名出現的兩家台灣電源與散熱供應商，都是本 universe 成員。台達另有公司液冷產品族的近似營收占比；光寶則在 2026 年 9 月宣布擬投資 DCX 約 25% 股權。產品族占比或策略投資都不等於 NVIDIA 清單中的具名 CDU 已取得客戶訂單、出貨量或產品毛利。
- **LGE／LG Electronics**：LG 電子的英文縮寫。2026-08-09 的 NVIDIA 清單可定位其 600kW 列項，但供應狀態欄空白，因此不能替它補成任何階段。
- **CDU1000-LTL-RW／RDF106CDT5192／CDU3000／LC-LL-WCDU-6011(S)**：分別是 AVC、Delta 與 LITEON 在 NVIDIA 清單中的 CDU 型號；CDU3000 是 2026 年 8 月 17 日快照中可定位的第二個 Delta 型號。型號只是辨識產品的名字；容量、供應狀態與量產證據仍要分欄閱讀。
- **TSE（Taiwan Stock Exchange，臺灣證券交易所）**：本文只用公司官網的 `TSE: 3017` 把 AVC 對應到臺灣上市公司奇鋐；這個代號本身不證明該 CDU 的客戶或收入。
- **FY2027（2027 財政年度）**：公司的 2027 會計年度，起訖日不一定等於 2027 曆年。本文引用的是 Daikin 的商用目標時間，不是目前已完成部署。

### 三句話抓重點

- 2026 年 8 月 2 日保存的 NVIDIA 清單先有三個台廠型號；8 月 9 日加入 LGE，8 月 17 日再出現 Delta CDU3000。每次快照只能在同日同欄換算容量，不能把後來新增的列回填到舊清單。
- 容量只回答設備在指定條件下設計可帶走多少熱；還要把熱性能曲線、TCS 壓頭、FWS 阻抗，以及每筆讀值的設備、位置、單位、時間與品質接起來，才知道這個數字落在什麼操作包絡線。平台列名與供應標籤也都不等於客戶已部署。
- 台達管理層已把「液冷產品」連到 2025 年約占合併營收 10% 的公司層級分子，但沒有拆成 L2A／L2L、具名 CDU、客戶、數量或產品毛利；光寶 9 月 3 日公告擬以約 1.76 億美元取得 DCX 約 25% 股權，也只讓整合路徑更具體，交割、共同產品鍵、具名客戶驗收與財務貢獻仍未完成。因此不能用容量或持股比例替公司排行。

### 為什麼重要

液冷題材最容易把不同關卡混成一張排行榜。讀這篇時先拆成五問：額定值是在什麼冷卻液、
溫度、流量與壓力下量到？產品與整機通過哪些可靠度測試？供應準備到哪一步？客戶是否真的
部署並驗收？公司是否已把交易認列為收入？

容量只回答第一問的一個截面，平台欄位只回答中間幾問的一部分；最後兩問仍要靠客戶與公司
資料。把五關分開，才不會看到 1MW 就推論某家公司一定比 380kW 的供應商更成熟或賺得更多。

### 接下來怎麼追

- 每週保存 NVIDIA 清單的型號、額定容量、驗證類別與原始供應標籤；只記錄欄位怎麼變，不自行替空白欄位補答案。
- 查 3017、2308、2301 的重大訊息、法說與季報；對台達先追「液冷產品族」如何拆成 L2A／L2L 與具名 CDU，等公司把型號連到客戶驗收、量產數量、實際收入及毛利，才把證據推進到產品層。
- 對光寶／DCX 先追交易是否完成交割，再追雙方是否公布共同型號、具名場域驗收、出貨量與同期間財務分子；「持股 25%」不能替代這四個節點。
- 追蹤 Daikin／NTT DATA 的概念驗證是否在 2027 年 3 月前公布可重算的節電、成本或自動化結果，以及 Daikin 對 2027 財政年度的商用目標是否維持。
- 另追 Daikin Applied D60-W 的 CDU 與乾式冷卻器：2027 年下半年可供應只是目標，先等具名型號上市與同架構場址驗收；不要把它當成 NTT DATA 的 PoC 成果。

### 想一想

- 如果一個型號容量較大，另一個型號的供應標籤看起來更往前，只靠這兩欄能判斷誰更接近客戶訂單與收入嗎？
- 客戶選擇冷卻設備時，除了容量，是否還會同時檢查流量、壓差、故障備援、材料相容性、維修網路與整套控制整合？
- 如果後續收入來自冰水主機、冷板或控制軟體，而不是冷卻液分配單元，研究中心應如何重新判斷價值落在哪一層？
- 如果一筆策略投資最後完成，但始終沒有共同型號、具名客戶驗收或產品財務分子，應把它留在「能力整合」還是升到「商業落地」？為什麼？
- 一張整套冷卻藍圖已公布，但其中兩種設備仍在開發，能說整套已交付嗎？高、低溫兩條迴路又各要驗哪一種負載？

## 主張與證據帳本

`證實` 只代表指定來源支持精確措辭；平台列名、認證或 MOU 都不自動證明客戶訂單、量產收入或獲利。

<!-- research_source
source_id: S1
role: other_primary
source_kind: living_index
publisher: NVIDIA Marketplace
title: DSX Infrastructure for AI Factory validated CDU list
published_at:
captured_at: 2026-08-02
accepted_at: 2026-08-02
status: active
url: https://marketplace.nvidia.com/en-us/enterprise/dsx-infrastructure/
locator: 2026-08-02 捕捉的 CDU 表；欄名 Cooling Capacity @ 4°C ATD 與 Supply Chain Status；AVC CDU1000-LTL-RW、Delta RDF106CDT5192、LITEON LC-LL-WCDU-6011(S) 三列
limitation: 頁面會持續改動、沒有固定發布日或不可變版本；清單只支持捕捉日看到的列名、欄位標示值與原始狀態，不提供完整跨廠測試協定、客戶、訂單、出貨量、收入、市占或毛利，頁面改版後舊值可能無法由外部重現
independence_group: nvidia-marketplace
-->

<!-- research_source
source_id: S2
role: company_release
source_kind: document
publisher: LG Electronics
title: LG Electronics Earns NVIDIA AI Data Center Validation for Its 600kW Coolant Distribution Unit
published_at: 2026-07-27
captured_at: 2026-08-02
accepted_at: 2026-08-02
status: active
url: https://www.lg.com/global/newsroom/news/eco-solution/lg-electronics-earns-nvidia-ai-factory-validation-for-its-600kw-coolant-distribution-unit/
locator: News Summary 與 Reliable Partner for Global Hyperscalers 段落；600kW CDU、超過 100 項 technical evaluation criteria；Expanding AI Infrastructure Capabilities 段落
limitation: LG 的公司公告沒有附完整測試資料、Marketplace 同欄口徑、供應狀態、實際部署數、訂單或財務貢獻；因此 600kW 不納入 M1 跨公司比較
independence_group: lg-electronics
-->

<!-- research_source
source_id: S3
role: company_release
source_kind: document
publisher: Daikin Industries
title: Daikin Holdings Singapore and Delta Electronics Sign MOU to Advance Next Generation Data Centre Cooling Solutions in Asia-Oceania Market
published_at: 2026-05-11
captured_at: 2026-08-02
accepted_at: 2026-08-02
status: active
url: https://www.daikin.com/press/2026/20260511
locator: 正文合作範圍段落；100kW 至 3000kW rack power density、Delta In-Rack／In-Row CDU portfolio 與 Daikin grey-space 至 chip-level 整合
limitation: MOU 與 100 至 3000kW 是合作組合涵蓋範圍，不是單一 RDF106CDT5192 型號的額定容量、客戶訂單、量產數量或收入預測
independence_group: daikin
-->

<!-- research_source
source_id: S4
role: company_release
source_kind: document
publisher: Daikin Industries
title: Daikin and NTT DATA Launch Joint Proof of Concept for AI-Driven Data Center Cooling Optimization
published_at: 2026-07-06
captured_at: 2026-08-02
accepted_at: 2026-08-02
status: active
url: https://www.daikin.com/press/2026/20260706
locator: Overview 與 Next steps；2026-07 至 2027-03 在 NTT DATA 日本資料中心驗證，目標 FY2027 commercial deployment
limitation: PoC 仍在進行，公告未提供節電、成本、可靠度實測結果，也不能用 FY2027 目標證明目前已商用或台灣供應商已取得收入
independence_group: daikin
-->

<!-- research_source
source_id: S5
role: exchange
source_kind: living_index
publisher: Taiwan Stock Exchange
title: 公開資訊觀測站公司申報查詢入口
published_at:
captured_at: 2026-08-02
accepted_at: 2026-08-02
status: active
url: https://mops.twse.com.tw/mops/web/index
locator: 2026-08-02 以 3017、2308、2301 重查重大訊息、法說會資料與季度財報的持續更新入口
limitation: 索引頁本身不證明 CDU 客戶、驗收、訂單、量產、收入或毛利；後續出現文件時須另建 document source
independence_group: twse-mops
-->

<!-- research_source
source_id: S6
role: other_primary
source_kind: living_index
publisher: Asia Vital Components
title: Asia Vital Components official homepage
published_at:
captured_at: 2026-08-02
accepted_at: 2026-08-02
status: active
url: https://www.avc.co/en-us/
locator: 2026-08-02 首頁 General Information；Asia Vital Components Co., Ltd、Taiwan listed company、TSE: 3017，並自稱 AVC
limitation: 只用於把 NVIDIA Marketplace 的 AVC 法律實體映射到 3017；公司首頁不證明指定 CDU 型號的客戶、訂單、出貨、收入或毛利
independence_group: avc
-->

<!-- research_source
source_id: S7
role: company_release
source_kind: living_index
publisher: Daikin Industries
title: Daikin Global Press Releases 2026
published_at:
captured_at: 2026-08-02
accepted_at: 2026-08-02
status: active
url: https://www.daikin.com/press/2026
locator: 2026-08-02 的 2026 press-release 索引可定位 2026-07-06 Daikin／NTT DATA PoC 與 2026-05-11 Daikin／Delta MOU
limitation: 動態索引只供追蹤新文件；索引本身不證明 PoC 結果、商用部署或財務貢獻，命中後須另建 document source
independence_group: daikin
-->

<!-- research_source
source_id: S8
role: other_primary
source_kind: living_index
publisher: NVIDIA Marketplace
title: DSX Infrastructure for AI Factory validated CDU list — 2026-08-09 capture
published_at:
captured_at: 2026-08-09
accepted_at: 2026-08-09
status: active
url: https://marketplace.nvidia.com/en-us/enterprise/dsx-infrastructure/?category=liquid_to_liquid&page=1&limit=15
locator: 2026-08-09 捕捉的 Liquid to Liquid CDU 表；LGE／LGE 列為 600kW、850LPM，validation type 列出 Hydraulic Test-Constant DP／Constant Flow、Flow Sensor Accuracy、Cold Start、Thermal Test-Low Load／Nominal Capacity、Pump Failover、Pumping Capacity，Supply Chain Status 欄空白；AVC、Delta、LITEON 三列容量與狀態同 2026-08-02 capture
limitation: 動態頁沒有不可變版本與變更日誌；本 source 只支持 2026-08-09 當下可定位欄位，不把空白供應狀態解釋為 Sample Ready、MP Ready、撤銷或量產，也不提供客戶、訂單、出貨、收入、毛利或完整跨廠測試協定
independence_group: nvidia-marketplace
-->

<!-- research_source
source_id: S9
role: standard
source_kind: document
publisher: Open Compute Project
title: Liquid to Liquid CDU Test Methodology and Performance Rating, Revision 1.0
published_at: 2024-11-01
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.opencompute.org/documents/ocp-wp-l-lcdu-test-methodology-performance-rating-r1-pdf
locator: PDF pp. 15–19 的 ingredient-level／system-level qualification、性能參數與建議 rating；pp. 20–22 的材料相容性、水壓、衝擊／振動、熱循環及法規文件要求
limitation: 這是 OCP 提出的通用測試與性能溝通方法，不是所有平台或客戶強制採用的共同認證；封面標示 August 2024，版本表另記錄 2024-11-01 initial release，本文保留版本表日期並揭露差異。文件不證明 NVIDIA 清單中的任何型號依這套方法通過，也不提供客戶、訂單、出貨、收入、市占或毛利
independence_group: opencompute-cdu
-->

<!-- research_source
source_id: S10
role: company_release
source_kind: living_index
publisher: NVIDIA
title: DSX Exchange BMS Integration Companion Guide
published_at:
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://docs.nvidia.com/dsx-exchange/bms-integration
locator: 2026-08-12 Object Types and Point Types、processArea、Metadata／Value Publication、Integration-Published Points 與 FAQ；CDU 可發布 LiquidTemperature、LiquidDifferentialPressure、LiquidFlow、LiquidPressure 等點位，primary／secondary 位置以 processArea 區分，value 帶 timestamp 與 quality，外部 setpoint／action request 由 BMS 套用 guardrails
limitation: 動態技術頁定義資料與控制交換契約，不要求每個場域發布所有點位，也不證明感測器校正精度、熱平衡、具名 CDU 的性能曲線、site commissioning、field reliability、客戶驗收或財務貢獻
independence_group: nvidia-dsx-docs
-->

<!-- research_source
source_id: S11
role: standard
source_kind: document
publisher: Open Compute Project
title: Guidelines for Using Propylene Glycol-Based Heat Transfer Fluids in Single-Phase Cold Plate-Based Liquid Cooled Racks
published_at: 2022-10-03
captured_at: 2026-08-14
accepted_at: 2026-08-14
status: active
url: https://www.opencompute.org/documents/guidelines-for-using-propylene-glycol-based-heat-transfer-fluids-in-single-phase-cold-plate-based-liquid-cooled-racks-final-pdf
locator: PDF pp. 6–10 的 TCS scope、PG25／PG55 配方與腐蝕測試；pp. 13–21 的過濾、啟動、濃度／凝固點監測、調整與 records
limitation: 這是 2022 年丙二醇基單相冷板 TCS 指引；published_at 採共同作者公開 publication listing 的日期，PDF 正文沒有獨立批准日。文件的 PG25／PG55 範圍、測試與維護條件不是水基、介電液、FWS 或所有客戶的通用門檻，也沒有比較熱傳、泵功、成本、產品 qualification 或具名場域結果
independence_group: open-compute-project
-->

<!-- research_source
source_id: S12
role: standard
source_kind: document
publisher: Open Compute Project
title: Guidelines for Using Water-Based Transfer Fluids in Single-Phase Cold Plate-Based Liquid-Cooled Racks
published_at: 2022-10-03
captured_at: 2026-08-14
accepted_at: 2026-08-14
status: active
url: https://www.opencompute.org/documents/guidelines-for-using-water-based-transfer-fluids-in-single-phase-cold-plate-based-liquid-cooled-racks-final-pdf
locator: PDF pp. 5–9 的 water-based TCS scope、典型水質與微生物欄位；pp. 12–20 的過濾、啟動、監測、調整與 records
limitation: 這是 2022 年水基、非 PG 單相冷板 TCS 指引；數值需依專案風險與 treatment plan 客製，不能套用到 PG、介電液、FWS 或所有平台。文件沒有比較兩種流體的熱傳效率、泵功、成本、產品 qualification 或具名場域結果
independence_group: open-compute-project
-->

<!-- research_source
source_id: S13
role: standard
source_kind: living_index
publisher: Open Compute Project
title: Cold Plate Sub-Project — Coolant Fluids workstream and accepted contributions
published_at:
captured_at: 2026-08-14
accepted_at: 2026-08-14
status: active
url: https://www.opencompute.org/wiki/Cooling_Environments/Cold_Plate
locator: 2026-08-14 capture 的 Active Workstreams 與 Accepted Contributions；Coolant Fluids 分列單相 glycol-based、單相 water-based 與 two-phase，頁面另列 July 2024 water draft、November 2025 updated PG draft，以及兩份 2022 accepted contributions
limitation: 動態工作頁只支持捕捉日的工作流與版本地圖；draft 標題不等於正式發布或已採用，本文沒有讀取 Google Drive 草案內容，也不把工作流存在改寫成產品通過、跨流體等效、場域採用或財務證據
independence_group: open-compute-project
-->

<!-- research_source
source_id: S14
role: management_commentary
source_kind: document
publisher: Delta Electronics
title: Delta Electronics 2Q 2026 Results Meeting Transcript
published_at: 2026-07-30
captured_at: 2026-08-14
accepted_at: 2026-08-14
status: active
url: https://filecenter.deltaww.com/IR/download/calendar/2Q26_Transcript.pdf
locator: PDF pp. 2、4、12；03:06 的事業成長說明、09:48 的 DDP 毛利呈現說明，以及 55:45–56:19 的 liquid-cooling products 約占 2025 年營收 10%／2026 年預期超過 12% 與 L2A／L2L 回答；下載檔 SHA-256 1d3cf7fb34d23713300c694b86e0af732115eb937b24996b649591aad107916b
limitation: 公司製作的英文逐字稿明示僅供參考、中文原音為準；10% 是管理層對 2025 年液冷產品族的近似說法，超過 12% 是 2026 年預期而非已實現結果，兩者都未拆出 L2A、L2L、具名 CDU、客戶、出貨量、金額或產品毛利。DDP 說明涉及報表呈現且管理層稱不影響淨利，不能改寫成產品毛利改善
independence_group: delta-electronics
-->

<!-- research_source
source_id: S15
role: company_filing
source_kind: document
publisher: Delta Electronics
title: 115 年第二季合併財務報告
published_at: 2026-07-29
captured_at: 2026-08-14
accepted_at: 2026-08-14
status: active
url: https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=2308&filename=202602_2308_AI1.pdf
locator: PDF pp. 89–90 的部門資訊與產品範圍；MOPS 索引檔名 202602_2308_AI1.pdf、115/07/29 16:26:39、1,808,979 bytes；下載檔 SHA-256 838b88e3b21639a122a4cdd88d87fe1bb3b185592d603184d65e5a955402ed08
limitation: 申報附件把電源及零組件、基礎設施等廣泛部門分開，但沒有單列液冷、L2A、L2L 或 RDF106CDT5192 的收入、數量與毛利；MOPS 索引 N=3 全數命中只證明指定三家公司附件可取得，不代表全部公司、全部 IR 文件或產品歸因皆完整
independence_group: delta-electronics
-->

<!-- research_source
source_id: S16
role: company_filing
source_kind: document
publisher: LITE-ON Technology
title: 115 年第二季合併財務報告
published_at: 2026-07-31
captured_at: 2026-08-14
accepted_at: 2026-08-14
status: active
url: https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=2301&filename=202602_2301_AI1.pdf
locator: PDF pp. 67–68 的雲端及物聯網部門範圍；MOPS 索引檔名 202602_2301_AI1.pdf、115/07/31 19:27:54、1,868,258 bytes；下載檔 SHA-256 ea26c644fb6e0f5ecc5029fca228c37dd878bf41982d043287ccf5b05f10213e
limitation: 雲端及物聯網部門同時包含資料中心、伺服器、網通、AI、物聯網、智慧裝置與影像等多種業務，沒有單列 LC-LL-WCDU-6011(S)、液冷收入、出貨量或產品毛利；部門數字不能直接當成液冷分子
independence_group: liteon-technology
-->

<!-- research_source
source_id: S17
role: company_filing
source_kind: document
publisher: Asia Vital Components
title: 115 年第二季合併財務報告
published_at: 2026-08-12
captured_at: 2026-08-14
accepted_at: 2026-08-14
status: active
url: https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=3017&filename=202602_3017_AI1.pdf
locator: PDF pp. 50–51 的部門資訊；MOPS 索引檔名 202602_3017_AI1.pdf、115/08/12 16:00:26、893,656 bytes；下載檔 SHA-256 418df6e7296a62f0e324fa71ba4325923dc7eba9b08b78250d8f98903f639746
limitation: 申報附件依海外與綜合管理等營運／地域性質呈現部門，沒有單列 CDU1000-LTL-RW、液冷收入、出貨量或產品毛利；部門分類不能直接當成液冷分子
independence_group: asia-vital-components
-->

<!-- research_source
source_id: S18
role: standard
source_kind: living_index
publisher: International Chamber of Commerce
title: Incoterms DDP — Delivered Duty Paid
published_at:
captured_at: 2026-08-14
accepted_at: 2026-08-14
status: active
url: https://library.iccwbo.org/clp/clp-incoterms.htm
locator: 2026-08-14 capture 的 DDP 條目；賣方在貨物已辦妥進口清關、於約定目的地到達運輸工具上待卸時交付，並承擔送達該地的成本、風險、進出口清關與關稅責任
limitation: ICC 條目只定義買賣雙方的交貨、成本與風險責任，不解釋台達特定合約的收入總額／淨額判斷、售價、成本、產品毛利或淨利；台達的報表影響仍以 S14 管理層原話為準
independence_group: international-chamber-of-commerce
-->

<!-- research_source
source_id: S19
role: other_primary
source_kind: living_index
publisher: Open Compute Project
title: STULZ Deschutes CDU – CyberCool Liquid Cooling Distribution Unit
published_at:
captured_at: 2026-08-14
accepted_at: 2026-08-14
status: active
url: https://www.opencompute.org/products/734/stulz-deschutes-cdu-cybercool-liquid-cooling-distribution-unit
locator: 2026-08-14 capture 的產品重點；Based on Google Deschutes 5.0 CDU Specification，並列 2MW @ 3°C ATD、500 GPM（1890 LPM）、80 PSI available pressure、N+1 sealless pumps 與 redundant power feeds
limitation: OCP 動態產品頁是供應商產品與 associated contribution 的公開列項，不是不可變測試報告；沒有完整指定 2MW、500 GPM、80 PSI 與 N+1 的共同測試 reference plane、流體、兩側溫度／流量、重複測試、量測不確定度、原始資料、part-load／故障工作點、site acceptance 或財務結果
independence_group: opencompute-cdu
-->

<!-- research_source
source_id: S20
role: standard
source_kind: living_index
publisher: ASHRAE
title: Chapter 13 Hydronic Heating and Cooling
published_at:
captured_at: 2026-08-14
accepted_at: 2026-08-14
status: active
url: https://handbook.ashrae.org/Handbooks/S20/SI/s20_ch13/s20_ch13_si.aspx
locator: 2026-08-14 capture 的 §2.2 Thermal Components；Equations (7)–(9) 以質量／體積流量、密度、比熱與跨設備水溫差計算熱傳率，並以 1000 kg/m³、4.18 kJ/(kg·K) 作 standard-water 條件；Heat-Carrying Capacity of Piping 段落
limitation: ASHRAE 頁面提供一般水力熱平衡方法，不是 Deschutes 或任一具名 CDU 的實測結果；standard-water 密度／比熱是假設值，不能替代 PG 配方、實際溫度物性、熱損失、流量分配、量測不確定度、瞬態、備援或場域驗收
independence_group: ashrae
-->

<!-- research_source
source_id: S21
role: other_primary
source_kind: living_index
publisher: NVIDIA Marketplace
title: DSX Infrastructure for AI Factory validated CDU list — 2026-08-17 capture
published_at:
captured_at: 2026-08-17
accepted_at: 2026-08-17
status: active
url: https://marketplace.nvidia.com/en-us/enterprise/dsx-infrastructure/?category=liquid_to_liquid&page=1&limit=30
locator: 2026-08-17 以 1–21 of 21 單頁捕捉 Liquid to Liquid CDU 表；可定位 AVC CDU1000-LTL-RW 1.2MW／1600LPM／Sample Ready、Delta RDF106CDT5192 1MW／1500LPM／MP Ready、Delta CDU3000 2MW／3200LPM／供應狀態空白、LITEON LC-LL-WCDU-6011(S) 380kW／600LPM／Sample Ready、LGE LGE 600kW／850LPM／供應狀態空白；CDU3000 另列 Hydraulic Test-Constant DP／Constant Flow、Flow Sensor Accuracy、Thermal Test-Low Load 與 Pumping Capacity 等 validation types
limitation: 動態頁沒有不可變版本或逐列變更日誌；本 source 只支持 2026-08-17 當下可定位的顯示欄位。空白供應狀態不得補成 Sample Ready、MP Ready、撤銷或量產；Compatible 類顯示、validation type 與平台列名也不提供完整測試數據、客戶、訂單、出貨、收入、毛利或跨廠共同協定
independence_group: nvidia-marketplace
-->

<!-- research_source
source_id: S22
role: other_primary
source_kind: living_index
publisher: NVIDIA Marketplace
title: DSX Infrastructure for AI Factory CDU list — 2026-08-24 schema and status capture
published_at:
captured_at: 2026-08-24
accepted_at: 2026-08-24
status: active
url: https://marketplace.nvidia.com/en-us/enterprise/dsx-infrastructure/?category=liquid_to_liquid&page=1&limit=28
locator: 2026-08-24 live DOM 的 CDU category 顯示 1–15 of 28 items；目前欄位為 Vendor、CDU Model、CDU Type、Cooling Capacity @ 4°C ATD、Wetted Materials Compatibility、Validation Type、Validation Status。第一頁 15 筆可見列的 Validation Status 全為 NVIDIA Product Qualified；可定位 AVC CDU1000-LTL-RW 1.2MW、Delta RDF106CDT5192 1MW、Delta CDU3000 2MW、LITEON LC-LL-WCDU-6011(S) 380kW 與 LGE LCD060 600kW
limitation: 本次只成功逐列捕捉第一頁 15／28 筆，沒有把未捕捉的第二頁個別狀態外推；動態頁缺不可變版本與變更日，現行 schema 不再顯示先前的流量與 Supply Chain Status，不能把 Product Qualified 一對一換算為 Sample Ready／MP Ready 或判定切換日期。列表也沒有原始測試、客戶部署、訂單、出貨、收入或毛利
independence_group: nvidia-marketplace
-->

<!-- research_source
source_id: S23
role: exchange
source_kind: living_index
publisher: Taiwan Stock Exchange
title: 光寶科技取得或處分資產重大訊息（2026-09-03）
published_at:
captured_at: 2026-09-04
accepted_at: 2026-09-04
status: active
url: https://openapi.twse.com.tw/v1/opendata/t187ap04_L
locator: 2026-09-04 捕捉的上市公司重大訊息日端點；公司代號 2301、發言日期 2026-09-03、發言時間 16:07:29。董事會決議對 DCX Liquid Cooling Systems Inc. 進行 176,000,000 美元策略投資，交割完成後持股 25%，價款於交割日支付、自有資金支應；交易金額占總資產 5.98%、占歸屬母公司業主權益 10.63%
limitation: 動態日端點不是不可變附件，且內容只支持董事會決議、交易條件與公司自報比率；尚未證明交割已完成、DCX 客戶與產品可歸屬光寶、共同型號通過驗收，或交易帶來收入、毛利與現金流
independence_group: liteon-technology
-->

<!-- research_source
source_id: S24
role: company_release
source_kind: document
publisher: LITE-ON Technology
title: LITEON to Invest in DCX Liquid Cooling Systems to Accelerate Global AI Data Center Growth
published_at: 2026-09-03
captured_at: 2026-09-04
accepted_at: 2026-09-04
status: active
url: https://www.liteon.com/en/news/press-center/content/liteon-dcx-liquid-cooling-systems-strategic-investment-2026
locator: Transaction Overview、About DCX 與合作說明；光寶表示交割完成後將持有 DCX 約 25%、投資金額約 176,000,000 美元。公告列出 DCX enterprise CDU 600kW–2.6MW、facility CDU 最高 16MW、cold plates、rack manifolds、immersion 與 modular systems，並稱雙方將共同開發產品、擴充工程／製造與市場推廣；另稱 DCX 已部署於全球前十大 AI data center operators 中的三家並出貨 75 國
limitation: 這是投資方公司公告；三家 operator 未具名，也沒有場域、型號、台數、測試版本、驗收條件、營收或毛利。公告沒有證明 DCX 產品與 NVIDIA 列名的 LITEON LC-LL-WCDU-6011(S) 是同一產品，也沒有證明交易已交割
independence_group: liteon-technology
-->

<!-- research_claim
claim_id: C1
label: verified
status: active
claim: 2026-08-02 捕捉的 NVIDIA Marketplace 同一 Cooling Capacity @ 4°C ATD 欄位列出 AVC CDU1000-LTL-RW 1.2MW、Delta RDF106CDT5192 1MW 與 LITEON LC-LL-WCDU-6011(S) 380kW；Supply Chain Status 依序為 Sample Ready、MP Ready 與 Sample Ready
supporting_source_ids: S1
contrary_source_ids:
as_of: 2026-08-02
basis: S1 在捕捉日的同一張 CDU 表可直接定位三個 vendor、model、capacity 與原始供應狀態
boundary: 只證實捕捉日動態清單內容；沒有不可變外部版本，頁面改動後舊值可能無法重現，且狀態標籤不能自行轉換為客戶量產、訂單、收入、市占或獲利
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C2
label: verified
status: active
claim: LG Electronics 表示其 600kW CDU 已通過 NVIDIA 超過 100 項技術評估標準
supporting_source_ids: S2
contrary_source_ids:
as_of: 2026-07-27
basis: S2 的 News Summary 與 Reliable Partner 段落直接提供 600kW 與超過 100 項 criteria
boundary: 公司公告沒有附完整測試結果，也不證明供應狀態、實際客戶部署、訂單、收入或獲利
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
claim: Daikin 與 Delta 的 MOU 把合作解決方案範圍描述為支援 100kW 至 3000kW rack power density，並涵蓋 Delta In-Rack 與 In-Row CDU portfolio
supporting_source_ids: S3
contrary_source_ids:
as_of: 2026-05-11
basis: S3 合作範圍段落直接列出 100kW 至 3000kW 與產品組合
boundary: 這是合作 portfolio scope，不是單一型號容量、產品完成度、訂單承諾、出貨量或財務預測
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
claim: Daikin 與 NTT DATA 的冷卻最佳化 PoC 規劃自 2026-07 執行至 2027-03，並以 FY2027 commercial deployment 為目標
supporting_source_ids: S4
contrary_source_ids:
as_of: 2026-07-06
basis: S4 的 Overview 與 Next steps 直接提供 PoC 期間及商用目標
boundary: 尚無完成結果、節電量、成本效益、正式採購或台灣供應商收入可供驗證
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C5
label: inference
status: active
claim: 三個 NVIDIA Marketplace 容量標示因捕捉日期與欄位一致，保留原始 MW／kW 後可正規化為 kW 比較；但頁面沒有完整跨廠測試協定，額定容量也不能作為效率、產品優劣、供應商量產成熟度、訂單或財務表現排名
supporting_source_ids: S1,S2,S3,S4
contrary_source_ids:
as_of: 2026-08-02
basis: S1 提供同欄容量標示與不同供應狀態，M1 保留來源原始單位並以固定算術正規化；S2 是另一份 LG 認證公告而不混入 M1，S3 與 S4 又分別停在 MOU scope 與 PoC 時鐘
boundary: 可比 verdict 只涵蓋 NVIDIA 欄位標示的絕對額定容量，不聲稱完整測試條件相同，也不評估效率、產品優劣、市占、價格、訂單、收入、毛利或市場是否已反映；工況、備援、服務及整合能力另須驗證
verification_needed: 需平台商公布狀態定義與更新紀錄，並以客戶部署及各公司財報核對量產和經濟結果
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C6
label: unverified
status: active
claim: 3017、2308、2301 已因 NVIDIA CDU 列名取得具財務重大性的新增量產訂單與獲利
supporting_source_ids:
contrary_source_ids:
as_of: 2026-08-02
basis: 現有來源只到 NVIDIA 平台列名、LG 認證、合作 MOU 與 PoC；未提供三家台廠客戶、數量、價格及財務貢獻
boundary: 不建立訂單金額、出貨量、市占、收入占比、毛利或客戶名的公司事實
verification_needed: 需客戶部署或驗收文件，並與三家公司法說、季報或重大訊息交叉核對具名產品、數量、收入與獲利
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C7
label: verified
status: active
claim: Asia Vital Components 官方首頁自稱 AVC，並明列該公司為臺灣上市公司 TSE 3017
supporting_source_ids: S6
contrary_source_ids:
as_of: 2026-08-02
basis: S6 General Information 同時列出完整英文公司名、AVC 自稱與 TSE: 3017
boundary: 只完成 NVIDIA vendor 名稱到法律實體／股票代號的映射，不證明 CDU1000-LTL-RW 的客戶、訂單、出貨、收入或毛利
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C8
label: verified
status: active
claim: 2026-08-09 捕捉的 NVIDIA Marketplace 已以可定位同表列項顯示 LGE／LGE 600kW、850LPM 與八類 validation test，Supply Chain Status 欄空白；同日 AVC 1.2MW／Sample Ready、Delta 1MW／MP Ready、LITEON 380kW／Sample Ready 的型號、容量與供應狀態未較 2026-08-02 capture 改變
supporting_source_ids: S8
contrary_source_ids:
as_of: 2026-08-09
basis: S8 在同一張 Liquid to Liquid CDU 表可直接定位四個 vendor、model、Cooling Capacity @ 4°C ATD、validation type 與原始 Supply Chain Status 欄
boundary: 只證實 2026-08-09 動態清單內容；空白狀態不自行補值，列名與 validation test 也不證明客戶驗收、量產訂單、收入、市占、毛利或跨廠測試結果可完全等同
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C9
label: inference
status: active
claim: LGE 從 2026-08-02 只有公司公告的 NVIDIA validation，前進到 2026-08-09 可在 NVIDIA Marketplace 同欄定位的 600kW 列項；但平台沒有給 LGE Supply Chain Status，因此證據階梯只升到「平台列名／validation」，不能升為 MP Ready、客戶部署、訂單或財務認列
supporting_source_ids: S2,S8
contrary_source_ids:
as_of: 2026-08-09
basis: S2 是 LG 對 600kW CDU validation 的公司公告，S8 是不同發行人的 NVIDIA 平台 capture；兩條來源鏈共同支持產品與平台列名，S8 的供應狀態欄仍為空白
boundary: 兩條來源鏈降低單一公司自述風險，但不等於獨立客戶驗收；不推算 supply stage、訂單、出貨量、市占、收入、毛利或現金流
verification_needed: 持續保存 NVIDIA 欄位變化，並以具名客戶部署與 LG 財務揭露驗證量產及經濟結果
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C10
label: verified
status: active
claim: OCP 的 L-L CDU 方法把性能測試分為元件層與完整系統層，建議以冷卻液、FWS 溫度與流量、TCS／FWS 壓力及 ATD 一起報告容量；可靠度章節另列材料相容性、水壓、衝擊／振動、熱循環與法規文件
supporting_source_ids: S9
contrary_source_ids:
as_of: 2024-11-01
basis: S9 PDF pp. 15–19 直接列出 qualification 層級與建議性能參數，pp. 20–22 分列材料、水壓、運輸／環境及 regulatory 文件類別
boundary: 只證實 OCP Revision 1.0 的建議方法與欄位，不宣稱它是所有客戶的共同強制標準，也不證明 NVIDIA 列名型號依此方法通過、產品彼此優劣、客戶採購或財務貢獻
verification_needed: 後續若平台或供應商公開具名型號的固定版本、測試條件、原始資料與 pass／fail，才能把通用方法連到特定產品結果
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C11
label: inference
status: active
claim: CDU 的 kW 額定值是固定熱與水力條件下的容量主張，不是整體資格分數；跨廠判讀至少還要分開看操作包絡線、元件與整機可靠度、平台列名與供應狀態、場域驗收及公司財務證據
supporting_source_ids: S8,S9
contrary_source_ids:
as_of: 2026-08-12
basis: S9 顯示容量必須連同冷卻液、溫度、流量、壓力與 ATD 閱讀，並把可靠度另列成多組測試；S8 又把容量、validation type 與 Supply Chain Status 分成不同欄位，因此不能把單一 kW 欄擴寫成總分
boundary: 這是研究中心用來避免跨層誤讀的判讀框架，不替各平台定義一致門檻，也不建立供應商排名、客戶、訂單、收入、市占、毛利或市場是否反映的結論
verification_needed: 需平台或客戶公布可重現的共同測試條件與具名型號結果，並由部署、採購與同期間公司財務資料分別驗證商業階段
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C12
label: verified
status: active
claim: OCP 的 L-L CDU 方法把性能報告分成熱性能、TCS 壓頭與 FWS 流動阻抗三張圖；其建議 rating 另把流體類型、FWS 溫度或水溫等級、流量、TCS／FWS 壓力條件與 ATD 綁在同一個 X kW 主張
supporting_source_ids: S9
contrary_source_ids:
as_of: 2024-11-01
basis: S9 PDF pp.16–20 分別定義 ATD 對熱負載曲線、TCS pressure-head 對 flow 曲線、FWS impedance 對 flow 曲線，並列出 fluid、FWS temperature、flowrate、dP 與 ATD 的 performance-reporting 建議
boundary: 只證實 OCP Revision 1.0 的建議報告格式與示例條件；不把示例數值當成所有客戶的強制門檻，也不證明 NVIDIA Marketplace 任一型號已依這三張圖測試、通過或可在具名場域達標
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
claim: NVIDIA DSX Exchange 的 BMS 契約為 CDU 支援液體溫度、流量、壓力與壓差等點位，以同一設備 ID 配合 processArea 區分一次側與二次側位置，並要求 value 帶 timestamp 與 quality；外部設定值或動作請求仍由 BMS 依安全 guardrails 決定是否執行
supporting_source_ids: S10
contrary_source_ids:
as_of: 2026-08-12
basis: S10 的 Object Types and Point Types、processArea、Value Publication 與 Integration-Published Points 直接列出 CDU 點位、位置上下文、timestamp／quality payload 及 BMS guardrail 權責
boundary: 資料契約支持的是欄位語意與交換責任，不表示所有點位都已安裝、讀值已校正、quality 等於量測不確定度合格、控制已 commissioned，或具名產品已完成平台／客戶驗收
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C14
label: inference
status: active
claim: 一個可核對的 CDU 容量主張至少要同時保留熱性能、TCS 壓頭、FWS 阻抗三張性能圖，以及能辨識設備、迴路位置、單位、時間與讀值品質的量測上下文；名牌 kW、單一即時數字或資料流存在都不能替代完整 qualification 與 site acceptance
supporting_source_ids: S9,S10
contrary_source_ids:
as_of: 2026-08-12
basis: S9 把同一 X kW 拆成熱與兩側水力條件，S10 則顯示即時值仍需設備／位置、工程單位、timestamp 與 quality 才能被正確解讀，且控制請求另受 guardrails 裁決；兩份文件共同形成性能與量測的雙層證據契約
boundary: 這是研究中心的證據檢查框架，不宣稱 OCP 與 NVIDIA 已發布單一共同認證、所有場域採同一點位／頻率／門檻，亦不建立供應商排名、客戶、訂單、收入、毛利或市場是否反映的結論
verification_needed: 需平台或客戶對具名型號公開版本化三張性能曲線、感測器位置／校正與品質規則、穩態測試原始資料、pass／fail、site commissioning 及驗收結果
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C15
label: verified
status: active
claim: OCP 的丙二醇 TCS 指引把 PG25 定義為 24.5–29.5 vol%、凝固點 9–15°F（−13 至 −9°C），PG55 定義為 53.0–57.5 vol%、凝固點 −37 至 −51°F（−38 至 −46°C）；配方還要有針對迴路金屬的緩蝕劑，並以濃度、凝固點、pH、儲備鹼度及溶解金屬等欄位持續核對
supporting_source_ids: S11
contrary_source_ids:
as_of: 2022-10-03
basis: S11 PDF pp. 7–9 與 pp. 17–20 直接列出 PG25／PG55 體積濃度、凝固點、緩蝕劑、現場濃度檢查及年度分析欄位
boundary: 這些是 OCP 2022 PG 指引的配方與維護範圍，不是所有商品配方的保證值，也不提供熱傳效率、黏度、泵功、CDU 容量、跨廠產品優劣、客戶部署或財務結果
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
claim: OCP 的水基與丙二醇基指引都要求流體、接液材料、接頭、操作條件、啟動與長期紀錄彼此相容，但兩份文件使用不同的流體身分與品質欄位：水基路徑追蹤 TSS／TDS、導電度、硬度與微生物等，PG 路徑另追蹤丙二醇濃度、凝固點、儲備鹼度與配方相關分析
supporting_source_ids: S11,S12
contrary_source_ids:
as_of: 2022-10-03
basis: S11 與 S12 的 General Overview、Typical Properties、Startup、Monitoring and Maintenance、Submittals 分別列出共同生命週期責任與 fluid-specific 欄位
boundary: 只證實兩份 OCP 方法的欄位分流；相同欄名也不代表門檻、測法或化學機制相同，更不能由此判定哪種流體熱效率、成本、可靠度或商業價值較高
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
claim: 2026-08-14 的 OCP Cold Plate 工作頁仍把單相 glycol-based、單相 water-based 與 two-phase coolant 分成不同流體工作範圍，並同時列出 2022 accepted contributions 與後續 water／PG drafts
supporting_source_ids: S13
contrary_source_ids:
as_of: 2026-08-14
basis: S13 Active Workstreams 直接列出三類 coolant scope 與 July 2024 water、November 2025 updated PG draft，Accepted Contributions 另列兩份既有單相指引
boundary: 動態頁面的 draft 名稱與工作流只代表方法仍在演進，不證明草案已發布、任一產品已採用、不同流體可互換，或市場已形成共同 qualification 與財務結果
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
claim: 同一個 CDU kW 主張若跨水基、PG25 或 PG55 比較，證據包必須固定實際流體與配方版本，並在該流體條件下重新核對熱性能、TCS 壓頭與 FWS 阻抗；水基水質表或 PG 凝固點／濃度表都不能單獨替另一條流體分支背書
supporting_source_ids: S9,S11,S12
contrary_source_ids:
as_of: 2026-08-14
basis: S9 要求容量連同 fluid、溫度、流量、壓力與三張性能圖閱讀；S11／S12 又顯示兩條流體路徑有不同配方、品質與維護契約，因此只換 kW 或 ATD 欄名不足以證明跨流體工作點等效
boundary: 這是研究中心的跨流體可比性閘門，不宣稱水基或 PG 必然較優，也未計算熱物性、泵功、能耗、成本、壽命或供應商排名；文件閾值是規格條件，不是抽樣績效，沒有 sampling SE／t
verification_needed: 需具名 CDU 對同一硬體版本、相同邊界條件與各流體配方公開校正後原始資料、三張性能曲線、重複測試、量測不確定度與 pass／fail
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C19
label: unverified
status: active
claim: NVIDIA Marketplace 的具名 CDU 型號已有可重現、版本化且涵蓋 water-based、PG25 與 PG55 的同條件三張性能曲線、流體分析、材料變更與 site acceptance 證據
supporting_source_ids:
contrary_source_ids:
as_of: 2026-08-14
basis: S1／S8 只提供動態容量、validation type、wetted materials 與供應狀態欄；S9／S11／S12 是通用方法，S13 是工作流索引，不能替具名產品補上跨流體測試結果
boundary: 不因公開欄位缺少就推論供應商內部沒有測試；只表示目前列出的公開來源不足以建立跨流體等效、qualification、場域驗收或公司財務事實
verification_needed: 平台、供應商與客戶需對同型號／同版本公開各流體配方、操作包絡、原始性能曲線、材料清單、變更控制、commissioning 與 acceptance 結果
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C20
label: verified
status: active
claim: 台達在 2026Q2 法說逐字稿中表示，液冷產品約占 2025 年合併營收 10%，並預期 2026 年占比將超過 12%；同場也把部分液冷零組件列為電源及零組件事業成長動能，並表示基礎設施事業所含液冷業務在 2026 上半年快速成長
supporting_source_ids: S14
contrary_source_ids:
as_of: 2026-07-30
basis: S14 的事業說明與 Q&A 可直接定位 liquid-cooling components、Infrastructure 所含 liquid cooling，以及管理層對 2025 約 10% 與 2026 預期超過 12% 的回答
boundary: `verified` 只證實管理層做出這些陳述；10% 是公司產品族的近似歷史占比，沒有底層金額與四捨五入規則，超過 12% 是預期而非已實現結果。兩者都沒有拆成 L2A／L2L、RDF106CDT5192、具名客戶、數量或產品毛利；單一發行人揭露不是統計樣本，沒有 sampling SE／t
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C21
label: inference
status: active
claim: 液冷財務證據至少要分成「公司液冷產品族占合併營收」、「含液冷的廣泛部門代理」與「具名 CDU 的客戶、數量、收入及毛利」三層；台達的 2025 年約 10% 只讓第一層成立，三家公司 2026Q2 申報附件的部門範圍仍不足以完成第三層型號橋接
supporting_source_ids: S14,S15,S16,S17
contrary_source_ids:
as_of: 2026-08-14
basis: S14 提供台達 aggregate liquid-cooling products 的公司占比；S15 把台達揭露在電源及零組件與基礎設施等廣泛部門，S16 的光寶雲端及物聯網涵蓋多類資料中心與裝置業務，S17 的奇鋐部門則依營運／地域性質呈現，三份申報附件都沒有把平台具名 CDU 接到客戶、數量、收入與毛利
boundary: 三層是研究中心的歸因檢查框架，不是會計準則、公司間成熟度排名或估值模型；它不否定公司可能在內部掌握更細資料，也不把未單列解釋成零收入。台達 10% 不能分配給單一型號，光寶與奇鋐的廣泛部門也不能當成液冷收入上限以外的精確分子
verification_needed: 三家公司以同期間、同合併範圍把具名 CDU 或可辨識產品族連到客戶驗收、出貨量、實際收入及產品毛利；台達另需把 aggregate liquid-cooling products 拆成 L2A／L2L 或具名型號
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C22
label: verified
status: active
claim: ICC 的 DDP 規則要求賣方把貨物辦妥進口清關並送到約定目的地、在到達運輸工具上待卸時完成交付，且賣方承擔送達該地的成本與風險
supporting_source_ids: S18
contrary_source_ids:
as_of: 2026-08-14
basis: S18 的 DDP 條目直接列出交貨地點、進口清關，以及賣方承擔成本與風險的責任
boundary: 交貨條件不等於產品毛利率，也不能單獨決定特定公司應採收入總額或淨額表達；台達本輪只表示部分液冷產品的 DDP 銷售提高報表毛利呈現但不影響淨利，不能據此推論液冷產品經濟性改善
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
claim: 2026-08-14 捕捉的 OCP STULZ Deschutes CDU 產品頁以 Google Deschutes 5.0 CDU Specification 為基礎，並列 2MW @ 3°C ATD、500 GPM（1890 LPM）、80 PSI available pressure、N+1 sealless pumps 與 redundant power feeds
supporting_source_ids: S19
contrary_source_ids:
as_of: 2026-08-14
basis: S19 產品重點直接列出容量、ATD、流量、可用壓力與備援配置
boundary: `verified` 只證實捕捉日 OCP 動態產品頁的公開列項；頁面沒有把全部數字接成可重現測試，也不證明任一 NVIDIA Marketplace 型號採相同條件、具名場域能達標、產品效率／可靠度較高，或台灣公司取得訂單與財務貢獻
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
claim: OCP 的 L-L CDU 方法把 ATD 定義為 TCS supply temperature 減 FWS supply temperature；ASHRAE 則以同一水路跨設備的質量流量、比熱與水溫升降計算熱傳率，因此 ATD 與迴路供回水 ΔT 是位置定義不同的兩個溫差
supporting_source_ids: S9,S20
contrary_source_ids:
as_of: 2026-08-14
basis: S9 PDF p.16 直接定義 ATD，S20 §2.2 Equations (7)–(9) 與 Heat-Carrying Capacity of Piping 直接定義跨設備水溫差、流量與熱傳率的關係
boundary: 兩份文件共同支持量測位置與物理量必須分開，不表示 OCP 與 ASHRAE 合併發布一套產品認證，也不提供 Deschutes 的實際 TCS／FWS 供回水溫、流體物性、熱損失、量測不確定度或 site pass／fail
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
claim: 若只為量綱教學，假設 S19 並列的 1890 LPM 是承載全部 2MW 的同一穩態標準水迴路，則流量為 31.5 L/s，依 ASHRAE 的 4.18 kJ/(kg·K) 與 1000 kg/m³ 條件反推迴路溫升約 15.19 K；這個條件式 ΔT 不是 S19 公布的產品實測值，也不能改寫成 3°C ATD
supporting_source_ids: S9,S19,S20
contrary_source_ids:
as_of: 2026-08-14
basis: 以 S19 的四捨五入流量 1890 LPM 與 2MW、S20 standard-water 物性代入 ΔT=q/(ṁ×cp)：1890/60=31.5 L/s，2000/(31.5×4.18)=15.1894888737 K；Python Decimal 與 awk 兩條獨立算術路徑均得 15.19 K，S9 則把 ATD 固定為另一組供水位置差
boundary: 這是 N=1 headline 工作點的條件式量綱核對，沒有 sampling SE／t；算術一致不消除模型不確定性。頁面未證明 1890 LPM 與 2MW 是同一 reference plane／同時量測，也未固定流體、實際密度／比熱、兩側流量、熱損失、流量分配、穩態區間、感測器不確定度、part-load、污堵、N+1 故障工作點或場域條件，因此不得用 15.19 K 評價產品、估算 CDU 台數、訂單或收入
verification_needed: 需具名 CDU 的版本化 test matrix 對同一工作點公開流體、FWS／TCS 四個溫度、兩側流量與壓差、熱負載 reference plane、穩態時窗、校正／不確定度、泵浦與備援狀態、原始資料及 pass／fail
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C26
label: verified
status: active
claim: 2026-08-17 捕捉的 NVIDIA Marketplace 清單可定位新增的 Delta CDU3000 列項，標示 2MW、3200LPM 與多項 hydraulic／flow／thermal／pumping validation types，Supply Chain Status 欄為空白；同次快照另保留 AVC 1.2MW、Delta RDF106CDT5192 1MW、LITEON 380kW 與 LGE 600kW 四個既有型號
supporting_source_ids: S8,S21
contrary_source_ids:
as_of: 2026-08-17
basis: S8 保存 2026-08-09 四個既有列項，S21 在 2026-08-17 同一動態清單逐頁捕捉時可定位 Delta CDU3000 及五個本研究追蹤型號的欄位
boundary: `verified` 只證實兩次快照間公開清單的可定位差異與 2026-08-17 顯示值；頁面沒有不可變歷史、完整測試結果、客戶部署、訂單、產量、具名型號收入或毛利。CDU3000 的 2MW 不能覆寫 RDF106CDT5192 的 1MW，也不能把 Delta 公司液冷產品族占比全數歸給任一型號
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C27
label: verified
status: active
claim: 2026-08-24 的 NVIDIA Marketplace CDU category 顯示 28 個 items，成功捕捉的第一頁 15 筆可見列全數標示 Validation Status 為 NVIDIA Product Qualified；現行欄位已改成含 Wetted Materials Compatibility 與 Validation Status，並不再顯示 2026-08-17 快照中的流量及 Supply Chain Status
supporting_source_ids: S21,S22
contrary_source_ids:
as_of: 2026-08-24
basis: S22 的 live DOM 可直接核對目前 denominator、七個欄位、第一頁 15 筆狀態及五個追蹤型號；S21 保存前一版 21 筆、流量與 Supply Chain Status 欄位，因此可證實兩次 capture 的 schema 與顯示值不同
boundary: 28 是當日頁面 item denominator，15 是本輪逐列捕捉母體；本文不聲稱未捕捉的 13 筆個別狀態。動態頁沒有正式 change log，不能判定欄位切換日、歷史產品換階段、qualification 判準、客戶 acceptance、產量或財務；15／15 也不是產業成功率，沒有 sampling SE／t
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
claim: NVIDIA Product Qualified 是目前平台明示的資格標籤，但不能與舊快照的 Sample Ready、MP Ready 或空白 Supply Chain Status 做一對一成熟度換算；研究中心應將 2026-08-17 與 2026-08-24 視為兩個 schema version，分別保留平台資格與供應／量產時鐘
supporting_source_ids: S21,S22
contrary_source_ids:
as_of: 2026-08-24
basis: S21 的舊版欄位同時保存 validation type、流量與 supply-chain labels，S22 的新版只顯示 validation type／status 與 wetted-material compatibility；缺共同定義、transition timestamp 與逐產品 change log，故不能在不同 schema 間直接排序
boundary: 兩版本分帳是研究中心的資料治理推論，不是 NVIDIA 發布的 taxonomy mapping；Product Qualified 仍不等於 sample availability、mass production、客戶部署、訂單、具名型號收入或毛利，也不改寫 C21 的三層財務歸因主命題
verification_needed: NVIDIA 發布版本化欄位定義與遷移規則，或同型號供應商／客戶文件把 Product Qualified、供應狀態、量產、site acceptance、出貨與財務共同鍵接起來
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C29
label: verified
status: active
claim: 光寶董事會於 2026-09-03 決議以 176,000,000 美元策略投資 DCX Liquid Cooling Systems；公司表示交割完成後將持有約 25% 股權，價款於交割日支付並以自有資金支應
supporting_source_ids: S23,S24
contrary_source_ids:
as_of: 2026-09-04
basis: S23 的交易所重大訊息直接列出董事會決議、金額、預定持股、付款時點與資金來源；S24 的公司公告提供相同交易金額與交割後持股安排
boundary: `verified` 只表示公司已公告交易安排；「交割完成後」不是已交割，25% 不是控制權，也不能把 DCX 的全部產品、客戶、收入、毛利或現金流先行歸入光寶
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
claim: 光寶 2026-09-03 公告把 DCX 的產品範圍描述為 600kW–2.6MW enterprise CDU、最高 16MW facility CDU、cold plates、rack manifolds、immersion 與 modular systems，並表示雙方規劃共同開發、工程與製造擴充及市場推廣；同一公告稱 DCX 已部署於全球前十大 AI data center operators 中的三家並出貨 75 國
supporting_source_ids: S24
contrary_source_ids:
as_of: 2026-09-03
basis: S24 的 About DCX、合作說明與交易新聞稿直接列出產品組合、合作範圍及公司對部署／出貨版圖的陳述
boundary: `verified` 只證實光寶做出上述公開陳述；operator 未具名，沒有安裝母體、型號、台數、資格測試、客戶驗收或財務分子，也沒有把 DCX 產品與 LC-LL-WCDU-6011(S) 建立共同鍵
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C31
label: inference
status: active
claim: 光寶對 DCX 的擬議持股與共同開發／製造／市場推廣計畫，為 2301 的液冷關聯新增一條策略整合路徑；但這條路徑不能與 NVIDIA 列名的 LC-LL-WCDU-6011(S) 合併成同一產品證據，也不足以升格為客戶資格、訂單、收入或毛利
supporting_source_ids: S1,S22,S23,S24
contrary_source_ids:
as_of: 2026-09-04
basis: S1／S22 保存光寶具名 CDU 的平台列項，S23／S24 則提供另一條 DCX 股權與整合計畫；四份來源缺少共同產品 ID、具名客戶、交割完成與財務歸因，因此只能並列兩條路徑，不能相互代填
boundary: 這是研究中心對證據路徑的分層推論，不表示交易必然完成、DCX operator 就是光寶客戶、兩家公司產品已合併，或供應鏈鄰接已轉成 2301 的營收受惠
verification_needed: 交易完成公告，以及雙方或具名客戶把共同型號、場域驗收、出貨數量、收入與產品毛利接到同一期間與合併範圍
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- transition
date: 2026-08-24
from: triaged
to: triaged
reason: marketplace_schema_and_product_qualified_status_versioned_without_financial_thesis_clock_refresh
evidence: sources:S22
-->

<!-- transition
date: 2026-09-04
from: triaged
to: triaged
reason: liteon_dcx_strategic_investment_added_without_financial_thesis_clock_refresh
evidence: sources:S23,S24
-->

<!-- transition
date: 2026-09-10
from: triaged
to: triaged
reason: institutional_power_water_constraints_cross_checked_with_pecos_plan_without_product_revenue_clock_refresh
evidence: sources:S25,S26
-->

<!-- research_source
source_id: S25
role: market_estimate
source_kind: document
publisher: Goldman Sachs Research
title: The Outlook for Data Center Power Demand as AI Token Use Grows — Exchanges transcript
published_at: 2026-09-01
captured_at: 2026-09-10
accepted_at: 2026-09-10
status: active
url: https://www.goldmansachs.com/insights/goldman-sachs-exchanges/the-outlook-for-data-center-power-demand-as-ai-token-use-grows
locator: Brian Singer 的第七個P physical environment段、Carly Davenport 的 nationwide power shortage及behind-the-meter bridge段；官方逐字稿
limitation: 機構分析及預測，不是場址性能測試；其區域供需判讀不能推成全美缺電或台廠訂單。原始HTML已保存於tmp，SHA256 775fab4de50852a456300078c02afc90d2fcfb902d6e13c2321edb28d2ab24b1
-->

<!-- research_source
source_id: S26
role: company_release
source_kind: document
publisher: Microsoft
title: Powering the next wave of AI: Expanding capacity with our new datacenter in Pecos
published_at: 2026-06-22
captured_at: 2026-09-10
accepted_at: 2026-09-10
status: active
url: https://blogs.microsoft.com/blog/2026/06/22/powering-the-next-wave-of-ai-expanding-capacity-with-our-new-datacenter-in-pecos/
locator: Noelle Walsh署名與日期；Advancing sustainability through innovation之Energy and emissions、Water stewardship段
limitation: will／anticipate／plan／expected均為公司計畫，沒有已營運的水電基線、冷卻系統用電、維修補水或供應商；初次充填後穩態不另耗水不等於整座園區全生命週期零用水。直接HTTP403，已讀官方web全文並保存工具文字截取而非原始HTML
-->

<!-- research_source
source_id: S27
role: company_release
source_kind: living_index
publisher: Microsoft
title: Microsoft Local — Texas community updates
published_at:
captured_at: 2026-09-10
accepted_at: 2026-09-10
status: active
url: https://local.microsoft.com/communities/americas/greater-san-antonio/
locator: 當日Local updates可見Open letter to Pecos and Reeves County；該公開信明示此Texas頁為後續進度入口
limitation: 索引含多個Texas場址，頁面會改變；僅作未來查找Pecos具名進度的入口，不能把San Antonio施工進度代填Pecos，也不證明本輪完成全部更新普查
-->

<!-- research_claim
claim_id: C32
label: inference
status: active
claim: 高盛2026-09-01所述的場址氣候、水電取捨與表後供電橋接，應解讀為需逐區域檢查的部署條件，不能擴張成全美普遍缺電或所有省水設計必然更耗電
supporting_source_ids: S25
contrary_source_ids:
as_of: 2026-09-10
basis: 逐字稿同時提出physical environment及bridge solution，並明說不預測全美普遍短缺；研究端據此把總量敘事縮到區域與方案條件
boundary: 這是對機構論述適用範圍的研究判讀；沒有實測冷卻效能、區域缺電機率或表後方案按期接網的驗證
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
claim: Microsoft在2026-06-22的Pecos公告規劃啟用時以同址天然氣表後供電、未來預期接網，並計畫閉式冷卻於初次充填後穩態運作不額外耗水
supporting_source_ids: S26
contrary_source_ids:
as_of: 2026-09-10
basis: S26的能源與用水段直接交代各項計畫與expected邊界；正式日期早於本輪捕捉日
boundary: 公司計畫不是竣工或實測；沒有公開Pecos的冷卻用電、全年取水、維修補水、供應商與實際營運日期，不能由此證明全園區零用水或低耗電
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C34
label: inference
status: active
claim: 液冷研究應把場址供電、冷卻水與電耗、設備驗收分開追蹤；機構的總需求論述與Pecos計畫提供研究線索，尚不能合併成台廠具名CDU的商業證據
supporting_source_ids: S25,S26
contrary_source_ids:
as_of: 2026-09-10
basis: S25指出總需求與場址限制可同時存在，S26提供買方計畫案例但未列設備與實績，因此新增場址檢查而非修改原產品財務判定
boundary: 兩條獨立發布鏈不是同場址的預測驗證；本輪未估CDU台數、電力缺口、節水率、台廠訂單或投資報酬，也不刷新C21主命題
verification_needed: 同一場址公布通電與營運日期、相同工作負載及氣候下的水電指標、具名設備驗收和供應商財務
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- monitoring_item
monitor_id: T9
status: active
claim_ids: C32,C33,C34
metric: Pecos供電階段、閉式冷卻實績與具名場址驗收
source_ids: S25,S26
watch_source_ids: S27
frequency: monthly
next_check: 2026-10-10
trigger: Microsoft或具名合作方公布Pecos啟用、接網、同工作負載水電實測及設備驗收，足以區分建設計畫與營運結果
invalidation: 官方取消或延後Pecos供電／冷卻方案，或實測顯示穩態補水及用電條件不同於原計畫；未披露不是零耗水或計畫失敗
-->

<!-- transition
date: 2026-10-09
from: triaged
to: triaged
reason: hyderabad_operating_announcement_and_fy25_reporting_boundaries_added_without_product_revenue_clock_refresh
evidence: sources:S28,S29,S30,S31,S32,S33
-->

<!-- research_source
source_id: S28
role: company_release
source_kind: document
publisher: Microsoft
title: AI Ambition into Action: Microsoft brings AI-ready capabilities across its India cloud infrastructure, establishes India South Central region as a strategic hub for Asia and Global South
published_at: 2026-09-21
captured_at: 2026-10-09
accepted_at: 2026-10-09
status: active
url: https://news.microsoft.com/source/asia/2026/09/21/ai-ambition-into-action-microsoft-brings-ai-ready-capabilities-across-its-india-cloud-infrastructure-establishes-india-south-central-region-as-a-strategic-hub-for-asia-and-global-south/
locator: India South Central now live、services rollout及high-efficiency mechanical cooling段；可見日期與HTML發表metadata一致
limitation: 公司啟用與冷卻陳述，不是第三方性能測試；額外服務仍分階段開放，未交代同場址設備版本、水電實測與台廠供應商。原始HTML SHA256 c3a667bf6328b8d5ca8a25e2689f5357058e7e354d428bee7cddf405ce434864
-->

<!-- research_source
source_id: S29
role: company_release
source_kind: document
publisher: Microsoft
title: Understanding water use at Microsoft datacenters
published_at: 2026-03-30
captured_at: 2026-10-09
accepted_at: 2026-10-09
status: active
url: https://local.microsoft.com/blog/understanding-water-use-at-microsoft-datacenters/
locator: 三種冷卻方式與chip-level closed-loop段；HTML datePublished為3/30，dateModified為8/14
limitation: 一般機制說明，沒有指定Hyderabad的完整架構；較早文件本次補讀，不視為十月新公告，亦不把修改日當首次發表日。原始HTML SHA256 4dd947dbccc0274a213d78fbd5b680a7ddd00a0cd84841d6fe0510c1a1976da7
-->

<!-- research_source
source_id: S30
role: company_release
source_kind: document
publisher: Microsoft
title: Open letter to Pecos and Reeves County
published_at: 2026-06-22
captured_at: 2026-10-09
accepted_at: 2026-10-09
status: active
url: https://local.microsoft.com/blog/open-letter-to-pecos-and-reeves-county/
locator: 從Texas社區入口連至公開信；planning new datacenters與closed-loop cooling段；HTML發表／修改metadata同為6/22
limitation: 仍屬建設與冷卻計畫，不能當十月新進度；本輪只查指定入口及其公開信，不代表普查全部公司更新。原始HTML SHA256 db527f4bf251d946fbf7858b78825904da6dbd73881613bba207029dfa0243b6
-->

<!-- research_source
source_id: S31
role: company_release
source_kind: document
publisher: Microsoft
title: 2026 Environmental Sustainability Report — Data Fact Sheet
published_at: 2026-07-09
captured_at: 2026-10-09
accepted_at: 2026-10-09
status: active
url: https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/2026-Microsoft-Environmental-Data-Fact-Sheet-PDF.pdf
locator: PDF第2頁核閱邊界、第25頁Table15、第26頁註腳；發布日期來自S32官方報告發布文及其同檔連結
limitation: 取件時PDF不證明歷史位元組未改；表15是FY25自有且營運控制場址，不含試運轉；第2節不在Deloitte核閱範圍。只渲染引用頁與相鄰頁，PDF SHA256 0fd180837df00b3427c3eae484a492224b8f18c381e82a2aed98b04553a197f6
-->

<!-- research_source
source_id: S32
role: company_release
source_kind: document
publisher: Microsoft
title: Responsibly building the AI future
published_at: 2026-07-09
captured_at: 2026-10-09
accepted_at: 2026-10-09
status: active
url: https://blogs.microsoft.com/on-the-issues/2026/07/09/responsibly-building-the-ai-future/
locator: 可見日期、當日發布2026環境報告的首段與註4 SustainabilityFactsheet2026連結；該連結解析至S31的CDN檔案
limitation: 只用於發布日期與報告範圍；直接HTTP403，保存web工具文字摘取而非完整HTML。與S28至S31皆同發行人，不能當獨立驗證。摘取SHA256 db1f353d83499103bd3e430ba9d7d87213f0bafc779f29c1b4c5fee2d43044bd
-->

<!-- research_source
source_id: S33
role: company_release
source_kind: living_index
publisher: Microsoft
title: Source Asia — India
published_at:
captured_at: 2026-10-09
accepted_at: 2026-10-09
status: active
url: https://news.microsoft.com/source/asia/region/india/
locator: India地區新聞索引，可見S28啟用公告連結
limitation: 動態地區入口，非全部場址或設備披露普查；直接HTTP403，已讀web工具頁並保存文字摘取，不是原始HTML。只作T10後續查找入口
-->

<!-- research_claim
claim_id: C35
label: verified
status: active
claim: Microsoft 9月21日宣布Hyderabad的India South Central區域啟用，額外Azure與AI服務將分階段開放，並稱高效率機械冷卻幾乎不使用冷卻水
supporting_source_ids: S28
contrary_source_ids:
as_of: 2026-10-09
basis: 官方公告同時載明now live、後續服務rollout與冷卻陳述
boundary: verified限於公司做出上述陳述；不表示全部服務或AI容量已可用，不證明全園區零取水、同場址實測或任何台廠訂單
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C36
label: verified
status: active
claim: Microsoft的一般用水說明區分外氣、蒸發式與氣冷冰水主機等設施冷卻方式，並說明晶片端閉式液冷可與這些方式搭配
supporting_source_ids: S29
contrary_source_ids:
as_of: 2026-10-09
basis: S29逐項說明環境與冷卻方式，以及chip-level closed-loop的相容關係
boundary: 一般技術說明不是Hyderabad設備清單，不能由低冷卻用水辨認CDU型號、驗收、效率或供應商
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
claim: Microsoft在7月9日發布涵蓋FY25的2026環境報告；資料表的地區用水用電明細屬未經Deloitte核閱的第2節，期間截至2025年6月30日，限自有且營運控制場址並排除試運轉，其取水與用電均為整體場址口徑
supporting_source_ids: S31,S32
contrary_source_ids:
as_of: 2026-10-09
basis: S32發布文連至S31；PDF第2頁界定只有第1節受核閱，第25至26頁Table15與註腳界定期間和範圍
boundary: 第2節未受核閱不等於整份報告未受核閱；帳單不可得時含估計。表15無Hyderabad或Pecos列項，不能用其他城市代填，也不能以整體場址取水除整體用電冒充IT用水效率
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C38
label: inference
status: active
claim: Hyderabad啟用新增可追蹤的營運場址，但不同冷卻方式、服務開放進度及既有設備效率改善，可能改變新增設備需求；較早年度的其他場址數據不能驗證該區域冷卻宣稱或台廠收入
supporting_source_ids: S25,S28,S29,S31
contrary_source_ids:
as_of: 2026-10-09
basis: 公司營運公告與一般冷卻技術說明的設備鍵缺失，FY25場址表的地點和期間也不相同；配合S25場址水電取捨框架，將多空路徑保留為待查條件
boundary: 研究端推論，不判定實際需求增減、節水率或用電代價；未估計設備台數、台廠訂單或投資報酬，C21與主命題時鐘不變
verification_needed: 同場址服務與負載、設備版本、連續營運水電紀錄，以及具名供應商驗收和同期間財務
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C39
label: unverified
status: active
claim: Hyderabad同場址冷卻的實測水電效能、具名CDU驗收及對本文台灣公司的收入貢獻仍待驗證
supporting_source_ids: S28,S29,S31
contrary_source_ids:
as_of: 2026-10-09
basis: 本輪已讀公告、一般技術說明與FY25地區表未提供同地點同期間設備及財務共同鍵
boundary: 已讀來源的缺口不代表設備未交付、表現不佳或公司沒有收入；不擴張為所有公開資訊均無披露
verification_needed: 場址及設備版本、工作負載與氣候條件、冷卻水電原始量測和維修補水、供應商驗收與收入毛利
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- monitoring_item
monitor_id: T10
status: active
claim_ids: C35,C36,C37,C38,C39
metric: Hyderabad服務開放、同場址冷卻配置與水電實績、具名設備財務
source_ids: S28,S29,S31,S32
watch_source_ids: S33
frequency: monthly
next_check: 2026-11-02
trigger: 公司或具名客戶提供Hyderabad同場址設備版本、連續營運期間冷卻水電、驗收及供應商財務共同鍵
invalidation: 公司修正啟用或冷卻陳述、同場址實測不符合冷卻用水宣稱，或設備與供應商歸屬不同；未披露不視為反證
-->

<!-- research_source
source_id: S34
role: company_release
source_kind: document
publisher: Delta Electronics
independence_group: delta-electronics
title: Delta to Showcase Energy-Saving Grid-to-Chip Infrastructure Solutions for Sustainable AI at OCP Global Summit 2026
published_at: 2026-10-08
captured_at: 2026-10-17
accepted_at: 2026-10-17
status: active
url: https://www.delta-americas.com/en-US/news/40271
locator: 可見日期與 Advanced Liquid Cooling Across Row, Rack, Board and Chip 段落；Project Deschutes 與另列的 800VDC CDU
limitation: 公司展前產品陳述及量產計畫，非平台資格或客戶驗收；不同產品未提供共同料號、版本與完整測試條件；與S35同一發行人，不能當兩條獨立驗證
-->

<!-- research_source
source_id: S35
role: company_release
source_kind: document
publisher: Delta Electronics
independence_group: delta-electronics
title: Delta Highlights Collaboration with NVIDIA in Advancing Energy-efficient 800 VDC Power and Cooling Solutions for AI Data Centers at OCP Global Summit 2026
published_at: 2026-10-15
captured_at: 2026-10-17
accepted_at: 2026-10-17
status: active
url: https://www.delta-americas.com/en-US/news/40272
locator: 可見日期、800 VDC 2.5MW L2L CDU 展示及液冷產品段落
limitation: 同一公司另一場展會陳述，不是NVIDIA獨立測試報告；未將2.5MW設備對回S34的3.6MW共同料號或版本，不可推為同款降規、撤回資格或實際收入
-->

<!-- research_claim
claim_id: C40
label: verified
status: active
claim: 台達10月8日分別介紹Project Deschutes Open In-Row CDU與800VDC 3.6MW LTL CDU；前者宣稱最高2MW且approach temperature為3°C，量產目標為2027年第一季
supporting_source_ids: S34
contrary_source_ids:
as_of: 2026-10-17
basis: 公司同一公告將兩項產品分段列示，且明示Project Deschutes的plans to begin mass production
boundary: 證實公司有此產品與計畫陳述，不把計畫當已量產；3°C條件只屬該Project Deschutes陳述，不移植到3.6MW或NVIDIA的4°C欄位
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C41
label: verified
status: active
claim: 台達10月15日另公布800VDC 2.5MW L2L CDU展會產品陳述
supporting_source_ids: S35
contrary_source_ids:
as_of: 2026-10-17
basis: 公司新聞稿的具名電壓與容量敘述
boundary: 未提供與S34的3.6MW設備共同料號及版本，不能稱為同款降規；公司合作敘述不等於NVIDIA已為該設備發布平台資格或客戶驗收
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C42
label: inference
status: active
claim: 同一家公司在不同日期公布的MW數值，也要先對齊產品身分與測試條件，才能判定性能變化；目前這三項產品陳述不可排成同款設備的升降級序列
supporting_source_ids: S34,S35
contrary_source_ids:
as_of: 2026-10-17
basis: 來源分列產品，且未給共同料號、版本、流體與完整ATD測試矩陣
boundary: 不否定公司宣稱數值，也不判定產品較差；不是同條件性能比較或市場份額估計，不追加NVIDIA歷史comparison，不刷新C21主命題時鐘
verification_needed: 同一料號版本、冷卻液與FWS/TCS操作條件、測試協定、原始結果及客戶驗收；商業貢獻另需交付數量與同期間收入毛利
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

## 10 月 17 日更新 台達的新 CDU 數字該怎麼比較

台達兩篇10月公告增加了產品線索，卻不能排成同款設備的升降級序列。
**已證實的是公司公告了以下規格與計畫，不是客戶驗收結果。**

| 公告日期 | 設備身分與公司陳述 | 可比性判定 |
|---|---|---|
| 2026-10-08 | Project Deschutes Open In-Row CDU，最高2MW、approach temperature 3°C；目標2027年第一季量產 | 指定溫差下的產品陳述；未來量產是計畫 |
| 2026-10-08 | 另列800VDC 3.6MW LTL CDU | 不可套用上一列的3°C條件 |
| 2026-10-15 | 800VDC 2.5MW L2L CDU | 與3.6MW沒有共同料號及版本，不能稱為降規 |

來源：[S34，10月8日公告](https://www.delta-americas.com/en-US/news/40271)、
[S35，10月15日公告](https://www.delta-americas.com/en-US/news/40272)。兩份均來自台達，屬同一消息鏈。

### 新手讀法 先認設備再比數字

**800VDC**是供電電壓，**MW**是冷卻功率，**ATD**是熱交換的溫差條件；它們回答不同問題。
就像不能只因兩台車都使用同一種燃料，就把不同車型的馬力當成改款前後比較，
兩台CDU都寫800VDC也不代表是同款。先找到料號、版本、冷卻液與測試條件，才有性能比較的起點。

**推論**是這些公告值得追蹤產品開發；**待驗證**的是同條件性能、平台資格、客戶驗收和收入。
接下來沿既有T5、T6查測試與量測，沿T8查具名設備的交付及財務；不改寫歷史平台快照或主命題期限。

想一想：如果較高MW的設備使用不同流體或溫差，它一定比較好嗎？
若量產日期仍是計畫，還要看見哪份客戶或出貨證據，才能把技術進展連到公司收入？

## 10 月 9 日更新：雲端區域啟用，距離液冷收入還差哪幾張證明？

**營運有進展，設備收入仍要另外查。** Microsoft 9 月 21 日宣布印度 Hyderabad 的
India South Central 雲端區域已啟用；部分額外 Azure 與 AI 服務仍待後續開放。

公司稱其高效率機械冷卻幾乎不使用冷卻水。這是公司對營運與冷卻設計的陳述，未附本文可核對的
同場址水電實測，也未列台灣設備供應商。[S28](https://news.microsoft.com/source/asia/2026/09/21/ai-ambition-into-action-microsoft-brings-ai-ready-capabilities-across-its-india-cloud-infrastructure-establishes-india-south-central-region-as-a-strategic-hub-for-asia-and-global-south/)

**少用冷卻水，不能直接推出哪一種設備賣得更多。** Microsoft 的一般技術說明列出外氣、
蒸發式與氣冷冰水主機等方式；晶片端閉式液冷可與不同設施冷卻方式搭配。這份背景文件
沒有指定 Hyderabad 的完整設備配置。高盛先前提醒的場址氣候與水電取捨，仍須按地點驗證。
[S29](https://local.microsoft.com/blog/understanding-water-use-at-microsoft-datacenters/)
[S25](https://www.goldmansachs.com/insights/goldman-sachs-exchanges/the-outlook-for-data-center-power-demand-as-ai-token-use-grows)

**已有數據，仍要對上地點、期間與核閱範圍。** Microsoft 7 月發布的環境報告資料表涵蓋
截至 2025 年 6 月 30 日的 FY25；地區明細表不在會計師核閱範圍內，亦沒有 Hyderabad 或
Pecos 列項。

其取水量含場址各用途，用電量涵蓋整體營運，不能把兩者相除當成 IT 設備的
用水效率。這份較早資料無法驗證 2026 年 9 月啟用區域的用水宣稱。
[S31，PDF 第 2、25、26 頁](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/2026-Microsoft-Environmental-Data-Fact-Sheet-PDF.pdf)
[S32，發布日期](https://blogs.microsoft.com/on-the-issues/2026/07/09/responsibly-building-the-ai-future/)

| 要判斷的事情 | 現有證據 | 還缺什麼 |
|---|---|---|
| 客戶是否開始服務 | Hyderabad 區域已宣布啟用，部分服務分階段開放 | 同場址負載、設備版本與運轉期間 |
| 冷卻是否省水且有效率 | 公司有冷卻陳述與較早年度的場址數據 | 同場址同期間冷卻水電、維修與試運轉範圍 |
| 台廠是否增加收入 | 本次來源沒有設備到台廠財務的共同對應 | 具名型號、客戶驗收、交付數量、同期間收入與毛利 |

研究端的多方路徑是：已啟用的區域讓設備整合與後續營運更容易追蹤。反方路徑是：服務逐步
開放、設備配置差異與既有系統效率提升，都可能使需求增量無法等比例變成新設備收入。
目前不足以選定其中一條為結果，也沒有據此增加任何台廠的客戶關係線。

Hyderabad 的下次人工查核排在 **11 月 2 日**，這是研究工作日期，並非公司預告。

Pecos 另在本次提前回查其 Texas 入口與 6 月公開信，取得的內容仍是建設計畫，未補齊 T9
所需實績；原 **10 月 10 日**期限保留。兩個場址各自追蹤，原 C21 產品財務主命題與逾期
提示均不刷新。[S30](https://local.microsoft.com/blog/open-letter-to-pecos-and-reeves-county/)

## 9 月 10 日機構情報：省水、接電與液冷，開始決定資料中心怎麼蓋

**新的研究重點，是設備放在哪裡運轉。** 高盛9月1日的公開研究談話把高溫、濕度及乾旱
納入資料中心限制：某些場址必須在少用水與少耗電之間取捨。分析師同時明說沒有預測全美
普遍缺電。因此「AI需要更多電」應接著問哪個地區、哪種供電方式及何時可用，不能一概
當成散熱設備需求增加。[S25](https://www.goldmansachs.com/insights/goldman-sachs-exchanges/the-outlook-for-data-center-power-demand-as-ai-token-use-grows)

**客戶已提出對應做法，但尚未交出運轉成績。** Microsoft 6月22日公布的Pecos計畫預期
初期用園區旁的天然氣設施直接供電，未來再接公共電網；冷卻系統則計畫於初次充填後，在
穩態運作中不額外耗水。這是本輪補讀的較早公司公告，不是9月新開幕。閉式循環也不能
被改寫成整座園區全生命週期零用水，公告並未提供可比較的冷卻用電實績。
[S26](https://blogs.microsoft.com/blog/2026/06/22/powering-the-next-wave-of-ai-expanding-capacity-with-our-new-datacenter-in-pecos/)

**對台股的價值，在於把待查問題問得更精確。** 以下是研究端由兩份原文推導的檢查方向
（C34），不是Pecos供應商名單，也沒有把場址規劃換算成台廠訂單。

| 研究環節 | 接下來應查什麼 | 什麼情況會縮窄判讀 |
|---|---|---|
| 散熱 | 目標場址的環境溫度、取水條件與冷卻用電，能否對回同一套設備驗收 | 只報省水，未交代增加的用電或維修條件 |
| 電源供應 | 初期供電與未來接網的時程、備援要求是否已落到客戶規格 | 用電計畫改期，設備仍在準備或驗證階段 |
| 個股研究 | 先沿本文3017、2308、2301既有產品證據，查具名客戶驗收與收入 | 只有平台列名、總體液冷占比或同業新聞，仍無本公司產品對應 |

機會與風險可能同時增加：需要更完整的場址整合，並不保證建設或收入認列更快。
下一次人工查核訂在**10月10日**，從Microsoft的
[Texas進度入口](https://local.microsoft.com/communities/americas/greater-san-antonio/)找Pecos的
具名更新；若仍只有計畫，就保留待驗證。這次增加場址支線，原有產品財務主命題及逾期
提示照常保留。

## 9 月 3 日更新：25% 投資把哪一關往前推？

這次新證據推進的是「公司如何補齊能力」而不是「具名 CDU 已經賺多少錢」。光寶擬以
1.76 億美元取得 DCX 約 25% 股權，並公開共同開發、擴產與市場推廣方向；這比單純平台列名
多了一條可追蹤的整合路徑。公告同時使用「交割完成後」，所以目前仍不能把交易寫成已完成。

| 問題 | 現在可回答 | 還不能回答 |
|---|---|---|
| 交易 | 董事會決議、1.76 億美元、交割後約 25% | 是否已交割、最終條件是否改變 |
| 能力範圍 | DCX 的 CDU、冷板、manifold、浸沒式與模組化產品，以及共同開發／擴產計畫 | 哪些產品將由光寶製造、何時量產、雙方責任與產能 |
| 客戶部署 | 光寶公告稱 DCX 服務三家全球前十大 AI data center operators、出貨 75 國 | operator 名稱、型號、台數、場域驗收、重複採購 |
| 平台產品橋接 | 光寶與 DCX 都有可辨識的液冷產品路徑 | DCX 產品是否等同 NVIDIA 列名的 `LC-LL-WCDU-6011(S)` |
| 財務 | 投資金額與公司自報資產／權益比率可定位 | DCX 或共同產品收入、毛利、現金流，以及對 2301 的認列方式與金額 |

新手可以把這件事拆成四個後續問題：交易有沒有交割？共同產品有沒有名稱？具名客戶有沒有
驗收？公司有沒有用同期間、同合併範圍公布收入與毛利？四個答案未接起來以前，25% 是
股權與合作強度的資訊，不是訂單或獲利的替代值。因此 C21 的財務橋接主命題與 evidence clock
都不刷新。

## 容量可以換算，商業成熟度不能跟著換算

先只做一件事：把同一天、同一張表、同一欄的容量換成相同單位。2026 年 8 月 2 日保存的
NVIDIA 清單共有三筆可比較資料；來源原值是 1.2MW、1MW、380kW，換算後是 1,200kW、
1,000kW、380kW。這個比較在查核帳本中記為 `M1`。

`M1` 只能回答「清單在那一天標示的額定容量誰大誰小」。頁面沒有公布完整跨廠測試程序，
所以它不能回答效率、產品優劣、驗證種類、供應準備、客戶訂單或財務表現。LG 的 600kW
當時只出現在另一份公司公告，來源欄位不同，因此不放進這張表硬比。

| 2026-08-02 清單中的供應商 | 產品型號 | 來源原始容量 | 換算成 kW | 平台原始供應標籤 | 這一列只能證明 |
|---|---|---:|---:|---|---|
| AVC／奇鋐（3017；S6 映射） | CDU1000-LTL-RW | 1.2MW | 1,200kW | Sample Ready | 同欄容量與平台列名 |
| Delta／台達電（2308） | RDF106CDT5192 | 1MW | 1,000kW | MP Ready | 同欄容量與平台列名 |
| LITEON／光寶科（2301） | LC-LL-WCDU-6011(S) | 380kW | 380kW | Sample Ready | 同欄容量與平台列名 |

<!-- metric_comparison
comparison_id: M1
comparison_kind: aligned_metric
observation_id: M1-O1
claim_id: C1
entity: AVC
metric: NVIDIA Marketplace Cooling Capacity at 4C ATD
reported_value: 1.2
value_kind: point
period_start: 2026-08-02
period_end: 2026-08-02
period_basis: point_in_time_nvidia_marketplace_capture
unit: MW
definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd
definition: NVIDIA Marketplace 同一欄 Cooling Capacity @ 4°C ATD 的來源顯示值；只表示頁面在捕捉日標示的額定容量，不代表完整跨廠測試協定相同
evidence_ids: S1
comparability: normalized_comparable
comparability_reason: 三筆資料來自同日同表同欄，但原始單位含 MW 與 kW；只在固定單位換算後比較欄位標示容量，不比較效率、完整工況、供應狀態或財務
normalization_method: reported_MW_multiply_by_1000_using_1MW_equals_1000kW
normalized_value: 1200
normalized_unit: kW
normalized_period_start: 2026-08-02
normalized_period_end: 2026-08-02
normalized_definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd_normalized_kw
-->

2026 年 8 月 9 日的新快照另建 `M2`，不覆寫 `M1`。`M2` 加入新出現的 LGE 同欄列項，
並重新保存當日四筆來源值；它仍只表示同日同欄的容量可以換算，不是商業成熟度排名。

2026 年 8 月 17 日再另建 `M3`：Delta 同時有 RDF106CDT5192 與新出現的 CDU3000，
因此觀測實體改用「供應商＋型號」而不是只寫公司名。這五筆仍只比較快照中的容量欄；同一
家公司有兩個不同型號，正好說明公司不能被壓成單一容量，也不能用 2MW 直接推成較高收入。

| 2026-08-17 清單列項 | 來源原始容量 | 換算成 kW | 平台原始供應標籤 |
|---|---:|---:|---|
| AVC CDU1000-LTL-RW | 1.2MW | 1,200kW | Sample Ready |
| Delta RDF106CDT5192 | 1MW | 1,000kW | MP Ready |
| Delta CDU3000 | 2MW | 2,000kW | 空白（不代填） |
| LITEON LC-LL-WCDU-6011(S) | 380kW | 380kW | Sample Ready |
| LGE LGE | 600kW | 600kW | 空白（不代填） |

<!-- metric_comparison
comparison_id: M2
comparison_kind: aligned_metric
observation_id: M2-O1
claim_id: C8
entity: AVC
metric: NVIDIA Marketplace Cooling Capacity at 4C ATD
reported_value: 1.2
value_kind: point
period_start: 2026-08-09
period_end: 2026-08-09
period_basis: point_in_time_nvidia_marketplace_capture
unit: MW
definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd
definition: NVIDIA Marketplace 同一欄 Cooling Capacity @ 4°C ATD 的 2026-08-09 來源顯示值；只表示捕捉日額定容量，不代表完整跨廠測試協定相同
evidence_ids: S8
comparability: normalized_comparable
comparability_reason: 四筆資料來自同日同表同欄，但原始單位含 MW 與 kW；只在固定單位換算後比較欄位標示容量，不比較效率、完整工況、供應狀態或財務
normalization_method: reported_MW_multiply_by_1000_using_1MW_equals_1000kW
normalized_value: 1200
normalized_unit: kW
normalized_period_start: 2026-08-09
normalized_period_end: 2026-08-09
normalized_definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd_normalized_kw
-->

<!-- metric_comparison
comparison_id: M2
comparison_kind: aligned_metric
observation_id: M2-O2
claim_id: C8
entity: Delta
metric: NVIDIA Marketplace Cooling Capacity at 4C ATD
reported_value: 1
value_kind: point
period_start: 2026-08-09
period_end: 2026-08-09
period_basis: point_in_time_nvidia_marketplace_capture
unit: MW
definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd
definition: NVIDIA Marketplace 同一欄 Cooling Capacity @ 4°C ATD 的 2026-08-09 來源顯示值；只表示捕捉日額定容量，不代表完整跨廠測試協定相同
evidence_ids: S8
comparability: normalized_comparable
comparability_reason: 四筆資料來自同日同表同欄，但原始單位含 MW 與 kW；只在固定單位換算後比較欄位標示容量，不比較效率、完整工況、供應狀態或財務
normalization_method: reported_MW_multiply_by_1000_using_1MW_equals_1000kW
normalized_value: 1000
normalized_unit: kW
normalized_period_start: 2026-08-09
normalized_period_end: 2026-08-09
normalized_definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd_normalized_kw
-->

<!-- metric_comparison
comparison_id: M2
comparison_kind: aligned_metric
observation_id: M2-O3
claim_id: C8
entity: LITEON
metric: NVIDIA Marketplace Cooling Capacity at 4C ATD
reported_value: 380
value_kind: point
period_start: 2026-08-09
period_end: 2026-08-09
period_basis: point_in_time_nvidia_marketplace_capture
unit: kW
definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd
definition: NVIDIA Marketplace 同一欄 Cooling Capacity @ 4°C ATD 的 2026-08-09 來源顯示值；只表示捕捉日額定容量，不代表完整跨廠測試協定相同
evidence_ids: S8
comparability: normalized_comparable
comparability_reason: 四筆資料來自同日同表同欄，但原始單位含 MW 與 kW；只在固定單位換算後比較欄位標示容量，不比較效率、完整工況、供應狀態或財務
normalization_method: identity_conversion_reported_kW_equals_normalized_kW
normalized_value: 380
normalized_unit: kW
normalized_period_start: 2026-08-09
normalized_period_end: 2026-08-09
normalized_definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd_normalized_kw
-->

<!-- metric_comparison
comparison_id: M2
comparison_kind: aligned_metric
observation_id: M2-O4
claim_id: C8
entity: LGE
metric: NVIDIA Marketplace Cooling Capacity at 4C ATD
reported_value: 600
value_kind: point
period_start: 2026-08-09
period_end: 2026-08-09
period_basis: point_in_time_nvidia_marketplace_capture
unit: kW
definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd
definition: NVIDIA Marketplace 同一欄 Cooling Capacity @ 4°C ATD 的 2026-08-09 來源顯示值；只表示捕捉日額定容量，不代表完整跨廠測試協定相同
evidence_ids: S8
comparability: normalized_comparable
comparability_reason: 四筆資料來自同日同表同欄，但原始單位含 MW 與 kW；只在固定單位換算後比較欄位標示容量，不比較效率、完整工況、供應狀態或財務
normalization_method: identity_conversion_reported_kW_equals_normalized_kW
normalized_value: 600
normalized_unit: kW
normalized_period_start: 2026-08-09
normalized_period_end: 2026-08-09
normalized_definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd_normalized_kw
-->

<!-- metric_comparison
comparison_id: M1
comparison_kind: aligned_metric
observation_id: M1-O2
claim_id: C1
entity: Delta
metric: NVIDIA Marketplace Cooling Capacity at 4C ATD
reported_value: 1
value_kind: point
period_start: 2026-08-02
period_end: 2026-08-02
period_basis: point_in_time_nvidia_marketplace_capture
unit: MW
definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd
definition: NVIDIA Marketplace 同一欄 Cooling Capacity @ 4°C ATD 的來源顯示值；只表示頁面在捕捉日標示的額定容量，不代表完整跨廠測試協定相同
evidence_ids: S1
comparability: normalized_comparable
comparability_reason: 三筆資料來自同日同表同欄，但原始單位含 MW 與 kW；只在固定單位換算後比較欄位標示容量，不比較效率、完整工況、供應狀態或財務
normalization_method: reported_MW_multiply_by_1000_using_1MW_equals_1000kW
normalized_value: 1000
normalized_unit: kW
normalized_period_start: 2026-08-02
normalized_period_end: 2026-08-02
normalized_definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd_normalized_kw
-->

<!-- metric_comparison
comparison_id: M1
comparison_kind: aligned_metric
observation_id: M1-O3
claim_id: C1
entity: LITEON
metric: NVIDIA Marketplace Cooling Capacity at 4C ATD
reported_value: 380
value_kind: point
period_start: 2026-08-02
period_end: 2026-08-02
period_basis: point_in_time_nvidia_marketplace_capture
unit: kW
definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd
definition: NVIDIA Marketplace 同一欄 Cooling Capacity @ 4°C ATD 的來源顯示值；只表示頁面在捕捉日標示的額定容量，不代表完整跨廠測試協定相同
evidence_ids: S1
comparability: normalized_comparable
comparability_reason: 三筆資料來自同日同表同欄，但原始單位含 MW 與 kW；只在固定單位換算後比較欄位標示容量，不比較效率、完整工況、供應狀態或財務
normalization_method: identity_conversion_reported_kW_equals_normalized_kW
normalized_value: 380
normalized_unit: kW
normalized_period_start: 2026-08-02
normalized_period_end: 2026-08-02
normalized_definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd_normalized_kw
-->

<!-- metric_comparison
comparison_id: M3
comparison_kind: aligned_metric
observation_id: M3-O1
claim_id: C26
entity: AVC CDU1000-LTL-RW
metric: NVIDIA Marketplace Cooling Capacity at 4C ATD
reported_value: 1.2
value_kind: point
period_start: 2026-08-17
period_end: 2026-08-17
period_basis: point_in_time_nvidia_marketplace_capture
unit: MW
definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd
definition: NVIDIA Marketplace 同一欄 Cooling Capacity @ 4°C ATD 的 2026-08-17 來源顯示值；只表示捕捉日額定容量，不代表完整跨廠測試協定相同
evidence_ids: S21
comparability: normalized_comparable
comparability_reason: 五筆資料來自同日同表同欄，觀測單位是供應商加型號；只在固定單位換算後比較欄位標示容量，不比較效率、完整工況、供應狀態、公司成熟度或財務
normalization_method: reported_MW_multiply_by_1000_using_1MW_equals_1000kW
normalized_value: 1200
normalized_unit: kW
normalized_period_start: 2026-08-17
normalized_period_end: 2026-08-17
normalized_definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd_normalized_kw
-->

<!-- metric_comparison
comparison_id: M3
comparison_kind: aligned_metric
observation_id: M3-O2
claim_id: C26
entity: Delta RDF106CDT5192
metric: NVIDIA Marketplace Cooling Capacity at 4C ATD
reported_value: 1
value_kind: point
period_start: 2026-08-17
period_end: 2026-08-17
period_basis: point_in_time_nvidia_marketplace_capture
unit: MW
definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd
definition: NVIDIA Marketplace 同一欄 Cooling Capacity @ 4°C ATD 的 2026-08-17 來源顯示值；只表示捕捉日額定容量，不代表完整跨廠測試協定相同
evidence_ids: S21
comparability: normalized_comparable
comparability_reason: 五筆資料來自同日同表同欄，觀測單位是供應商加型號；只在固定單位換算後比較欄位標示容量，不比較效率、完整工況、供應狀態、公司成熟度或財務
normalization_method: reported_MW_multiply_by_1000_using_1MW_equals_1000kW
normalized_value: 1000
normalized_unit: kW
normalized_period_start: 2026-08-17
normalized_period_end: 2026-08-17
normalized_definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd_normalized_kw
-->

<!-- metric_comparison
comparison_id: M3
comparison_kind: aligned_metric
observation_id: M3-O3
claim_id: C26
entity: Delta CDU3000
metric: NVIDIA Marketplace Cooling Capacity at 4C ATD
reported_value: 2
value_kind: point
period_start: 2026-08-17
period_end: 2026-08-17
period_basis: point_in_time_nvidia_marketplace_capture
unit: MW
definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd
definition: NVIDIA Marketplace 同一欄 Cooling Capacity @ 4°C ATD 的 2026-08-17 來源顯示值；只表示捕捉日額定容量，不代表完整跨廠測試協定相同
evidence_ids: S21
comparability: normalized_comparable
comparability_reason: 五筆資料來自同日同表同欄，觀測單位是供應商加型號；只在固定單位換算後比較欄位標示容量，不比較效率、完整工況、供應狀態、公司成熟度或財務
normalization_method: reported_MW_multiply_by_1000_using_1MW_equals_1000kW
normalized_value: 2000
normalized_unit: kW
normalized_period_start: 2026-08-17
normalized_period_end: 2026-08-17
normalized_definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd_normalized_kw
-->

<!-- metric_comparison
comparison_id: M3
comparison_kind: aligned_metric
observation_id: M3-O4
claim_id: C26
entity: LITEON LC-LL-WCDU-6011(S)
metric: NVIDIA Marketplace Cooling Capacity at 4C ATD
reported_value: 380
value_kind: point
period_start: 2026-08-17
period_end: 2026-08-17
period_basis: point_in_time_nvidia_marketplace_capture
unit: kW
definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd
definition: NVIDIA Marketplace 同一欄 Cooling Capacity @ 4°C ATD 的 2026-08-17 來源顯示值；只表示捕捉日額定容量，不代表完整跨廠測試協定相同
evidence_ids: S21
comparability: normalized_comparable
comparability_reason: 五筆資料來自同日同表同欄，觀測單位是供應商加型號；只在固定單位換算後比較欄位標示容量，不比較效率、完整工況、供應狀態、公司成熟度或財務
normalization_method: identity_conversion_reported_kW_equals_normalized_kW
normalized_value: 380
normalized_unit: kW
normalized_period_start: 2026-08-17
normalized_period_end: 2026-08-17
normalized_definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd_normalized_kw
-->

<!-- metric_comparison
comparison_id: M3
comparison_kind: aligned_metric
observation_id: M3-O5
claim_id: C26
entity: LGE LGE
metric: NVIDIA Marketplace Cooling Capacity at 4C ATD
reported_value: 600
value_kind: point
period_start: 2026-08-17
period_end: 2026-08-17
period_basis: point_in_time_nvidia_marketplace_capture
unit: kW
definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd
definition: NVIDIA Marketplace 同一欄 Cooling Capacity @ 4°C ATD 的 2026-08-17 來源顯示值；只表示捕捉日額定容量，不代表完整跨廠測試協定相同
evidence_ids: S21
comparability: normalized_comparable
comparability_reason: 五筆資料來自同日同表同欄，觀測單位是供應商加型號；只在固定單位換算後比較欄位標示容量，不比較效率、完整工況、供應狀態、公司成熟度或財務
normalization_method: identity_conversion_reported_kW_equals_normalized_kW
normalized_value: 600
normalized_unit: kW
normalized_period_start: 2026-08-17
normalized_period_end: 2026-08-17
normalized_definition_key: nvidia_marketplace_cooling_capacity_at_4c_atd_normalized_kw
-->

## 額定容量只是操作包絡線的一個截面

OCP 的 2024 年 L-L CDU 方法補上 NVIDIA 動態清單沒有展開的「讀規格說明書」。它先提醒：
不同供應商因客製化與缺乏共同格式，可能用不同條件描述性能；因此建議把容量連同冷卻液、
FWS 進水溫度與流量、TCS／FWS 壓力及 ATD 一起報告。換句話說，`600kW` 不是一張總成績單，
而是設備在一組熱與水力條件下的工作點。

這也解釋了為什麼兩台都標 `600kW` 的 CDU，現場整合仍可能不同：一台可能需要較高流量或
設施壓力，另一台可能只支援特定冷卻液；若沒有相同條件與原始資料，就不能只看 kW 說兩者
完全等效。本文的 `M1`／`M2`／`M3` 仍只比較 NVIDIA 同日同欄的**標示值**，不把 OCP 方法倒填成
那些產品已實際採用的測試程序。

| 證據包要固定什麼 | 新手可以問的白話問題 | OCP 方法能支持到哪裡 | 還不能因此判定 |
|---|---|---|---|
| 熱條件 | 這個容量是在多大的兩側溫差與熱負載下量到？ | ATD、熱負載與流量要一起說明 | 效率、產品優劣或現場一定可達 |
| 水力條件 | 設施端與伺服器端各要多少流量與壓力？ | FWS／TCS 流量、壓力與壓頭是性能邊界 | 客戶機房一定有足夠泵送能力 |
| 冷卻液與材料 | 用哪一種液體，金屬、密封件與濾材能否長期共存？ | 冷卻液種類、材料相容性、腐蝕與流體分析要分開記錄 | 已完成多年現場壽命驗證 |
| 測試對象 | 測的是單一零件，還是整台 CDU 組裝完成後的系統？ | 元件層與完整系統層 qualification 是兩個層級 | 平台列名產品已走完同一套流程 |
| 機械與環境可靠度 | 承壓、運輸、振動、溫濕度變化時會不會漏或變形？ | 水壓、衝擊／振動、熱循環等測試應分列 | 通過單項就等於整機與場域驗收 |
| 文件與法規 | 測試版本、原始資料、限制及安全文件是否可回查？ | 方法要求一般測試報告與 safety／EMC／材料文件 | 已取得訂單、部署或收入 |

這張表是**判讀框架，不是認證名單**。S9 是 OCP 提出的通用方法；沒有任何一頁證明 AVC、
Delta、LITEON 或 LGE 依這份 Revision 1.0 完成全部測試。因此研究中心只把 C10／C12 的方法
事實、C13 的資料契約與 C11／C14 的分層推論接在容量欄後面，不刷新 C9 的公司／平台證據時鐘，
也不改變「財務證據仍缺」的結論。

## 一個 kW 要同時讀三張性能圖與一張量測身分證

**先看熱能不能搬走。** OCP 的熱性能圖不是只放一個最大 kW，而是在指定 FWS／TCS 流量與
設施進水溫度下，把 ATD 對應到可支撐的熱負載。讀者可以把它想成「熱交換器在這組溫差與
流量下，能把多少熱從伺服器側交給設施側」。換一種流體、進水溫度或流量，工作點就可能移動；
所以不同型號若只報最大容量、沒有同一組曲線，仍不能說現場表現完全等效。

**再看二次側推不推得動。** TCS 壓頭曲線回答 CDU 泵浦在不同流量下還能提供多少壓力能力；
現場的管路、快速接頭、分流器與冷板則會形成壓降。只有泵浦能力和整條二次水路阻力在目標流量
相交到可接受的工作點，冷卻液才真的能送到各支路。名牌 kW 不會自動告訴讀者這個交點在哪裡，
也不會說明一台泵浦失效後的備援工作點。

**最後看設施端供不供得上。** FWS 阻抗曲線回答設施水流過 CDU 一次側需要付出多少壓差；
機房則必須供應相符的水溫、流量與壓力。這一關和 TCS 壓頭方向不同：前者在檢查設備向設施
要求多少水力條件，後者在檢查 CDU 能向伺服器迴路提供多少泵送能力。把兩張 PQ 曲線混成一張，
就會看不出瓶頸是在機房一次側、CDU 泵浦，還是伺服器二次側。

| 要看的成績單 | 橫軸與縱軸在回答什麼 | 能支持的問題 | 還不能因此判定 |
|---|---|---|---|
| 熱性能曲線 | 在指定 FWS／TCS 流量與進水溫度下，ATD 對應多少熱負載 | 這組熱條件下可支撐的容量工作點 | 兩台不同條件的 CDU 完全等效、效率較高或已通過客戶驗收 |
| TCS 壓頭 PQ 曲線 | CDU 二次側在不同流量下可提供多少壓頭 | 泵浦能否克服伺服器側管路、接頭、分流器與冷板阻力 | 備援切換一定成功、每個支路都有足夠流量或長期可靠 |
| FWS 阻抗 PQ 曲線 | 設施水通過 CDU 一次側在不同流量下形成多少壓差 | 機房是否可能供應設備要求的溫度、流量與壓力 | 具名場域已完成改造、調試或可在所有季節達到名牌容量 |
| 量測身分證 | 哪台設備、哪一側／位置、量測類型、單位、時間與讀值品質 | 即時資料是否能對到正確物件、位置與時間，並排除明示的不健康讀值 | 感測器已校正、量測不確定度合格、曲線已重現或產品已通過資格驗證 |

三張曲線說明**性能條件**，量測身分證說明**現場數字如何被解讀**。NVIDIA DSX 契約讓同一台
CDU 的一次側入口、一次側出口、二次側供水與二次側回水可以用相同設備 ID、不同 `processArea`
區分；數值另帶工程單位、時間戳與品質旗標。這避免把 `27` 誤當成不同位置、不同單位或過期的
讀值，卻不會自動證明感測器校正、穩態條件或熱平衡正確。

控制資料還要再分成三類：感測值描述現況，設定值描述目標，動作請求要求系統改變狀態。
NVIDIA 明示外部設定值與隔離請求要先經 BMS 的最小／最大值、變化速率與失聯回退等安全限制；
因此「資料已送到」和「設備已安全執行」是兩個證據節點。研究中心把完整階梯依序讀成：

1. 名牌容量與平台欄位先形成待核對主張。
2. 三張性能圖固定熱與水力工作點。
3. 量測身分證讓場域讀值能對到正確設備、位置與時間。
4. 校正、穩態、故障切換與整體試運轉再驗證系統可重現。
5. 客戶驗收、部署分母與公司財務最後才回答商業結果。

這個順序是證據階梯，不是供應鏈或重要性排序。S9 沒有證明 NVIDIA 型號採用同一套 OCP
曲線，S10 也沒有證明每個場域都發布全部點位；兩份資料只能共同說明，容量與即時資料要怎麼
被問對問題，不能替任何供應商補上產品通過、客戶部署、訂單或收入。

## 500 GPM 不是 2MW：先把流量、迴路溫升與 3°C ATD 拆開

OCP 的 STULZ Deschutes 產品頁把 `2MW @ 3°C ATD`、`500 GPM（1890 LPM）`、`80 PSI`
與 `N+1` 泵浦並列。這些數字很適合當讀規格的練習，因為它們分屬四種量綱；把它們排在同一列，
不代表任何兩個可以直接畫等號。

| Headline | 它量的是什麼 | 正確的下一問 | 不能直接改寫成什麼 |
|---|---|---|---|
| 2MW @ 3°C ATD | 指定 approach 條件下的熱負載主張 | 流體、兩側流量與溫度、reference plane、穩態時窗及不確定度是什麼？ | 任何現場都可交付 2MW、設備效率或公司收入 |
| 500 GPM（1890 LPM） | 單位時間通過的體積流量 | 是 FWS 還是 TCS、哪個位置、使用哪種流體、與 2MW 是否同時量測？ | 500 GPM 就等於 2MW，或流量越大產品越好 |
| 3°C ATD | `TCS 供水溫度 − FWS 供水溫度` | 兩個感測器的位置、校正與當時熱負載為何？ | TCS 回水減供水的迴路溫升 |
| 80 PSI available pressure | 頁面並列的 CDU 水力能力 headline | 這個壓力對應哪一側、哪個流量？完整 PQ 曲線、整條 TCS 阻力與單泵失效工作點在哪裡？ | 散熱容量、效率或所有支路實際壓差 |
| N+1 泵浦 | 正常需求 N 組之外多一組備援的架構 | 故障切換後剩餘流量、壓頭、熱負載與切換時間是否通過？ | 拔掉一泵後仍必然維持全部 headline |

### 用熱平衡做一次條件式量綱核對

ASHRAE 把水側顯熱寫成 `q = ṁ × cp × ΔT_loop`：`q` 是熱功率，`ṁ` 是質量流量，`cp`
是流體比熱，`ΔT_loop` 是**同一迴路**跨設備的溫升或溫降。為了示範這條式子怎麼抓出錯讀，
先把假設寫在算式前面：假設產品頁四捨五入後的 1890 LPM 就是承載全部 2MW 的同一迴路流量、
系統已達穩態、流體採 ASHRAE standard-water 條件 `ρ=1000 kg/m³`、`cp=4.18 kJ/(kg·K)`，
且暫時不計熱損失與量測誤差。那麼：

1. `1890 LPM ÷ 60 = 31.5 L/s`；在上述密度假設下等於 `31.5 kg/s`。
2. `ΔT_loop = 2000 kW ÷ (31.5 kg/s × 4.18 kJ/(kg·K)) = 15.19 K`。

Python Decimal 與 awk 兩條獨立算術路徑都得到 `15.1894888737 K`，本文只顯示到 `15.19 K`。
這個結果的用途不是替產品補規格，而是證明 **15.19 K 的迴路溫升與 3°C ATD 回答不同問題**。
前者在同一水路看回水與供水；後者在 CDU 熱交換器兩側看 TCS 供水與 FWS 供水。即使兩者同時
成立，也不應相等，更不能把其中一個當成另一個的換算式。

這不是統計估計：來源只有一個產品 headline 工作點，沒有 rack、CDU 或場域樣本，因此沒有
sampling SE 或 t 值。兩路算術一致只排除手算錯誤，沒有消除更重要的模型不確定性：S19 沒有
明示 1890 LPM 與 2MW 是否屬同一 reference plane／同一時刻，也未固定實際流體與物性、兩側
流量、熱損失、支路分配、感測器誤差、part-load、污堵或 N+1 切換後工作點。若實際使用 PG、
不同溫度下的水，或頁面流量是另一側 headline，就必須改用相應的密度、比熱與量測位置重算。

### 多空小作文先共用同一張熱工護照

**偏多敘事**可以是：若客戶要求單機在高熱負載、受限流量與高壓頭下工作，熱交換器、泵浦、
變頻驅動、過濾、感測、備援與整合驗證的內容可能增加，具備完整設計與服務能力的供應商可能
承接更多價值。但這仍要看到具名 BOM、qualification、量產台數、客戶驗收與收入／毛利，不能
只把資料中心 MW 除以 2MW 就當成 CDU 訂單數。

**偏空敘事**可以是：2MW 只是指定條件下的 headline；場域水溫、流體、PQ 交點、部分負載、
污堵裕量與故障備援都可能讓可交付工作點下移。另一方面，更大的迴路溫升、較低阻力冷板、共享
CDU 或系統控制也可能降低所需設備數。這些同樣不能靠想像定案，仍要回到同一份資料。

多空共同裁決的最小熱工護照應固定：**設備／韌體版本、流體與物性、FWS／TCS 四個供回水
溫度、兩側流量、兩側壓差或 PQ 曲線、熱負載 reference plane、ATD、迴路 ΔT、泵浦電力、
N+1 狀態、穩態時窗、感測器校正與不確定度、污堵／過濾狀態、測試通過／失敗及 site
acceptance**。資料不齊時，研究結論只能停在「可做條件式量綱核對」，不能升成產品排名、
設備台數、供應商訂單或財務預測。

## 同樣寫 kW，水基、PG25 與 PG55 仍是三條證據分支

**先辨識名牌數字使用哪一種流體。** 冷卻液不是規格表最後一行的耗材備註，而是熱性能、
水力條件、材料與維護共同使用的測試版本。OCP 2022 年把 treated water 與 propylene glycol
分成兩份指引；丙二醇文件又分 PG25 與 PG55。三者都可用在單相冷板 TCS 的研究問題，卻不是
三個可直接互換的名稱。若兩台設備都寫 `600kW @ 4°C ATD`，但沒有說明實際流體與配方，讀者
還不能確定兩個工作點是否使用同一把尺。

**再把共同責任與流體專屬欄位分開。** 兩份 OCP 指引都要求流體、接液材料、接頭、溫度、
壓力、過濾、啟動樣本與後續紀錄彼此相容；這是共同骨架。專屬欄位則不能混用：水基路徑要
管理 TSS、TDS、導電度、硬度與微生物等水處理狀態，PG 路徑要另固定丙二醇濃度、凝固點、
儲備鹼度與配方相關分析。共同骨架回答「每條迴路都要管理什麼責任」，專屬欄位回答「這條
流體實際要量什麼」。

| 查核位置 | 水基路徑要保留什麼 | PG25／PG55 路徑要保留什麼 | 最容易出現的錯讀 |
|---|---|---|---|
| 流體身分 | 水源、處理方案、初始水質與添加物 | 商品／配方版本、丙二醇體積濃度、抑制劑與稀釋水 | 只寫「water」或「glycol」，沒有版本與濃度 |
| 防凍邊界 | S12 沒有提供 PG 濃度－凝固點表，不能借用 | PG25 為 24.5–29.5 vol%、凝固點 9–15°F（−13 至 −9°C）；PG55 為 53.0–57.5 vol%、−37 至 −51°F（−38 至 −46°C） | 把 `25`／`55` 當成設備容量或所有商品的固定單點 |
| 微生物控制 | 以填充／運轉微生物量、處理方案與趨勢管理 | S11 只在 glycol 濃度維持高於 25 vol% 時稱流體具抑菌性 | 把「biostatic」誤寫成無菌，或推成永遠不需監測 |
| 腐蝕與材料 | 水化學、金屬離子、完整接液材料與變更重審 | 針對迴路金屬的緩蝕配方、修訂後 ASTM D8040 腐蝕試驗、溶解金屬與材料變更重審 | 看到一種金屬合格，就外推所有密封、接頭與塗層 |
| 啟動與換液 | 清潔、沖洗、合格填充、代表樣本與 treatment plan | 新迴路先以選定 PG 流體循環帶出殘留後排放，再正式填充、留樣；既有迴路換液另核對相容性 | 把一次壓測／漏測當成流體 commissioning 完成 |
| 容量與水力 | 用實際水基配方重建熱性能與兩側 PQ 工作點 | 用實際 PG 配方與濃度重建同一組曲線 | 把另一種流體的 kW、流量或壓差直接貼到本配方 |

表中的 PG 濃度與凝固點保留 **2022 年 S11 的歷史範圍**，不是現行全部產品的門檻，也不是供應商績效樣本；因此沒有抽樣 `n`、
sampling SE 或 t 值，也不能據此排列熱效率、泵功、成本與壽命。S11 沒有提供黏度、比熱或
跨流體容量比較，S12 也沒有宣稱 treated water 必然優於 PG。研究中心只量到「兩套文件的
證據欄位不同」，沒有量到「哪一種流體在所有場域更好」。

2026 年新版 S36 的 Table 1 明示其中數值是代表值，不應當成規格使用。本表不把新版數字覆蓋
舊版；實際採購仍須固定文件版本、商品配方與專案驗收條件。[C45]

**最後才問 kW 能不能搬過去。** S9 的三張性能圖提供一個簡單閘門：先在熱性能圖固定流體、
兩側流量、進水溫度與 ATD，再用 TCS 壓頭圖確認二次側推得動，用 FWS 阻抗圖確認設施端供得上。
只要流體或配方版本改變，就要以該版本重新核對這三張圖；不能拿水基的化學合格表替 PG 熱性能
背書，也不能拿 PG 凝固點合格替水基場域的材料、污染與泵送條件背書。

給初學者的最短讀法是依序問四句：**流體是什麼版本？容量曲線是否真的使用這個版本？所有
接液材料與啟動程序是否對應同一版本？換件、補液與長期監測後，這個版本是否仍成立？** 四句
都能由具名資料回答，容量才從名牌值前進到可重現的工作點；再往後仍要另看場域驗收、部署分母
與公司收入。OCP 現行工作頁還列著 2024 water draft 與 2025 updated PG draft，表示版本地圖
仍在演進；草案名稱只能成為監測入口，不能回頭改寫 2022 accepted documents 或替產品補證。

## 為什麼值得持續追蹤

市場現在不只問「有沒有液冷產品」，還問產品走到哪一關。NVIDIA 清單讓不同供應商的容量與
原始供應標籤出現在同一個查核框架；LG 的驗證公告、Daikin／Delta 的合作範圍，以及
Daikin／NTT DATA 的概念驗證，則提醒讀者：產業價值不只在一台設備的 kW，還包括設施端冷卻、
伺服器端冷卻、控制整合與長期運作。研究中心因此沿著五關追蹤，不做單純的容量排行榜。

## 從規格到收入要過五關

先判斷眼前資料在回答哪一問，再看它還缺什麼。容量、準備進度與商業結果是不同的尺，不能
把前一關的數字直接帶到下一關。

| 先問哪一關 | 這一關能回答什麼 | 本輪已有的公開證據 | 仍然缺什麼 |
|---|---|---|---|
| 1. 容量規格 | 設備在指定熱與水力條件下設計可帶走多少熱 | NVIDIA 同日同欄的三筆容量，對應 M1；OCP 方法把容量拆成熱性能、TCS 壓頭與 FWS 阻抗三張曲線，NVIDIA DSX 再示範讀值需要設備／位置、單位、時間與品質上下文 | 各型號實際採用的共同測試程序、完整操作包絡線、感測器校正／不確定度、穩態原始資料與 pass／fail |
| 2. 元件、整機與平台測試 | 零件與完整 CDU 是否通過性能、承壓、材料及環境可靠度測試，產品是否被平台列出 | OCP 提出元件層／系統層及多類可靠度方法；NVIDIA 列出 AVC、Delta、LITEON；LG 另稱 600kW 設備通過超過 100 項條件 | 哪些具名型號依哪一版方法通過、完整門檻與 pass／fail，以及各產品是否走相同流程 |
| 3. 供應準備 | 平台在捕捉日給產品哪一個原始供應標籤 | Delta 為 MP Ready；AVC、LITEON 為 Sample Ready | 標籤對應的產能、良率、庫存、交期與客戶承諾；LG 當時沒有可重現狀態 |
| 4. 場域整合與客戶部署 | 系統是否在接近真實或真實場域運作，並走向驗收 | Daikin／Delta 規劃 100 至 3000kW 產品範圍；Daikin／NTT DATA 概念驗證預計至 2027 年 3 月 | 節電、成本、可用率、商用接受度，以及具名客戶是否完成驗收 |
| 5. 公司收入 | 產品是否帶來訂單、收入、毛利與現金流 | 台達管理層表示 2025 年液冷產品約占合併營收 10%，但只到公司產品族分子 | 三家公司把具名 CDU 接到客戶驗收、數量、實際收入、產品毛利與現金流；台達另需拆開 L2A／L2L 與型號 |

只有第一關的 `M1` 容量完成「換成相同單位後可比」判定。平台的兩種供應標籤沒有公開的共同
量產率或財務定義，因此本文不把它們換算成成熟度分數。第五關現在多了一筆台達公司的產品族
占比，卻仍沒有三家公司同產品、同期間、同會計定義的數字，所以不能比較誰更接近收入。

## 財務分母階梯：10% 已經比部門代理更近，但還不是那台 CDU

讀液冷財務揭露，最重要的不是先問「數字大不大」，而是先問**這個分子究竟裝了什麼**。
本輪把三種常被混在一起的數字拆開：

| 財務層級 | 分子與分母 | 本輪證據到哪裡 | 不能跨過的界線 |
|---|---|---|---|
| 1. 公司液冷產品族 | 所有 liquid-cooling products ÷ 同期間合併營收 | 台達管理層表示 2025 年約 10%，並預期 2026 年超過 12% | `約 10%` 沒有底層金額與四捨五入規則；`超過 12%` 是預期，不是已實現結果；兩者都沒有拆成 L2A、L2L 或 CDU |
| 2. 廣泛部門代理 | 含有液冷的整個事業部 ÷ 合併營收 | 台達申報附件仍以電源及零組件、基礎設施等部門呈現；光寶雲端及物聯網與奇鋐營運／地域部門範圍也都比液冷大 | 不能把整個部門都算成液冷，也不能拿三種不同部門定義互排 |
| 3. 具名型號橋接 | 某一 CDU 的客戶驗收、數量、收入與毛利 ÷ 對齊的公司分母 | 尚未完成 | 台達的 10% 不能分配給 RDF106CDT5192；AVC 與 LITEON 的平台型號也沒有公司財務分子 |

這裡的 10% 是**單一發行人對公司全集合的近似陳述**，不是從樣本估計母體；來源沒有提供底層
產品收入、四捨五入規則或跨期重述，因此沒有可計算的 sampling SE／t，也不宜反推一個看似
精確的金額。2026 年「超過 12%」更只能放在管理層預期欄，不能先寫進實績。

### 為什麼同一句「液冷」仍可能裝了不同產品

法說提問先談 L2A，管理層回答時使用較廣的 `liquid-cooling products`，並表示 L2A 的生命週期
可能比市場預期長、公司同時觀察 L2L。這個回答說明產品族可能跨越架構與零組件，卻沒有給出
各分支占比。研究中心因此保留原詞，不把 10% 偷換成「L2L CDU 占比」，也不把 NVIDIA 上的
1MW 型號當成這個分子的全部。

### DDP 改變報表呈現，不等於產品毛利變好

台達在同場說明，第一季部分液冷產品採 DDP 銷售，使報表毛利率看起來較高，但對淨利沒有影響。
ICC 對 DDP 的定義重點是賣方負責送達約定目的地、進口清關並承擔相關成本與風險；它描述的是
交貨責任，不是產品經濟性。若只看到「毛利率較高」就推論液冷售價、成本結構或產品毛利改善，
會把交易條件造成的報表呈現和真正的單位經濟混在一起。下一份有用的證據應直接給出同產品、
同期間的收入、成本或毛利，而不是再次只給公司整體毛利率。

## 什麼情況會讓容量排行榜失真

- **相同 kW 可能落在不同操作包絡線**：客戶必須確認現場 FWS／TCS 的溫度、流量、壓力與冷卻液能否落入設備條件；只知道額定容量，還不知道泵浦負擔、材料相容性或故障時可用能力。
- **把流量、ATD 與迴路溫升當成同一個數字**：GPM 只描述體積流量，ATD 比較 TCS 與 FWS 供水，迴路 ΔT 則比較同一側供回水；少了流體物性與量測位置，就不能由任一 headline 反推出其餘數字。
- **客戶可能要的是模組化與維修能力**：客戶可能依機櫃或整排配置採多台設備，而不是選單台最大容量；泵浦備援、占地、隔離、維修時間與服務網路都可能更重要。
- **平台通過測試不保證快速轉單**：LG 已公告超過 100 項驗證，但公告沒有同欄容量定義、平台供應狀態、客戶或訂單；這不是否定驗證，而是說不同來源的欄位不能互相代填。
- **價值可能落在整套控制與設施端**：Daikin／NTT DATA 正驗證空調、冰水主機與液冷的整合控制。若節能與可靠度主要來自控制軟體或設施端設備，只看 CDU 容量會錯估價值分配。
- **合作範圍不等於已完成產品**：Daikin／Delta 規劃的 100 至 3000kW 是合作備忘錄中的產品範圍，不能拿來覆蓋 NVIDIA 對 Delta 單一型號的 1MW 額定值，也不能當成未來收入預測。

## 來源與證據邊界

- [S1：NVIDIA Marketplace DSX Infrastructure 動態清單](https://marketplace.nvidia.com/en-us/enterprise/dsx-infrastructure/)（2026-08-02 capture；頁面沒有不可變版本，後續須另留新 capture）。
- [S2：LG 600kW CDU NVIDIA validation 公告](https://www.lg.com/global/newsroom/news/eco-solution/lg-electronics-earns-nvidia-ai-factory-validation-for-its-600kw-coolant-distribution-unit/)（官網日期 2026-07-27）。
- [S3：Daikin／Delta 下一代資料中心冷卻 MOU](https://www.daikin.com/press/2026/20260511)（2026-05-11）。
- [S4：Daikin／NTT DATA 冷卻最佳化 PoC](https://www.daikin.com/press/2026/20260706)（2026-07-06）。
- [S5：公開資訊觀測站持續更新入口](https://mops.twse.com.tw/mops/web/index)。
- [S6：AVC 官方首頁的 Asia Vital Components／TSE 3017 映射](https://www.avc.co/en-us/)。
- [S7：Daikin 2026 新聞稿索引](https://www.daikin.com/press/2026)。
- [S8：NVIDIA Marketplace DSX Infrastructure 動態清單](https://marketplace.nvidia.com/en-us/enterprise/dsx-infrastructure/)（2026-08-09 capture；LGE 已有可定位 600kW 列項，供應狀態欄空白）。
- [S9：OCP《Liquid to Liquid CDU Test Methodology and Performance Rating》Revision 1.0](https://www.opencompute.org/documents/ocp-wp-l-lcdu-test-methodology-performance-rating-r1-pdf)（元件／整機 qualification、性能條件與可靠度測試的建議方法；不是產品認證名單）。
- [S10：NVIDIA DSX Exchange BMS Integration Companion Guide](https://docs.nvidia.com/dsx-exchange/bms-integration)（2026-08-12 capture；CDU 點位、位置／單位／時間／品質上下文與 BMS guardrails 的資料契約；不是產品性能或場域驗收結果）。
- [S11：OCP《Guidelines for Using Propylene Glycol-Based Heat Transfer Fluids》](https://www.opencompute.org/documents/guidelines-for-using-propylene-glycol-based-heat-transfer-fluids-in-single-phase-cold-plate-based-liquid-cooled-racks-final-pdf)（2022-10-03；PG25／PG55 配方、腐蝕、啟動與維護指引；不是跨流體性能排名）。
- [S12：OCP《Guidelines for Using Water-Based Transfer Fluids》](https://www.opencompute.org/documents/guidelines-for-using-water-based-transfer-fluids-in-single-phase-cold-plate-based-liquid-cooled-racks-final-pdf)（2022-10-03；水基 TCS 的水質、啟動與維護指引；門檻不能套到 PG）。
- [S13：OCP Cold Plate Sub-Project 工作頁](https://www.opencompute.org/wiki/Cooling_Environments/Cold_Plate)（2026-08-14 capture；現行 coolant workstream、draft 與 accepted contribution 版本地圖；不是草案已發布證明）。
- [S14：台達 2026Q2 法說逐字稿](https://filecenter.deltaww.com/IR/download/calendar/2Q26_Transcript.pdf)（2026-07-30；公司液冷產品族占比、事業成長與 DDP 回答；英文稿僅供參考、中文原音為準）。
- [S15：台達 115 年第二季合併財務報告](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=2308&filename=202602_2308_AI1.pdf)（部門仍大於液冷產品族，沒有具名 CDU 分子）。
- [S16：光寶科 115 年第二季合併財務報告](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=2301&filename=202602_2301_AI1.pdf)（雲端及物聯網涵蓋多種業務，不能直接當液冷收入）。
- [S17：奇鋐 115 年第二季合併財務報告](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=3017&filename=202602_3017_AI1.pdf)（部門按營運／地域性質呈現，沒有具名 CDU 分子）。
- [S18：ICC Incoterms DDP 定義](https://library.iccwbo.org/clp/clp-incoterms.htm)（2026-08-14 capture；說明交貨、清關、成本與風險責任，不是產品毛利定義）。
- [S19：OCP STULZ Deschutes CDU 產品頁](https://www.opencompute.org/products/734/stulz-deschutes-cdu-cybercool-liquid-cooling-distribution-unit)（2026-08-14 capture；並列 2MW @ 3°C ATD、500 GPM、80 PSI 與 N+1，沒有完整可重現測試包）。
- [S20：ASHRAE Chapter 13 Hydronic Heating and Cooling](https://handbook.ashrae.org/Handbooks/S20/SI/s20_ch13/s20_ch13_si.aspx)（2026-08-14 capture；水側熱平衡、standard-water 物性與管路攜熱能力的一般方法，不是具名 CDU 測試結果）。
- [S21：NVIDIA Marketplace DSX Infrastructure 動態清單](https://marketplace.nvidia.com/en-us/enterprise/dsx-infrastructure/)（2026-08-17 capture；新增 Delta CDU3000 2MW／3200LPM 列項，供應狀態空白；舊快照不覆寫）。
- [S22：NVIDIA Marketplace CDU schema／status capture](https://marketplace.nvidia.com/en-us/enterprise/dsx-infrastructure/)（2026-08-24 live DOM；category denominator 28、第一頁逐列捕捉 15 筆且皆顯示 NVIDIA Product Qualified；新版不再顯示舊流量／Supply Chain Status，未捕捉第二頁個別狀態）。
- [S23：TWSE 上市公司重大訊息日端點](https://openapi.twse.com.tw/v1/opendata/t187ap04_L)（2026-09-04 capture；光寶 9 月 3 日董事會決議對 DCX 投資 1.76 億美元、交割後持股約 25%；動態端點不證明交易已交割）。
- [S24：光寶投資 DCX 公司公告](https://www.liteon.com/en/news/press-center/content/liteon-dcx-liquid-cooling-systems-strategic-investment-2026)（2026-09-03；產品與共同開發／擴產／市場推廣範圍，以及三家前十大 operator／75 國的公司陳述；operator、型號、台數與財務均未揭露）。

**可證實：** 各自快照中同日同欄的容量、平台原始供應標籤、8 月 17 日新出現的 Delta CDU3000 列項、LG 自述驗證、合作備忘錄範圍與概念驗證時程；OCP 文件另可證實其建議的性能報告欄位、可靠度測試類別及 Deschutes 產品頁的 headline。ASHRAE 可證實水側熱平衡的一般關係；它與 OCP 的 ATD 定義也足以證實「迴路溫升」和「兩側供水 approach」是兩個位置不同的溫差。台達管理層也確實做出「2025 年液冷產品約占合併營收 10%、2026 年預期超過 12%」的陳述，但前者是近似產品族占比，後者是預期。光寶已公告擬以 1.76 億美元取得 DCX 約 25% 股權與雙方整合計畫；這證實的是交易安排與公司陳述，不是已交割或已實現財務。

**待驗證：** 平台狀態的精確判準、具名客戶、部署數、訂單、具名 CDU 收入、產品毛利、
現金流與實際節能結果。15.19 K 只是標準水與同一穩態 reference plane 假設下的條件式算術，
不是 Deschutes 實測、3°C ATD 的另一種寫法或設備效率。台達產品族占比不能分配給單一
L2A／L2L 或 RDF106CDT5192；OCP 方法也不能證明某一具名產品已完成相同測試。合作名單、
平台列名、額定 kW、headline 流量／壓力或廣泛部門數字都不得替代這些產品與公司層級證據。
光寶／DCX 還要等待交割完成、共同產品 ID、具名 operator／場域驗收，以及可對回 2301 的
出貨與財務分子；持股比例不能替這些欄位代填答案。

## 8 月 9 日複核：LG 進入清單，但供應階段仍空白

- `T1` 預先登錄的觸發條件已命中：LGE 從公司公告中的驗證資訊，前進到 NVIDIA 清單可定位的
  600kW／850LPM 列項；但原始供應狀態欄仍空白，不能代填成 `Sample Ready` 或 `MP Ready`。
- AVC、Delta、LITEON 的原列型號、容量與供應狀態未變；`M1` 保留 2026 年 8 月 2 日三筆歷史
  快照，`M2` 另存 8 月 9 日四筆同欄觀測。
- 新證據只把 LGE 推到「平台列名／validation」；客戶部署、訂單、量產、收入與獲利仍沒有
  可重算證據。下一輪改由 `T4` 追蹤原始欄位變化。

## 8 月 12 日方法補強：三張性能圖與量測身分證補上 kW 背後的問題

- 本輪後來找到的 S9 發布於 2024 年；它把容量拆成熱性能、TCS 壓頭與 FWS 阻抗三張圖，
  也把元件、整機、水壓、材料、運輸與環境可靠度分開。這補的是讀法，不是 2026 年產品新進展。
- S10 是 8 月 12 日捕捉的現行 NVIDIA 資料契約：它要求 CDU 讀值帶設備／位置、工程單位、
  timestamp 與 quality，並把感測、設定值、動作請求及 BMS guardrails 分開。資料可以被正確
  交換，仍不表示感測器已校正、三張性能圖已重現或場域已通過驗收。
- S9 早於現有公司與平台證據；S10 雖是本日捕捉的現行頁面，卻只定義資料交換，沒有指向
  任何 NVIDIA 列名產品的 pass／fail。本輪新增內容也沒有追加到 C9 主命題；因此保留 `last_reviewed_at: 2026-08-09`、
  `review_due: 2026-08-14` 與 C9，不用周邊方法或資料契約假刷新證據時鐘。
- 後續若平台公開同型號、同版本、同測試條件的原始資料與結果，才可把 C10 的通用方法推進
  到特定產品；在那之前，C11／C14 只是避免把 kW 或即時資料當總分的分層框架。

## 8 月 14 日方法補強：先固定流體分支，再談容量可比

- 本輪以 2022 年同日發布的 S11／S12 拆開丙二醇基與水基 TCS；兩份文件有共同的材料、啟動、
  監測與變更責任，卻使用不同流體身分、化學與維護欄位。PG25／PG55 的濃度與凝固點是規格
  範圍，不是抽樣績效，也沒有跨流體熱效率、泵功、成本或壽命比較可供外推。
- S9 已要求容量帶著冷卻液與三張熱／水力曲線；S11／S12 進一步證明「冷卻液」不能只留一個
  泛稱。C18 因此新增流體版本閘門，但仍是方法推論；S1／S8 沒有具名產品的跨流體曲線與場域
  驗收，C19 保持待驗證。
- S13 是 2026-08-14 的現行工作頁，支持的是 workstream 與 draft／accepted 版本地圖；本文未
  讀取 Google Drive 草案內容，也不把 draft 名稱改寫成正式規格或產品採用。
- S11／S12 發布於 C9 主命題之前，S13 雖是本日 living capture，卻只支持新 C17 並作 T7 的
  版本監測入口；三者都沒有追加到 C9。故這次方法補強當時不刷新 `last_reviewed_at`、
  `base_confidence` 與公司／平台結論；後續的 Q2 財務監測再另行留下新期限。

## 8 月 14 日方法補強：把 2MW、500 GPM 與 3°C ATD 放回正確位置

- S19 是一個 OCP 動態產品頁工作點，S9 是 OCP 通用 CDU 測試方法；兩者保守合併只算一條
  OCP 消息鏈。S20 的 ASHRAE 水側熱平衡是第二條獨立方法鏈。N=2 條消息鏈不是兩台 CDU、
  兩座場域或全產業樣本，也不增加 comparison ledger。
- C25 的 `15.19 K` 只在「1890 LPM 與 2MW 同屬一條穩態 standard-water 迴路」的明示假設下
  成立。Python Decimal 與 awk 重算一致，只有算術誤差檢查功能；沒有 sampling SE／t，且流體、
  reference plane、熱損失、感測器、部分負載、污堵與備援造成的工程不確定性仍未量化。
- 本輪提前核對 `T6`，只新增一個可讀的 headline 工作點與量綱橋；沒有具名型號的三張版本化
  曲線、四個溫度、校正／不確定度、穩態原始資料、故障切換與 site pass／fail，因此未完整命中
  trigger。`T6` 保持 active，immutable fields 與 2026-08-31 `next_check` 不變。
- 新證據沒有追加到 C21 的公司財務主命題，也沒有改變 NVIDIA 四個原型號的捕捉狀態；因此
  保留 `last_reviewed_at: 2026-08-14`、`review_due: 2026-08-16` 與 `base_confidence: medium`，
  不用熱工教材再刷新一次主命題時鐘。

## 8 月 14 日監測複核：先有公司液冷分子，仍沒有具名 CDU 橋接

- 本輪依 `T2` 預先登錄範圍，用同一 MOPS 索引查 2301、2308、3017 的 115 年 Q2 中文合併
  財報；明示母體 N=3、命中 3、缺件 0，並逐頁核對各自部門資訊。這是指定公司母體的精確
  census，不是抽樣估計，因此沒有 sampling SE／t；它也不代表全 121 檔、所有 IR 附件或
  液冷相關公司都已掃完。
- 新支持來自 S14：台達管理層把 aggregate liquid-cooling products 連到 2025 年約 10% 的
  公司營收分子，並給出 2026 年超過 12% 的預期。這讓「公司液冷產品族」前進到直接財務
  歸因，但 10% 沒有底層金額與產品拆分，12% 以上也尚未成為實績。
- S15–S17 的正式財報仍停在廣泛部門：台達同一液冷敘事可能跨電源及零組件與基礎設施，
  光寶雲端及物聯網涵蓋多類產品，奇鋐則依營運／地域性質呈現。三份附件都沒有把 NVIDIA
  平台上的具名 CDU 接到客戶驗收、數量、收入與毛利。
- `T2` 因出現新支持而退役，但原 trigger 沒有完整命中；`T8` 接續追公司產品族到具名型號的
  最後一段橋。這批新證據把文章核心從 C9 的單次平台列名進展，推進為 C21 的「產品族分子、
  廣泛部門代理、具名型號橋接」三層主命題；C9 仍保留為歷史有效 claim，不被覆寫。因此
  `last_reviewed_at` 更新為 2026-08-14、`review_due` 取所有 active monitor 最早的 T4
  2026-08-16，`base_confidence` 維持 medium；這次時鐘刷新由 S14–S17 的新主命題證據承擔，
  不是用 DDP 名詞或周邊方法假刷新。

## 8 月 17 日監測複核：Delta 多一個型號，不等於多一段收入

- `T4` 的型號變化 trigger 命中：S21 可定位 Delta CDU3000 的 2MW、3200LPM、validation
  types 與空白供應狀態；AVC、Delta 原型號、LITEON、LGE 四列的本文追蹤欄位未變。
- `M3` 以「供應商＋型號」保存五筆容量，讓同一家公司可以同時有 1MW 與 2MW 兩個產品；
  它不把兩筆加總成公司容量、不判斷哪個型號較成熟，也不把空白狀態補成量產。
- 新證據只增加平台產品集合與測試類別的可見度，沒有命中 `T8` 所需的客戶驗收、數量、
  具名型號收入或產品毛利。因此 C21 主命題、`last_reviewed_at`、`review_due` 與
  `base_confidence` 均不刷新；下一次 T4 實際檢查日由 append-only monitor review 帳本排程。

## 8 月 24 日監測複核：平台改了考卷欄位，不能硬接舊成績

- 目前 CDU category 顯示 28 個 items；本輪成功逐列捕捉第一頁 15 筆，這 15 筆的
  `Validation Status` 全為 `NVIDIA Product Qualified`。未捕捉的另外 13 筆不外推個別狀態，
  因此不能寫成「28 筆全數 qualified」。[S22]
- AVC、Delta、LITEON 與 LGE 的追蹤型號仍可定位，LGE model 顯示為 `LCD060`；但新版頁面不再
  顯示舊版的流量與 `Supply Chain Status`，改以 `Wetted Materials Compatibility` 與
  `Validation Status` 呈現。這命中 T4 的 schema／status trigger。[S21][S22]
- 新手最重要的讀法是：`Product Qualified` 回答平台資格，`Sample Ready／MP Ready` 原本回答供應
  階段；沒有 NVIDIA 的版本遷移規則，就不能說前者「高於」或「等於」後者。研究中心保留兩份快照，
  不覆寫歷史，也不把資格標籤推成客戶驗收、量產、收入或毛利。[S21][S22]
- C21 的公司產品族、廣泛部門與具名 CDU 財務橋接沒有新證據，所以 `last_reviewed_at`、
  `review_due`、`base_confidence` 與主命題 evidence clock 不刷新；T4 的實際下次檢查日只寫入
  append-only monitor review 帳本。

## 影響路由

<!-- impact
group_id: thermal
stock_ids: 3017
direction: uncertain
hypothesis_refs:
note_action: watch
action_due: 2026-08-09
rationale: NVIDIA 2026-08-02 capture 直接列出 AVC CDU1000-LTL-RW、1.2MW 與 Sample Ready，S6 把 AVC 映射到 TSE 3017，可作平台資格與狀態監測起點
evidence_boundary: 法律實體映射與平台列名只到捕捉日原始狀態；不證明奇鋐具名客戶、量產數量、訂單、收入占比、市占或毛利
-->

<!-- impact
group_id: powersupply
stock_ids: 2308,2301
direction: uncertain
hypothesis_refs:
note_action: watch
action_due: 2026-08-09
rationale: NVIDIA capture 分別列出 Delta RDF106CDT5192 1MW／MP Ready 與 LITEON LC-LL-WCDU-6011(S) 380kW／Sample Ready，Daikin MOU提供台達整合範圍；光寶2026-09-03公告擬取得DCX約25%股權並規劃共同開發、製造擴充及市場推廣，新增可追蹤的策略整合路徑
evidence_boundary: 台達另有 aggregate liquid-cooling products 約占 2025 年合併營收 10% 的管理層陳述；光寶／DCX交易仍待交割，operator未具名且DCX產品未與LC-LL-WCDU-6011(S)建立共同鍵。平台列名、狀態、MOU、持股安排與公司產品族占比都不證明具名客戶、量產出貨、產品收入、市占、毛利或現金流
-->

## 持續驗證清單

<!-- monitoring_item
monitor_id: T1
status: retired
claim_ids: C1,C5
metric: NVIDIA CDU 型號、同欄額定容量、validation type 與 Supply Chain Status 變化
source_ids: S1
watch_source_ids: S1
frequency: weekly
frequency_detail: 每週保存一次 Marketplace 表格 capture；重大產品或資格更新時提前
next_check: 2026-08-09
trigger: AVC、Delta、LITEON 的型號、容量、validation type 或供應狀態改變，Sample Ready 轉階段，或 LGE 以可定位欄位正式出現
invalidation: NVIDIA 移除型號、撤回資格、重新定義 4°C ATD 欄位，或同一型號容量被重編；屆時保留舊 observation 並追加新比較，不覆寫 M1
retired_at: 2026-08-09
retirement_reason: 預先登錄的 LGE 可定位列項 trigger 已命中；新增 S8、C8、C9 與 M2 保存 2026-08-09 capture，後續欄位變化改由 T4 接續
-->

<!-- monitoring_item
monitor_id: T2
status: retired
claim_ids: C6
metric: 台廠 CDU 客戶驗收、量產出貨與財務認列
source_ids: S1,S3,S6
watch_source_ids: S5
frequency: quarterly
frequency_detail: 每季法說、財報與重大訊息發布後逐公司核對
next_check: 2026-08-14
trigger: 3017、2308 或 2301 首次把具名 CDU 型號連到客戶驗收、量產數量、收入及毛利
invalidation: 公司明確表示指定 CDU 專案取消、沒有相關訂單／收入或退出該產品；到期只有平台列名、MOU 或整體液冷敘事時維持 C6 待驗證，不視為反證
retired_at: 2026-08-14
retirement_reason: 三家公司 2026Q2 正式財報已完成指定母體複核，台達另出現公司液冷產品族約占 2025 年營收 10% 的新支持；但具名 CDU 客戶、數量、收入與產品毛利 trigger 未完整命中，後續由 T8 追產品族到型號的橋接
-->

<!-- monitoring_item
monitor_id: T3
status: active
claim_ids: C3,C4,C5
metric: Daikin／Delta 系統整合與 Daikin／NTT DATA PoC 的節電、成本、可靠度及商用階段
source_ids: S3,S4
watch_source_ids: S7
frequency: event_driven
frequency_detail: Daikin 新聞稿、PoC 里程碑或 FY2027 商用更新出現時重查
next_check: 2026-09-30
trigger: PoC 公布可重算的基線、節電、成本或可靠度結果，或正式商用部署、客戶採購與部署範圍
invalidation: Daikin／NTT DATA 官方宣告 PoC 失敗、取消或延後超過 2027-03，或結果顯示整合控制沒有改善預先定義指標；沒有公開結果只維持待驗證並觸發 freshness downgrade
-->

<!-- monitoring_item
monitor_id: T4
status: active
claim_ids: C8,C9
metric: NVIDIA CDU 型號、同欄額定容量、validation type 與 Supply Chain Status 的後續變化
source_ids: S8
watch_source_ids: S8
frequency: weekly
frequency_detail: 每週保存一次 Marketplace 表格 capture；重大產品、資格或供應狀態更新時提前
next_check: 2026-08-16
trigger: AVC、Delta、LITEON、LGE 的型號、容量、validation type 或原始供應狀態改變，空白狀態取得平台明示值，或新增 universe 供應商的可定位列項
invalidation: NVIDIA 移除型號、撤回資格、重新定義 4°C ATD 欄位，或同一型號容量被重編；屆時保留 M1／M2，另建新 comparison，不回寫歷史 capture
-->

<!-- monitoring_item
monitor_id: T5
status: active
claim_ids: C10,C11
metric: NVIDIA CDU 列項是否公開可重現的操作包絡線、元件／整機範圍、可靠度結果與版本化證據包
source_ids: S8,S9
watch_source_ids: S8
frequency: monthly
frequency_detail: 每月在 Marketplace 週捕捉之外，另核對 validation type、測試條件與可下載文件；出現完整 protocol 或具名產品結果時提前
next_check: 2026-08-31
trigger: 平台對具名型號公開冷卻液、ATD、FWS／TCS 流量與壓力、測試版本、原始資料及 pass／fail，或明示採用與 OCP Revision 1.0 可對照的方法
invalidation: 平台明示各型號使用不可互比的定義、撤回測試結果，或新文件顯示 C11 所列條件仍不足以描述性能；屆時縮窄判讀框架，不覆寫 S9 的歷史方法內容
-->

<!-- monitoring_item
monitor_id: T6
status: active
claim_ids: C12,C13,C14
metric: 具名 CDU 是否把熱性能曲線、TCS 壓頭、FWS 阻抗與可辨識設備／位置／單位／時間／品質的 telemetry 接成可重現場域證據
source_ids: S9,S10
watch_source_ids: S8,S10
frequency: monthly
frequency_detail: 每月核對 Marketplace 產品附件與 DSX BMS 文件版本；具名型號新增曲線、校正、穩態或 commissioning evidence 時提前
next_check: 2026-08-31
trigger: 平台或客戶對同一型號公開版本化三張性能曲線、感測器位置與校正／不確定度、timestamp／quality 規則、穩態原始資料、故障切換及 site pass／fail
invalidation: 新版共同方法證明單一 kW 與既有 Marketplace 欄位已完整固定三張性能圖、量測品質及所有場域驗收條件；屆時縮窄 C14，不把資料契約存在當成公司財務證據
-->

<!-- monitoring_item
monitor_id: T7
status: active
claim_ids: C15,C16,C17,C18,C19
metric: 具名 CDU 與 OCP 方法是否把 water-based、PG25、PG55 的配方版本、三張性能曲線、材料變更與場域驗收接成可重現的跨流體證據
source_ids: S9,S11,S12
watch_source_ids: S13,S8
frequency: monthly
frequency_detail: 每月核對 OCP Coolant Fluids workstream、accepted／draft 版本地圖與 Marketplace 附件；正式新版或具名跨流體結果出現時提前
next_check: 2026-08-31
trigger: OCP 正式發布新版 water／PG 文件，或平台、供應商與客戶對同一 CDU 版本公開各流體配方、熱性能、TCS 壓頭、FWS 阻抗、量測不確定度、材料變更、commissioning 與 pass／fail
invalidation: 具名重複測試證明流體或配方版本在本文列出的完整熱、水力、材料與場域條件下不影響工作點，或正式新版方法合併分支並提供等效規則；屆時依新證據修正 C18，不以 draft 標題或單一 kW 欄代替結果
-->

<!-- monitoring_item
monitor_id: T8
status: active
claim_ids: C6,C20,C21
metric: 公司液冷產品族占比到具名 CDU 客戶、數量、實際收入與產品毛利的橋接
source_ids: S14,S15,S16,S17
watch_source_ids: S5
frequency: quarterly
frequency_detail: 每季法說、財報與重大訊息發布後逐公司核對；具名型號、客戶驗收或產品財務出現時提前
next_check: 2026-11-14
trigger: 3017、2308 或 2301 把平台具名 CDU 連到客戶驗收、量產數量、實際收入及產品毛利，或台達把 aggregate liquid-cooling products 的實際占比拆成 L2A／L2L／CDU 與具名型號
invalidation: 公司明確取消或退出具名 CDU、表示沒有相關訂單／收入，或後續正式揭露修正台達 2025 約 10% 的產品族口徑；只有廣泛部門、總體液冷敘事、DDP 報表呈現或年度預期時，C6 仍維持待驗證
-->

## 接下來看到什麼，判定才會改變

- **平台欄位改變**：若 NVIDIA 改寫 AVC、Delta、LITEON 或 LGE 的原始供應狀態，就追加新快照、來源與觀測；不得修改 `M1`、`M2` 或 `M3` 的歷史紀錄。
- **公司補上商業證據**：台達已有公司液冷產品族的近似歷史占比，但仍須把它拆成 L2A／L2L、CDU 與具名型號；3017、2308、2301 若在法說或財報同時揭露具名設備的客戶驗收、量產數量、實際收入與產品毛利，才可完成產品層商業橋接。
- **概念驗證交付結果**：Daikin／NTT DATA 若公布結果，需有可重算的節電、成本或可靠度基線；官方宣告失敗、取消或延後超過 2027 年 3 月才構成反證，沒有公開結果只維持待驗證。
- **容量與收入走出相反順序**：若較高容量型號長期停留送樣，而較低容量型號先取得部署與收入，就會直接否定「容量可代表商業成熟度」的市場捷徑。
- **容量欄位定義改變**：若 NVIDIA 改變 `Cooling Capacity @ 4°C ATD` 定義，或顯示不同型號不能共用同一欄位，`M1` 的可比結論只保留在 2026 年 8 月 2 日快照，不外推到新版清單。
- **公開可重現的資格驗證包**：只有平台或客戶把具名型號、版本、冷卻液、溫度、流量、壓力、測試矩陣、原始資料與 pass／fail 接起來，才把「列出測試名稱」升為可對照的產品結果；OCP 通用方法本身不能代替這份證據。
- **三張曲線與量測品質接到同一型號**：只有熱性能、TCS 壓頭與 FWS 阻抗曲線能對回同一設備版本，且現場資料另揭露感測位置、單位、時間、quality、校正／不確定度與穩態條件，才可判斷名牌工作點是否可在具名場域重現；資料流存在本身仍不是驗收或收入。
- **流體分支能否對回同一設備版本**：平台若只寫 `water`、`glycol` 或 wetted materials，仍不足以證明跨流體等效；要看到實際配方、濃度、三張性能曲線、材料與換液／變更紀錄、commissioning 及客戶 pass／fail，才可把 water-based、PG25 或 PG55 的結果放進同一比較。

<!-- transition
date: 2026-10-17
from: triaged
to: triaged
reason: added_delta_cdu_product_announcements_and_comparability_boundaries_without_thesis_clock_refresh
evidence: sources:S34,S35
-->

<!-- research_source
source_id: S36
role: standard
source_kind: document
publisher: Open Compute Project / PG fluid contributors
independence_group: open-compute-project
title: Guidelines for Using Propylene Glycol-Based Heat Transfer Fluids in Liquid Cooled Racks — Revision 2.0, Version 1.0.0
published_at: 2026-09-15
captured_at: 2026-10-19
accepted_at: 2026-10-19
status: active
url: https://www.opencompute.org/wp-content/uploads/2026/10/OCP-PG25-Guidelines-V1.0.0.pdf
locator: PDF 95頁；p1封面版次及9/15日期、p2版本歷史；pp9–10閉式TCS範圍；p16 Table1腳註；pp17–18 Table2追溯記錄；pp19–20 §6.1–6.2濕接材料兼容與變更再驗。原檔SHA256 5731d7036848e15612229a33b65d2af948b68477a6359e256f198885037a7f43；引用頁及相鄰頁已渲染，第二位reviewer使用同一下載檔離線重算SHA並核對日期、條文、表格腳註及像素，未重下載
limitation: 建議性指引非具名產品認證；本輪核指定條款，不宣稱完成全95頁新舊差異。封面日、版本歷史June2026及URL上傳路徑October分開；不含FWS，也無同款CDU跨流體曲線、場域驗收或公司財務。與S11同屬OCP消息鏈，不新增獨立實作樣本
-->

<!-- research_claim
claim_id: C43
label: verified
status: active
claim: OCP新版丙二醇流體指引封面列Revision 2.0、Version 1.0.0及2026年9月15日；適用範圍為CDU到冷板IT設備之間的閉式TCS，不涵蓋FWS，內容定位為需按專案調整的建議性基線
supporting_source_ids: S36
contrary_source_ids:
as_of: 2026-10-19
basis: S36 p1封面及pp9–10 Introduction直接列出文件身分、閉式次迴路、FWS排除及建議性質
boundary: 只證實文件與適用範圍；本輪接受日不是發布日，不將June版本歷史或October上傳路徑當發布日；不是具名CDU客戶資格、法規強制條件或投運結果
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C44
label: verified
status: active
claim: 新版指引Table2把流體來源與批次、交貨日及COA、分析報告、元件更換、系統液量與處理紀錄列入追溯；§6.2並建議在系統最高操作溫度核對濕接材料兼容性，未來更換材料或設計也要再次驗證
supporting_source_ids: S36
contrary_source_ids:
as_of: 2026-10-19
basis: S36 pp17–18 Table2及p19 §6.2，p20接續說明材料配方差異與清單非完備
boundary: 條文存在不等於供應商已執行；COA是批次分析文件，不代替CDU性能曲線、場域運行／故障紀錄、客戶簽核或營收；不把建議性指引外推為法規義務
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C45
label: verified
status: active
claim: 新版PG指引Table1的腳註明示表中數值為代表值，不應解讀為規格
supporting_source_ids: S36
contrary_source_ids:
as_of: 2026-10-19
basis: S36 p16 Table1末尾腳註直接區分representative values與specifications
boundary: 只描述新版表格的使用界線，不回寫2022年S11及C15，也不替任何商品建立或撤銷合格門檻；本輪沒有發布新舊數值的統計比較
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

## 10 月 19 日更新 PG 流體指引能回答哪些驗收問題

**新版指引提供一張可追問的清單，仍不是任何一台 CDU 的合格證。** OCP 文件封面標示
2026 年 9 月 15 日、Revision 2.0、Version 1.0.0。它處理的是 CDU 通往晶片冷板的閉式
TCS；建築端的 FWS 不在這份指引範圍內。文件建議使用者依材料、配方與專案條件調整做法，
不是拿到規格書就完成設備或整座場址驗收。[C43]

新手可以先記住兩個詞：**COA 是某一批冷卻液的分析證明；濕接材料是實際碰到冷卻液的
金屬、塑膠與密封件等。** 新版把批次、分析報告、元件更換、液量與處理紀錄連在一起，
並建議最高工作溫度下的相容性確認；更換材料或設計後，也建議重新驗證。[C44]

讀公司產品說明時，可以依序問：用的是哪個批次？密封件或管材換過嗎？最高工作溫度下
重新驗過嗎？如果答案只是一張通用材料清單，就還不能對回那台設備的實際狀態。
下一份值得追的文件，是**同一設備或場址的批次、變更、測試與客戶簽核紀錄**。

也別把通用數值表當成全部商品的合格線：新版 Table 1 明確標為代表值而非規格；本文前面
保留的濃度與凝固點表則來自 2022 年舊版。兩版應分開讀，不能把不同版本的欄位拼成新的
驗收標準。[C45] 這次增加的是方法條款；C19 的具名跨流體證據與 C21 的主命題仍需各自
接受實際產品、場域及商業證據檢驗。

來源：[S36 新版 PG 流體指引](https://www.opencompute.org/wp-content/uploads/2026/10/OCP-PG25-Guidelines-V1.0.0.pdf)。

<!-- transition
date: 2026-10-19
from: triaged
to: triaged
reason: added_pg_guideline_scope_and_material_traceability_without_thesis_clock_refresh
evidence: sources:S36
-->

<!-- research_source
source_id: S37
role: management_commentary
source_kind: document
publisher: Delta Electronics
independence_group: delta-electronics
title: Delta Electronics 3Q26 Earnings Conference — company English transcript
published_at: 2026-10-29
captured_at: 2026-11-17
accepted_at: 2026-11-17
status: active
url: https://filecenter.deltaww.com/IR/download/calendar/3Q26_Transcript.pdf
locator: PDF p1會議日期及翻譯免責、p7 Q11 CFO回答；官方法說索引列10/29。原件SHA256 ddbb3089a881b711fdf7879d577a8c5a2b577731fde606373a5a0be316172d5e；p7及相鄰p6、p8已渲染核對
limitation: 公司整理的英文稿只供參考、中文原音優先；只接納公司自身液冷揭露，不採稿內對其他公司的轉述。金額與占比皆約數，未提供產品分項核閱附註、客戶、數量或毛利；同Delta消息鏈不是新增獨立交叉驗證
-->

<!-- research_source
source_id: S38
role: management_commentary
source_kind: living_index
publisher: LITEON Technology
independence_group: liteon-technology
title: Earnings Conference — 2026 3Q Investor FAQ
published_at:
captured_at: 2026-11-17
accepted_at: 2026-11-17
status: active
url: https://www.liteon.com/en/download/investor-conference
locator: 2026 3Q下Investor FAQ之What is the current progress of the liquid cooling business；原始HTML SHA256 6fa834d7392d34ad18ea36acd21c00c24144836b4011000cabc4c1ca520a94e4。固定引用本輪保存的FAQ段落，非全頁其他季度或最新側欄
limitation: 活頁沒有該FAQ獨立發布日，2026Q3是回答期間而非取件日；公司自述出貨，不提供具名客戶、型號ID、台數、收入、毛利或買方驗收。不是NVIDIA Marketplace列項，也不把官方網站所附第三方LSEG逐字稿算第二條獨立來源
-->

<!-- research_claim
claim_id: C46
label: verified
status: active
claim: 台達2026Q3公司英文法說稿載明CFO表示，2026年第三季液冷收入約新台幣250億元、約占同期總營收13%；全年占比相近仍是管理層預期
supporting_source_ids: S37
contrary_source_ids:
as_of: 2026-11-17
basis: S37 p7 Q11的CFO回答將3Q26約NT$25bn、around13%與full-year expected分開
boundary: verified只證實公司對2026-07-01至09-30液冷產品族的近似揭露，不是具名CDU財報附註；NT$25bn換成250億元只做單位換算，不由約13%反推精確收入。不拆給L2A、L2L或任何平台型號；單一發行人揭露不是推論樣本，無sampling SE或t
verification_needed: 同期產品分項、定義與可重算金額；若要歸因具名CDU，另需客戶驗收、數量與產品損益
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C47
label: verified
status: active
claim: 光寶2026Q3官方Investor FAQ表示120kW CDU於第三季開始出貨，第四季預期放量；220kW CDU當時仍在設計階段
supporting_source_ids: S38
contrary_source_ids:
as_of: 2026-11-17
basis: S38的2026 3Q液冷問題將began shipments、expected to ramp up與under design分開
boundary: 120kW與220kW是公司產品描述而非本輪實測容量，沒有相同流體、ATD或測試包；不得與Marketplace的380kW LC-LL-WCDU-6011(S)合併。出貨陳述未列客戶、台數、認列金額、毛利或收現；不把Q4預期或220kW設計當成已完成
verification_needed: 公司與客戶以同一型號及版本連接出貨、驗收、數量和期間損益；下一次回查Q4放量是否實現
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C48
label: inference
status: active
claim: 台達液冷產品族收入與光寶CDU出貨各自補上一個商業節點，但兩者不能用來排列CDU公司優劣，也尚未把平台列名接到同款設備的客戶驗收及財務貢獻
supporting_source_ids: S37,S38,S22
contrary_source_ids:
as_of: 2026-11-17
basis: S37是公司產品族的季度收入與占比；S38是產品描述加出貨階段；S22是較早的平台型號欄位，三者沒有共同產品ID與測試條件
boundary: 這是研究端的不可比性判斷，不表示出貨沒有收入，也不否定公司可能掌握內部明細；不以缺乏公開分解認定零受惠
verification_needed: 固定同一產品ID、版本、客戶、期間、數量、認列與毛利，再分別評估材料性；不得用總營收代填
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

## 11 月 17 日更新 液冷收入與產品出貨各前進到哪裡

台達已提供新的**產品族收入**：公司第三季法說稿載明，2026年7至9月液冷收入約新台幣
250億元、約占同季總營收13%；全年占比相近仍是預期。[C46] 光寶官方FAQ則表示，
120kW CDU已在第三季開始出貨，第四季預期放量；220kW CDU仍在設計。[C47]

新手可以把「產品族」想成店裡的一整類商品，把「型號」想成其中一件商品的編號。
台達回答的是整類賣了多少，光寶回答的是某類設備開始交貨。這比展示或合作意向更具體，
但還不能把台達的收入分給某一台CDU，也不能把光寶120kW產品當成平台清單上另一個型號。
收入占比、額定容量與交貨階段不是同一把尺，不能據此替兩家公司排名。[C48]

接著可以問三個問題：**交貨的是哪個型號？客戶是否驗收？同一季究竟認列多少收入及毛利？**
第一個問題避免串錯產品，第二個分清交貨與通過驗收，第三個才讓商業重要性可重算。
追蹤台達下一季的產品分項與光寶Q4出貨更新；若只重述產品族或展望，具名CDU的財務橋接
仍屬待驗證。原T8及主命題時鐘不因這兩項局部進展延長。

來源：[S37 台達2026Q3公司法說稿](https://filecenter.deltaww.com/IR/download/calendar/3Q26_Transcript.pdf)、
[S38 光寶2026Q3官方FAQ](https://www.liteon.com/en/download/investor-conference)。

<!-- monitoring_item
monitor_id: T11
status: active
claim_ids: C46,C48
metric: 台達液冷產品族季度實際收入、占比及定義是否延續或修正，與具名CDU分解分開
source_ids: S37
watch_source_ids: S5
frequency: quarterly
frequency_detail: 下一季公司法說或正式更正時回查；2027-02-17為研究端檢查日，非公司公布承諾
next_check: 2027-02-17
trigger: 公司下一季或更正文件提供液冷產品族實際金額、同期分母與定義，或正式拆開L2A／L2L／CDU及產品毛利
invalidation: 公司修正3Q26金額或範圍、重分類導致前後不可比時追加更正；全年仍只有預期時不得當實績，產品族收入不得分給單一型號
-->

<!-- monitoring_item
monitor_id: T12
status: active
claim_ids: C47,C48
metric: 光寶120kW CDU的Q4放量預期與220kW設計階段是否由同款產品的實際交付資料接續
source_ids: S38
watch_source_ids: S38
frequency: quarterly
frequency_detail: 下一季法說與產品公告後複核；具名客戶驗收或正式更正時提前
next_check: 2027-02-17
trigger: 同一型號與版本揭露Q4實際出貨、客戶驗收、數量及認列，或220kW產品正式進入下一階段
invalidation: 公司撤回出貨陳述、延後產品或Q4放量未實現時按對應產品下修；不能用其他容量或DCX產品的進展代填
-->

<!-- transition
date: 2026-11-17
from: triaged
to: triaged
reason: added_quarterly_liquid_cooling_family_revenue_and_cdu_shipment_statement_without_named_model_financial_bridge
evidence: sources:S37,S38
-->

<!-- research_source
source_id: S39
role: company_release
source_kind: document
publisher: Daikin Industries / Daikin Applied
independence_group: daikin
title: Daikin Applied Introduces 60 MW AI Factory Cooling Reference Architecture
published_at: 2026-11-11
captured_at: 2026-11-23
accepted_at: 2026-11-23
status: active
url: https://www.daikin.com/press/2026/20261111
locator: 開頭D60-W與two temperature loops段；Air and liquid cooling working as one system at the rack；Getting from design to capacity faster末段。Global頁日期11/11，內文Minneapolis新聞稿日期11/10，兩者分開。原始HTML SHA256 7c1b4cc1a73efaf435b52b57024773b2f6a18cdf338f7bbf25f0bef7bbc68948
limitation: 公司參考設計與上市目標，不是具名場址運轉或測試結果；本輪只接納新聞稿明示內容，未把連結中的完整設計包當成已驗證。Daikin集團同一發布鏈，不增加獨立來源數；不屬NTT DATA PoC結果，亦未指認台灣CDU供應商或財務分子
-->

<!-- research_claim
claim_id: C49
label: verified
status: active
claim: Daikin Applied公布D60-W參考架構，設計對象為60MW IT負載；高溫液體迴路服務CDU，另一條專用低溫迴路服務機櫃空氣冷卻RCU，屬從機櫃到環境排熱的系統藍圖
supporting_source_ids: S39
contrary_source_ids:
as_of: 2026-11-23
basis: S39開頭明示reference architecture、60MW IT load及two temperature loops，RCU段說明剩餘空氣熱量走低溫迴路
boundary: 60MW是同一參考設計的IT負載，不是單台CDU容量、實際投入運轉容量或採購量；高低溫是相對迴路角色，本主張不自行補出溫度值、現場效率或跨廠容量比較
verification_needed: 同架構具名場址、設備型號、兩迴路工作點與驗收結果
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C50
label: verified
status: active
claim: Daikin Applied在同一D60-W公告明示其CDU與資料中心乾式冷卻器仍在開發，目標為2027年下半年可供應
supporting_source_ids: S39
contrary_source_ids:
as_of: 2026-11-23
basis: S39的Getting from design to capacity faster末段直接使用currently under development與availability targeted for the second half of 2027
boundary: verified只證實公司發布此開發狀態與未來目標，不等於已上市、出貨、驗收或認列收入；不延伸到同稿其他設備的可供應狀態，也不將2027H2曆年目標與NTT DATA的FY2027商用目標合併
verification_needed: 同一產品的正式可供應、交付及驗收文件，或公司對時程的正式修正
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

## 11 月 23 日更新 整套設計公布不代表所有設備已交付

**兩條水路先按工作分開，不只看總容量。** Daikin Applied 的 D60-W 是以60MW IT負載為
對象的參考藍圖。高溫迴路服務CDU，低溫迴路服務RCU，後者收走機櫃剩餘的空氣熱量。
新手可以先把它想成兩組不同工作需求的水路；不能因同在一張圖上，就把設備容量與
現場工作點混為一談。[C49]

**藍圖裡仍有尚未上市的設備。** 同稿明示Daikin Applied的CDU及資料中心乾式冷卻器還在
開發，目標是2027年下半年可供應。這不是客戶已收到貨的日期，也不是NTT DATA那項
概念驗證已成功。下一步要查同款產品何時正式可供應，再查哪個場址採用與完成驗收。[C50]

讀完可以問：哪一份文件證明的是設計，哪一份證明產品已交付？若只有整體架構新聞，
能否把它分配成某家台灣供應商的訂單？本次只補上設計角色與開發時程，原T3的PoC結果、
C21主命題及其證據時鐘都不變。

來源：[S39 大金D60-W官方公告](https://www.daikin.com/press/2026/20261111)。

<!-- monitoring_item
monitor_id: T13
status: active
claim_ids: C49,C50
metric: D60-W指定CDU及資料中心乾式冷卻器的可供應狀態、同架構場址與雙迴路驗收
source_ids: S39
watch_source_ids: S7
frequency: quarterly
frequency_detail: 下一季度檢查正式產品與專案公告；2027-02-23為研究端工作日，早於公司2027H2目標，具名產品發布或時程修正時提前
next_check: 2027-02-23
trigger: Daikin公布同一D60-W產品正式可供應、具名交付或場址雙迴路驗收，或正式更新原2027H2目標
invalidation: 公司撤回或延後原目標，或具名驗收顯示雙迴路設計須實質調整時追加修正；沒有新公告不等於產品失敗，其他設備出貨不得代填此CDU與乾式冷卻器
-->

<!-- transition
date: 2026-11-23
from: triaged
to: triaged
reason: added_d60w_reference_architecture_and_development_target_without_poc_or_thesis_clock_refresh
evidence: sources:S39
-->

<!-- transition
date: 2026-12-27
from: triaged
to: triaged
reason: separate_operating_trial_from_measured_savings_without_thesis_clock_refresh
evidence: sources:S40,S41
-->

## 12 月 28 日｜重新查核與判斷邊界

LG 在 7 月宣布 600 kW 冷卻液分配設備取得 NVIDIA 驗證；Vertiv 在 9 月另宣布 2.3 MW CoolChip 取得 DSX Ready。後者有特定方案名稱，不能把先前清單的『已驗證』全數改寫成這個資格。（S2、S42、S43）

NVIDIA 明列資格對應單一產品，不及於整家廠商。兩家自報的散熱容量沒有在同一進水條件下比較，不能排名，更不能用來推算已裝機容量。

**下一步**：在 NVIDIA 目錄逐型號核對資格類別、溫差和供應狀態。若版本或資格不同，拆列；只有場站公布同型號驗收才列為部署。

<!-- research_source
source_id: S42
role: company_release
source_kind: document
publisher: Vertiv
title: Vertiv｜CoolChip CDU 取得 DSX Ready
published_at: 2026-09-21
captured_at: 2026-12-28
accepted_at: 2026-12-28
status: active
url: https://www.vertiv.com/en-emea/about/news-and-events/news-releases/2026/vertiv-coolant-distribution-unit-qualified-as-nvidia-dsx-ready-for-ai-factory-infrastructure/
locator: 首兩段：2.3 MW model
limitation: NVIDIA 明列資格對應單一產品，不及於整家廠商。兩家自報的散熱容量沒有在同一進水條件下比較，不能排名，更不能用來推算已裝機容量。
independence_group: vertiv
-->

<!-- research_source
source_id: S43
role: company_release
source_kind: living_index
publisher: NVIDIA
title: NVIDIA｜DSX Ready
published_at:
captured_at: 2026-12-28
accepted_at: 2026-12-28
status: active
url: https://www.nvidia.com/en-us/data-center/products/dsx/dsx-ready/
locator: FAQ：資格僅適用 specific qualified product or solution
limitation: 動態頁日後可能改變，12/28 僅記錄本次可見內容。NVIDIA 明列資格對應單一產品，不及於整家廠商。兩家自報的散熱容量沒有在同一進水條件下比較，不能排名，更不能用來推算已裝機容量。
independence_group: nvidia-dsx-docs
-->

<!-- research_claim
claim_id: C53
label: inference
status: active
claim: LG 在 7 月宣布 600 kW 冷卻液分配設備取得 NVIDIA 驗證；Vertiv 在 9 月另宣布 2.3 MW CoolChip 取得 DSX Ready。後者有特定方案名稱，不能把先前清單的『已驗證』全數改寫成這個資格。
supporting_source_ids: S2,S42,S43
contrary_source_ids:
as_of: 2026-12-28
basis: S2 首段：NVIDIA validation；S42 首兩段：2.3 MW model；S43 FAQ：資格僅適用 specific qualified product or solution
boundary: NVIDIA 明列資格對應單一產品，不及於整家廠商。兩家自報的散熱容量沒有在同一進水條件下比較，不能排名，更不能用來推算已裝機容量。
verification_needed: 在 NVIDIA 目錄逐型號核對資格類別、溫差和供應狀態。若版本或資格不同，拆列；只有場站公布同型號驗收才列為部署。
resolution:
-->

<!-- transition
date: 2026-12-28
from: triaged
to: triaged
reason: check_scope_and_limits_of_C53_without_extending_core_clock
evidence: sources:S2,S42,S43
-->
