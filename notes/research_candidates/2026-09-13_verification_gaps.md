# 故障隔離、模擬與玻璃核心：下一份證據要補什麼

本輪先處理到期追蹤，未為湊篇數新增文章。三題由該輪一手來源初查產生，已另行提交
選擇帳本，供下一次深入驗證；初查發現與未完成事項如實保存，不把這份帳本追認成研究前
就知道的結果。排序依可回查證據、可證偽性、知識增量及台灣產業責任角色安排，不是投資排序。

既有 Section 301、800VDC、Q2 文件及 PCIe 6 文章另做定向更新；9/10 三篇交付案例仍在
研究中心，不重複建文。原雷達與選擇歷史保留。

<!-- research_radar
schema_version: 2
radar_id: RADAR-2026-09-13-01
as_of: 2026-09-13
next_review: 2027-01-04
status: active
method: 到期monitor的一手來源初查產生三個未完成問題，先凍結再安排後續深研。SSCB按具名測試可證偽性及電源角色居前，HBFSim按方法增量次之但不採待核倍率，玻璃核心因多為既有框架重述而等待客戶結果；全部watch，不用來源篇數或公司logo當独立證據。
selection_cycle_id: RS-2026-09-13-01
-->

<!-- research_candidate
candidate_id: RC-800V-SSCB-FAULT-ISOLATION
rank: 1
title: 800V固態斷路器的故障隔離與選擇性保護
group_ids: powersupply,power
reader_group_questions: powersupply => 同一供電系統遇到故障時，哪一層負責隔離且維持其餘負載？ | power => 功率元件的型號與故障測試，如何對上系統驗收要求？
reader_question: 能提高供電效率的元件，是否也能安全切斷系統故障？
reader_starting_point: Infineon與SolarEdge合作把固態斷路器的故障隔離和電力轉換分開。目前還缺同型號實測及客戶驗收，合作消息不能當成部署或收入。
reader_terms: 固態斷路器 => 用功率半導體控制電流通斷的保護裝置 | 選擇性保護 => 故障時按設計隔離對應區段而非讓全系統斷電 | 故障包絡 => 測試涵蓋的電壓電流及故障時間條件
reader_next_step: 先找同型號同版本的故障測試與客戶驗收，確認隔離責任後才追部署數量和收入。
priority: p2
knowledge_value: high
status: watch
evidence_posture: preliminary
why_now: 到期追蹤初查發現Infineon9/9與SolarEdge合作把SSCB故障隔離與SST轉換分開；台灣電源及功率元件角色相關但沒有同產品實測和財務共同鍵，先凍結未來深研問題而非追認商業成功。
knowledge_gain: 區分電力轉換、故障隔離與末端降壓，建立可重用的保護責任及測試邊界；合作稿與引述公司同一消息鏈，不計為兩份獨立驗收。
first_rejection: 若仍只有合作稿或微秒級設計目標而沒有具名型號與可回查測試，就不另寫重複文章或新增公司受惠線。
next_evidence: 取得同一SSCB型號與版本的電壓故障包絡及選擇性保護實測，核對客戶驗收與可比器件或替代拓撲；之後才追部署分母和收入。
next_check: 2027-01-06
route: watch_only
article_topic_id:
graph_id:
sources: Infineon9/9原始合作稿 => https://www.infineon.com/press-release/2026/infpr202609-138 | OCP配電責任與後續工作入口 => https://www.opencompute.org/community/power-distribution
-->

<!-- research_candidate
candidate_id: RC-HBFSIM-MODEL-VALIDATION
rank: 2
title: HBFSim的模擬、校準與外部驗證邊界
group_ids: memory,ipdesign
reader_group_questions: memory => 文中的真實裝置是一般儲存裝置還是已交付的HBF樣品？ | ipdesign => 控制器與模型的參數如何由未參與擬合的工作負載驗證？
reader_question: 模擬器的結果，要補哪些驗證才能用來理解真實記憶體？
reader_starting_point: 作者能核對舊實驗留下的檔案，但換一台機器從頭建置，未必能重現結果。目前還缺同設定的跨機重跑和獨立實機測試，不能把模擬速度當成晶片效能。
reader_terms: 模擬 => 用模型與假設重現部分系統行為 | 校準 => 用已知資料調整模型參數 | 外部驗證 => 用未參與調整的資料檢查模型能否成立
reader_next_step: 先把代號翻成該版的完整架構名稱，核對請求計數、計時方式、工作負載與執行紀錄，再找未用於校準的實機測試。
priority: p2
knowledge_value: high
status: watch
evidence_posture: preliminary
why_now: 到期HBF追蹤初查找到9/9研究者HBFSim v1；模擬與校準的學習增量高，但摘要倍率有待核差異且沒有實體HBF樣品，先保留方法候選。
knowledge_gain: 把研究者方法、模型擬合、可重現運行與真實晶片分層；10/8已核v3、v0.1.1與固定proof及reference原始紀錄，仍缺相同共同鍵的fast原始run，舊倍率與秒數未對齊，沒有重跑或外部驗證，不採效能點估計。
first_rejection: 若未取得原始run或作者勘誤便無法對齊秒數與倍率，或只有擬合點沒有外部驗證，就不發布效能點估計或HBF硬體受惠結論。
next_evidence: 先核對版本化PDF與作者原始run及勘誤，再分開NVMe校準與HBF模型參數，要求未參與擬合的驗證工作負載和實體裝置邊界。
next_check: 2027-01-04
route: watch_only
article_topic_id:
graph_id:
sources: 研究者HBFSim v1 => https://arxiv.org/html/2609.09800v1 | SK hynix9/9系統共同設計策略 => https://news.skhynix.com/en/future-forum-2026/ | 作者v1.0.0計數修正與重跑範圍 => https://github.com/SlugLab/HBFSim/blob/bf998e2e366435012a7134bab986332811650813/docs/releases/v1.0.0.md | 作者v1.1配置表 => https://github.com/SlugLab/HBFSim/blob/c57a52de015bea88d3b452928e9e84a9d84e4c54/docs/reference/placements.md | 後續開發版配置表 => https://github.com/SlugLab/HBFSim/blob/e2dc48b9c3303b191a56aaa0e68ba745e796e309/docs/reference/placements.md
-->

<!-- research_candidate
candidate_id: RC-GLASS-CORE-CUSTOMER-RELEASE
rank: 3
title: 玻璃核心從展示到客戶資格與製造結果
group_ids: pcb,packtest,material
reader_group_questions: pcb => 玻璃是在基板核心還是別的位置，設計與製造要求如何不同？ | packtest => 同一封裝產品有沒有客戶資格和連續批次良率？ | material => 玻璃只是暫時承載還是留在成品內，對應哪一種材料結果？
reader_question: 看到玻璃基板展示後，如何確認它真的走入客戶產品？
reader_starting_point: 同樣使用玻璃，把零件埋進基板和放在基板上是兩種做法，客戶的測試結果不能互用。目前還缺同一款產品通過客戶測試、再按相同做法穩定生產的紀錄。
reader_terms: 玻璃核心 => 作為封裝基板結構核心的玻璃 | 暫時承載 => 製程中支撐材料而不一定留在成品 | 客戶資格 => 具名客戶依要求完成特定產品版本的驗證
reader_next_step: 找同一封裝產品的客戶資格、連續批次良率與量產日期，先分清玻璃的用途再比較。
priority: p2
knowledge_value: medium
status: watch
evidence_posture: preliminary
why_now: Samsung Electro-Mechanics9/10展稿新增玻璃核心與導孔加工展示，現有主題已分carrier與glass-core；知識重複較多，等待客戶資格或製造結果再深化。
knowledge_gain: 只有新客戶或製造共同鍵才會超越既有玻璃角色地圖；公司展稿與材料供應商用途說明不是互相替客戶資格背書。
first_rejection: 若仍只有展品或單站加工能力，未有同一封裝產品的客戶資格及量產结果，就不另立文章或將carrier出貨算成glass-core採用。
next_evidence: 取得同一glass-core封裝產品與版本的客戶資格及製造結果，逐項分開carrier與interposer角色，核對連續批次良率及量產時間而非展會日期。
next_check: 2027-01-13
route: watch_only
article_topic_id:
graph_id:
sources: Samsung Electro-Mechanics9/10展稿 => https://samsungsem.com/global/newsroom/news/view.do?id=10522 | Corning玻璃用途入口 => https://www.corning.com/worldwide/en/products/advanced-optics/product-materials/semiconductor-laser-optic-components/semiconductor-glass-wafers.html
-->

## 9月18日回查

三題維持原凍結順位與拒絕條件，不以本次複核重新選題。HBFSim 已取得 17 頁 v1 PDF，
只渲染引用及相鄰頁；摘要、實驗章節和作者 README 的倍率與秒數仍有待作者解釋的差異。
核對過算式不代表模型已被外部驗證，更不代表實體 HBF 樣品表現，所以繼續觀察，
9/25 再找原始運行紀錄或勘誤。SSCB 和玻璃核心仍依原定 9/30 找具名產品測試與客戶資格，
未取得新證据便不新增公司受惠線。原選題理由及來源發布日保留。

## 10月4日回查：維持原排序，區分未成熟與未完成

- **SSCB，順位1維持 watch**：重讀 Infineon 9/9 合作稿，仍未取得同型號故障包絡、原始波形與客戶驗收。另見 [9/29 Eaton SST 公告](https://www.infineon.com/press-release/2026/infpr202609-146)，它是電力轉換旁支，不替固態斷路器的選擇性保護背書。10/7 先找同型號測試與買方附件，不新增受惠公司線。
- **HBFSim，順位2維持 watch 且逾期**：本輪未完成作者原始運行紀錄與勘誤回查，保留9/25期限，不用重開論文入口當成完成複核。下一工作優先補作者版本、倍率與秒數共同鍵，再決定是否具備外部驗證；不採效能點估計。
- **玻璃核心，順位3維持 watch**：重讀 Samsung 展示與 Corning 角色說明，另查 [SKC 新聞室9/22資金及工程狀態](https://www.skc.kr/m/eng/Conmmunication/newsroom/system.do?menuCd=006001)。資金、展示、可靠度測試及概念驗證準備，不是同一客戶產品資格與連續批次製造結果。10/11 再查具名 qualification、良率與出貨分母。

三題原選題理由、第一拒絕、順位與知識價值均保留，不用本輪發現重排凍結歷史。雷達下次工作日10/7只是排程，不代表HBFSim已完成回查或任何來源變新。

## 10月8日回查

**SSCB 維持順位1及觀察狀態。** 已回查 Infineon 與 SolarEdge 的合作稿，並讀到
[SolarEdge 9/10官方框架說明](https://corporate.solaredge.com/en/news-and-media/local-announcements/dc-powertrain-ai-data-centers)。
它區分實驗室轉換級帶載與完整系統驗證，SSCB 只是候選保護方案，不是通用強制要求。
[白皮書入口](https://marketing.solaredge.com/800-vdc-protection-and-grounding-white-paper)只有摘要，
[平台頁](https://www.solaredge.com/us/data-centers)另把完整規格及保護圖列為 NDA 取得資料。
未取得同型號故障包絡、原始波形或買方驗收，不能把取件不足記成查無新文件；10/15 再查公開附件，不申請或繞過限制。

**HBFSim 維持順位2及觀察狀態。** 本輪核對 [9/30 v3](https://arxiv.org/html/2609.09800v3)、
[10/6 v0.1.1](https://github.com/SlugLab/HBFSim/releases/tag/v0.1.1) 與
[固定版本作者紀錄](https://github.com/SlugLab/HBFSim/blob/d2e6ce239c117c640fe68c8b5b2a7c77cf184da6/docs/proofs/2026-08-11-hybrid-complete.md)。
新版把延遲注入誤差限於指定增量測試；舊摘要與作者紀錄的秒數、倍率仍未對齊。
雖已取得 [reference 原始紀錄](https://github.com/SlugLab/HBFSim/blob/d2e6ce239c117c640fe68c8b5b2a7c77cf184da6/docs/proofs/artifacts/2026-08-11-vllm-exact/result.json)，
仍缺可逐欄配對的 fast 紀錄，不能自行把算術商數當成實測性能。
[CPU 複核紀錄](https://github.com/SlugLab/HBFSim/blob/d2e6ce239c117c640fe68c8b5b2a7c77cf184da6/docs/proofs/2026-10-06-ucie-release-cpu.md)
也不能代替獨立 GPU 工作負載驗證或實體 HBF 測量。10/15 優先追倍率勘誤、配對運行紀錄與未參與擬合的驗證資料。

**玻璃核心本輪未重查。** 保留10/11期限、順位3與原拒絕條件，不把另外兩題的回查當成三題全數完成。
三題都沒有升格文章或新增受惠公司線；凍結排序、選題理由及第一拒絕不變。

## 10月10日有界提前回查

玻璃核心只重讀原Samsung 9/10展示稿與Corning用途頁，仍須區分glass-core、暫時carrier及
interposer；尚未取得同一客戶產品／版本的資格、連續批次良率及出貨共同鍵。未全面掃描三家公司
新聞或客戶附件，所以不是完整到期結案。維持順位3、watch及10/11期限，不把取件日當新證據日。
SSCB與HBFSim本輪未重查，保留10/15節點。三題凍結排序、第一拒絕與升格門檻均不變。

本輪可發布增量來自既有PLP到期追蹤：補齊SEMI後繼文件／CER，更新原文章與圖譜，不新增
重複候選。光寶10/9美國建廠契約公告另路由到2301正式筆記複核；只是工程承諾，不是客戶訂單，
不得把它與Microsoft Pecos場址或其他公司的AI機房計畫拼接。

## 10月12日到期回查與旁支發現

玻璃核心維持順位3／medium／watch。SKC索引直取成功，最新可見9/22；重讀其
[同日公告](https://www.skc.kr/m/eng/Conmmunication/newsroom/newsDetail.do?gubun=006005&seq=1746)，
embedding初步評估後進可靠度測試，nonembedding則準備年底前概念驗證，與10/4已讀範圍
相同。Absolics用途宣傳沒有同一客戶／版本／連續批次良率。Samsung新聞列表未完整取得，
不宣稱全產業沒有新消息。10/19再找客戶資格、製造與交付共同鍵；原選題理由和第一拒絕不變。

SSCB與HBFSim本輪未重新裁決，仍保留順位1、2及10/15節點。兩個800V既有monitor共用
OCP附件缺口，不能當成SSCB具名故障测试已完成；NVIDIA公開白皮書示意也不是客戶驗收。

既有PCIe文章已接續本次完整名單捕捉，沒有另建重複候選。另讀到
[Astera 10/8 Aries 7公告](https://ir.asteralabs.com/news-releases/news-release-details/astera-labs-announces-aries-7-industrys-first-pcie-7-signal)：
Q4 2026是對選定客戶的預計送樣，銅／光連接產品組合不等於已量產或已具名部署。這只是
下一輪初查線索，尚未升為新凍結候選或改動三題排名；10/16先查OCP10/12–15具名展示及
產品測試，再追實際送樣與qualification。不得從合作或展示新增台灣公司收入線。

## 10月14日公告線索分流：先問能否接上可核對的結果

三題本輪未重新研究或裁決，維持原順位、知識價值與第一拒絕；SSCB／HBFSim仍10/15，
玻璃核心仍10/19。Aries7的10/16初查節點也保留，沒有用新公告重排凍結歷史。

本輪[上市重大訊息](https://openapi.twse.com.tw/v1/opendata/t187ap04_L)與
[上櫃重大訊息](https://www.tpex.org.tw/openapi/v1/mopsfin_t187ap04_O)命中18列、14家公司，
發言日期都為10/13；10/12及10/14未觀測，不能當三日完整普查。以下是初查工作順序，
不是新的凍結評分或投資排名：

1. **京元電子：客戶預付款如何變成測試服務？** 10/13兩份公告須一起讀：一份為美國子公司
   產能與客戶預付款協議，另一份因契約結構調整取消原保證安排。新協議未披露金額，
   不可把舊保證額填成新預付款，更不可當已收現或收入。先追同一契約的付款、產能驗收、
   抵服務費及會計認列；10/16查公司與客戶附件。證據與台股連結直接、可證偽性高，但
   目前仍屬單一公司公告鏈，沒有足夠共同鍵形成新文章或財務圖譜線。
2. **M31／力成法說：先等會議，再看實際財務與問答。** 公告排定M31於11/6、力成於10/27
   說明，排程不是已公布成果。M31既有來源衝突仍保留；不能拿會議預告解除衝突。
   **均華的Q3自結**另與同日媒體澄清分開：自結未經查核／核閱，媒體預測亦非公司指引。
   10/16先補正式索引與核心文件路由，不由自結直接更新完整財報結論。
3. **欣興：局部停工與生產影響是否一致？** 10/13公告事故及部分作業停工，並由公司自述
   目前不影響生產。後一句不是獨立查證結果；10/16先追主管機關與復工文件，再找同廠區
   產能／交付影響，不將事故直接寫成全公司停產或營收下修。

其餘設備交易、資本及人事公告保留逐列語境；原始解析欄位與雜湊供本地回查，不取代附件。
光寶既有美國工程契約線索的核心財報複核尚未完成，留在待辦而非宣稱已驗證。上述各題
尚未具備足夠獨立文件與可比結果，故本輪只更新既有機櫃動作文章的量測邊界。

## 10月17日回查

SSCB與HBFSim已做有界回查，仍維持順位1、2及watch，10/21補下一份證據。
SSCB重讀Infineon與SolarEdge合作／平台及白皮書入口，仍未取得同型號故障波形、
選擇性保護及買方驗收；實驗室轉換級帶載不等完整斷路器驗證，NDA附件不申請也不繞過。
Mt. Diablo v1.0.0已定位但原件403、未取得可檢視頁，本輪不接受其新技術數字。

HBFSim實讀[v0.1.1發布列表](https://github.com/SlugLab/HBFSim/releases)、
[v3版本紀錄](https://arxiv.org/abs/2609.09800)及
[CPU複核紀錄](https://github.com/SlugLab/HBFSim/blob/v0.1.1/docs/proofs/2026-10-06-ucie-release-cpu.md)。
原固定版本fast/reference配對證據本輪兩路取件失敗；CPU測試不能代GPU工作負載或
實體HBF測試，不發布倍率。玻璃本輪未查，維持順位3與10/19期限。

既有Aries7線索重讀[供應商產品介紹](https://www.asteralabs.com/resources/blog/nothing-out-of-reach-the-aries-pcie-7-family-delivers-copper-and-optical-signal-conditioning-for-ais-next-chapter/)，
尚缺同產品原始測試、送樣及買方資格，10/23接續，不改凍結名單。10/14留下的京元電子
預付款、欣興復工及光寶工程契約後續，本輪尚未完成雙端附件核對，不延後原期限或宣稱結案。

本輪文章增量回到既有Helios、CPO與液冷資格主題：公司自述初始系統運行、系統整合展示、
不同設備的規格比較，各自保留商業成熟度限制。公告另留下8358投資更正、6213集團內股利
與3211季度自結線索；這些不是新凍結候選，也不由合併數字推AI／BBU收入。
三題原始選擇理由、priority、knowledge value、第一拒絕與歷史選擇帳本均不改寫。

## 10月19日回查

玻璃核心仍是順位3、medium、watch。重讀[SKC新聞入口](https://www.skc.kr/m/eng/Conmmunication/newsroom/system.do?menuCd=006001)
的9/22敘述、[Samsung 9/10展稿](https://samsungsem.com/global/newsroom/news/view.do?id=10522)
與[Corning玻璃用途](https://www.corning.com/worldwide/en/products/advanced-optics/product-materials/semiconductor-laser-optic-components/semiconductor-glass-wafers.html)：
可靠度測試、概念驗證準備與加工展示仍不能替同產品的客戶資格、連續批次良率及量產結果。
Samsung最新新聞列表本輪只回空殼，不能說沒有新消息。10/26補客戶與製造資料；
這與glass T3共用來源，不算另一個獨立驗證。SSCB與HBFSim本輪未重裁決，保留10/21。

研究增量放回既有液冷與開放互連文章：PG25指南的材料相容與追溯要求，及互連規格發布、
公司自述正在出貨系統與未來預覽的區隔；正在出貨不等客戶收貨完成。沒有新增凍結候選、投資順位或台廠財務受惠線。

## 10月21日回查

SSCB仍是順位1、high、watch。重讀[Infineon合作原稿](https://www.infineon.com/press-release/2026/infpr202609-138)、
[IEC 60947-10範圍摘要](https://webstore.iec.ch/en/publication/67514)及OCP配電入口，
仍缺同型號故障包絡、選擇性保護原始波形與客戶驗收；IEC全文未取得。
本輪取得的Mt. Diablo原PDF只補規格文件，不是SSCB產品測試。10/26補具名測試與買方附件。

HBFSim仍是順位2、high、watch。[版本列表](https://arxiv.org/abs/2609.09800)仍列v3，
[發布頁](https://github.com/SlugLab/HBFSim/releases)仍列v0.1.1；
[CPU紀錄](https://github.com/SlugLab/HBFSim/blob/v0.1.1/docs/proofs/2026-10-06-ucie-release-cpu.md)
保留失敗與未執行範圍，不是完整GPU重跑。缺同工作負載的可配對原始run、倍率勘誤及實體HBF外部驗證，
10/26續查，不採性能點估計。玻璃本輪未重查，維持順位3、medium、watch與10/26節點。

新知識放回Rubin交付與AI功率緩衝兩篇既有文章：DSX POD工廠／運輸／現場交接，
Mt. Diablo正常脈衝與停電備援分工。兩者有可回查原文、可證偽測試與知識增量，但沒有
台灣公司產品財務共同鍵；不另造重複候選、不重排凍結歷史、不新增公司受惠線。

10/20公告另留下華邦、環球晶11/3法說與弘塑10/29活動的事件節點，預告不是已公布結果。
高力CB收款、光洋科聯貸、日月光子公司買設備與未執行股份處分分開保留，不能拼成AI收入。
既有京元電子預付款、欣興復工與光寶工程後續仍未完成雙端核對，不追認結案。

## 10月24日提前回查：有新版本，不等於有獨立重現

原凍結順位仍是SSCB／HBFSim／玻璃，priority與knowledge value不改，三題均維持watch，
下一工作節點10/26。這是研究待辦排序，不是股票或投資排名。

**HBFSim有可辨識的版本增量，但未升格。** [v0.1.2原始發布說明](https://github.com/SlugLab/HBFSim/blob/ed6f5559673767bd620eb8174fdf61bdc7aa3639/docs/releases/v0.1.2.md)
於10/23發布；固定commit為`ed6f5559673767bd620eb8174fdf61bdc7aa3639`。本輪讀到
固定工作流程、衍生結果、版本設定、重建與驗證限制，不只是把原CPU測試換標籤。
但兩側是不同attempt、各一次觀察，固定提示只有兩個輸出token；不能當重複試驗或
單一因素的因果加速。完整raw logs與ACK原件留在作者處，公開精簡表不是已取得原始配對紀錄。

原batch的後處理失敗與離線pin修復分開保留；publication validation只驗CPU與版本，
沒有新完整GPU重建、跨機重現或實體HBF校準。本輪不發性能倍率或支持率，10/26仍追
可配對的原始run、完整配置、乾淨重建及外部實體驗證。固定版本材料見
[重建範圍](https://github.com/SlugLab/HBFSim/blob/ed6f5559673767bd620eb8174fdf61bdc7aa3639/reproduction/olmoe-full147-v0.1.2/REBUILD.md)。

**SSCB仍缺同型號保護測試。** [Infineon 10/21新稿](https://www.infineon.com/press-release/2026/infpr202610-012)
談的是GaN高壓IBC轉換，不是SSCB選擇性斷路與故障包絡。知識增量放回既有800V文章，
不借新稿替順位1升格；OCP索引、Marketplace取件失敗與IEC摘要也不當完整產品pass。

**玻璃仍缺客戶與製造共同鍵。** 重讀Samsung展示、Corning用途及SKC新聞入口，
仍未取得同一glass-core產品的客戶資格、連續批次良率與量產結果。SKC較新的銅箔消息
不是玻璃證據，不刷新本題時計。三題保留各自第一拒絕原因，未新增凍結候選。

公告旁支另留5299 Q3董事會結果、6182資本規劃、8155租約與6488子公司增資。
下一步先找正確期間附件、實收與資產口徑，不由資本交易、使用權資產或集團內增資推AI收入。


## 10月26日回查與下一份文件

三題維持凍結順位、知識價值及watch，沒有升格新文章或新增公司受惠關係。
下一次自動化執行不等於每題都有新文件；回查日改依公開事件或週期安排，證據日不延長。

**SSCB，順位1。** [SolarEdge 10/13展示稿](https://investors.solaredge.com/news-releases/news-release-details/solaredge-showcases-mvac-800-vdc-ai-factory-power-technology)
仍是SST cell及架構模型、轉換級實驗室帶載與完整路徑驗證進行中，沒有同SSCB型號故障波形或客戶pass。
[10/15法說預告](https://investors.solaredge.com/news-releases/news-release-details/solaredge-announce-financial-results-third-quarter-ended-1)
列11/4美東08:00（台灣當晚21:00），安排11/5取得會後附件。需核的仍是斷路器型號、故障包絡、
選擇性保護與買方驗收，不是綜合營收、SST展示或GaN IBC合作。

**HBFSim，順位2。** [發布頁](https://github.com/SlugLab/HBFSim/releases/tag/v0.1.2)仍為v0.1.2，
程式tag仍是`ed6f5559673767bd620eb8174fdf61bdc7aa3639`；文件更名與校驗整理不算新GPU實驗。
公開包未補齊大型raw／SHM／模型原件，完整GPU乾淨重建、跨機重現及實體HBF外部校準仍缺。
11/2再查固定release與原始紀錄，不發性能倍率；若先有可回查原件則提前處理。

**玻璃核心，順位3。** [SKC新聞室](https://www.skc.kr/m/eng/Conmmunication/newsroom/system.do?menuCd=006001)
可讀的玻璃進度仍是embedding可靠度測試、non-embedding年底前PoC準備；10/20銅箔消息不挪作玻璃證據。
另讀Samsung展示及Corning用途頁，仍缺同產品客戶資格與連續批次製造結果。11/2續查，
年底尚未到，不把尚未公布結果判為計畫失敗。

本輪的新教材放回既有AI儲存文章：讀取成功、實際加速路徑與端到端收益分開驗證，
不因新增軟體方法而推台灣SSD訂單。家登10/25公告另提醒每股配息率的分母變化：
CB轉換增加股數，但兩類配發總額不變；這是公告判讀線索，不另立市場文章或更動正式筆記。

## 10月28日：先分清誰說的、何時實現

SSCB／HBFSim／玻璃保留凍結順位及watch。原工作節點分別為11/5、11/2、11/2，
本輪沒有重驗這三題，也沒有借相鄰產品消息提前升格；仍分別等待同型號保護與買方驗收、
配對原始run及外部實體校準、同產品客戶資格與連續批次結果。

[SK hynix 3Q26公告](https://news.skhynix.com/en/q3-2026-business-results/)帶來可教學的證據層次，
已放回AI記憶體分層文章：當季出貨、下一季展望、未來總產能長約與HBF路線圖不可互換。
這不補足HBFSim的實體驗證，更不能從LTA推出台廠收入，因此不新增重複候選或公司受惠線。

本輪46列公告另路由正確季度附件與更正文件。4755媒體澄清要分引述及公司回應；
2368的標題與正文月份不一致，保留衝突等待更正，不能自行選一個月份。取得索引不等讀過PDF。
10/30的掃描工作優先補Q3附件與限流後未請求項目；原三題研究排序不等投資排序。

## 10月31日：承認局部完成，但不跳過剩餘關卡

原三題SSCB／HBFSim／玻璃保留凍結順位及watch，工作節點仍為11/5、11/2、11/2。
本輪沒有重跑HBFSim，也沒有把新季營收或相鄰製程消息當作這三題的升格證據。
Lam的新玻璃文章仍需分carrier與永久glass core；單站製程能力不是同封裝客戶驗收。

本輪優先將[光寶新季原稿](https://www.liteon.com/en/news/press-center/content/quarterly-third-eps-2026)
放回800VDC七關文章：Q4原型出貨展望、其他電源量產展望、Q3與前三季廣義收入分開。
知識價值在於讀懂產品、期間、階段、財務分母，不是新公司的受惠排名；台股財務歸因仍待驗。
UEC另完成1.1原件及差異說明取得，GE Vernova補新季付款／履約旁支，沿用既有文章不重複建題。
這兩項只命中各自monitor的文件／會計分支，不代表產品合規或具名電廠投運。

下一份值得完整研究的是Microsoft新季CapEx、融資租賃與現金PP&E橋接，原件已保存；
尚未逐項對齊應付款與起租時點，不把三個數字強湊成相等，也不先發跨公司FCF排名。
光寶11/10先補同型號交付，UEC11/7補條文到測試對照，電力設備逐案歸因仍待季度原件。

本輪公告只覆蓋10/30，不能宣稱完整10/28–31窗口。新增3338貸與公告元／仟元衝突待更正，
3231租賃是替換既有物件，不重加成擴產；2059母子注資、債券面額上限及工程預算也分開。
附件索引與限流另列實際狀態，沒有把取得失敗改寫成查無文件或把索引成功改成PDF已驗證。

## 11月2日月度回查：取得文件與完成驗證分開

三題原順位、知識價值、第一拒絕與升格條件維持，沒有為湊篇數另建文章。
SSCB尚未到11/5原工作日，本輪電源旁支的規格索引也沒有同型號故障測試與買方驗收，不延後原日期。

HBFSim已讀[版本列表](https://github.com/SlugLab/HBFSim/releases)、[v0.1.2](https://github.com/SlugLab/HBFSim/releases/tag/v0.1.2)
及[固定commit重建說明](https://raw.githubusercontent.com/SlugLab/HBFSim/ed6f5559673767bd620eb8174fdf61bdc7aa3639/reproduction/olmoe-full147-v0.1.2/REBUILD.md)。
作者仍將全新GPU重建／跨機重現列為未驗證，完整原始運行附件未公開；CPU檢查不代替GPU行為、
實體HBF或未參與擬合資料的校準。本輪未實跑，也未重讀完整v3 PDF，不報效能倍率。
11/9追完整原始紀錄、乾淨環境重建及實體校準，維持順位2／watch。

玻璃核心實讀[SKC新聞室10/28 Q3段](https://www.skc.kr/m/eng/Conmmunication/newsroom/system.do?menuCd=006001)：
embedding可靠度及必要良率工作，與non-embedding的客戶概念驗證討論分開。
仍缺同一路徑客戶資格完成及量產／良率／商業交付結果，不把集團半導體材料獲利分給Absolics。
11/9追同產品客戶原件，維持順位3／watch；進行中不等於失敗。

本輪可發布增量放回既有文章：Advantest新季市場區間維持而非上修、CPO可靠度事件與分母、
OFAC付款處理狀態，並更正國巨兩取得管道不等兩條獨立經濟證據。Microsoft現金／租賃橋仍未閉合，
不發布跨公司排名。AMD官方預定美國11/3盤後發表Q3，台灣11/4先看實際附件，
不把Oracle文中MI355X的GA文字搬給Helios。研究排序是查證工作的先後，不是投資建議。

## 11月4日 新季文件優先補既有問題

SSCB、HBFSim、玻璃核心維持原凍結順位、知識價值及watch。三題本輪未重新裁決，
下一節點仍為11/5、11/9、11/9，沒有把相鄰產品或新季營收當成原測試已完成。

本輪增量放回既有兩篇文章。[AMD 11/3結果](https://ir.amd.com/financial-information/sec-filings/content/0000002488-26-000188/q32026991.htm)
把Anthropic列入首批Helios工作負載；[11/4申報](https://ir.amd.com/financial-information/sec-filings/content/0000002488-26-000191/amd-20260926.htm)
說明AMD與客戶、製造夥伴的整櫃責任。知識價值在於辨認「誰提供什麼」，尚缺同品牌配置、
場站及客戶驗收，不由資料中心分部總額推Helios或台廠收入。

[Amkor Q3申報](https://www.sec.gov/Archives/edgar/data/1047127/000104712726000052/amkr-20260930.htm)
把Arizona工程成本、美國CHIPS尚未收款與韓國另案已收款分開。這是可重查的財務／資金狀態，
不是兩地資格、量產或訂單移轉證據；保留原主命題時鐘，11/30追各案付款與收款調節。

11/3官方公告另留下環球晶與Micron的私募CB及長期供應規劃、華邦建廠預算、設備採購與
新季財報節點。董事會規劃、發行面額上限、累計採購批次及實際收款分開處理；先取得同案
契約、交付與財務原件，不追認為新凍結候選或已發生收入。環球晶Q3原簡報已讀，
Novara火災、跨廠調配及新廠爬坡仍缺產能、交付與價格的數值調節，維持原追蹤未閉合。

本輪也更正補件清單：六份正式Q2筆記已有歷史簽核，但舊review未同步反映；
只作registry狀態對齊，不算六份新研究或本輪重新簽核。詳細剩餘清單與來源在11/4方法回顧。

## 11月7日 版本、量產與交付不能互相代替

三題維持原順位、知識價值、第一拒絕及watch。SSCB已補讀
[SolarEdge 11/4新季結果](https://investors.solaredge.com/news-releases/news-release-details/solaredge-announces-third-quarter-2026-financial-results)：
公司稱SST現場展示帶來潛在合作方與客戶興趣，並非SSCB同型號故障測試或買方驗收。
另讀Infineon合作稿、SolarEdge平台頁及白皮書入口，公開設計描述仍缺原始波形與產品共同鍵；
白皮書本體未取得，完整規格及保護圖仍列NDA。不申請或繞過限制，11/21按兩週節奏重查公開附件，
若先有具名測試即提前；這是工作日，不是公司承諾的發布日。

HBFSim本輪未重跑或重驗原始紀錄，保留11/9節點。玻璃只就既有到期monitor讀Samsung與
Corning用途／製程入口，Intel原文仍受限；沒有取得同一客戶產品的資格與連續批次結果。
不把這個有界檢查當三家公司全部新聞掃描或候選已閉合，候選11/9節點不改。

有價值的增量回到五篇既有研究：日月光量產自述與實際財務分開，UEC工作簿修訂／資料格式／
引用規格分開，NVHBM架構不當實體樣品，Hut分期工程不當融資完成，GE出貨不當產出。
沒有新增重複文章，也沒有台股產品／財務共同鍵就新增受惠線。

公告旁支留下8155保證及Q2附註更正的11/9補件工作；工程合約、預算變更、集團內資金回流、
額定增資與實付分開，母子公司同案公告不重算。公告及附件索引覆蓋仍partial，詳見本輪方法回顧。

## 11月9日 HBFSim原件回查：能下載不代表可獨立重現

本輪實讀[版本列表](https://github.com/SlugLab/HBFSim/releases)，最新仍列v0.1.2，並核對
[固定commit的重建說明](https://raw.githubusercontent.com/SlugLab/HBFSim/ed6f5559673767bd620eb8174fdf61bdc7aa3639/reproduction/olmoe-full147-v0.1.2/REBUILD.md)
與[同commit版本說明](https://raw.githubusercontent.com/SlugLab/HBFSim/ed6f5559673767bd620eb8174fdf61bdc7aa3639/docs/releases/v0.1.2.md)。
作者仍把乾淨環境完整GPU重建及跨機GPU效能重現列為未驗證；大型原始紀錄等未作公開附件。
CPU檢查、部分重新連結與兩次不同嘗試，都不能代替同條件重複GPU測試、實體HBF校準或外部保留樣本。

本輪未執行重建、未重新閱讀完整論文，亦未取得完整可配對原始紀錄，因此不報倍率或支持率。
兩份原件SHA256分別為552c998cb059d8ea30f293b68c99f69a55b6da1cf0ea753ed3a518fbc37629eb及
32bf62edddf6744e5b7e236386961ad3bc976dd2714f4bc4573e07b9a002b9b3；只證明本輪核對的固定文件，
不宣稱所有分支或歷史都未變。順位2、知識價值、watch與原升格／拒絕條件維持；11/23為兩週工作回查，
不是作者發布承諾，若先有完整原始紀錄、勘誤或外部驗證則提前處理。

## 11月9日 玻璃與新季文件的邊界

玻璃核心回查[SKC新聞室](https://www.skc.kr/m/eng/Conmmunication/newsroom/system.do?menuCd=006001)、
[三星電機展稿](https://samsungsem.com/global/newsroom/news/view.do?id=10522)與
[Corning用途頁](https://www.corning.com/worldwide/en/products/advanced-optics/product-materials/semiconductor-laser-optic-components/semiconductor-glass-wafers.html)。
SKC 10/28仍把可靠度、良率及客戶概念驗證列為後續工作，展示與材料能力沒有補上同一產品的
客戶放行及連續批次結果；Corning直接取件受限，經官方頁搜尋服務可讀的用途描述不當完整
即時清單。維持順位3／watch，11/16再追具名客戶與製造共同鍵。SSCB未到期，保留11/21。

本輪不新增重複文章，將可回查增量放回四篇既有研究：新季現金公式、國巨新舊比較欄差異、
快取故障條件及晶粒架構正式版。所有原主命題時鐘不動；文件取得與新功能不等商業驗收。
博智補更正公告與實際下載附註未同步，另在方法回顧明列待取得的替換原件，不拿原版「無」
否定已公布的保證資訊。11/11總檢查先處理ERCOT/CDU取件與當日到期項，不為湊篇數升格。

## 11月11日 到期優先，取得管道與內容驗證分開

本輪先處理凍結的19項到期追蹤。三個候選尚未到各自期限，未重新完整研究，原順位、
知識價值、why_now、第一拒絕與升格條件不變：玻璃11/16、SSCB 11/21、HBFSim 11/23。
總檢查11/13是補件工作日，不表示三題完成新驗證，也不是發行人發布承諾。

可用增量回到既有800VDC與製程控制研究：ERCOT官方附件的文字現在可經閱讀服務取得，
但本地原PDF仍受限，程序補件不能當具名專案通電；Onto產品類別新季實績與KLA全年預期
分層，不把不同口徑或公司規模拿來排名，更不能由美商需求推台廠營收。

官方新聞入口另浮現記憶體認證及GPU工作負載保存／還原線索，但只讀入口標題，未核證書
範圍、功能原文或失效條件，不算新候選已深研，不改凍結排序。先補到期原件，比另立重複
題材更有價值。公告僅涵蓋11/10；Q3索引69目標中12有匹配、2428遇限流後停止、56未查，
沒有將入口成功或尚未查詢當全文驗證。完整範圍與下一份證據見本輪方法回顧。

## 11月17日 六個既有問題有增量，候選仍按原門檻

三候選維持原順位、知識價值、第一拒絕與watch。玻璃回查[SKC新聞室](https://www.skc.kr/m/eng/Conmmunication/newsroom/system.do?menuCd=006001)
及[Absolics入口](https://www.absolicsinc.com/)，未取得同一客戶產品的資格通過與連續批次結果；SKC 10/28仍列可靠度、良率及概念驗證工作，Absolics入口內容不足以支持量產。11/24補具名原件，不等廠商承諾；SSCB 11/21、HBFSim 11/23尚未到期，不用新標題重排。

知識增量放回六篇既有文章：UCIe新版規格與實體驗收分開，Rubin供應陳述與未核驗重跑分開，液冷產品族收入與具名CDU出貨分開，群聯廣義AI組合與儲存產品歸因分開，國巨累計財報轉單季並保留舊比較差異，AXT產品／地區收入解釋不拼成未披露交叉金額。沒有新增重複文章，也不由產業鄰接推台廠受惠。

本輪凍結85項中84項有界檢查，SPHBM4台灣端T2未執行，11/20優先補查而非寫成沒有新證據。重大訊息僅覆蓋11/16、21列16公司；12份季報查詢只是索引成功，其他未查項不冒充完整掃描。國巨新財報及六篇更新各附可回查來源，完整判定與原始語意檢查見本輪方法回顧；研究順序不是投資排名。

### 11月18日補查

SPHBM4 T2已以實際11/18日期追加有界檢查：Faraday、創意、南電、力成及SK hynix原文仍缺同產品／時程／角色的雙向鍵，欣興與創意Q3原件、Micron附件等未完成，11/25補件，不稱全台查無。原凍結85項已各有一次回查，仍有80待驗、4窄分支支持及1有界無新文件。午夜新增11項保留到期供11/20工作；不是把工作日期更新當研究全部證實。

### 11月18日晚間接續：承諾、程序與可取得性

晚間新輪次已逐一有界回查前述11項：10待驗、1限定正式簽核登錄無新增；另提前補Rubin T3的具名GA分支，不混入到期母體。CAPEX新增公司承諾／保證表及未付款狀態，Helios新增微軟工程程序，Rubin補營運商GA日期、機型與預留方式；三篇既有文章及圖譜同步，原主命題時計不動。沒有新建重複文章或台股財務受惠線。

三候選維持原順位及watch，SSCB 11/21、HBFSim 11/23、玻璃11/24。新增待選線索為[NVIDIA 11/17供應鏈承諾公告](https://nvidianews.nvidia.com/news/nvidia-expands-commitments-with-supply-chain-partners-to-support-ai-infrastructure-buildout)：專用產能、預付款及未來產出有台股查證價值，但本輪只作來源掃描，不給新分數或搶先升格。11/20先凍結是否另立「承諾到供應商現金」候選、列第一拒絕，再追同案供應商文件。矽品先進封裝擴產不等既有CPO光引擎容量，景碩ABF也不能冒充SPHBM4或Helios專屬鍵。

公告僅覆蓋11/17、13列6公司；6213更正、5234媒體澄清、3711設備與工程等說明已讀，附件未全驗收。公司端舊Q2完整簽核仍待做，6271取件恢復不當今日新申報；CDU平台及KLA舊季附件缺口如實保留。11/20先補Helios會後同產品文件與公告缺日，其他weekly項11/25重試；工作日期不是發行人承諾。

## 11月21日 故障保護仍缺同產品測試

SSCB維持順位1及watch。[SolarEdge平台頁](https://www.solaredge.com/us/data-centers)的公開內容仍把完整規格、保護圖列為保密協議下提供；本輪閱讀服務可讀，本地直取403，兩種取得結果分開。[白皮書入口](https://marketing.solaredge.com/800-vdc-protection-and-grounding-white-paper)只有摘要，未取得本體，也不申請或繞過限制。

[11/4財報稿](https://investors.solaredge.com/news-releases/news-release-details/solaredge-announces-third-quarter-2026-financial-results)說的是SST展示與潛在客戶興趣；[10/13展稿](https://investors.solaredge.com/news-releases/news-release-details/solaredge-showcases-mvac-800-vdc-ai-factory-power-technology)仍分開轉換級帶載與整條供電路徑驗證。[OCP配電入口](https://www.opencompute.org/community/power-distribution)可定位規格與工作組，並非同型號故障測試及客戶驗收。未取得原凍結門檻的完整證據，不新增文章、產品合格或財務受惠線。按既有兩週節奏12/5重查公開測試附件；若先有具名測試，提前處理。

HBFSim 11/23、玻璃11/24尚未到期，本輪未重新裁決。三題原順位、知識價值與第一拒絕保留，總檢查日11/23只是工作安排。上輪的供應承諾線索已於11/21另行事前凍結為定向研究，不重排這三題；結果另存同日候選紀錄。

## 11月23日 模擬研究仍缺完整外部重現

HBFSim 維持順位2與watch。[發布列表](https://github.com/SlugLab/HBFSim/releases)仍以v0.1.2為最新版本；公開main最新提交是10/23的`696cc8418e2d2375cdfd249ca5833dfd97e1e0f2`。本輪重新取得並閱讀固定版本的[重建說明](https://raw.githubusercontent.com/SlugLab/HBFSim/ed6f5559673767bd620eb8174fdf61bdc7aa3639/reproduction/olmoe-full147-v0.1.2/REBUILD.md)及[版本說明](https://raw.githubusercontent.com/SlugLab/HBFSim/ed6f5559673767bd620eb8174fdf61bdc7aa3639/docs/releases/v0.1.2.md)，兩份原件雜湊與11/9相同。作者仍把完整乾淨環境GPU重建與跨機重現列為未驗證；兩次不同嘗試各一筆觀察，也不是同條件重複實驗。大型原始紀錄未公開，CPU發布檢查不能填補這個缺口。

因此不發布效能倍率、不把模擬轉成實體HBF採用或台股受惠線。下一份有價值的證據仍是可配對的完整運行紀錄、作者勘誤與未參與擬合的外部驗證，按兩週工作節奏12/7重查；具名新材料先出現就提前。這不是作者發布承諾。本輪沒有執行第三方程式或重跑模型。

SSCB與玻璃本輪未到期，不重新裁決，分別保留12/5與11/24。三題的凍結順位、知識價值、選題理由與第一拒絕不變；雷達11/24總檢查只承接玻璃到期工作，不表示所有候選已取得新證據。

## 11月25日 產品狀態、部署與收入分開

玻璃核心維持順位3與watch。本輪讀[SKC新聞室](https://www.skc.kr/eng/Conmmunication/newsroom/system.do?menuCd=006001)的10/28 Q3段落，仍須接續良率與客戶概念驗證；[Corning用途頁](https://www.corning.com/worldwide/en/products/advanced-optics/product-materials/semiconductor-laser-optic-components/semiconductor-glass-wafers.html)區分承載與導孔角色，不能互替客戶資格。[三星電機列表](https://samsungsem.com/global/newsroom/news/list.do)動態回傳No Results不代表全站沒有消息。未取得同一glass-core封裝版本的客戶資格與製造結果，依兩週工作節奏12/9補件；原排名、第一拒絕與下一證據要求不變，不另立重複文章。

SSCB12/5與HBFSim12/7尚未到期，本輪不重新裁決。既有CPO文章補上Lambda具名部署，以及Q3450新版狀態與仍矛盾的佈線分母；記憶體分層文章補HP收入、出貨台數、部門利潤及次年度會計口徑案例。這些增量不構成台股受惠或投資排序，也不刷新原主命題時鐘。

全域11/27先承接三項尚未開始的Q2完整簽核；其原11/25到期日期保留。上品11/18法說可補公司產品與產業分類，但缺物質、法域及客戶切換共同鍵，不升格為PFAS受惠文章。11/23–25公告掃描僅觀測兩市場11/24，命中15列10公司；缺日明列，法說邀請與工程補充公告不當新增量產或訂單證據。

## 11月28日 收貨、設計與分類口徑各自驗證

三個候選尚未到期，保留SSCB12/5、HBFSim12/7、玻璃12/9及原順位、第一拒絕與下一證據門檻，沒有重新評分或升格。這輪知識增量回到既有Helios、AI儲存及國巨文章：供應商轉述實驗室收貨不等買方驗收；搬得更快、搬得更少與重配快取要用不同測試問題；同季產品分類須對讀法定金額與簡報占比，未調節不自行宣稱重列。

新線索來自[上市重大訊息](https://openapi.twse.com.tw/v1/opendata/t187ap04_L)與[上櫃重大訊息](https://www.tpex.org.tw/openapi/v1/mopsfin_t187ap04_O)：光寶的收購條件、矽品土地廠房與設備、旺矽工程設備、環球晶重建產線，可安排「核准／交易／付款／驗收／產出」的同案查證。現有公告不足以推出新增有效產能、AI專屬訂單或台廠營收；本輪只列待選線索，不給事後分數或取代凍結候選。穎崴對媒體成長預估的澄清亦不能當公司財測。

請求11/25–28公告窗口，實際只有上市11/27與上櫃11/26；21列15家公司並非完整四天覆蓋。15家公司Q3索引查到12家，8155限流後停止，8210及8996未查；不能把被擋與未查算沒有季報。11/30總檢查優先接續三項原11/25完整簽核工作，國巨本輪已補取原件但未簽核，不以旁支文章更新順延；這是工作安排而非公司公告承諾，也不是投資排名。

## 11月30日 正式標準前進一關，產品資格仍待證據

三個凍結候選未到期，保留SSCB12/5、HBFSim12/7、玻璃12/9及原順位、第一拒絕與
升格條件，不因新標題重排。有效增量回到既有224G、PCIe與面板封裝文章，而不是另立
重複主題：[OIF CEI-06.0](https://www.oiforum.com/wp-content/uploads/OIF-CEI-06.0.pdf)
已把224G MR／LR寫入正式介面契約，只支持標準分支；[Hyve／Astera公告](https://www.asteralabs.com/news/hyve-solutions-and-astera-labs-collaborate-to-bring-ai-inference-capacity-to-customers-faster/)
仍預計2027Q1供貨；[Lam設備文章](https://newsroom.lamresearch.com/advanced-packaging-next-frontier-ai-scaling/?blog=true)
的SABRE 3D累積數量未拆panel用途。共同規範、商用計畫與設備系列出貨，都不能當同板
資格、客戶實際驗收或台廠財務受惠。

新的待選線索是技嘉11/29的出口澄清，來源為[上市重大訊息原始說明](https://openapi.twse.com.tw/v1/opendata/t187ap04_L)。
公司以序號指認2025年底送往馬來西亞的樣本機，陳述已取得許可；「對庫存與業績無影響」
也只是公司說法，未以監管、交易、退貨或財務原件獨立驗證。後續需對齊產品版本、收貨人／
最終用途、許可及庫存／現金流，不能移植成Rubin或Helios證據，也不混成Section301關稅。
本輪只列未評分線索，尚無研究前選擇凍結、完整反證及雙向文件，不升格新文章。

公告請求11/28–30，兩市場僅觀測11/29，均缺11/28及11/30；只有1列universe命中，
不稱全窗口無其他消息。技嘉Q3季報索引找到文件但未下載全文，不能驗證11月事件影響。
三項完整正式複核仍保留原11/25到期，不用29筆有界回查沖銷未做工作。12/2安排月初
方法回溯與缺件接續；Amkor已公告的12/1 15:35 MST會議對應台北12/2 06:35，會後
才追同案進度與付款附件。工作安排不是廠商承諾，研究順位不是投資建議。

## 12月2日 月初回溯：先辨認案件與產品，再接受新支持

三個凍結候選均尚未到期，保留SSCB12/5、HBFSim12/7、玻璃12/9與原順位、知識價值、
第一拒絕及升格門檻，沒有另開事後選題輪。以下是既有研究的處理優先級，不是投資排名：

| 優先級 | 可驗證增量／知識價值 | 處理與下一證據 |
|---|---|---|
| 1 | USTR台灣新提案：防止把同名法源下不同案件、提案與生效措施混用 | 更新既有Section301文章與政策邊；12/9追正式刊登／修訂及公司同產品責任，不推台股稅負 |
| 2 | HPE具名Helios出貨：原OR分支得到新支持，能教讀者區分品牌出貨與客戶驗收 | 更新既有文章並新增HPE直接出貨線；12/9追配置及客戶原件，Anthropic／Azure不連帶通過 |
| 3 | 已取得原件的京元、環球晶與6271：取件突破有價值，但不可假裝完成語意重算或正式簽核 | 分別補測試聯表、8吋vs12吋產品鍵及focused evidence pack；三項正式複核仍保留11/25到期 |

來源為[USTR台灣預刊通知](https://ustr.gov/sites/default/files/files/Press/Releases/2026/Taiwan%20FRN.pdf)、
[AMD公告](https://ir.amd.com/news-events/press-releases/detail/1308/amd-and-hpe-accelerate-ai-deployment-and-enterprise-modernization-for-customers)、
[HPE公告](https://www.hpe.com/us/en/newsroom/press-release/2026/12/hpe-and-amd-accelerate-open-at-scale-ai-infrastructure-solutions.html)。
同一合作的兩家公告只算一條事件鏈；新取得文件不等於新發布，更不等於主命題轉為新鮮。

另有[NVIDIA 12/1資料處理參考架構](https://developer.nvidia.com/blog/scaling-data-processing-for-agentic-workloads-with-nvidia-reference-architecture/)
可接續儲存／運算分工：廠商模型的吞吐數字仍缺固定工作負載、原始測試與服務水準，不能拿來
排名架構或推出台灣供應商收入。這次只列未評分線索；未事前凍結，不新建文章或圖譜財務線。

公告窗口11/30–12/2僅觀測兩市場12/1，缺11/30及12/2；20列15家公司與15/15季報索引
只支持事件／附件發現。設備採購、預算補充、使用權資產與庫藏股不轉成AI訂單或新增有效產能。
12/5先接續到期候選與未完成原件工作；本輪完整方法回溯另記12月月報，不改寫舊快照。

## 12月7日 先對齊場址、產品與測試版本

**SSCB維持順位1與觀察。** 本輪重讀[Infineon合作稿](https://www.infineon.com/press-release/2026/infpr202609-138)、
[SolarEdge平台頁](https://www.solaredge.com/us/data-centers)及[白皮書入口](https://marketing.solaredge.com/800-vdc-protection-and-grounding-white-paper)。
平台的轉換效率、認證路徑與全公司累積出貨，不是同型號斷路器的故障包絡、選擇性保護及客戶驗收；
公開白皮書入口仍只讀到摘要，完整規格另標NDA，未申請或繞過。平台頁在網頁檢索可讀、直接下載403，兩種取得狀態分開保留。
[Infineon活動頁](https://www.infineon.com/event/webinar/2026/why-coolsic-jfet-is-the-heart-of-modern-sscbs)
排定12/15的09:00–10:00及17:00–18:00 CET，對應台北12/15的16:00–17:00及12/16的00:00–01:00。
12/16再找公開會後文件與具名測試；排程不是測試已通過，也不保證會後公開附件。

**HBFSim維持順位2與觀察。** [作者發布入口](https://github.com/SlugLab/HBFSim/releases)仍列10/23的v0.1.2，
公開main最新提交仍為`696cc8418e2d2375cdfd249ca5833dfd97e1e0f2`。本輪已讀固定的
[重建說明](https://github.com/SlugLab/HBFSim/blob/e1f696453d93645116ac8c00cc286c31a80b580c/reproduction/olmoe-full147-v0.1.2/REBUILD.md)
與[原程式標籤版本說明](https://github.com/SlugLab/HBFSim/blob/ed6f5559673767bd620eb8174fdf61bdc7aa3639/docs/releases/v0.1.2.md)：
歷史執行、CPU發布檢查、全新GPU重建及跨機驗證仍是不同層次；公開包沒有大型原始運行紀錄。
不執行第三方程式、不發布效能倍率，沿用兩週工作節奏12/21補可配對原件與外部驗證，不把取件成功當模型驗證。

玻璃核心候選保留順位3與12/9；同題到期monitor的有界來源查核不等候選完整升格。
三題的初始順位、知識價值、選擇理由及第一拒絕不變，沒有新增受惠公司線。
十二月完整方法回溯已於12/2完成，本輪只追加實際回查與新快照，不改寫月初紀錄。

本輪可發布知識增量回到[Hut 8既有分期交付研究](../research_topics/2026-09-10_dc_phase_delivery.md)：
12/1新租約的公用電力、改造目標及合約總值，與Beacon Point兩期分開查。原兩項追蹤沒有因旁支消息通過，
圖譜保留舊線時鐘，只增加可回查的新案規劃線；未建台灣供應商受惠或財務線。
Intel背面供電的兩份技術附件另留待補線索：跨製程的壓降圖與不同產品的散熱圖不能拼成單一對照實驗。
本輪尚未完成原件封存及圖表核對，不採其中效能數字、不升格或重排候選。

公告請求12/3–7，兩市場都只觀測12/6批次，均缺12/3、4、5、7；當批universe未命中，
不能寫成整段期間沒有公告。Q3兩表121檔配對只作索引完整度，不替代正式附件與內容複核。
12/9總檢查接續玻璃及其他到期項；三項正式簽核工作仍保留原11/25期限，未用本輪回查掩蓋。

## 12月9日 來源可信度與正式文件狀態優先

本輪優先處理既有研究的兩個可回查增量，並非另開選題輪或投資排名：

| 優先級 | 知識增量與證據邊界 | 下一個可證偽節點 |
|---|---|---|
| 1 | NVIDIA延遲季報與指定內控結論不得依賴：教讀者分開申報狀態、控制與財報數字，不自行推定重編或台廠損失 | 12/11核正式10-Q或更正，逐項對回承諾保證；公司意圖不當承諾日期 |
| 2 | USTR台灣產能過剩案12/3正式刊登：補足程序狀態，不把提案當課徵 | 12/16查修訂與最終行動；原1/5與1/25程序節點保留，仍缺公司產品共同鍵 |

來源分別是[NVIDIA原申報](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm)
與[GovInfo正式公報](https://www.govinfo.gov/content/pkg/FR-2026-12-03/html/2026-24558.htm)。更新原文章、
新手說明、ledger與兩張圖譜；不另開重複文章。舊主命題不刷新，NVIDIA財務線保留11/17，
只有政策程序邊由12/3新證據更新；沒有新增台灣公司受惠或損失線。

**玻璃候選仍是順位3／watch。** 本輪讀Samsung展稿、Corning用途及SKC新聞室，仍缺同一
glass-core產品版本的客戶資格與連續批次製造結果；Absolics首頁未取得，不能說沒有消息。
按既有兩週工作節奏12/23補共同鍵，展示、carrier與interposer不能互換。SSCB12/16、
HBFSim12/21尚未到期，三題原順位、知識價值、第一拒絕與升格條件不變。

[Phison12/8活動稿](https://www.phison.com/zh-tw/phison-ai-solution-day-on-premises-ai-solutions/)
只列新展示線索：記憶體延伸、資源編排與應用管理不等同一SSD型號的客戶驗收、實測成本或收入。
交易所12/8另有3037資本預算／長交期預訂及子公司處分、6274產業角色澄清；來源為
[上市原始公告](https://openapi.twse.com.tw/v1/opendata/t187ap04_L)與
[上櫃原始公告](https://www.tpex.org.tw/openapi/v1/mopsfin_t187ap04_O)。前者要補實際執行、
產能用途與財務調節，後者先分開公司回應與所引外部估算、CCL與銅箔上下游；均未取得足夠
雙向原件，不新增評分、文章或圖譜曝險。12/11有界回查後再決定是否另開事前選擇輪。

公告窗口12/8–9僅觀測12/8，29列16家，兩市場12/9均缺；Q3兩表121家配對只作索引。
液冷平台原表取件逾時、部分標準附件及會員原件未完成，失敗不當無新證據。
三項完整正式獨立簽核仍保留11/25逾期。十二月完整回溯已於12/2完成；本輪只追加
真實回查與方法快照，不計支持率，也不把所有來源查詢稱為完成驗證。

## 12月12日 正式申報前進，履約與產品驗證仍各自等待

本輪優先把[NVIDIA正式10-Q](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm)
併回既有AI CapEx文章：同期間承諾與保證表已核對，提交狀態、內控整改及現金責任分開。
這項知識增量可教讀者檢查「新文件」是否真的是「新金額」；僅更新直接相關圖譜線，
沒有替台灣供應商填營收或損失。12/16追更正、整改測試及逐租約事件。

另外兩個增量併回既有800VDC與AI儲存文章，而非重開候選：ERCOT的正式發布通知只關閉
報告是否公布這一分支，報告原PDF取件仍受阻；光寶已寄首批樣品的10月說法與後續預計
時程分開。OCP v2.8明示實體寫入定義，只支持規格閱讀，不完成具名產品驗收。
前者12/18補程序文件，後者12/17補版本與產品共同鍵。正文、新手段落及圖譜同步，
原T4／T5的商業條件及所有主命題時計不被旁支更新。

SSCB、HBFSim及玻璃核心三個凍結候選保留原順位、知識價值、第一拒絕及watch。
下一節點依序為12/16、12/21、12/23；本輪沒有重新評分或為湊篇數升格。

公司公告仍只作待選線索：

- 欣興的預算、長交期預訂與實付分開；處分案兩個持有人公布的同一集團損益區間不能加兩次。
  [買方10/27原件](https://www.meiko-elec.com/pdf/ir/news/2026/261027.pdf)的簽約及承接仍是預計節點，
  不因本輪才取得就改稱12月已交割。下一份證據是正式契約、成交及會計結果。
- 台燿的[CCL製造角色](https://www.tuc.com.tw/en-us/technology2)與
  [銅箔規格](https://www.co-tech.com/uploads/images/products/file/LP410_DataSheet.pdf)可區分上下游責任，
  不證明雙方合約或公司財損；未取得司法原件，不作法律結論。
- 12/11旺矽投資、停止購地與取消子公司額度是不同事件；健策資安公告所稱當時無影響，
  不是鑑識結案；矽品設備採購的「批」不是機台數，也不能直接指定HBM用途。
  先追同案完成、用途與財務，不新增公司曝險線。

公告入口為[上市](https://openapi.twse.com.tw/v1/opendata/t187ap04_L)與
[上櫃](https://www.tpex.org.tw/openapi/v1/mopsfin_t187ap04_O)。12/10–12/12窗口只觀測12/11，
12列9家公司，兩市場均缺12/10與12/12；Q3兩表121配對只作索引，不是全文核閱或獨立樣本。
三項完整正式簽核未完成，仍保留11/25期限；已取得的舊包或部分新原件不等新簽核。
12/14總檢查接續到期工作與缺件，十二月完整方法回溯已12/2完成，不再重寫月初快照。

## 12月14日 部分掃描：先完成欠件，再補可驗證的知識差異

本輪工作優先順序是既有到期任務內的安排，並非重排凍結雷達或投資排行：

| 順序 | 已完成的知識增量 | 仍不能下的結論／下一份證據 |
|---|---|---|
| 1 | 同欣電Q3正式筆記四核心文件、同包獨立複核；淨利歸屬、增置與付現分開 | 新產品仍無具名財務橋；1/15查Q4完整數字。德微舊欠件另保留11/25 |
| 2 | Hut 8買斷義務、租期修改與已調整比較基準 | 不是新AI租約全文、搬空或已收租；12/21找同案條件及實際履約 |
| 3 | Lenovo具名AST2700配置，保留核心規格衝突 | 採用OR分支有支持，仍非同版安全或產品財務；12/28查更正、資格與交付 |
| 4 | ASE低功耗BGA內部失效定位流程的部署與分工 | 準確率非良率，FOCoS未驗證；12/28找同產品分母、根因與製造成效 |

來源分別回到[同欣電固定版本筆記](https://github.com/dennisliuck/strong-weak-scanner/blob/0299afedc5a6ed3cd9d0053c35352fd859cabd57/notes/qualitative/6271_%E5%90%8C%E6%AC%A3%E9%9B%BB.md)、
[Hut 8正式申報](https://www.sec.gov/Archives/edgar/data/1964789/000110465926133026/tm2630922d1_8k.htm)、
[Lenovo原指南](https://lenovopress.lenovo.com/lp2539.pdf)及
[ASE原公告](https://www.aseglobal.com/press-room/ase-brings-new-efficiency-and-precision-to-semiconductor-failure-analysis/)。
既有Helios文章另補[AIC10/23公司自述](https://www.aicipc.com/resources-detail/20261023/)：不能只稱展示，
也不能把平台量產詞移成AIC品牌系統出貨或收入。以上併回原文章、ledger及圖譜，沒有重複建文。

SSCB、HBFSim與玻璃核心仍保留原順位、知識價值、第一拒絕及watch；依序12/16、12/21、12/23
補原門檻，未到期不重選。新掃到的[Reflection Beam技術報告](https://reflection.ai/documents/beam-model-tech-report.pdf)
先留未評分線索：恢復服務、保留進度與恢復運算利用率是不同終點；本輪只核87–88頁及相鄰頁，
尚缺同版重複對照、故障注入共同鍵與成本，發布日未確認，不升格文章或新增財務線。

兩市場公告請求12/13–14只觀測12/13，均缺12/14；已觀測批次沒有命中universe，不是全窗口
零公告。Q3兩表121配對及6271／2327直接附件索引只作取得線索。國巨同SHA與動態殼、AVC法說、
JEDEC及部分ASE IR未讀範圍分開保留，不把缺件當反證。12/16先接續SSCB與其他到期工作及公告缺日；
12/2月初完整方法回溯保留，本輪只追加有界檢查和方法快照。

## 12月16日 先釐清文件狀態，再研究商業結果

這是本輪研究工作排序，不是投資建議，也未更動凍結候選的原順位與知識價值：

| 工作優先級 | 知識增量與一手證據 | 下一節點／不可越過的界線 |
|---|---|---|
| 1 | 德微Q3四核心原件同包離線複核，查到損益表與收入附註差異；[固定簽核版](https://github.com/dennisliuck/strong-weak-scanner/blob/4529f1cc92f324319bd64c2d631e03c5def6bbde/notes/qualitative/3675_%E5%BE%B7%E5%BE%AE.md)保存conflicted | 12/23追公司更正／調節；簽核程序完成不等疑點消失，更不追認產品收入假說 |
| 2 | [DG GROW程序說明](https://transition-pathways.europa.eu/chemicals/regulatory-roadmap/echa-committees-conclude-scientific-assessment-eu-wide-pfas)與[UBA交付公告](https://www.umweltbundesamt.de/pfas-beschraenkung-finale-racseac-stellungnahme)；[ERCOT報告](https://www.ercot.com/files/docs/2026/12/10/Batch_Zero_Verification_and_Audit_Report_2026-12-10-.pdf)已讀程序文字 | PFAS12/21補最終意見逐用途附件；ERCOT12/18補原PDF圖表與項目鍵。科學意見非生效法規、資格非送電，兩題原AND仍缺件 |
| 3 | [NVIDIA訓練基準](https://developer.nvidia.com/blog/nvidia-tensorrt-llm-delivers-fastest-mlperf-v6-1-rl-training-on-nvidia-vera-rubin/)、[SKC10/28](https://www.skc.kr/m/eng/Conmmunication/newsroom/newsDetail.do?gubun=006005&seq=1750)及[CEA-Leti／ST](https://www.cea.fr/cea-tech/leti/english/Pages/What%27s-On/Press%20release/PR_HybridBondingST.aspx) | 12/23追同版實跑紀錄、玻璃客戶通過與完整產品；訓練配方不當線上服務，改善工作不當通過，GaN RF局部試驗不外推HBM |

以上併回六篇既有文章（含優先清單）、新手段落與直接相關圖譜，不另建重複文章。
唯一原追蹤條件新支持是德微的工作簽核；新教材旁支不替其餘商業條件勾選完成。

SSCB仍順位1／watch。本輪讀[Infineon12/15活動頁](https://www.infineon.com/event/webinar/2026/why-coolsic-jfet-is-the-heart-of-modern-sscbs)，
白皮書連結要求登入，未註冊、未讀到原文，不能當同條件故障測試或客戶驗收。依兩週節奏12/30
補公開附件與具名產品測試；HBFSim12/21、玻璃12/23及三題升格／拒絕條件保持原樣。

新增但未評分的線索是[力成Q3簡報](https://www.pti.com.tw/Handlers/ConferenceDownload.ashx?col=briefing&lang=en&id=4759fd98-e514-490c-89fe-53c007e745e3)：
指定頁顯示FCBGA進度及另一封裝路線的未來時程，仍非HBM2具名訂單；先追同產品、客戶與收入。
台達液冷英文逐字稿及光寶FAQ亦有局部新資訊，但尚未完成中文原音、引用頁及最新完整財報
對核，不刊未複核數字、不把總液冷占比借給某型號或新木場展示案，亦不升格或新增曝險線。

兩市場[上市](https://openapi.twse.com.tw/v1/opendata/t187ap04_L)／
[上櫃](https://www.tpex.org.tw/openapi/v1/mopsfin_t187ap04_O)請求12/15–16，均只觀測12/15，
15列9家，缺12/16；Q3兩表121配對僅索引。公告不是15個獨立經濟事件：神達同一增資兩端
不能加兩次、廣達母子公司投資是同一鏈、金像電資金來源更正不當新79億元案；
欣興與矽品的多批設備也不能直接命名為HBM產能。台達美國不動產仍為擬購，台燿11月
自結不與核閱季度混用。12/18補缺日與同案完成、用途及財務原件。

54項凍結到期中，48筆實查已登錄；國巨T5、MISSED T11，以及美國區域封裝T8、
液冷資格T8、液冷迴路T2、action contract T3的完整工作未完成。新木場雙向案例雖有局部閱讀，
仍缺合約責任、驗收與專案財務；上述六項不填假完成、不延後原期限。
12/2完整月度回溯保留，本輪追加快照；不以查核事件數計支持率。

## 2026-12-19｜同一個數字，代表的是同一件事嗎？

三個候選維持觀察，排序沒有改變。這是研究優先順序，不是投資建議。

1. **固態斷路器（高，12/30）**：測試能否切斷故障電流，才有機會改變電源與保護元件的分工。
   [Mt. Diablo 1.0.0](https://www.opencompute.org/documents/mt-diablo-disaggregated-power-rack-specification-v1-0-0/)
   頁19、22要求逐路保護與殘餘電流偵測；頁30的短路耐受要求在交流市電側，不能當成直流開斷實測。
   10/8 是生效日；官方原檔直取受限，僅核文字，不代填發布日。
   [SolarEdge](https://corporate.solaredge.com/en/news-and-media/local-announcements/dc-powertrain-ai-data-centers)
   在實驗室帶載的是轉換級；[白皮書](https://marketing.solaredge.com/800-vdc-protection-and-grounding-white-paper)
   只讀到下載頁提要。仍等同型號、同線路的故障曲線、上下游是否正確隔離及客戶驗收。
2. **HBFSim（高，12/21）**：比新跑分更值得追的是「舊實驗需不需要重跑」。
   [作者發布紀錄](https://api.github.com/repos/SlugLab/HBFSim/releases/tags/v1.0.0)為 12/18 18:43:59 UTC，台灣 12/19。
   [固定版本說明](https://github.com/SlugLab/HBFSim/blob/bf998e2e366435012a7134bab986332811650813/docs/releases/v1.0.0.md)
   的 Device helper 指出，舊路徑若啟用 request accounting，可能把同一頁請求按平行執行單元重複計入。
   作者要求重跑受影響的結果。不能拿上限反推修正值，也不知道這是否解釋舊文秒數與倍率差異。
   首表比較插入量測程式本身的成本，沒有注入模擬等待；a2／a3 預設實作又有變化。
   先要原始設定、版本與成對執行紀錄，再找模型外的實體驗證。軟體更新不證實樣品交付或控制器訂單。
3. **玻璃核心（中，12/23）**：[SKC 9/22 與 10/28 說明](https://www.skc.kr/m/eng/Conmmunication/newsroom/system.do?menuCd=006001)
   把嵌入型的可靠度、良率改善和非嵌入型的概念測試分開。兩者不能互補成同一產品通過；
   [Absolics](https://www.absolicsinc.com/) 的商業化時間軸也不能替代客戶簽核、連續合格批次與量產紀錄。

**台灣公告練習：同筆錢會在幾張公告出現？** [上市 12/18](https://openapi.twse.com.tw/v1/opendata/t187ap04_L)
的南亞科年度資本預算、投標授權不是付款與得標。緯創對 WisLab 增資與後者擬改良建物即使同額，
也不能逕認同一用途或兩筆外部投資；WUS 的 Westport D2 更新要核「原額＋增額＝新額」，不加總三欄。
欣興與 UMTC HOLDINGS 更正同一日本標的的各自持股處分，不能重複算集團利益。
矽品使用權及工程不是產品資格。[上櫃 12/17](https://www.tpex.org.tw/openapi/v1/mopsfin_t187ap04_O)
的漢磊提前終止租約也不直接提供產出。下一步找成交、現金支付、驗收和產品身分；目錄僅有部分日期，不將未見當零。

本輪四篇舊文各補一個判讀問題：美光兩個產品世代的客戶能否對上、季長如何影響出貨比較、
ERCOT 換業主會不會重複計算、TDK 車用驗證能否移給商用料號。均未改變主命題或擴張台股曝險。

## 2026-12-21｜代號相同，實驗條件就相同嗎？

沿用凍結的研究排序。先看能否用具名結果推翻、能補上哪個圖譜缺口，再核對台灣端責任。三題都保留觀察，不是投資排序。

1. **固態斷路器（高，12/30）**：[Infineon 合作稿](https://www.infineon.com/press-release/2026/infpr202609-138)與 [SolarEdge 保護白皮書入口](https://marketing.solaredge.com/800-vdc-protection-and-grounding-white-paper)只能定位保護責任，後者是索取頁。要看同一型號在具名故障條件下，故障支路切斷時其他負載有沒有繼續工作。台灣電源整合商的驗收與功率元件商的性能仍須分開。
2. **HBFSim（高，12/28）**：[作者 v1.1 發布記錄](https://github.com/SlugLab/HBFSim/releases/tag/v1.1)在上輪取件後出現。[該版選項表](https://github.com/SlugLab/HBFSim/blob/c57a52de015bea88d3b452928e9e84a9d84e4c54/docs/reference/placements.md)的 `p` 是多個使用端共用交換式 CXL 記憶體頻寬（cxl-pool）；[後續開發版](https://github.com/SlugLab/HBFSim/blob/e2dc48b9c3303b191a56aaa0e68ba745e796e309/docs/reference/placements.md)的 `p` 卻是各端有自己的快取，經共用連線存取外部 HBF（hbf-pool）。照抄一個字母可能換了硬體假設。
   先保存完整架構名稱、執行版本及設定檔。[開發版計時說明](https://github.com/SlugLab/HBFSim/blob/e2dc48b9c3303b191a56aaa0e68ba745e796e309/docs/perf/fast-timing-modes.md)還得核對相依的首次讀取與實際啟用次數（serial_launches），不能倒套舊版。[舊實驗策略表](https://github.com/SlugLab/HBFSim/blob/e2dc48b9c3303b191a56aaa0e68ba745e796e309/reproduction/olmoe-full147-v0.1.2/STRATEGY.json)不是完整執行環境，不能僅憑彙總開關判定上輪計數問題是否發生。兩版來自同一團隊，未重跑、不採倍率，不能推台灣控制器設計案或晶片出貨。
3. **玻璃核心（中，12/23）**：[SKC 新聞目錄](https://www.skc.kr/m/eng/Conmmunication/newsroom/system.do?menuCd=006001)的 12/20 銅箔訴訟與 12/18 公益消息不回答玻璃基板資格。10/28 提到改善仍不足以對上同一客戶、同一結構的連續批次和簽核。先追這些共同條件，才談材料、基板和封裝各自的角色。

## 2026-12-27｜新文件能改變哪一個判斷？

按可核實性、推翻條件、能新增的關係與台灣供應鏈責任，保留原排序及首次拒絕條件。都未達另立文章或新增公司關係的門檻，排序不是投資建議。

1. **固態斷路器｜高，12/30**：[OCP 白皮書圖 7.7](https://www.opencompute.org/wp-content/uploads/2026/10/DCF-Power-Distribution-LVDC-white-paper-version-1.1.0.pdf#page=117)示範沒有逆向保護的故障情境。這張圖能提醒我們觀察旁邊的伺服器是否掉電，不能證明[合作案](https://www.infineon.com/press-release/2026/infpr202609-138)的斷路器通過測試。[SolarEdge 索取頁](https://marketing.solaredge.com/800-vdc-protection-and-grounding-white-paper)也不是報告。先找對應型號、相同故障下各支路的電流和隔離時間，再分別問元件廠與台灣電源整合商誰驗收。
2. **HBFSim｜高，12/28**：核對[發布版](https://raw.githubusercontent.com/SlugLab/HBFSim/c57a52de015bea88d3b452928e9e84a9d84e4c54/docs/reference/placements.md)與[12/26 開發版](https://raw.githubusercontent.com/SlugLab/HBFSim/a48b9c754014763f651355b1de0d336a09c36d28/docs/reference/placements.md)，同一代號 `p` 仍分別指向 cxl-pool 和 hbf-pool。對照上輪，舊實驗的[策略](https://raw.githubusercontent.com/SlugLab/HBFSim/a48b9c754014763f651355b1de0d336a09c36d28/reproduction/olmoe-full147-v0.1.2/STRATEGY.json)和[結果索引](https://raw.githubusercontent.com/SlugLab/HBFSim/a48b9c754014763f651355b1de0d336a09c36d28/reproduction/olmoe-full147-v0.1.2/evidence/RESULTS_INDEX.json)各自位元未變。程式更新不代表舊實驗已重做。先查完整開關及成對重跑，再追模擬以外的裝置測試；不以倍率推算台灣記憶體或控制器訂單。
3. **玻璃核心｜中，12/30**：[SKC 10/28 原文](https://www.skc.kr/m/eng/Conmmunication/newsroom/newsDetail.do?gubun=006005&seq=1750)的嵌入型可靠度測試、良率目標與非嵌入型概念測試討論須分列。[目錄](https://www.skc.kr/m/eng/Conmmunication/newsroom/system.do?menuCd=006001)的 12/20 銅箔訴訟與 12/18 公益消息沒有改變這個判斷。待同一結構有客戶放行與批次良率或出貨紀錄，再區分材料、載板和封裝的實際責任。

## 2026-12-28｜能讀到舊結果，是否也能重做？

三項維持原研究順序。先問有沒有能被推翻的測試，再看能否補上台灣公司的具體責任；不是股票排序。

1. **固態斷路器｜高，12/30**：重查[原廠合作公告](https://www.infineon.com/press-release/2026/infpr202609-138)與[保護文件索取頁](https://marketing.solaredge.com/800-vdc-protection-and-grounding-white-paper)。要看同一型號切掉故障支路時，其餘支路是否持續供電。仍欠電流、時間、系統驗收三者對應，不能由元件廠合作推出電源整合商訂單。
2. **HBFSim｜高，1/4**：作者[重建指南](https://raw.githubusercontent.com/SlugLab/HBFSim/a48b9c754014763f651355b1de0d336a09c36d28/reproduction/olmoe-full147-v0.1.2/REBUILD.md)把歷史執行紀錄、移動檔案後的軟體檢查、重新建置和跨機重現分開，後兩項仍未驗證。[後續分析](https://raw.githubusercontent.com/SlugLab/HBFSim/a48b9c754014763f651355b1de0d336a09c36d28/reproduction/olmoe-full147-v0.1.2/FOLLOWUP.md)指出載入模型只是初始化的一部分，幾種計時也沒有獨立對齊。下一步要求兩台機器用相同原始版本、完整設定與工作負載各自重跑，分列準備與生成時間。即使能重現，仍要有模型之外的裝置測試，才談控制器效能。
3. **玻璃核心｜中，12/30**：[SEMI 7501](https://downloads.semi.org/web/wstdsbal.nsf/18a679096dfd445188256d35007d447d/4cc1fdb9d8e859a488258e7d0036cab6%21OpenDocument)談製程支撐，不能代替 [SKC](https://www.skc.kr/m/eng/Conmmunication/newsroom/newsDetail.do?gubun=006005&seq=1750) 的封裝內玻璃核心。這次只在[面板級封裝](../research_topics/2026-08-02_panel_level_packaging_readiness.md)補充承載板辨識；沒有擴充玻璃核心候選。等同一結構、同一客戶的放行與量產紀錄，再談載板與材料公司的供應角色。

## 2026-12-30｜把規格與整套系統的結果分開

1. 固態斷路器（高，1/6）：[元件合作稿](https://www.infineon.com/press-release/2026/infpr202609-138)的微秒級設計目標，不能替代[系統商公開摘要](https://marketing.solaredge.com/800-vdc-protection-and-grounding-white-paper)提醒的安裝條件。後者提到算例，本班未取得算例全文。先取直流支路阻抗、切斷波形及其他支路是否掉電；缺同站測試就不連到台廠出貨。
2. HBFSim（高，1/4）：直取同一版本的[重建說明](https://raw.githubusercontent.com/SlugLab/HBFSim/a48b9c754014763f651355b1de0d336a09c36d28/reproduction/olmoe-full147-v0.1.2/REBUILD.md)與[後續分析](https://raw.githubusercontent.com/SlugLab/HBFSim/a48b9c754014763f651355b1de0d336a09c36d28/reproduction/olmoe-full147-v0.1.2/FOLLOWUP.md)。前者要求完整重建與跨機驗證，後者明列各計時來源未獨立校準。歷史報告讀得到，不等於本班重跑成功；先校時、重現同一負載，再比對實機。
3. 玻璃核心（中，1/13）：[SEMI 修訂範圍](https://downloads.semi.org/web/wstdsbal.nsf/18a679096dfd445188256d35007d447d/4cc1fdb9d8e859a488258e7d0036cab6%21OpenDocument)是方形玻璃承載板；[SKC 的兩條產品線](https://www.skc.kr/m/eng/Conmmunication/newsroom/newsDetail.do?gubun=006005&seq=1750)分處基板評估與試驗洽談。等同一客戶、同一基板版本的可靠度通過及良率或出貨。支撐工具不算成品中的玻璃核心。

依可被實測推翻的程度、台灣供應鏈能否指名及新增知識排序，三題維持觀察。此次儲能與傳輸規則更新均非以上候選的驗收結果。

### 2027-01-01｜年末公告先對法人與交付物

新線索按可回查原件、能否被下一份文件推翻、能否新增關係及台灣公司的直接角色排序，非投資排序。未到既有三題重選日，不改凍結值。

1. **優先核對：神達與 Bloom 的設備案。** [公開資訊觀測站](https://mopsov.twse.com.tw/mops/web/t05st01) 3706，115/12/31 序 1，第 5、6、10、23 項：MiTAC Information Systems Corp. 董事會決議向 Bloom Energy Corporation 取得營業用設備，預計交易額 **185,622 千美元**，按合約進度付款。這是預算，不是已付款或認列收入。[Bloom 8/6 的合作稿](https://www.bloomenergy.com/news/bloom-energy-continues-to-set-the-standard-for-ai-onsite-power-with-expanded-mitac-partnership/)提及 Fremont 廠新案及 San Jose 既有設施，列的卻是 MiTAC Computing Technology Corp.。同一集團不等於同一契約。先找把買方、案址與合約對上的公告，再追驗收或供電日；若是不同廠就分案。暫不連線或另立文章。
2. **其次：封裝廠買的是哪一步製程的設備？** 同站 3711，115/12/31 序 5，向 Onto 採購只能辨識交易對手，未對到 310 mm 產線、型號與正式起產日。先回既有面板封裝題；若是其他工序，不納入該線。
3. **排除：媒體預估。** 2408（12/30）及 6284（12/31）公告對預測來源的澄清，不是公司交付的財測，不作需求或營收依據。

既有候選維持觀察：[固態斷路器](https://marketing.solaredge.com/800-vdc-protection-and-grounding-white-paper)（1/6）只讀到摘要，缺同站故障切斷及其餘負載存活紀錄；[HBFSim 同版後續分析](https://raw.githubusercontent.com/SlugLab/HBFSim/a48b9c754014763f651355b1de0d336a09c36d28/reproduction/olmoe-full147-v0.1.2/FOLLOWUP.md)（1/4）末段仍缺等條件純 GPU 基準，單項加速不得外推全程，也不是實體送樣；[SKC](https://www.skc.kr/m/eng/Conmmunication/newsroom/newsDetail.do?gubun=006005&seq=1750)（1/13）分列可靠度與良率工作、試驗洽談，缺同版客戶放行。前兩題能直接設計對照，玻璃核心待客戶紀錄再提高優先序。
