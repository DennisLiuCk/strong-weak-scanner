# 燃氣設備預約、轉單與交付

以GE Vernova季度披露為案例，分開看預約、正式訂單、預付款與設備交付。
產業視圖列出後續查核欄位；公司視圖只記錄已披露的設備出貨，未連接台廠收入。

<!-- knowledge_graph_meta
schema_version: 1
graph_id: power-equipment-conversion
root_node_id: product:gas-power-equipment
label: 燃氣設備預約與交付
summary: 俄亥俄州個案收款過半、設備仍未出貨。分開看預約、施工、現金與交付，不將單一案例外推到其他訂單。
article_ids: MI-2026-09-10-POWER-EQUIPMENT-CONVERSION
status: active
-->

<!-- knowledge_edge
edge_id: KG-PEC-C01
view: company
from_id: company:ge-vernova
to_id: product:gas-power-equipment
relation: produces
claim_refs: MI-2026-09-10-POWER-EQUIPMENT-CONVERSION#C2,MI-2026-09-10-POWER-EQUIPMENT-CONVERSION#C9
note_refs:
evidence_state: verified
commercial_stage: production
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-10-28
review_due: 2027-01-28
status: active
boundary: 只證實GE Vernova披露2026Q3全球燃氣設備出貨5 GW；不是同季工廠產出或現場驗收，未辨認資料中心客戶或台灣供應商收入。
next_trigger: 下一季度同口徑出貨與具名客戶文件。
-->

<!-- knowledge_edge
edge_id: KG-PEC-I01
view: industry
from_id: product:gas-power-equipment
to_id: metric:gas-backlog-and-reservations
relation: measured_by
claim_refs: MI-2026-09-10-POWER-EQUIPMENT-CONVERSION#C12,MI-2026-09-10-POWER-EQUIPMENT-CONVERSION#C2,MI-2026-09-10-POWER-EQUIPMENT-CONVERSION#C9
note_refs:
evidence_state: inference
commercial_stage: planned
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-12-28
review_due: 2027-01-28
status: active
boundary: Q3欄位可作約數算術銜接，轉單是既有承諾內部移動；含預約合計不是全部正式訂單，未計產業轉換率、投運率或台廠營收。
next_trigger: 同定義的新增預約、既有預約轉單、出貨及季末存量。
-->

<!-- knowledge_edge
edge_id: KG-PEC-I02
view: industry
from_id: product:gas-power-equipment
to_id: capability:gas-project-construction-readiness
relation: requires
claim_refs: MI-2026-09-10-POWER-EQUIPMENT-CONVERSION#C12,MI-2026-09-10-POWER-EQUIPMENT-CONVERSION#C4
note_refs:
evidence_state: inference
commercial_stage: planned
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-12-28
review_due: 2027-01-28
status: active
boundary: 從GE Vernova所述轉單流程提出施工查核問題，未證實每個客戶專案已完成準備。
next_trigger: 公司或客戶提供管線、工程總包及設備時程的配對。
-->

<!-- knowledge_edge
edge_id: KG-PEC-I03
view: industry
from_id: product:gas-power-equipment
to_id: metric:equipment-prepayments-and-obligations
relation: measured_by
claim_refs: MI-2026-09-10-POWER-EQUIPMENT-CONVERSION#C3,MI-2026-09-10-POWER-EQUIPMENT-CONVERSION#C5,MI-2026-09-10-POWER-EQUIPMENT-CONVERSION#C8,MI-2026-09-10-POWER-EQUIPMENT-CONVERSION#C11,MI-2026-09-10-POWER-EQUIPMENT-CONVERSION#C12
note_refs:
evidence_state: inference
commercial_stage: planned
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-12-28
review_due: 2027-01-28
status: active
boundary: 據管理層，SoftBank 俄亥俄州案在出貨前已收逾半合約款；新季合約負債是合併口徑且增量含Prolec GE收購，不是全部燃氣SRA預收；期末存量不等九個月收入流量，亦不能換算設備GW或推具名電廠投運。
next_trigger: 同口徑負債、認列收入與收購影響調節，再追同一客戶交付及投運配對。
-->

<!-- knowledge_edge
edge_id: KG-PEC-I04
view: industry
from_id: product:gas-power-equipment
to_id: stage:gas-equipment-commissioning
relation: passes_through
claim_refs: MI-2026-09-10-POWER-EQUIPMENT-CONVERSION#C6
note_refs:
evidence_state: inference
commercial_stage: planned
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-09-10
review_due: 2026-10-31
status: active
boundary: 出貨後仍須現場安裝及測試；管理層產出與投運展望尚待驗證，沒有統一專案交期。
next_trigger: 實際季度產出及具名專案的安裝、測試與投運文件。
-->
