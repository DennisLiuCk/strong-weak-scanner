# 面板級封裝（PLP）知識圖譜

本圖先把扇出架構、晶片先放／線路先做與方形面板載體拆開，再把面板本體、Panel FOUP、
load port／自動搬運、planned line、名目面積、合格產出、客戶資格與穩定量產經濟性接回同一張圖。
ASE 的 310×310 mm 線仍是具名規劃；SEMI Doc7453已有CER程序通過，Doc7498則是另一交接介面的制定活動。
35.9536891656% 也只是名目幾何增幅，三者都不是已完成跨設備互通、HVM或降本。

11/30文章補入Lam 11/16的範圍判讀：SABRE 3D系列累計出貨不能直接算成面板工具出貨。
同文的panel採用仍需時間，不能把其他封裝用途的成熟度移給具名面板產線；原公司邊及期限不變。

<!-- knowledge_graph_meta
schema_version: 1
graph_id: panel-level-packaging
root_node_id: concept:panel-level-packaging
label: 面板級封裝（PLP）
summary: 分開fan-out流程、panel本體、FOUP與loadport；7453程序通過不等於出版或設備互通。ASE第一季目標仍是planned；Lam系列累計出貨也不能移作panel出貨，幾何增幅不能替代良率、合格產出及成本。
article_ids: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS
status: active
-->

<!-- knowledge_edge
edge_id: KG-PLP-C01
view: company
from_id: company:lam-research
to_id: concept:panel-level-packaging
relation: has_capability
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C1
note_refs:
evidence_state: verified
commercial_stage: qualification
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-06-25
review_due: 2026-08-23
status: active
boundary: Salzburg center 具 panel R&D、pilot、engineering test 與 early qualification 能力；不是具名客戶 HVM 或工具財務貢獻。
next_trigger: Lam 與具名客戶公開 panel tool qualification、HVM yield、throughput 與出貨。
-->

<!-- knowledge_edge
edge_id: KG-PLP-C02
view: company
from_id: company:applied-materials
to_id: concept:panel-level-packaging
relation: develops_packaging
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C3
note_refs:
evidence_state: verified
commercial_stage: planned
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-05-03
review_due: 2026-08-23
status: active
boundary: Applied 已簽約收購 NEXX 以補 panel ECD，但公告日交易仍待完成；不證明整合、客戶採用、收入或份額。
next_trigger: 交易完成、NEXX 整合、具名客戶 qualification 與財務揭露。
-->

<!-- knowledge_edge
edge_id: KG-PLP-C03
view: company
from_id: company:5234
to_id: concept:panel-level-packaging
relation: develops_packaging
claim_refs:
note_refs: 5234#S1,5234#S4
evidence_state: inference
commercial_stage: capability
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-07-12
review_due: 2026-08-21
status: active
boundary: 達興材料獨立核驗筆記支持其布局 WLP／PLP 的離型層與感光介電材料，且半導體產品組合已有量產與驗證項目；公開資料未把特定料號、量產項目或收入逐一對到 panel-level packaging 客戶與 HVM 線，因此此線維持推論。
next_trigger: 達興與客戶雙向公布 PLP 具名材料、panel form factor、qualification、量產項目、出貨量及產品收入／毛利。
-->

<!-- knowledge_edge
edge_id: KG-PLP-C04
view: company
from_id: company:3711
to_id: concept:panel-level-packaging
relation: develops_packaging
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C7
note_refs:
evidence_state: verified
commercial_stage: planned
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-09-12
status: retired
boundary: ASE 公開 310x310mm automated line、FOCoS／FOCoS-Bridge compatibility 與 2027 expected production；不證明截至 2026-08-12 已 production release、客戶 qualification、HVM yield、出貨或財務貢獻。
next_trigger: ASE 公布同一 310x310mm platform 的實際 production release、具名客戶產品、qualification、連續良率／throughput 與可辨識財務結果。
-->

<!-- knowledge_edge
edge_id: KG-PLP-I01
view: industry
from_id: concept:panel-level-packaging
to_id: component:panel-substrate
relation: uses_component
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C2,MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C3
note_refs:
evidence_state: verified
commercial_stage: capability
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-06-25
review_due: 2026-08-23
status: active
boundary: 方形或長方形 panel 是製程載體，不代表特定尺寸、材料或供應商已成標準或量產。
next_trigger: 客戶產品公開 panel 長寬、厚度、材料與 qualification。
-->

<!-- knowledge_edge
edge_id: KG-PLP-I02
view: industry
from_id: concept:panel-level-packaging
to_id: metric:area-utilization
relation: measured_by
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C2,MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C4
note_refs:
evidence_state: inference
commercial_stage: capability
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-02
review_due: 2026-08-23
status: active
boundary: 面積利用率是幾何分子之一，不能單獨證明每個合格封裝成本較低。
next_trigger: 同一產品在 wafer／panel 路徑的可排數、good-package yield、cycle time 與成本。
-->

<!-- knowledge_edge
edge_id: KG-PLP-I03
view: industry
from_id: concept:panel-level-packaging
to_id: capability:uniformity-control
relation: requires
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C2
note_refs:
evidence_state: verified
commercial_stage: qualification
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-06-25
review_due: 2026-08-23
status: active
boundary: Lam 明列大面積 uniformity 為挑戰；沒有客戶線分布、規格與良率資料可判定問題已解決。
next_trigger: 具名 panel process 的 across-panel uniformity 與 yield correlation。
-->

<!-- knowledge_edge
edge_id: KG-PLP-I04
view: industry
from_id: concept:panel-level-packaging
to_id: capability:yield-management
relation: requires
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C2,MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C4
note_refs:
evidence_state: inference
commercial_stage: qualification
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-02
review_due: 2026-08-23
status: active
boundary: 良率是單位成本必要分母，但本輪沒有具名產品 good-package yield 或報廢成本。
next_trigger: 客戶披露一致定義的 panel good-package yield、可靠度與成本。
-->

<!-- knowledge_edge
edge_id: KG-PLP-I05
view: industry
from_id: concept:panel-level-packaging
to_id: metric:panel-throughput
relation: measured_by
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C2,MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C4
note_refs:
evidence_state: inference
commercial_stage: qualification
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-02
review_due: 2026-08-23
status: active
boundary: 大 panel 的理論輸出必須扣除 cycle time 與設備利用率；現有來源沒有可比 throughput 數字。
next_trigger: 具名工具在客戶線的 panels per hour、cycle time 與 uptime。
-->

<!-- knowledge_edge
edge_id: KG-PLP-I06
view: industry
from_id: concept:panel-level-packaging
to_id: standard:panel-size
relation: requires
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C2,MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C3
note_refs:
evidence_state: verified
commercial_stage: concept
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-06-25
review_due: 2026-08-23
status: active
boundary: Lam 明示 ecosystem 仍在決定 panel size，Applied 的 510x515mm or more 只是能力／路線敘述，不是統一標準。
next_trigger: OSAT、設備、材料與基板供應鏈採用可核對的共同 form factor。
-->

<!-- knowledge_edge
edge_id: KG-PLP-I07
view: industry
from_id: concept:panel-level-packaging
to_id: process:panel-ecd
relation: includes
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C3
note_refs:
evidence_state: verified
commercial_stage: planned
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-05-03
review_due: 2026-08-23
status: active
boundary: NEXX 具 large-area panel ECD 技術且交易簽約；交易完成、客戶 qualification 與量產收入仍未證。
next_trigger: Acquisition closing、產品整合、具名客戶出貨與財務貢獻。
-->

<!-- knowledge_edge
edge_id: KG-PLP-I08
view: industry
from_id: concept:panel-level-packaging
to_id: group:packtest
relation: routes_to
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C5
note_refs:
evidence_state: unverified
commercial_stage: application_opportunity
materiality: unknown
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-02
review_due: 2026-10-31
status: active
boundary: OSAT 是 process integration 搜尋路由，沒有 universe 公司具名 panel HVM 與財務證據。
next_trigger: OSAT 與客戶雙向確認 panel form factor、qualification、量產與財務。
-->

<!-- knowledge_edge
edge_id: KG-PLP-I09
view: industry
from_id: concept:panel-level-packaging
to_id: group:semiequip
relation: routes_to
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C5
note_refs:
evidence_state: unverified
commercial_stage: application_opportunity
materiality: unknown
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-02
review_due: 2026-10-31
status: active
boundary: 多種 panel tool 形成設備搜尋路由，不證明台灣設備商能處理目標尺寸或已通過客戶量產資格。
next_trigger: 具名工具、panel size、客戶 qualification、量產出貨與收入。
-->

<!-- knowledge_edge
edge_id: KG-PLP-I10
view: industry
from_id: concept:panel-level-packaging
to_id: group:pcb
relation: routes_to
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C5
note_refs:
evidence_state: unverified
commercial_stage: application_opportunity
materiality: unknown
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-02
review_due: 2026-10-31
status: active
boundary: 大型基板與 form factor 是 PCB／載板研究入口，沒有 universe 公司具名 PLP 客戶、qualification 或財務證據。
next_trigger: 基板商與客戶對同一 panel product、尺寸、量產與財務雙向核對。
-->

<!-- knowledge_edge
edge_id: KG-PLP-I11
view: industry
from_id: concept:panel-level-packaging
to_id: concept:fan-out-packaging
relation: includes
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C6,MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C23,MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C24
note_refs:
evidence_state: verified
commercial_stage: capability
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-09-12
status: active
boundary: Fan-out 是 PLP 常見封裝架構，但 SEMI 只說 many applications include fan-out；不能把所有 PLP 都定義成 fan-out，也不能把 fan-out 自動等同 panel form factor。
next_trigger: 具名產品同時公開 fan-out architecture、carrier format、process flow 與 qualification。
-->

<!-- knowledge_edge
edge_id: KG-PLP-I12
view: industry
from_id: concept:panel-level-packaging
to_id: process:chip-first-fan-out
relation: includes
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C6
note_refs:
evidence_state: verified
commercial_stage: capability
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-09-12
status: active
boundary: Chip-first 指先放置／包封晶粒再形成 RDL 的先後順序；它不指定唯一 panel size，也不證明 die shift、warpage、yield 或 cost 已達量產要求。
next_trigger: 同一 chip-first panel product 公布 die-shift distribution、RDL alignment、good-package yield 與 customer release。
-->

<!-- knowledge_edge
edge_id: KG-PLP-I13
view: industry
from_id: concept:panel-level-packaging
to_id: process:chip-last-fan-out
relation: includes
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C6
note_refs:
evidence_state: verified
commercial_stage: capability
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-09-12
status: active
boundary: Chip-last／RDL-first 指先形成 RDL 再接合晶粒；降低 RDL 製作期間的 die-shift 問題不等於接合、封裝後良率、可靠度或成本已通過。
next_trigger: 同一 chip-last panel product 公布 RDL yield、die attach／mold result、customer qualification 與 HVM output。
-->

<!-- knowledge_edge
edge_id: KG-PLP-I14
view: industry
from_id: concept:panel-level-packaging
to_id: component:reconstituted-panel
relation: uses_component
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C6
note_refs:
evidence_state: verified
commercial_stage: capability
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-09-12
status: active
boundary: 重構面板是把 singulated dies 重新排列並固定後供批次加工的中間載體；它不一定留在最終 package，也不能替 package substrate 或 customer product 身分。
next_trigger: 具名產品公開 carrier／mold stack、release、RDL、singulation 與 final package cross-section。
-->

<!-- knowledge_edge
edge_id: KG-PLP-I15
view: industry
from_id: concept:panel-level-packaging
to_id: component:fine-pitch-rdl
relation: uses_component
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C6,MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C7
note_refs:
evidence_state: verified
commercial_stage: capability
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-09-12
status: active
boundary: Fraunhofer 與 ASE 都把 RDL 放在 fan-out 核心，ASE 並列出自家 platform line-space；單一 L/S 數字不證明跨面板 uniformity、yield、reliability 或 production release。
next_trigger: 同一 panel product 公布 RDL stack、across-panel distribution、defect／yield correlation 與 customer qualification。
-->

<!-- knowledge_edge
edge_id: KG-PLP-I16
view: industry
from_id: concept:panel-level-packaging
to_id: standard:semi-3d20-panel-characteristics
relation: requires
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C6
note_refs:
evidence_state: verified
commercial_stage: concept
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-09-12
status: active
boundary: 3D20 管面板特性，3D23 另管玻璃承載板。7501 核准修訂活動及舊版被取代標示，不足以確認 310 毫米條文內容、設備互通或量產。
next_trigger: OSAT、設備與材料鏈對同一 panel format 公開 carrier spec、FOUP／loadport compatibility 與 production qualification。
-->

<!-- knowledge_edge
edge_id: KG-PLP-I17
view: industry
from_id: concept:panel-level-packaging
to_id: component:panel-foup
relation: uses_component
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C9
note_refs:
evidence_state: verified
commercial_stage: concept
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-13
review_due: 2026-09-12
status: active
boundary: E181 公開摘要把 Panel FOUP 定義為運送與儲存載具並列出現行 510–515mm／600mm subordinate standards；未列 310mm 不代表專有載具不存在或產線不可行。
next_trigger: 正式 310mm FOUP standard 發布，並由具名載具與產線公布版本化採用、槽位、支撐及搬運相容結果。
-->

<!-- knowledge_edge
edge_id: KG-PLP-I18
view: industry
from_id: concept:panel-level-packaging
to_id: component:panel-foup-load-port
relation: requires
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C10
note_refs:
evidence_state: verified
commercial_stage: concept
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-13
review_due: 2026-09-12
status: active
boundary: E182 公開摘要證明 load port 是製程設備端的 FOUP 裝卸介面並涵蓋自動搬運；不證明 ASE 310mm line 或任何跨廠牌組合已互通。
next_trigger: 具名 310mm FOUP、load port、設備與搬運系統對同一發布版本完成 interoperability test。
-->

<!-- knowledge_edge
edge_id: KG-PLP-I19
view: industry
from_id: concept:panel-level-packaging
to_id: stage:310mm-panel-interface-standardization
relation: passes_through
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C11
note_refs:
evidence_state: verified
commercial_stage: planned
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-13
review_due: 2026-09-12
status: retired
boundary: SEMI Doc 7405 只證明 310mm square Panel FOUP 新標準活動與 projected timetable；activity approval 不是 ballot、TC approval、publication、adoption 或 HVM。
next_trigger: Doc 7405 或後繼編號正式發布，3D20／E181／E182 對應 310mm 版本完成，且具名產線公開採用。
-->

<!-- knowledge_edge
edge_id: KG-PLP-I20
view: industry
from_id: concept:panel-level-packaging
to_id: process:panel-good-output-cost-passport
relation: requires
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C14,MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C15,MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C16
note_refs:
evidence_state: inference
commercial_stage: validation
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-14
review_due: 2026-09-12
status: active
boundary: 五本帳是研究中心依 ASE／SEMI 名目尺寸與 Lam 良率／throughput／cost 邊界建立的比較框架，不是共同標準、實測 panel／wafer A/B test 或公司降本證據。
next_trigger: 同一具名產品與版本公布 carrier identity、usable layout、final good disposition、good units per hour、完整 cost per good package 與連續批次不確定度。
-->

<!-- knowledge_edge
edge_id: KG-PLP-I21
view: industry
from_id: concept:panel-level-packaging
to_id: metric:gross-carrier-area-to-good-package-contract
relation: measured_by
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C15,MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C16
note_refs:
evidence_state: inference
commercial_stage: validation
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-14
review_due: 2026-09-12
status: active
boundary: 310×310 方形對直徑 300mm 圓形的 35.9536891656% 只是不扣邊緣的 N=1 名目幾何；沒有 usable map、site layout、yield、time 或 cost 分母，不能當面積利用率、合格產出或降本效果。
next_trigger: 同一 package outline 與 revision 在 wafer／panel 路徑提供 usable map、候選位置、final good units、panel／wafer per hour、uptime、scrap、cost scope 與 customer qualification。
-->

<!-- knowledge_edge
edge_id: KG-PLP-C05
view: company
from_id: company:3711
to_id: concept:panel-level-packaging
relation: develops_packaging
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C20
note_refs:
evidence_state: verified
commercial_stage: planned
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-27
review_due: 2026-10-23
status: active
boundary: 接續C04：ASE舊文章的2027第一季投產目標，不是10/10實際投產、客戶放行或收入；不升級commercial_stage或獨佔性。
next_trigger: 同一310x310平台的實際production release、具名客戶qualification、連續良率與throughput；前瞻日期不自動過關。
-->

<!-- knowledge_edge
edge_id: KG-PLP-I22
view: industry
from_id: concept:panel-level-packaging
to_id: stage:310mm-panel-interface-standardization
relation: passes_through
claim_refs: MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C17,MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C18,MI-2026-08-02-PANEL-LEVEL-PACKAGING-READINESS#C19
note_refs:
evidence_state: verified
commercial_stage: planned
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-10-10
review_due: 2026-10-23
status: active
boundary: 接續I19：7453的CER列Passed，7498僅啟動另一panel交接介面活動；同SEMI群組不算獨立產品驗收。未核正式出版版號、具名設備採用、互通或客戶放行。
next_trigger: 7453正式出版及程序結果、7498後續與scope配對，再核同版本產線互通和產品放行，不把Loadport同名當同介面。
-->
