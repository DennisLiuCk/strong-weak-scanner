# 資料中心分期交付

同一園區已有租客時，按工程期別分開查看融資、初次通電及資料廳交付。本圖以Beacon Point
作具名案例；公司公布的未來目標保留為規劃階段，沒有台灣供應商收入歸因。

<!-- knowledge_graph_meta
schema_version: 1
graph_id: dc-phase-delivery
root_node_id: concept:dc-phase-delivery
label: 資料中心分期交付
summary: 分開各期融資、交付與新案搬遷義務。12月簡報把二期租期改列17年並調整比較值，仍不等融資、AI驗收或實收。新案規劃不推台廠收入。
article_ids: MI-2026-09-10-DC-PHASE-DELIVERY
status: active
-->

<!-- knowledge_edge
edge_id: KG-DCP-C01
view: company
from_id: company:hut8
to_id: concept:dc-phase-delivery
relation: plans_deployment
claim_refs: MI-2026-09-10-DC-PHASE-DELIVERY#C2,MI-2026-09-10-DC-PHASE-DELIVERY#C11
note_refs:
evidence_state: verified
commercial_stage: planned
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-11-04
review_due: 2026-12-07
status: active
boundary: 只證實公司公布兩期租約、Q3工程階段及交付目標；planned保留，未證實客戶驗收、如期上線、起租或台灣公司訂單。
next_trigger: 官方文件披露各期實際交付與驗收，或調整原時程。
-->

<!-- knowledge_edge
edge_id: KG-DCP-C02
view: company
from_id: company:hut8
to_id: concept:dc-phase-delivery
relation: plans_deployment
claim_refs: MI-2026-09-10-DC-PHASE-DELIVERY#C13,MI-2026-09-10-DC-PHASE-DELIVERY#C14,MI-2026-09-10-DC-PHASE-DELIVERY#C16,MI-2026-09-10-DC-PHASE-DELIVERY#C18
note_refs:
evidence_state: verified
commercial_stage: planned
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-12-01
review_due: 2026-12-14
status: active
boundary: 只支持12/1另案18年租約與2027Q2自營AI改造及預期起租；200MW是公用電力而非IT容量。舊使用者搬遷通知及買斷義務不等已搬空、AI驗收或實付。不能刷新Beacon Point舊線或推台廠財務。
next_trigger: 同案合約起租、改造完成、客戶接收及實際現金流，而非集團租約總額。
-->

<!-- knowledge_edge
edge_id: KG-DCP-C03
view: company
from_id: company:hut8
to_id: concept:dc-phase-delivery
relation: plans_deployment
claim_refs: MI-2026-09-10-DC-PHASE-DELIVERY#C17,MI-2026-09-10-DC-PHASE-DELIVERY#C19
note_refs:
evidence_state: verified
commercial_stage: planned
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-12-01
review_due: 2026-12-21
status: active
boundary: 單列12月簡報的二期租期及比較基準調整；四案資本支出及已融資總額不填二期或新案資金。不是新交付或實收，不延展C01/I04舊工程融資線。
next_trigger: 修改後同一期租約、具名融資與付款條件及實際履約，而非重述多案TCV。
-->

<!-- knowledge_edge
edge_id: KG-DCP-I01
view: industry
from_id: concept:dc-phase-delivery
to_id: stage:dc-phase-financing
relation: passes_through
claim_refs: MI-2026-09-10-DC-PHASE-DELIVERY#C1,MI-2026-09-10-DC-PHASE-DELIVERY#C3
note_refs:
evidence_state: inference
commercial_stage: planned
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-09-10
review_due: 2026-10-10
status: retired
boundary: 此為逐期查證框架，第一期已融資不能證明第二期同樣完成；不作全產業信用結論。
next_trigger: 第二期融資完成公告及明確資金用途。
-->

<!-- knowledge_edge
edge_id: KG-DCP-I02
view: industry
from_id: concept:dc-phase-delivery
to_id: stage:dc-initial-energization
relation: passes_through
claim_refs: MI-2026-09-10-DC-PHASE-DELIVERY#C1,MI-2026-09-10-DC-PHASE-DELIVERY#C4
note_refs:
evidence_state: inference
commercial_stage: planned
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-09-10
review_due: 2026-10-10
status: active
boundary: 初次通電是獨立工程節點，原文件是未來目標，並未代表IT設備已安裝或可用。
next_trigger: 實際送電文件及涵蓋工程範圍。
-->

<!-- knowledge_edge
edge_id: KG-DCP-I03
view: industry
from_id: concept:dc-phase-delivery
to_id: stage:dc-data-hall-delivery
relation: passes_through
claim_refs: MI-2026-09-10-DC-PHASE-DELIVERY#C1,MI-2026-09-10-DC-PHASE-DELIVERY#C4
note_refs:
evidence_state: inference
commercial_stage: planned
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-09-10
review_due: 2026-10-10
status: active
boundary: 各期初次資料廳交付目標不等於全期容量交付或租金已開始收取。
next_trigger: 客戶驗收、實際交付規模與起租條件。
-->

<!-- knowledge_edge
edge_id: KG-DCP-I04
view: industry
from_id: concept:dc-phase-delivery
to_id: stage:dc-phase-financing
relation: passes_through
claim_refs: MI-2026-09-10-DC-PHASE-DELIVERY#C9,MI-2026-09-10-DC-PHASE-DELIVERY#C12
note_refs:
evidence_state: inference
commercial_stage: planned
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-11-04
review_due: 2026-12-07
status: active
boundary: 接續I01的查證框架：Q3季報仍稱二期融資在推進；母公司revolver、實際動用與該期資金分開，沒有交付或台廠受惠歸因。
next_trigger: 第二期具名融資完成、資金用途及條件，或同一期別工程與交付更新。
-->
