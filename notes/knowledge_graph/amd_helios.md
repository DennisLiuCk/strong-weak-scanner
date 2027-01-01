# AMD Helios 部署階梯知識圖譜

本圖把參考設計、整機廠品牌系統化、整櫃資格、開始生產、預計出貨、客戶測試、正式上線與
未來部署分開，並將運算、網路、電力、液冷、控制、配置基準、變更重驗、機械資格與維修責任
接回同一整櫃；沒有交付與公司財務證據前，線條不升級成客戶機群、訂單或獲利。

<!-- knowledge_graph_meta
schema_version: 1
graph_id: amd-helios
root_node_id: product:amd-helios
label: AMD Helios 部署階梯
summary: 以參考設計、品牌系統與配置共同鍵追Helios；12/2合作公告新增HPE具名品牌出貨，Microsoft實驗室收貨及初期驗證另列。兩家合作稿不是兩次獨立驗收；品牌出貨、客戶同配置驗收與台廠財務仍分開。
article_ids: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER
status: active
-->

<!-- knowledge_edge
edge_id: KG-HEL-C01
view: company
from_id: company:amd
to_id: product:amd-helios
relation: owns_platform
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C2,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C43,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C44
note_refs:
evidence_state: verified
commercial_stage: production
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-07-23
review_due: 2026-08-09
status: active
boundary: AMD 的生產說法與型號規格不證明客戶收貨、驗收或收入。兩款容量不同，機架頁每顆頻寬有兩種表述，未釐清前不比較實機效能。
next_trigger: AMD 確認實際出貨或 multi-GW deployment，並提供客戶、容量與收入邊界。
-->

<!-- knowledge_edge
edge_id: KG-HEL-C02
view: company
from_id: company:microsoft
to_id: product:amd-helios
relation: tests
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C7,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C29,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C34,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C35,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C39
note_refs:
evidence_state: verified
commercial_stage: validation
materiality: named_product
exclusivity: multi_source
exclusivity_scope: Azure AI 基礎設施同時使用外部方案與 purpose-built silicon，不是 Helios 排他採用。
as_of: 2026-11-23
review_due: 2026-12-05
status: active
boundary: AMD新述研究實驗室秋季收貨與初期驗證，仍不是Microsoft獨立驗收；缺同品牌配置、具名場站及測試範圍。Microsoft活動文的MI300X GA與HDv2 preview不屬MI455X；不升為Helios正式服務或台廠收入。
next_trigger: Microsoft 公開同一品牌配置、場站及驗收，並另列 Azure 產品開放狀態與區域。
-->

<!-- knowledge_edge
edge_id: KG-HEL-C03
view: company
from_id: company:openai
to_id: product:amd-helios
relation: tests
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C29,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C31
note_refs:
evidence_state: verified
commercial_stage: validation
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-10-12
review_due: 2026-10-23
status: active
boundary: AMD 10/12 及 11/3 稱 OpenAI 初始系統已運行，兩次同源。年底仍未核對到具名品牌機櫃及運行日期或範圍；原第四季時程未達，不代表沒有試跑。
next_trigger: OpenAI 確認同一品牌配置、場站、日期與驗收範圍，再分開追正式服務與使用量。
-->

<!-- knowledge_edge
edge_id: KG-HEL-C04
view: company
from_id: company:meta
to_id: product:amd-helios
relation: tests
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C29
note_refs:
evidence_state: verified
commercial_stage: validation
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-10-12
review_due: 2026-10-23
status: active
boundary: AMD 10/12 稱 Meta 初始 Helios 系統已安裝並運行、驗證進行中；不是完整品牌配置驗證通過或 Meta 獨立驗收，採購量與排他性仍未知。
next_trigger: Meta 公開同一品牌配置與場站的驗收結果、日期及部署分母。
-->

<!-- knowledge_edge
edge_id: KG-HEL-C05
view: company
from_id: company:anthropic
to_id: product:amd-helios
relation: plans_deployment
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C5,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C47,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C48
note_refs:
evidence_state: verified
commercial_stage: planned
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-07-21
review_due: 2026-08-09
status: active
boundary: 最高 2 GW 是合作上限，首個 GW 仍預計 2027H1 開始部署。首批有條件取得，可經服務商；全數取得情境的整期支出不是固定金額、已上線容量或 AMD 收入。
next_trigger: Anthropic 或 AMD 確認首批部署開始並提供日期、容量與後續擴張。
-->

<!-- knowledge_edge
edge_id: KG-HEL-C06
view: company
from_id: company:2356
to_id: product:amd-helios
relation: builds_systems
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C6
note_refs:
evidence_state: verified
commercial_stage: ecosystem
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-05-21
review_due: 2026-08-09
status: active
boundary: Inventec 被列為協助打造 Helios-based systems 的夥伴，不等於新增訂單、份額、收入、毛利或現金流。
next_trigger: 2356 公司文件把 Helios／MI450 系列連到量產出貨與可辨識財務足跡。
-->

<!-- knowledge_edge
edge_id: KG-HEL-C07
view: company
from_id: company:3231
to_id: product:amd-helios
relation: builds_systems
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C6
note_refs:
evidence_state: verified
commercial_stage: ecosystem
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-05-21
review_due: 2026-08-09
status: active
boundary: Wistron 生態系列名不等於 Helios 新訂單、分配份額、收入或毛利。
next_trigger: 3231 正式揭露 Helios／MI450 量產、出貨與財務貢獻。
-->

<!-- knowledge_edge
edge_id: KG-HEL-C08
view: company
from_id: company:6669
to_id: product:amd-helios
relation: builds_systems
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C19,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C30
note_refs:
evidence_state: verified
commercial_stage: integration
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-10-12
review_due: 2026-10-23
status: active
boundary: 緯穎 10/12 再列 Helios 主要元件與整合角色；沒有固定品牌 SKU、完整資格、出貨或財務分母，不能把 AMD 所列四家客戶接成緯穎供貨。
next_trigger: 6669 公開版本化品牌產品、整櫃 qualification、客戶／實際出貨與可辨識財務足跡。
-->

<!-- knowledge_edge
edge_id: KG-HEL-C09
view: company
from_id: company:3693
to_id: product:amd-helios
relation: builds_systems
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C6,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C20,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C42
note_refs:
evidence_state: verified
commercial_stage: integration
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-06-01
review_due: 2026-09-15
status: active
boundary: AIC公司頁確認機械架構與展示，10/23另自述平台進量產；仍缺品牌SKU、完整BOM、整櫃資格、客戶驗收、具體出貨及財務分母。不將平台階段詞當AIC品牌系統交付，原整合邊時鐘及材料性保留。
next_trigger: 3693 公開具名 Helios 產品、配置清單、qualification、已發生出貨與財務貢獻。
-->

<!-- knowledge_edge
edge_id: KG-HEL-C10
view: company
from_id: company:3711
to_id: product:amd-helios
relation: develops_packaging
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C6
note_refs:
evidence_state: verified
commercial_stage: ecosystem
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-05-21
review_due: 2026-08-09
status: active
boundary: ASE／SPIL 的 EFB／2.5D 技術開發或資格角色不等於 Helios 專屬訂單、產能利用、收入或獲利。
next_trigger: 3711 公司文件把具名封裝產品連到 Helios／MI450 量產與財務結果。
-->

<!-- knowledge_edge
edge_id: KG-HEL-C11
view: company
from_id: company:6239
to_id: product:amd-helios
relation: develops_packaging
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C6
note_refs:
evidence_state: verified
commercial_stage: ecosystem
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-05-21
review_due: 2026-08-09
status: active
boundary: PTI 的 EFB／2.5D 技術開發或資格角色不等於 Helios 專屬訂單、量產收入或獲利。
next_trigger: 6239 公司文件揭露 Helios／MI450 封裝量產、收入與毛利。
-->

<!-- knowledge_edge
edge_id: KG-HEL-C12
view: company
from_id: company:3037
to_id: product:amd-helios
relation: supports_substrate
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C6
note_refs:
evidence_state: verified
commercial_stage: ecosystem
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-05-21
review_due: 2026-08-09
status: active
boundary: Unimicron 被列為 AMD 載板或先進封裝夥伴，不是 Helios-specific 訂單、份額、收入或毛利證據。
next_trigger: 3037 將具名產品與 Helios／MI450 資格、出貨及財務貢獻連結。
-->

<!-- knowledge_edge
edge_id: KG-HEL-C13
view: company
from_id: company:3189
to_id: product:amd-helios
relation: supports_substrate
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C6
note_refs:
evidence_state: verified
commercial_stage: ecosystem
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-05-21
review_due: 2026-08-09
status: active
boundary: Kinsus 生態系列名不是 Helios-specific 新訂單、分配份額、收入、毛利或現金流。
next_trigger: 3189 公司文件揭露具名 Helios／MI450 載板資格、出貨與財務轉換。
-->

<!-- knowledge_edge
edge_id: KG-HEL-C14
view: company
from_id: company:8046
to_id: product:amd-helios
relation: supports_substrate
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C6
note_refs:
evidence_state: verified
commercial_stage: ecosystem
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-05-21
review_due: 2026-08-09
status: active
boundary: Nan Ya PCB 被列為 AMD 載板或先進封裝夥伴，不等於 Helios-specific 訂單、收入或獲利。
next_trigger: 8046 揭露具名 Helios／MI450 產品資格、量產出貨與財務貢獻。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I01
view: industry
from_id: product:amd-helios
to_id: concept:rack-scale
relation: contains
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C11
note_refs:
evidence_state: inference
commercial_stage: capability
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-08-12
status: retired
boundary: 原線條依 C1 把 Helios 寫成已跨過只有參考設計的階段；C11 已修正此讀法，改由 I13 以參考設計、品牌系統與整櫃資格邊界重建。
next_trigger: 已由 KG-HEL-I13、I14、I22 與 I23 接續；本歷史線條不再參與 active graph。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I02
view: industry
from_id: product:amd-helios
to_id: stage:production
relation: reaches_stage
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C2
note_refs:
evidence_state: verified
commercial_stage: production
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-07-23
review_due: 2026-08-09
status: active
boundary: Production 是製造里程碑，不等於客戶已驗收、部署或 AMD 已認列收入。
next_trigger: AMD 確認開始實際出貨並提供數量或客戶邊界。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I03
view: industry
from_id: product:amd-helios
to_id: stage:shipment
relation: moves_to
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C3
note_refs:
evidence_state: verified
commercial_stage: planned
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-07-20
review_due: 2026-08-09
status: active
boundary: 2026 下半年 shipment 是前瞻時程，不是已出貨數量、時間點或收入。
next_trigger: AMD 或 Microsoft 確認首批 Helios 實際出貨與驗收。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I04
view: industry
from_id: product:amd-helios
to_id: stage:cloud-deployment
relation: moves_to
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C29
note_refs:
evidence_state: verified
commercial_stage: deployment
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-10-12
review_due: 2026-10-23
status: active
boundary: 這條線只表示 AMD 公告的四家初始系統已安裝並運行，不是獨立驗收、雲端 GA 或已知容量；Anthropic 的未來時程不包含在這次初始運行名單，亦不刷新 C11 主時鐘。
next_trigger: 同一品牌配置與場站的客戶確認、部署分母及正式服務狀態。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I05
view: industry
from_id: product:amd-helios
to_id: stage:validation
relation: passes_through
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C4
note_refs:
evidence_state: verified
commercial_stage: validation
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-07-23
review_due: 2026-08-09
status: active
boundary: Meta validation 仍是測試階段，不等於通過、採購量、部署日期或財務結果。
next_trigger: Meta 確認 validation 完成或改採替代平台。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I06
view: industry
from_id: product:amd-helios
to_id: component:efb
relation: uses_packaging
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C6
note_refs:
evidence_state: verified
commercial_stage: ecosystem
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-05-21
review_due: 2026-08-09
status: active
boundary: EFB 技術開發或資格角色不等於已取得 Helios 專屬量產訂單。
next_trigger: AMD 與封裝夥伴可雙向核對產品、資格、量產及財務貢獻。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I07
view: industry
from_id: product:amd-helios
to_id: process:2_5d-3d
relation: uses_packaging
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C6
note_refs:
evidence_state: verified
commercial_stage: ecosystem
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-05-21
review_due: 2026-08-09
status: active
boundary: 2.5D 生態系角色不證明任一台灣封裝商的 Helios 專屬份額或財務貢獻。
next_trigger: 具名產品、量產產能與收入能在 AMD 與夥伴文件雙向核對。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I08
view: industry
from_id: product:amd-helios
to_id: component:substrate
relation: uses_substrate
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C6
note_refs:
evidence_state: verified
commercial_stage: ecosystem
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-05-21
review_due: 2026-08-09
status: active
boundary: 廣泛 AMD 載板合作不是 Helios-specific 訂單、分配份額、收入或毛利。
next_trigger: 載板公司以具名產品連結 Helios／MI450 資格、量產與財務結果。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I09
view: industry
from_id: product:amd-helios
to_id: group:serverodm
relation: routes_to
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C6
note_refs:
evidence_state: verified
commercial_stage: ecosystem
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-05-21
review_due: 2026-08-09
status: active
boundary: 族群路由來自具名夥伴角色，不代表所有 ODM／機構公司都參與或已受惠。
next_trigger: 公司文件揭露具名系統、驗收、量產出貨與財務足跡。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I10
view: industry
from_id: product:amd-helios
to_id: group:packtest
relation: routes_to
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C6
note_refs:
evidence_state: verified
commercial_stage: ecosystem
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-05-21
review_due: 2026-08-09
status: active
boundary: 技術合作與資格認證不等於封測量產、利用率、收入或獲利。
next_trigger: 封裝夥伴揭露具名量產產品與可辨識財務貢獻。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I11
view: industry
from_id: product:amd-helios
to_id: group:pcb
relation: routes_to
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C6
note_refs:
evidence_state: verified
commercial_stage: ecosystem
materiality: adjacent
exclusivity: unknown
exclusivity_scope:
as_of: 2026-05-21
review_due: 2026-08-09
status: active
boundary: 被列名的是廣泛 AMD 載板合作，不能擴張成整個 PCB 族群的 Helios 訂單。
next_trigger: 載板公司以具名產品、資格與量產財務資料完成映射。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I12
view: industry
from_id: product:amd-helios
to_id: concept:purpose-built-silicon
relation: competes_with
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C7
note_refs:
evidence_state: verified
commercial_stage: concept
materiality: adjacent
exclusivity: multi_source
exclusivity_scope: Microsoft 明確表示 Azure AI 基礎設施同時採用外部創新與自家 purpose-built silicon and systems。
as_of: 2026-07-20
review_due: 2026-08-09
status: active
boundary: Helios 成為可部署選項不等於排他標準，新增支出與既有架構份額重分配仍無法分解。
next_trigger: Microsoft 揭露各架構部署範圍、利用率、工作負載或資本支出分配。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I13
view: industry
from_id: product:amd-helios
to_id: concept:rack-scale
relation: contains
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C11,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C12
note_refs:
evidence_state: inference
commercial_stage: integration
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-08-19
status: active
boundary: Helios 是涵蓋運算、網路、電力、液冷、控制軟體與維修的機架級參考設計；這不表示 AMD 直接出售單一成品或任一品牌系統已通過整櫃資格。
next_trigger: 具名 OEM／ODM 品牌系統公開固定配置、整櫃資格與實際交付。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I14
view: industry
from_id: product:amd-helios
to_id: stage:reference-design
relation: reaches_stage
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C10
note_refs:
evidence_state: verified
commercial_stage: concept
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-09-12
status: active
boundary: AMD 現行 FAQ 明示 Helios 是 reference design 且 not a product for sale；這不是品牌型號、量產出貨或客戶部署。
next_trigger: AMD 或 OEM／ODM 公開可採購品牌系統、配置邊界與正式產品文件。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I15
view: industry
from_id: product:amd-helios
to_id: standard:open-rack-wide
relation: uses_standard
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C10,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C12
note_refs:
evidence_state: verified
commercial_stage: concept
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-09-12
status: active
boundary: 採 Open Rack Wide 參考架構不等於任一 Helios 品牌系統取得 OCP 認證、通過客戶資格或已部署。
next_trigger: 具名品牌系統提供 ORW 規格版本、符合性範圍與資格結果。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I16
view: industry
from_id: product:amd-helios
to_id: component:ai-compute-tray
relation: contains
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C12
note_refs:
evidence_state: verified
commercial_stage: integration
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-09-12
status: active
boundary: 參考設計包含 compute tray 角色；這不是任一 OEM 實際托盤 BOM、版本、測試結果或量產數量。
next_trigger: OEM／ODM datasheet 固定運算托盤配置並提供托盤與整櫃資格邊界。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I17
view: industry
from_id: product:amd-helios
to_id: component:ai-scale-up-switch-tray
relation: contains
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C12
note_refs:
evidence_state: verified
commercial_stage: integration
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-09-12
status: active
boundary: 參考設計包含 switch tray 與 scale-up 角色；峰值頻寬或單一交換模組存在不等於整櫃工作負載穩定。
next_trigger: 具名品牌系統公開拓撲、交換托盤版本、壓力測試與故障恢復結果。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I18
view: industry
from_id: product:amd-helios
to_id: component:rack-power-shelf
relation: contains
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C12
note_refs:
evidence_state: verified
commercial_stage: integration
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-09-12
status: active
boundary: 參考設計包含 power shelf 與垂直匯流排；這不證明機房供電、突波、保護、備援、效率或維修隔離已通過。
next_trigger: 具名品牌系統與場站文件固定電力配置並公開整櫃負載、保護與備援資格。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I19
view: industry
from_id: product:amd-helios
to_id: component:rack-manifold
relation: contains
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C12
note_refs:
evidence_state: verified
commercial_stage: integration
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-09-12
status: active
boundary: 參考設計包含 cooling manifold 與 quick disconnect；接上冷卻迴路不等於流量、壓差、漏液、材料相容與故障隔離已通過。
next_trigger: 具名品牌系統公開液冷版本、介面、整櫃熱負載與可靠度資格結果。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I20
view: industry
from_id: product:amd-helios
to_id: capability:rack-serviceability
relation: requires
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C12
note_refs:
evidence_state: verified
commercial_stage: integration
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-09-12
status: active
boundary: AMD 公開設計強調模組抽換與低干擾維修；這不是客戶現場的故障定位時間、可用率或維修成功率。
next_trigger: OEM／ODM 或客戶公開維修程序、替換時間、故障隔離與復原後重驗結果。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I21
view: industry
from_id: product:amd-helios
to_id: capability:rack-lifecycle-control
relation: requires
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C12
note_refs:
evidence_state: verified
commercial_stage: integration
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-09-12
status: active
boundary: 參考設計列出 BMC、ROCm、觀測與 lifecycle 管理責任；這不證明特定硬體、韌體與軟體組合已在生產機群長期穩定。
next_trigger: 具名品牌系統固定軟硬體相容矩陣並提供更新、回退、遙測與復原證據。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I22
view: industry
from_id: product:amd-helios
to_id: stage:oem-systemization
relation: passes_through
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C32,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C36,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C37
note_refs:
evidence_state: verified
commercial_stage: integration
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-11-16
review_due: 2026-11-28
status: active
boundary: AMD不出售完整機櫃；Dell新文具名品牌方案與網路儲存、部署維護責任，Supermicro另文的H15已出貨不能移植到Helios。只更新品牌整合這一層，不代表同配置交付驗收、官方延期或台廠收入。
next_trigger: 同一品牌型號與版本的OEM／ODM配置、交付及客戶驗收原件；分開產品動詞，不能用其他平台出貨或部門總收入補產品分子。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I23
view: industry
from_id: product:amd-helios
to_id: stage:integrated-rack-qualification
relation: passes_through
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C13,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C14,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C21
note_refs:
evidence_state: unverified
commercial_stage: qualification
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-09-12
status: active
boundary: 系統工程方法顯示整櫃資格要綁定配置與變更後重驗，但本輪沒有具名 Helios 品牌系統的完整 test matrix、pass／fail、change／retest、場站驗收與生產機群證據。
next_trigger: 平台方、OEM／ODM 或客戶公開同一 Helios 品牌型號與版本的整櫃資格資料包及 site acceptance／production-fleet 結果。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I24
view: industry
from_id: product:amd-helios
to_id: capability:rack-configuration-baseline
relation: requires
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C21,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C34,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C38
note_refs:
evidence_state: inference
commercial_stage: qualification
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-11-13
review_due: 2026-11-20
status: active
boundary: Microsoft已描述Helios版本化基準方法；AMD／Arista白皮書另談實驗室網路驗證，其與客戶運行說法缺共同配置及截點。本線仍是研究推論，不是已取得具名場站配置包、通過資格或出貨遭反證，保留原邊期限。
next_trigger: 具名 Helios 品牌系統公開 factory inventory、BOM／SBOM、設定、場站輸入、測試條件、簽核與交接的同版紀錄。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I25
view: industry
from_id: product:amd-helios
to_id: process:rack-change-triggered-regression
relation: requires
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C21
note_refs:
evidence_state: inference
commercial_stage: qualification
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-12
review_due: 2026-09-12
status: active
boundary: NVIDIA 與 Google／OCP 文件支持變更後重驗及變更紀錄的方法，但不能替 Helios 證明 retest matrix、結果、客戶驗收或生產穩定。
next_trigger: 具名 Helios 品牌系統公開硬體、韌體、線纜、場站等變更類型與對應必重跑測項、結果及回退條件。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I26
view: industry
from_id: product:amd-helios
to_id: concept:rack-mechanical-qualification-passport
relation: requires
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C22,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C23,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C24,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C25
note_refs:
evidence_state: inference
commercial_stage: qualification
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-14
review_due: 2026-09-12
status: active
boundary: ORW Base 與 Meta 實作分開介面、payload 及滿載／空櫃／裝箱穩定條件，支持把機械證據分帳；目前沒有具名 Helios 品牌 SKU 的完整 mechanical report、場站簽核、出貨或財務。
next_trigger: OEM／ODM 或客戶公開同一 Helios 品牌型號與 revision 的質量／重心／支點、結構、relocation、static、shipping、site acceptance 與 change／retest 資料包。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I27
view: industry
from_id: product:amd-helios
to_id: metric:rack-mass-force-support-reaction
relation: requires
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C23,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C26
note_refs:
evidence_state: inference
commercial_stage: qualification
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-08-14
review_due: 2026-09-12
status: active
boundary: 4,700 kg、46.091255 kN 與 250 N／25.4929053244 kgf 只是在固定標準重力下分開質量與力；未加入 frame、包裝、動態加速度、重心、支點或場站條件，不能形成地板反力或產品 pass。
next_trigger: 具名機架交付逐項 mass ledger、總質量、重心、輪組／leveler／anchor 幾何、搬運加速度、各支點反力、不確定度與 site pass／fail。
-->

<!-- knowledge_edge
edge_id: KG-HEL-I28
view: industry
from_id: product:amd-helios
to_id: concept:deployment-product-identity
relation: requires
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C28
note_refs:
evidence_state: inference
commercial_stage: qualification
materiality: unknown
exclusivity: unknown
exclusivity_scope:
as_of: 2026-09-07
review_due: 2026-09-30
status: active
boundary: 這條線只表示部署證據需要產品身分共同鍵，不是產品已通過qualification。HUMAIN公告已上線的是MI355X，MI400仍為後續計畫且未定位Helios品牌SKU；不建立HUMAIN客戶線、不升級既有公司曝險或C11時鐘。
next_trigger: 相同代別、品牌SKU、場站、日期的供應商交付與客戶驗收；如要連財務，另需同期間具名公司收入分母。
-->

<!-- knowledge_edge
edge_id: KG-HEL-C15
view: company
from_id: company:oracle
to_id: product:amd-helios
relation: tests
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C29,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C45
note_refs:
evidence_state: verified
commercial_stage: validation
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-10-12
review_due: 2026-10-23
status: active
boundary: AMD 單方稱 Oracle 初始系統運行；Oracle 另述 72 顆 MI455X 參考架構，未連到同批場站或驗收。不能推定已全面開放、實際容量、排他性或供應商收入。
next_trigger: Oracle 自有文件給出同一系統配置、場站、日期、驗收與服務開放狀態。
-->

<!-- knowledge_edge
edge_id: KG-HEL-C16
view: company
from_id: company:anthropic
to_id: product:amd-helios
relation: tests
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C31
note_refs:
evidence_state: verified
commercial_stage: validation
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-11-04
review_due: 2026-11-11
status: active
boundary: AMD 11/3單方稱Anthropic在首批Helios執行模型與工作負載；沒有客戶自有品牌配置、場站、日期或驗收分母，不是首個GW開始部署、最高2GW已上線或產品收入。原計畫線另存且期限未刷新。
next_trigger: Anthropic或具名整機廠對上同配置場站及交付驗收；容量與財務另查同期間原件。
-->

<!-- knowledge_edge
edge_id: KG-HEL-C17
view: company
from_id: company:hpe
to_id: product:amd-helios
relation: produces
claim_refs: MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C40,MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#C41
note_refs:
evidence_state: verified
commercial_stage: shipment
materiality: named_product
exclusivity: unknown
exclusivity_scope:
as_of: 2026-12-02
review_due: 2026-12-09
status: active
boundary: AMD與HPE對同一合作事件陳述具名Helios品牌出貨及設計可用；不是兩個獨立客戶驗收、具名場站部署或收入。不能把同篇Helion及2027供應功能移到Helios當期，亦不把HPE訂單分配給台廠。
next_trigger: 同品牌配置的客戶、場站、出貨日期及驗收原件；若追財務，另需同期間具名產品收入成本，不沿圖譜一跳推定。
-->
