# 混合接合（Hybrid bonding）知識圖譜

本圖把成熟度拆成應用、W2W／D2W 接法、介面世代與具名產品階段，也把百分比分成對準量測覆蓋、
介面完整、測試結構電性與最終產品合格四個分母。Pitch 平方的理想站點密度、overlay 分子角色、pad
layout、電阻 spread 與良率另由互連縮放護照串接，不能合成一個技術排名。Sony 影像感測器、TSMC
SoIC 與 AMD 3D V-Cache 提供已應用或 production 格；200nm／140nm 試驗結構與 pathfinding PDK 則
保留在各自早期格。台灣族群只保留研究路由，沒有公司量產線。

<!-- knowledge_graph_meta
schema_version: 1
graph_id: hybrid-bonding
root_node_id: concept:hybrid-bonding
label: 混合接合（Hybrid bonding）
summary: 連接 Sony 影像感測器、TSMC SoIC 與 AMD 3D V-Cache 的既有應用／production 證據，再分開逐顆接晶圓、晶圓接晶圓、探索型設計規則、200nm／140nm 試驗結構、pitch 平方理想密度、overlay 分子、pad layout、電阻分布、介面完整、測試結構電性與最終產品合格分母；任何成熟格、百分比或幾何指數都不能替其他應用、接法、介面世代或量測層繼承資格。
article_ids: MI-2026-08-02-HYBRID-BONDING-READINESS
status: active
-->

<!-- knowledge_edge
edge_id: KG-HYB-C01
view: company
from_id: company:ev-group
to_id: concept:hybrid-bonding
relation: provides_tooling
claim_refs: MI-2026-08-02-HYBRID-BONDING-READINESS#C2
note_refs:
evidence_state: verified
commercial_stage: capability
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-05-28
review_due: 2026-08-16
status: active
boundary: EVG GEMINI FB 參與 imec 200nm W2W 試驗車與 overlay 結果；不證明具名量產客戶、設備份額、出貨或財務貢獻。
next_trigger: EVG 與客戶公開具名 HVM qualification、throughput、量產出貨與可靠度。
-->

<!-- knowledge_edge
edge_id: KG-HYB-C02
view: company
from_id: company:applied-materials
to_id: concept:hybrid-bonding
relation: provides_tooling
claim_refs: MI-2026-08-02-HYBRID-BONDING-READINESS#C3
note_refs:
evidence_state: verified
commercial_stage: capability
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2025-10-07
review_due: 2026-08-16
status: active
boundary: Kinex 是具名整合 D2W 工具且公司稱多類客戶使用；未揭露客戶、qualification、HVM yield、出貨量或收入。
next_trigger: Applied／Besi 與具名客戶雙向確認 HVM qualification、出貨及財務貢獻。
-->

<!-- knowledge_edge
edge_id: KG-HYB-C03
view: company
from_id: company:sony-semiconductor
to_id: concept:hybrid-bonding
relation: uses_packaging
claim_refs: MI-2026-08-02-HYBRID-BONDING-READINESS#C6
note_refs:
evidence_state: verified
commercial_stage: deployment
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2024-04-22
review_due: 2026-08-19
status: active
boundary: Sony 官方技術回顧把 Cu-Cu hybrid bonding 放入 2015 stacked BI-CIS 與後續產品功能演進；未公開各代流程、良率、throughput、成本或供應商份額。
next_trigger: Sony 對具名產品世代補充 W2W／D2W、pitch、合格產出、可靠度與量產分母。
-->

<!-- knowledge_edge
edge_id: KG-HYB-C04
view: company
from_id: company:tsmc
to_id: concept:hybrid-bonding
relation: owns_platform
claim_refs: MI-2026-08-02-HYBRID-BONDING-READINESS#C7
note_refs:
evidence_state: verified
commercial_stage: production
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2022-06-17
review_due: 2026-08-19
status: active
boundary: TSMC 表示 N7 SoIC CoW／WoW chips 已在 production 並列出 CPU＋SRAM 與 IPU＋DTC 應用；沒有逐產品良率、throughput、成本、利用率或財務分子。
next_trigger: TSMC 固定產品、接法與節點後披露 qualification、合格產出、產能利用或可定位財務分母。
-->

<!-- knowledge_edge
edge_id: KG-HYB-C05
view: company
from_id: company:amd
to_id: concept:hybrid-bonding
relation: uses_packaging
claim_refs: MI-2026-08-02-HYBRID-BONDING-READINESS#C7
note_refs:
evidence_state: verified
commercial_stage: production
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2022-03-21
review_due: 2026-08-19
status: active
boundary: AMD 把 EPYC 7003 3D V-Cache 商用處理器描述為 copper-to-copper hybrid bonding bumpless design；不採用公司效能倍數，也未取得接合良率、成本或供應商分子。
next_trigger: AMD 對具名世代補充製造資格、接合介面、出貨分母或供應鏈雙向核對。
-->

<!-- knowledge_edge
edge_id: KG-HYB-I01
view: industry
from_id: concept:hybrid-bonding
to_id: process:die-to-wafer-hybrid-bonding
relation: includes
claim_refs: MI-2026-08-02-HYBRID-BONDING-READINESS#C1,MI-2026-08-02-HYBRID-BONDING-READINESS#C3,MI-2026-08-02-HYBRID-BONDING-READINESS#C18
note_refs:
evidence_state: verified
commercial_stage: capability
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-03-02
review_due: 2026-08-16
status: active
boundary: 本邊描述 NanoIC／Kinex 的 pathfinding PDK 與整合設備客戶使用；新增CEA-Leti／ST GaN RF的10µm D2W short-loop只含頂部五層金屬，是另一應用的局部結構驗證，不是完整產品或AI／HBM資格。AMD／N7 CoW的既有production格不能替其他格完成tape-out或HVM；教材旁支不刷新原時鐘。
next_trigger: 完整 tape-out、客戶 qualification、good-die yield 與 throughput。
-->

<!-- knowledge_edge
edge_id: KG-HYB-I02
view: industry
from_id: concept:hybrid-bonding
to_id: process:wafer-to-wafer-hybrid-bonding
relation: includes
claim_refs: MI-2026-08-02-HYBRID-BONDING-READINESS#C2
note_refs:
evidence_state: verified
commercial_stage: capability
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-05-28
review_due: 2026-08-16
status: active
boundary: 本邊只描述 imec 200nm W2W 試驗車；TSMC N7 WoW production 格不能讓不同 pitch 與產品的試驗車自動取得客戶 HVM electrical yield。
next_trigger: 具名 logic-to-logic 或 memory-to-logic 產品 qualification 與 HVM 資料。
-->

<!-- knowledge_edge
edge_id: KG-HYB-I03
view: industry
from_id: concept:hybrid-bonding
to_id: stage:pathfinding-pdk
relation: passes_through
claim_refs: MI-2026-08-02-HYBRID-BONDING-READINESS#C1
note_refs:
evidence_state: verified
commercial_stage: concept
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-03-02
review_due: 2026-08-16
status: active
boundary: NanoIC 第一版明確是 exploratory／pathfinding；不能視為完整製造套件或量產設計生態。
next_trigger: PDK 進入 fabrication-ready tape-out 並產出實體 silicon。
-->

<!-- knowledge_edge
edge_id: KG-HYB-I04
view: industry
from_id: concept:hybrid-bonding
to_id: stage:test-vehicle
relation: passes_through
claim_refs: MI-2026-08-02-HYBRID-BONDING-READINESS#C2
note_refs:
evidence_state: verified
commercial_stage: capability
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-05-28
review_due: 2026-08-16
status: active
boundary: 200nm 結果出自 routable test vehicle；不是客戶最終商品、產能或成本資料。
next_trigger: 從 test vehicle 進入具名 product qualification 的一手證據。
-->

<!-- knowledge_edge
edge_id: KG-HYB-I05
view: industry
from_id: concept:hybrid-bonding
to_id: capability:overlay-control
relation: requires
claim_refs: MI-2026-08-02-HYBRID-BONDING-READINESS#C2
note_refs:
evidence_state: verified
commercial_stage: capability
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-05-28
review_due: 2026-08-16
status: active
boundary: Sub-40nm overlay 是指定試驗車結果與關鍵能力，不證明量產設備長期分布、良率或同業工具性能。
next_trigger: 客戶線 overlay distribution、drift control 與 HVM yield correlation。
-->

<!-- knowledge_edge
edge_id: KG-HYB-I06
view: industry
from_id: concept:hybrid-bonding
to_id: process:cmp-planarization
relation: requires
claim_refs: MI-2026-08-02-HYBRID-BONDING-READINESS#C2
note_refs:
evidence_state: verified
commercial_stage: capability
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-05-28
review_due: 2026-08-16
status: active
boundary: imec 試驗流程需要 CMP 控制平坦度與 Cu recess；技術需要不等於台灣 CMP 工具或耗材公司已供貨。
next_trigger: 客戶與供應商對同一量產 CMP step、qualification 與財務貢獻雙向核對。
-->

<!-- knowledge_edge
edge_id: KG-HYB-I07
view: industry
from_id: concept:hybrid-bonding
to_id: group:packtest
relation: routes_to
claim_refs: MI-2026-08-02-HYBRID-BONDING-READINESS#C5
note_refs:
evidence_state: unverified
commercial_stage: application_opportunity
materiality: unknown
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-02
review_due: 2026-10-31
status: active
boundary: 封裝、known-good-die 與接合後檢查形成研究入口，沒有 universe OSAT 具名量產與財務證據。
next_trigger: OSAT 與客戶雙向確認具名 hybrid bonding 產品、qualification、出貨與財務。
-->

<!-- knowledge_edge
edge_id: KG-HYB-I08
view: industry
from_id: concept:hybrid-bonding
to_id: group:semiequip
relation: routes_to
claim_refs: MI-2026-08-02-HYBRID-BONDING-READINESS#C5
note_refs:
evidence_state: unverified
commercial_stage: application_opportunity
materiality: unknown
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-02
review_due: 2026-10-31
status: active
boundary: Bonding、CMP、clean、overlay 與 inspection 是設備搜尋路由，不代表 universe 設備商已進客戶量產線。
next_trigger: 具名工具、客戶 qualification、量產出貨與收入。
-->

<!-- knowledge_edge
edge_id: KG-HYB-I09
view: industry
from_id: concept:hybrid-bonding
to_id: group:material
relation: routes_to
claim_refs: MI-2026-08-02-HYBRID-BONDING-READINESS#C5
note_refs:
evidence_state: unverified
commercial_stage: application_opportunity
materiality: unknown
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-02
review_due: 2026-10-31
status: active
boundary: SiCN、Cu、清洗化學品與 CMP 耗材是材料入口；沒有台灣公司具名料號、qualification、份額或財務證據。
next_trigger: 材料商與客戶對同一量產製程完成雙向核對。
-->

<!-- knowledge_edge
edge_id: KG-HYB-I10
view: industry
from_id: concept:hybrid-bonding
to_id: product:stacked-cmos-image-sensor
relation: names_application
claim_refs: MI-2026-08-02-HYBRID-BONDING-READINESS#C6
note_refs:
evidence_state: verified
commercial_stage: deployment
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2024-04-22
review_due: 2026-08-19
status: active
boundary: Sony 技術回顧證明 stacked CIS 是較早混合接合應用家族；不同感測器世代、材料與多層流程仍須逐格判定。
next_trigger: 具名感測器世代對上接法、pitch、qualification、良率與出貨分母。
-->

<!-- knowledge_edge
edge_id: KG-HYB-I11
view: industry
from_id: concept:hybrid-bonding
to_id: product:tsmc-soic
relation: names_application
claim_refs: MI-2026-08-02-HYBRID-BONDING-READINESS#C7
note_refs:
evidence_state: verified
commercial_stage: production
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2022-06-17
review_due: 2026-08-19
status: active
boundary: N7 SoIC CoW／WoW 有 production 聲明；SoIC 平台內其他節點、接法與 bond pitch 不沿用同一成熟度。
next_trigger: 各 SoIC 世代固定產品、接法與介面後公開 qualification、良率、throughput 或成本。
-->

<!-- knowledge_edge
edge_id: KG-HYB-I12
view: industry
from_id: concept:hybrid-bonding
to_id: product:amd-3d-v-cache
relation: names_application
claim_refs: MI-2026-08-02-HYBRID-BONDING-READINESS#C7
note_refs:
evidence_state: verified
commercial_stage: production
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2022-03-21
review_due: 2026-08-19
status: active
boundary: EPYC 7003 3D V-Cache 是具名商用 hybrid-bond product family；不代表其他 CPU、GPU、HBM 或細間距試驗格相同成熟。
next_trigger: AMD 或製造端對同一產品世代補充接合資格、產量、良率或財務分母。
-->

<!-- knowledge_edge
edge_id: KG-HYB-I13
view: industry
from_id: concept:hybrid-bonding
to_id: metric:hybrid-bond-overlay-measurement-coverage
relation: measured_by
claim_refs: MI-2026-08-02-HYBRID-BONDING-READINESS#C9
note_refs:
evidence_state: verified
commercial_stage: capability
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2025-09-08
review_due: 2026-08-19
status: active
boundary: EVG40 D2W 的 100% 指每顆 die 都有 overlay measurement；不是每顆都通過門檻，更不是 void-free、電性或最終產品良率。
next_trigger: 具名產品線公開量測覆蓋、門檻、全分布、die／wafer／lot 數與後續產品判定。
-->

<!-- knowledge_edge
edge_id: KG-HYB-I14
view: industry
from_id: concept:hybrid-bonding
to_id: metric:hybrid-bond-interface-integrity-yield
relation: measured_by
claim_refs: MI-2026-08-02-HYBRID-BONDING-READINESS#C10
note_refs:
evidence_state: verified
commercial_stage: capability
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2022-07-12
review_due: 2026-08-19
status: active
boundary: EVG HICC 的 100% void-free 是單次多 die 示範的介面檢查結果且未公布 die 數；不能替代導通、功能、可靠度、重複 lot 或成本。
next_trigger: 具名產品公開介面檢查方法、受測母體、缺陷分布並和電性及可靠度逐件對上。
-->

<!-- knowledge_edge
edge_id: KG-HYB-I15
view: industry
from_id: concept:hybrid-bonding
to_id: metric:hybrid-bond-test-structure-electrical-yield
relation: measured_by
claim_refs: MI-2026-08-02-HYBRID-BONDING-READINESS#C11,MI-2026-08-02-HYBRID-BONDING-READINESS#C12
note_refs:
evidence_state: verified
commercial_stage: capability
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2024-05-29
review_due: 2026-08-19
status: active
boundary: imec 的 Kelvin、daisy-chain、單接點電阻、介電擊穿與 yield 各有指定試驗拓樸；沒有共同產品分母，不能跨 pitch、接法或產品排名。
next_trigger: 公開 topology、chain／contact 數、門檻、樣本、wafer／lot 分布、可靠度及其和最終產品的對應。
-->

<!-- knowledge_edge
edge_id: KG-HYB-I16
view: industry
from_id: concept:hybrid-bonding
to_id: metric:hybrid-bond-final-product-yield
relation: measured_by
claim_refs: MI-2026-08-02-HYBRID-BONDING-READINESS#C14
note_refs:
evidence_state: unverified
commercial_stage: application_opportunity
materiality: unknown
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-13
review_due: 2026-08-19
status: active
boundary: 本輪沒有具名 AI、HBM 或 chiplet 產品公開完整投入、合格產出、重複 lot、可靠度、throughput、成本與供應商財務分母。
next_trigger: 產品商、製造端與供應商對同一版本完成六欄品質護照、qualification 與財務期間雙向核對。
-->

<!-- knowledge_edge
edge_id: KG-HYB-I17
view: industry
from_id: concept:hybrid-bonding
to_id: process:hybrid-bond-interconnect-scaling-passport
relation: measured_by
claim_refs: MI-2026-08-02-HYBRID-BONDING-READINESS#C17
note_refs:
evidence_state: inference
commercial_stage: concept
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-14
review_due: 2026-08-19
status: active
boundary: 十欄護照是跨來源研究整合，不是 IEEE、TEL、IBM、imec、客戶或產業共同標準，也不是量產資格或投資排名。
next_trigger: 同一具名產品版本同時公開接法網格、pad、overlay、介面、電性、可靠度、製造與商業共同鍵。
-->

<!-- knowledge_edge
edge_id: KG-HYB-I18
view: industry
from_id: concept:hybrid-bonding
to_id: metric:hybrid-bond-pitch-overlay-density-boundary
relation: measured_by
claim_refs: MI-2026-08-02-HYBRID-BONDING-READINESS#C15,MI-2026-08-02-HYBRID-BONDING-READINESS#C16,MI-2026-08-02-HYBRID-BONDING-READINESS#C17
note_refs:
evidence_state: inference
commercial_stage: capability
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-14
review_due: 2026-08-19
status: active
boundary: 平方密度與 overlay-to-pitch 只是公開 pitch／bound 的條件化換算；來源的接法、pad layout、分子、樣本與電性母體不同，不能跨試驗排名或推導 usable links、產品良率、成本與公司受惠。
next_trigger: 同一載具公開 grid、pad geometry、overlay vector distribution、電阻與良率分布，並跨 die、wafer、lot 重複。
-->
