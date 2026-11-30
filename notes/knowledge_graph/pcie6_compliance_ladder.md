# PCIe 6 高速連線的測試與部署階梯

11/30文章新增Hyve與Astera Labs合作案例：同一公告中的架構測試、商務接洽、預期可供應
與客戶正式部署須分開。Apex系統仍預期2027年第一季可供應，不把供應商測試改作已上線
的客戶驗收；不新增台股受惠線，也不刷新既有公司邊期限。

<!-- knowledge_graph_meta
schema_version: 1
graph_id: pcie6-compliance-ladder
root_node_id: concept:pcie6-deployment-readiness
label: PCIe 6 高速連線的測試與部署階梯
summary: 分開鏈路正確性、公開列名、供應商測試與客戶部署；10/12清單21筆64GT/s及8/24的19列歷史保留。Hyve與Astera的Apex可供應目標仍是2027Q1，合作和測試不代替驗收或財務，原公司邊不升級。
article_ids: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER
status: active
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I01
view: industry
from_id: organization:pci-sig
to_id: concept:pcie6-deployment-readiness
relation: owns_platform
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C14,MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C16,MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C23
note_refs:
evidence_state: verified
commercial_stage: ecosystem
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-24
review_due: 2026-08-31
status: active
boundary: PCI-SIG 維護測試角色 必要項 互通門檻與 Integrators List；2026-08-24 清單已有 19 筆 64 GT/s 列項，但沒有逐項原始結果、完整互通矩陣、production fleet 或財務。
next_trigger: 把具名 64 GT/s 列項接到受測邊界 必要測項 interop 對手 有效分母與客戶部署。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I02
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: standard:pcie6
relation: uses_standard
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C14
note_refs:
evidence_state: verified
commercial_stage: concept
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-08-19
status: active
boundary: PCIe 6.x 測試角色與部分必要項已由工作坊政策界定；制度存在不等於特定產品通過或部署。
next_trigger: 可定位的產品 角色 connector 邊界 pass revision rate 與 lane 結果。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I03
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: stage:official-compliance
relation: passes_through
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C14,MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C16,MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C23
note_refs:
evidence_state: verified
commercial_stage: validation
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-24
review_due: 2026-08-31
status: active
boundary: Workshop 提供 64 GT/s official testing，且清單已列出具名產品；公開資料仍未提供每列的原始 test-area 結果與互通分母。
next_trigger: PCI-SIG 或 lab 公開具名 64 GT/s 原始結果 必要測項與互通對手。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I04
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: stage:integrators-listing
relation: passes_through
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C13,MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C16,MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C23
note_refs:
evidence_state: verified
commercial_stage: platform_listing
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-24
review_due: 2026-08-31
status: retired
boundary: 2026-08-24 清單已有 19 筆 PCIe 6.x 64 GT/s 列項；這只前進官方列名時鐘，不把不同列拼成同一 platform，也不等於客戶部署或財務。
next_trigger: 每列補齊測試日 送表日 列名日 必要測項 interop 對手與 production platform。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-C01
view: company
from_id: company:astera-labs
to_id: concept:pcie6-deployment-readiness
relation: produces
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C3,MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C23
note_refs:
evidence_state: verified
commercial_stage: production
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-24
review_due: 2026-08-31
status: active
boundary: 公司宣稱 portfolio ramp production；2026-08-24 清單另有 Astera retimer 與 switch 的 64 GT/s 列項，但不等於同一具名 fleet 部署或公司財務。
next_trigger: Official listing 與客戶端 production topology 部署的雙向證據。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-C02
view: company
from_id: company:micron
to_id: concept:pcie6-deployment-readiness
relation: produces
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C4,MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C23
note_refs:
evidence_state: verified
commercial_stage: production
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-24
review_due: 2026-08-31
status: active
boundary: Micron 宣稱 9650 SSD high-volume production，2026-08-24 清單另列 9650 Max／Pro；仍沒有具名客戶 fleet 分母、利用率或財務拆分。
next_trigger: 客戶平台實際部署 利用率 數量與財務共同鍵。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-C03
view: company
from_id: company:8299
to_id: concept:pcie6-deployment-readiness
relation: reaches_stage
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C23
note_refs:
evidence_state: verified
commercial_stage: platform_listing
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-24
review_due: 2026-08-31
status: active
boundary: PCI-SIG 清單可定位 Phison PS7161 x16 linear redriver 與 PS5303 x4 SSD controller 的 64 GT/s 列項；沒有具名客戶 topology、production fleet、出貨、收入、毛利或現金流，不得由列名推成受惠。
next_trigger: 群聯與平台或客戶雙向公布 PS7161／PS5303 qualification、部署量、出貨與同期間財務。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I05
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: component:pcie-retimer
relation: includes
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C3,MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C23
note_refs:
evidence_state: verified
commercial_stage: production
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-24
review_due: 2026-08-31
status: active
boundary: 64 GT/s 清單已有三筆 retimer；列名不提供完整 interop 對手或 multi-vendor production topology。
next_trigger: Retimer 列項與 host switch endpoint 的同一 production topology。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I06
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: component:pcie-fabric-switch
relation: includes
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C3,MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C23
note_refs:
evidence_state: verified
commercial_stage: production
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-24
review_due: 2026-08-31
status: active
boundary: 64 GT/s 清單已有四筆 switch／bridge；不證明它們與具名 host endpoint retimer 組合已部署。
next_trigger: Switch 與獨立 host endpoint retimer 的 64 GT/s 測試及客戶部署。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I07
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: product:micron-9650
relation: includes
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C4,MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C23
note_refs:
evidence_state: verified
commercial_stage: production
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-24
review_due: 2026-08-31
status: active
boundary: 9650 同時有公司量產聲明與 64 GT/s 公開列項；不代表完整 PCIe 6 生態系或客戶部署完成。
next_trigger: 9650 與具名 production host switch retimer 組合。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I08
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: stage:vendor-interoperability
relation: passes_through
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C3
note_refs:
evidence_state: verified
commercial_stage: validation
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2025-05-01
review_due: 2026-09-15
status: active
boundary: 公司 lab 與客戶 qualification 是 vendor interop 證據；測試矩陣與客戶未完整公開。
next_trigger: 至少兩家獨立元件供應商公開拓撲 速率 firmware 與可重現結果。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I09
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: stage:pcie6-platform-deployment
relation: passes_through
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C24
note_refs:
evidence_state: unverified
commercial_stage: deployment
materiality: unknown
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-24
review_due: 2026-09-15
status: active
boundary: 完整 production fleet 是尚未由現有來源證實的未來節點。
next_trigger: 具名客戶揭露完整平台 元件組合 部署量與實際運行結果。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I10
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: group:ipdesign
relation: routes_to
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C7
note_refs:
evidence_state: unverified
commercial_stage: application_opportunity
materiality: unknown
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-03
review_due: 2026-08-10
status: active
boundary: 只建立高速介面 IC 搜尋路由；沒有 universe 公司具名 compliance design win 或財務曝險。
next_trigger: 平台端與公司端雙向確認產品 64 GT/s qualification 出貨與財務。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I11
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: group:serverodm
relation: routes_to
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C7
note_refs:
evidence_state: unverified
commercial_stage: application_opportunity
materiality: unknown
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-03
review_due: 2026-08-10
status: active
boundary: 只建立 server platform 搜尋路由；不證明具名 PCIe 6 fleet 訂單或收入。
next_trigger: 客戶與 ODM 雙向公布完整平台 qualification 部署與財務貢獻。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I12
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: group:pcb
relation: routes_to
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C7
note_refs:
evidence_state: unverified
commercial_stage: application_opportunity
materiality: unknown
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-03
review_due: 2026-08-10
status: active
boundary: 只建立 64 GT/s 板材與訊號路由；不證明具名 stack-up qualification 份額或財務。
next_trigger: 平台與 PCB CCL 公司雙向確認材料 stack-up qualification 出貨與財務貢獻。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I13
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: process:pcie-pam4-signaling
relation: includes
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C8,MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C12
note_refs:
evidence_state: verified
commercial_stage: capability
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-09-12
status: active
boundary: PAM4 是 64 GT/s 實體層機制；規格採用不等於具名產品已通過電氣與協定測試。
next_trigger: 具名產品在公開測試中揭露 PAM4 通道條件 BER 與通過狀態。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I14
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: concept:pcie-flit-mode
relation: includes
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C8
note_refs:
evidence_state: verified
commercial_stage: capability
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-09-12
status: active
boundary: 固定 256 Byte Flit 是錯誤控制的共同資料單元；支援 Flit 不等於應用層工作負載正確。
next_trigger: 具名主機 終端與交換元件公開 Flit negotiation 及錯誤恢復結果。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I15
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: capability:pcie-error-control
relation: requires
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C8
note_refs:
evidence_state: verified
commercial_stage: capability
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-09-12
status: active
boundary: FEC CRC 與 replay 共同管理錯誤；具備機制不表示連線零錯誤或無重送延遲。
next_trigger: 公開 FBER FEC 可修正範圍 CRC 未修正錯誤與 replay 統計。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I16
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: metric:pcie-first-bit-error-rate
relation: measured_by
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C8
note_refs:
evidence_state: verified
commercial_stage: capability
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-09-12
status: active
boundary: FBER 是規格錯誤模型的一個量測；本文沒有具名產品的實測樣本 分布或誤差。
next_trigger: 具名裝置在可重現通道條件下公布 FBER 與錯誤聚集結果。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I17
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: stage:pcie-electrical-testing
relation: passes_through
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C9,MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C25
note_refs:
evidence_state: inference
commercial_stage: validation
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-08-19
status: active
boundary: 電氣測試是相容性計畫的一個正式區域；區域存在不表示具名產品已通過目標速率。
next_trigger: PCI-SIG 或供應商公開具名 64 GT/s electrical pass 與測試條件。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I18
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: stage:pcie-configuration-testing
relation: passes_through
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C9,MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C25
note_refs:
evidence_state: inference
commercial_stage: validation
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-08-19
status: active
boundary: 設定空間測試檢查能力宣告與存取行為；不能由電氣結果替代，也不代表具名產品已通過。
next_trigger: 具名產品公開 configuration test 模組版本與通過狀態。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I19
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: stage:pcie-link-protocol-testing
relation: passes_through
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C9,MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C25
note_refs:
evidence_state: inference
commercial_stage: validation
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-08-19
status: active
boundary: 鏈路協定測試是獨立成績單；不能由能連線或支援 Flit 推成完整通過。
next_trigger: 具名產品公開 link protocol 模組版本 速率與通過結果。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I20
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: stage:pcie-transaction-protocol-testing
relation: passes_through
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C9,MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C25
note_refs:
evidence_state: inference
commercial_stage: validation
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-08-19
status: active
boundary: 交易協定測試檢查讀寫 回覆與排序；不能由實體層眼圖或單次互通替代。
next_trigger: 具名產品公開 transaction protocol 模組版本與通過結果。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I21
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: stage:pcie6-financial-attribution
relation: passes_through
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C7,MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C25
note_refs:
evidence_state: unverified
commercial_stage: financial
materiality: unknown
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-09-12
status: active
boundary: 技術驗證與列名不能直接推成台灣供應商收入 毛利或現金流；本輪沒有公司雙向財務證據。
next_trigger: 平台端具名產品與供應商端同期間出貨 份額 價格 收入及毛利雙向核對。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I22
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: concept:pcie-test-object-contract
relation: requires
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C15
note_refs:
evidence_state: inference
commercial_stage: qualification
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-08-19
status: active
boundary: 測試物件合約是研究中心整理由制度欄位推出的證據框架，不是 PCI-SIG 新增的認證名稱或產品成熟度分數。
next_trigger: 第一項 64 GT/s 公開列名能重建物件 角色 邊界 必要測項 互通與列名日期。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I23
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: stage:pcie-component-specific-testing
relation: passes_through
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C14
note_refs:
evidence_state: verified
commercial_stage: validation
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-08-19
status: active
boundary: 板卡或系統在 CEM connector 邊界通過不能替邊界後方 redriver 或 retimer 取得元件列名；本文沒有具名元件通過結果。
next_trigger: 具名訊號元件以 component 角色另行完成必要電氣與功能測試。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I24
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: stage:pcie-lane-margining
relation: passes_through
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C14
note_refs:
evidence_state: verified
commercial_stage: validation
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-08-19
status: active
boundary: 工作坊政策把 lane margining 列為 5.0 與 6.x AIC System 必要測項；必要性不表示任何具名產品已通過或長期部署穩定。
next_trigger: 具名 64 GT/s AIC 與 System 公開 lane margining 方法 結果與可重現條件。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I25
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: stage:pcie-integrators-eligibility
relation: passes_through
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C16
note_refs:
evidence_state: verified
commercial_stage: platform_listing
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-08-19
status: active
boundary: 80% interoperability 所有必要 compliance tests 與 listing form 共同構成公開列名程序；未立即列名不是測試失敗的直接證據。
next_trigger: 具名產品公開測試日 送表日與 Integrators List date added 並完成 eligibility chain。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I26
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: process:pcie-zero-error-exposure-passport
relation: requires
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C18,MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C19
note_refs:
evidence_state: inference
commercial_stage: validation
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-14
review_due: 2026-09-12
status: active
boundary: 暴露護照是研究中心依 PCIe 分層錯誤架構與零事件方法建立的閱讀框架，不是 PCI-SIG 新增認證；本輪沒有具名產品 counter 或長時間結果。
next_trigger: 具名 PCIe 6 平台公開實計暴露 counter 定義 raw FEC corrected CRC residual replay application 結果及降速重訓停機缺口。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I27
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: metric:pcie-zero-event-upper-error-rate
relation: measured_by
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C17,MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C19
note_refs:
evidence_state: inference
commercial_stage: validation
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-14
review_due: 2026-09-12
status: active
boundary: 零事件上界只有在事件定義 實計分母 同質固定率與獨立性成立時適用；假想 10^12 bits 算例不是產品 BER 合規門檻或比較。
next_trigger: 具名測試同時揭露實計分母 零事件定義 模型適用性與可獨立重算的單側界線。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I28
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: metric:pcie-lane-margining-evidence-contract
relation: measured_by
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C20,MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C21,MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C22
note_refs:
evidence_state: inference
commercial_stage: validation
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-23
review_due: 2026-09-23
status: active
boundary: PCI-SIG 與 Keysight 文件只支持功能語意 測項與角色程序分界；PHY2-7／PHY2-8 的 traceable-metric 文字不能外推到 75-22，本輪也沒有具名 64 GT/s DUT 原始值 共同門檻 field reliability 或公司財務。
next_trigger: 具名 64 GT/s DUT 把角色 port方向 test ID 規格MOI工具 approved system 原始時間電壓 margin 可追溯校正 預先門檻 unit lane環境分母與運行 field結果共同公開。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I29
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: concept:pcie-test-object-contract
relation: requires
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C26
note_refs:
evidence_state: inference
commercial_stage: validation
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-09-13
review_due: 2026-09-30
status: active
boundary: 第141場只列5.0產品及retimer測試 不能把活動序號當作世代或客戶平台驗收的進度；這不撤回第140場歷史 64GT/s既有列項或改變公司曝險。
next_trigger: 追活動自己的正式測試範圍與後續列名 並另取得同一6.x平台版本的資格與部署結果。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-I30
view: industry
from_id: concept:pcie6-deployment-readiness
to_id: stage:integrators-listing
relation: passes_through
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C27
note_refs:
evidence_state: verified
commercial_stage: platform_listing
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-10-12
review_due: 2026-10-19
status: active
boundary: 本輪公開清單21列是3系統11擴充卡3retimer4switch/bridge的可見列數，不是獨立產品或客戶數；歷史19列未重建，不能將差2當作本月新增，也不能將AMD系統角色擴成完整跨廠部署。
next_trigger: 新列名補齊受測物件 版本 必要測試 原始結果 interop對手 測試及送表日期，再另追同一客戶部署。
-->

<!-- knowledge_edge
edge_id: KG-PCIE6-C04
view: company
from_id: company:amd
to_id: concept:pcie6-deployment-readiness
relation: reaches_stage
claim_refs: MI-2026-08-03-PCIE6-COMPLIANCE-LADDER#C27
note_refs:
evidence_state: verified
commercial_stage: platform_listing
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-10-12
review_due: 2026-10-19
status: active
boundary: AMD EPYC 9006在帶CEM插槽的System類別列64GT/s x16及10/5列名日，Identifier與Function空白；只到該公開受測角色，不代表全CPU家族 每張主板 所有韌體或Helios部署，亦無收入或台股財務橋接。
next_trigger: AMD與測試方公開同一板 韌體 版本 互通對手及客戶配置，再核對驗收 出貨與財務；列名撤回或邊界縮窄時追加修正。
-->
