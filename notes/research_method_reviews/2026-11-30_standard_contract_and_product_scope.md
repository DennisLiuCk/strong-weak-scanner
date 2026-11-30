# 11月30日研究循環：標準契約、產品範圍與實物驗證

## 接續、凍結與未完成工作

原工作目錄先pull取回遠端；使用者分支無上游，未合併或改設定，也未動未追蹤檔。
既有隔離工作區快轉至main `decc14de9f256ebee801f34b4fd56eb43930c300`再建立本輪分支。
前次研究`4b1d753b69714dc1ea50b358a752979913b116c8`的tests、qualitative-quality及Pages
皆成功；目前main實際Pages部署8164171649亦成功，公開index／research逐位元組對上
基準，沒有待補的前次研究發布。本輪不重建相同文章。

先執行queue、radar與method audit，凍結32項到期monitor。topic_id#monitor_id排序後
以換行串接的SHA256為`95822507e26303a04f60347e490928ab1ecde0e962b898f84a4e4bbeee88736f`。
29項完成有範圍的實查：25待驗、3有界無新證據、1標準分支新支持。逐筆append原有效
期限、來源、取得限制及下一工作日；未取得證據的項目不更新source或claim時計。

PRIORITY-Q2 T9、YAGEO T5、MISSED-PRIORITY T11未完成新的全篇正式簽核，仍保留原
11/25到期，不產假review或行政順延。盤點剩餘對象為6271／3675、2327，以及2308／2337／
6488／8261；已完成者不重列。國巨上輪原件與未簽核草稿保留；四個核心role之外尚需舊季
財報及簡報才能完整保留現金差異，不能錯標為股東會文件或刪除衝突來通過focused契約。
本輪未開始另一套完整證據包，不宣稱這三項已完成複核。11/2已有本月完整方法回溯，
今天新增增量快照；下次12月首輪另做月度完整回溯。

## 三篇既有文章的知識增量

**224G：正式考卷已出現，產品及格仍需實測。** [OIF CEI-06.0原件](https://www.oiforum.com/wp-content/uploads/OIF-CEI-06.0.pdf)
封面日期11/13且明示approved；第32／33章提供224G MR／LR通道參考平面、COM程序及
收發器要求。原T1是IPC／IEEE／OIF的OR，本輪OIF分支已達正式IA加channel／test contract，
不能因缺公司財務就事後提高門檻。S20／C20–C21只記這個窄支持：MR最多500mm PCB、
1 connector、每lane raw BER≤5×10⁻⁶；LR最多1000mm backplane、2 connectors、raw
BER≤10⁻⁴，均假設FEC達更正後≤10⁻¹⁵。這是同版規範，不是實測資料，沒有抽樣N或SE。
速率子集合、封裝、收發器及FEC假設仍須對齊，不能把不同reach門檻拿來排材料優劣。

C5的8月歷史保留，現行導覽與圖譜I03／I13改接正式MR／LR；I13由concept移至ecosystem，
不升公司線、材料性、同板重現或財務線。IEEE11/9程序報告仍不足以確認正式發布，OIF引用
IEEE附件也不能替其核准。IPC取得逾時如實保留。C9仍待驗、C4主命題時計不動。

**PCIe：可詢價、預計供貨與買方驗收是三件事。** [Hyve／Astera 11/16公告](https://www.asteralabs.com/news/hyve-solutions-and-astera-labs-collaborate-to-bring-ai-inference-capacity-to-customers-faster/)
列Orion CB／FT／LB進入Apex的計畫，預期2027Q1可供應。S21／C29只核實公司陳述，
C30說明供應商受控benchmark不是具名客戶production deployment，不採宣傳倍率。
原稿也沒有可直接對齊的同一Gen6完整配置；不能只憑Scorpio品牌補齊。T7／T8原共同
條件不動，新手段落解釋展示、可供應、驗收的差別，圖譜只同步摘要，沒有新受惠線。

**面板封裝：累積分母先問用途。** [Lam 11/16文章](https://newsroom.lamresearch.com/advanced-packaging-next-frontier-ai-scaling/?blog=true)
對SABRE 3D說全球累積出貨超過500台，沒有揭露統計起點或panel用途數量；面板另段仍
說採用需要時間。S19／C21–C22分開公司說法與可比性限制，不能寫成500台panel設備、
500位客戶或ASE特定平台驗收，也不反推面板出貨為零。新手練習先問設備、用途、期間，
再追安裝、驗收與穩定量產；T3的同平台實際投產及資格條件不變。

## 其他到期項：查到什麼，沒有查到什麼

- 緯穎Q3原PDF已取得，定向讀收入政策與單一分部頁及相鄰頁；合併單一分部不能隔離
  Rubin／Helios同產品出貨、驗收與財務。這不是全公司／全頁審計，更不是買方第二鏈。
- SEC recent資料本輪HTTP200，11/23 8-K Item5.02是人事事項；沒有逐租約付款、保證
  觸發與補償共同鍵。既有11/17 CFO說明不能因重讀變新證據，未遍歷全部歷史申報。
- AMD WP-73780原PDF與已登錄S34雜湊一致，Microsoft實驗室收貨已於11/28收錄；
  不重複計證據或自行把不同配置／資訊截點判成反證。
- MLCommons固定rules／edition與一組Alluxio真實submission已取得。兩組summary／
  config／metadata是10寫0讀與0寫10讀、train:false的兩phase，不是兩個獨立production
  實驗或baseline／treatment。結果tree標truncated:true，未全庫遍歷、未執行第三方程式、
  不報效能；仍缺同版本production重複run、fault injection與正確回載／成本共同鍵。
- 三份電容原PDF SHA與既有版本相同；TDK轉址不等新版，舊算例差異不算新反證。
  SAFE 11/30 patch是名稱與註解變更，不是新BMC／整櫃安全報告。DSX訊息收發驗證不等
  現場實體隔離閉環；EMC入口阻擋不等全球只有少數合格實驗室。
- EPA與eCFR讀到的仍是既有規則狀態；Title40總更新日不等705.20修訂，未把proposal
  當final exemptions。Sandisk新季簡報經閱讀工具可讀但本地403，不能聲稱原PDF離線
  取件成功；tape-out／預計samples仍不是產品分層工作負載或客戶驗收。

這些結果各自限定來源與閱讀範圍，完整URL及下次工作節奏保存在monitor ledger；查無
符合條件的內容不等公司沒有業務，也不等該主張已被否定。

## 候選與掃描覆蓋

SSCB12/5、HBFSim12/7、玻璃12/9未到期，三題凍結順位、知識價值、第一拒絕及watch
不變。32項到期優先，不為篇數升格。技嘉出口澄清只列未評分待選線索，沒有事後排名。

公告請求11/28–30，上市批次5列、上櫃4列，兩市場只觀測11/29、均缺11/28及11/30，
所以scope=partial。121檔母體僅命中技嘉1列；Q3損益與資產負債表121配對只是觸發索引，
不是121份全文驗證。技嘉Q3索引找到`202603_2376_AI1.pdf`，3,478,853 bytes，11/13上傳；
本輪未取原PDF，不能用該索引證明11/29事件沒有庫存或財務影響。

技嘉11/29 19:10:28原始說明指認2025年底交馬來西亞的樣本機及許可，公司稱無庫存／業績
影響。保留公司歸因，未取得監管或交易原件獨立驗證；GB300也不移植成Rubin／Helios，
出口許可不混成Section301。該列canonical JSON SHA256為
`883c79b96090f5e5327c4ddf18147d2d55087e363524c9ed74ce85b4c9bfe733`，不是HTTP原bytes
雜湊。來源為[交易所官方API](https://openapi.twse.com.tw/v1/opendata/t187ap04_L)，根代理
完整讀該列說明並另以網頁工具核對；下一步仍須同產品、收貨／最終用途、許可與財務共同鍵。

全域下一工作12/2安排月初方法回溯及缺件。Amkor12/1 15:35 MST對應台北12/2 06:35，
其monitor12/3會後回查同案設施與現金附件；Sandisk12/11為已列投資人活動後補件。
這些工作日不是公司保證發布資料或交付的日期；研究排序不是投資建議。

## 獨立核對與方法修正

根代理使用同一份原件而未重下載，重算OIF PDF 20,020,254 bytes及SHA256
`4a5b04454048ab490d5affaaafef221991c2856cb6b75d9e9f078eee28eb3f21`，目視封面、695–697及
715–717頁，逐欄核對長度、connector、raw／corrected BER、規範與實測的差別、參考平面
及COM引用。只對本輪引用條款核對，不稱全734頁版本差異審計，不聲稱重算實際板的COM。
引用頁及相鄰頁影像保存tmp，不入版控。

Astera原HTML 338,018 bytes SHA256
`36e465f89aa8e425de94c95bd7c4057be7f653f68aaed0f43dad27f8343a6503`，根代理核原文planned／
expected、供應商測試及2027Q1段落，另讀官方IR鏡像，不把鏡像算新獨立來源。Lam原HTML
SHA256 `22792dd0efb4e8e2acdd6d465bae5a340b7fbda0f6c6ca4bed265663cb13a231`重算相同，
根代理另讀原官方全文的設備與面板分段。兩位讀者的複核不是兩條經濟消息鏈；Astera／Hyve
聯合稿、Lam自述與OIF規範各保留原始產生者，沒有台灣客戶獨立財務佐證。

本輪查找教訓是OIF current-work頁與正式IA目錄必須並讀；只看project標題或單一字串
會漏新版。取得正式原件後，依原OR承認窄分支，不因研究主命題仍未成熟而否認新標準。
方法文件另固定系列分母、未來供貨與客戶驗收分層；舊source與claim日期不回寫。

新增append-only快照RMA-2026-11-30-01：1023個active claim、188個monitor、1415筆
回查，累計114新支持、4反證、195有界無新證據、1102待驗。42篇topic仍過期；876條
當日原過期edge中僅兩條OIF技術邊有新證據，剩874。這些是流程盤點，不是獨立經濟
樣本，不計支持率、研究命中率或投資成效；3項未完成正式簽核仍到期。

## 發布驗證

本輪未改UI、策略、正式DB、個股正式筆記或歷史頁。研究發布與每日行情更新分開，
既有final風險旗標coverage缺口不因白天checkpoint成功而視為已修復。
Windows11 10.0.26200、python.org Python3.12.10，清除PYTHONUTF8／PYTHONIOENCODING
（utf8_mode=0）及設定PYTHONUTF8=1（utf8_mode=1）兩輪，最終皆通過六項lint／歷史檢查、
1167項完整測試（各9項略過）與隔離重建。首輪3項舊測試因固定來源、主張及詞彙數量失敗；
只按本輪實際新增更新數量，原內容與邊界斷言保留，另新增8項回歸測試固定窄支持及未完成
母體。既有market_calendar未關閉檔案的ResourceWarning仍在，未宣稱無警告。

首頁三篇修訂日皆為11/30，研究庫仍282篇，方法面板採RMA-2026-11-30-01與1415筆回查。
318份受保護檔案（含正式DB、92份歷史頁、正式筆記與入口文件）逐檔與基準相同；42篇
主命題時計未動，AGENTS／CLAUDE一致。過期及降級保留，文章更新不是主命題已證實。
本輪未操作瀏覽器或主張全頁目視驗收；原件PDF引用頁核對與頁面payload檢查分開記錄。

本機成功不代替遠端CI、同SHA實際Pages部署及公開index／research位元組比對；提交後
另保存發布收據，不在提交前宣稱線上成功。
