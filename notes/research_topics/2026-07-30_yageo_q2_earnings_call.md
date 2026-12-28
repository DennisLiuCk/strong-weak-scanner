# 國巨 2026Q2 法說：毛利率、AI 組合與被動元件需求更新

<!-- research_topic
topic_id: MI-2026-07-30-YAGEO-Q2-EARNINGS-CALL
schema_version: 3
status: triaged
priority: p1
captured_at: 2026-07-30
source_published_at: 2026-07-29
last_reviewed_at: 2026-08-09
review_due: 2026-08-15
source_type: official_company
publisher: YAGEO Group
publisher_domain: yageogroup.com
canonical_url: https://yageogroup.com/SalesResources/ResourceLibrary/item/19061
source_chain_id: yageo-2q26-earnings-call-20260729
stock_ids: 2327
group_ids: passive
trigger_type: quarterly_results_and_earnings_call
evidence_role: candidate_source
route: formal_note_candidate
thesis_claim_id: C5
base_confidence: medium
confidence_basis: Q2 營收可由國巨簡報與 TWSE 轉載的公司月營收交叉重算，但兩個取得管道仍依賴同一公司申報，不是兩條獨立經濟驗證；正式核閱季報補上 H1 現金流與 IFRS 資產負債，不代替產品財務歸因；focused pack 獨立簽核、價格範圍、交期與稼動率仍待補
cross_company_numbers: false
schema_migrated_at: 2026-08-02
-->

<!-- transition
date: 2026-07-30
from: initial
to: inbox
reason: caught_by_official_event_calendar_backfill_after_priority_scan_omission
evidence: source_chain:yageo-2q26-earnings-call-20260729
-->
<!-- transition
date: 2026-07-30
from: inbox
to: triaged
reason: official_q2_deck_directly_hits_registered_h1_h2_proof_points
evidence: sources:S1,S2
-->
<!-- transition
date: 2026-08-09
from: triaged
to: triaged
reason: twse_stock_report_independently_reconciled_q2_revenue_without_overstating_full_filing_coverage
evidence: sources:S2,S4
-->
<!-- transition
date: 2026-08-09
from: triaged
to: triaged
reason: editorial_plain_language_wave8_learning_no_conclusion_change
evidence: editorial:plain_language_wave8
-->
<!-- transition
date: 2026-08-11
from: triaged
to: triaged
reason: editorial_plain_language_wave133_yageo_margin_bridge_no_conclusion_change
evidence: editorial:plain_language_wave133_yageo_margin_bridge
-->
<!-- transition
date: 2026-08-11
from: triaged
to: triaged
reason: editorial_plain_language_wave148_yageo_beginner_opening_no_conclusion_change
evidence: editorial:plain_language_wave148_yageo_beginner_opening
-->
<!-- transition
date: 2026-08-14
from: triaged
to: triaged
reason: profit_free_cash_flow_cash_stock_and_working_capital_ledgers_added_from_existing_deck_without_refreshing_thesis_clock
evidence: sources:S2,S3
-->
<!-- transition
date: 2026-08-14
from: triaged
to: triaged
reason: formal_q2_cash_flow_and_cash_definition_boundary_added_without_refreshing_revenue_thesis_clock
evidence: sources:S2,S5
-->
## 新手先讀：這篇在講什麼

### 名詞小字典

- **毛利率**：營收扣掉直接銷售成本後占營收的比例；改善可能來自價格、產品組合、成本或稼動率，不能只靠一個原因解釋。
- **產品組合**：不同產品或應用在營收中的占比；高毛利產品占比提高，可能推升整體毛利率。
- **季增／年增**：分別與上一季、去年同一季相比；兩種增幅的比較基準不同，不能混成同一個成長速度。
- **每股盈餘（EPS）**：公司稅後盈餘按流通股數換算到每一股的結果；它是整家公司數字，不會自動指出哪個產品帶來獲利。
- **稼動率**：實際使用產能占可用產能的程度；稼動率提高可能改善固定成本分攤，但本文資料尚未揭露這個數字。
- **鉭質電容**：使用鉭材料、常見於高可靠度或高階電子應用的電容；銷售成長不等於所有被動元件同步漲價。
- **MLCC（積層陶瓷電容）**：以多層陶瓷與金屬電極堆疊的小型電容。不同尺寸、容量、電壓與可靠度等級的供需可能分化，不能把單一高階料號的變化寫成全產品線同步漲價。
- **TWSE（臺灣證券交易所）**：上市公司申報與市場資料的官方入口。本文使用其個股報告交叉核對月營收；該摘要頁不等同完整季度財報與會計師附註。
- **核閱財務報告**：包含會計師核閱報告與附註的季度正式文件；法說簡報中的已檢閱摘要不等同完整季報。
- **自由現金流（FCF）**：公司在法說簡報使用的現金流指標。本輪正式季報可把 2026 上半年顯示值接到營業現金流減購置不動產、廠房及設備，但公司未直接公布固定公式，因此不能假定未來一定不變。
- **IFRS 現金及約當現金**：正式財務報表中的會計科目；本篇以季報資產負債表與現金流量表的同一科目為準。
- **管理口徑現金**：公司簡報為管理分析彙整的現金或類現金數字；即使標題與 IFRS 科目相同，只要金額無法逐項調節，就不能互相替代。
- **現金存量**：資產負債表在某一天的現金餘額；它是時點數，不等於一整季產生的自由現金流。
- **現金流量橋**：把營業、投資、籌資與匯率影響接到期初、期末現金的調節式；每一項都是期間流量，合計後才解釋現金存量變化。
- **金融資產購置**：把現金換成按公允價值或攤銷後成本衡量的金融資產；它會列在投資現金流，但不等於購置廠房設備，也不等於資金永久消失。
- **營運資金**：應收、存貨、應付與其他營運項目占用或提供的資金。本文用應收帳款加存貨減應付帳款做窄版代理值，不把它冒充完整會計定義。
- **強度代理比率**：把期末應收、存貨或應付除以同季營收或銷貨成本的診斷比率；它不是用平均餘額計算的正式 DSO、DIO 或 DPO。
- **EBITDA**：利息、所得稅、折舊與攤銷前盈餘；它是另一種獲利口徑，不等於營業現金流或自由現金流。
- **Python**：本文用來執行第一條確定性算術重算的程式語言；執行結果本身不是新的公司證據。
- **Decimal**：Python 的十進位精確運算型別；本文用它避免二進位浮點顯示誤差，再以另一種工具獨立核對。
- **SHA-256**：檔案內容的雜湊指紋；同一指紋可確認核對的是同一份 PDF，但不能單獨證明文件內容為真。

### 三句話抓重點

- 國巨官方 Q2 簡報同時公布營收、毛利率、AI 終端占比與鉭質電容銷售變化。公司公布的營收，還能用 TWSE 的 4、5、6 月月營收重新加總核對。2026 年 8 月 14 日上傳的正式季報又補上完整上半年現金流。
- 正式季報可把上半年自由現金流機械接回營業現金流減購置不動產、廠房及設備，也能把營業、投資、籌資與匯率四條流量接到期末 IFRS 現金。
- 這些新資料足以啟動進一步查證；但簡報與正式季報使用同名「現金及約當現金」卻相差 525.82515 億元。在公司提供逐項調節前，管理口徑不能冒充 IFRS 科目，也不能拿現金增加直接證明本業轉現。

### 為什麼重要

**先拆開看成長來源。** 營收和每股盈餘成長，不代表所有產品都同步變好。還要分清哪些改善
來自價格、哪些來自高毛利產品占比提高，以及哪些效果被成本或較弱的標準品需求抵銷。

**再看 AI 到底占多少。** 國巨這次公布 AI 終端占營收 16%，也說明價格調整與 AI 產品組合
如何影響毛利率。這讓「AI 需求強」可以拆成較具體的營收占比與獲利線索。

**最後確認文件能證明到哪裡。** 正式核閱財報已補上營業、投資、籌資與匯率現金流，也讓上半年
自由現金流顯示值可以重算；但簡報現金口徑仍無逐項調節，產品價格範圍、交期、稼動率與客戶
合約也沒有因此被證明。會計橋補齊，不等於商業敘事一起通關。

### 接下來怎麼追

- 把 2026Q2 核閱財報做成 frozen evidence pack，由不同 reviewer 離線重算期間、單位、現金流與附註邊界，完成正式筆記簽核。
- 追公司是否提供簡報管理口徑現金與 IFRS 現金的逐項調節，並在下一季重算同口徑自由現金流、金融資產與融資變化。
- 追公司後續法說是否說明價格調整涵蓋的產品、交期、稼動率、通路庫存與客戶合約。
- 等正式筆記完成原始文件封存、逐頁核對與第二次獨立複核後，再判斷原本兩個可驗證假說是否需要改變。

### 想一想

- 毛利率上升時，如何分辨是售價、產品組合、成本下降還是稼動率改善？
- AI 終端占營收提高，是否足以證明每一類 MLCC 與電阻都同步受惠？
- 法說簡報與正式季報使用同一個現金名稱卻出現不同金額時，應先要求哪一張調節表？
- 淨利增加、自由現金流減少、期末現金大增，為什麼可以在同一季同時發生？

## 先把這一季的結果分成四組數字

**先看公司總額。** 國巨簡報列示 2026Q2 營收 444.56 億元；TWSE 個股報告的 4、5、6 月
營收加總為 444.56327 億元，兩者在四捨五入後一致。這一步只確認整季營收對得上。

**再看獲利結果。** 毛利率為 38.5%，季增 0.4 個百分點、年增 2.9 個百分點；簡報也列出
EPS。這些數字說明結果變好，但還沒有把售價、產品組合、成本與稼動率各自貢獻多少拆開。

**最後看產品與應用。** AI 終端占營收 16%，鉭質電容銷售季增 14.1%、年增 44%，MLCC 與
電阻的成長幅度高於整體。這些是不同範圍的數字，不能相加，也不能改寫成所有產品同步受惠。

| 本文四組數字 | 目前資料 | 先回答什麼 | 還不能回答什麼 |
|---|---|---|---|
| 公司營收 | Q2 444.56 億元；TWSE 月營收加總 444.56327 億元 | 整季營收是否能由第二條官方鏈對上 | 哪個產品、客戶或題材貢獻多少 |
| 整體毛利率 | 38.5%；季增 0.4 個百分點、年增 2.9 個百分點 | 公司整體銷售扣除直接成本後的結果是否改善 | 售價、組合、成本與稼動率各貢獻多少 |
| AI 終端占比 | 占營收 16% | 公司如何描述 AI 應用在整體營收中的位置 | 每一類 MLCC、電阻或電容的 AI 收入與毛利 |
| 產品銷售變化 | 鉭質電容季增 14.1%、年增 44%；MLCC 與電阻成長高於整體 | 哪些產品類別本季成長較快 | 全產品線漲價、滿載、長交期或長約訂單 |

四組數字的分母不同：營收與毛利率是公司總額，AI 是應用占比，鉭質電容、MLCC 與電阻是
產品類別。先把分母分開，才不會把同一季的多個好消息重複算成同一筆成長。

## 毛利率上升，要依序追四種可能原因

**售價與產品組合，目前有公司說法。** 公司表示價格調整與 AI 產品組合優化是毛利率改善因素；
這能確認管理層如何解釋本季結果，還不能量化兩者各自貢獻。

**成本不是本輪的正向證據。** 公司同時把投入成本上升與標準品需求增加列為抵銷因素，因此不能
把毛利率改善改寫成「成本已下降」，也不能只保留有利因素而忽略抵銷項目。

**稼動率仍是缺口。** 簡報沒有揭露產線使用程度、交期、訂單覆蓋或客戶合約；沒有這些資料，
就無法判斷固定成本分攤是否改善，也不能證明需求已進入滿載或長約階段。

| 四個拆解問題 | 本篇目前能說 | 還要補什麼 | 不應直接推成 |
|---|---|---|---|
| 售價有沒有提高？ | 公司把價格調整列為毛利改善因素 | 哪些產品、哪些客戶、調整幅度與生效時間 | 所有 MLCC 已全面漲價 |
| 高毛利產品占比有沒有提高？ | 公司把 AI 產品組合優化列為改善因素，AI 終端占營收 16% | 各產品與應用的收入、毛利率及前後期占比 | AI 占比提高就代表所有被動元件同步受惠 |
| 成本有沒有下降？ | 公司反而表示投入成本上升抵銷部分效益 | 原料、人工、折舊與併購後成本橋接 | 毛利率提高就是成本下降 |
| 產能有沒有用得更滿？ | 本輪沒有稼動率、交期或訂單覆蓋資料 | 產能、出貨、交期、庫存與客戶合約 | 已滿載、供不應求或已有長約 |

因此，目前最安全的說法是「價格調整與 AI 產品組合對毛利率有幫助，但成本與標準品需求抵銷
部分效益」；至於四個原因各占多少，仍要等公司提供可重建的毛利橋接。

## 淨利變好，現金不一定同速進來：四本帳與兩張現金調節橋

國巨簡報第 8、11、13 頁把三種看似衝突的數字放在同一季：Q2 合併淨利為 94.55 億元，較
Q1 的 80.38 億元增加 17.6%；公司簡報所列自由現金流卻由 77.52 億元降至 57.83 億元，季減
25.4%；簡報管理摘要所列現金及約當現金則由 1,052.04 億元升至 2,000.78 億元，增加
948.74 億元 [S2]。2026 年 8 月 14 日上傳的正式季報 [S5] 補上完整上半年現金流，也揭露
另一個 IFRS 現金數字。先分帳，才不會把「有獲利」、「有現金流」、「有融資」與「帳上類
現金很多」寫成同一句話。

| 三本帳 | 2026Q1 | 2026Q2 | 機械變化 | 正確問題 | 不能直接回答 |
| --- | ---: | ---: | ---: | --- | --- |
| 合併淨利 | 80.38 億元 | 94.55 億元 | +17.6% | 當季收入扣除費用與稅後的會計成果 | 客戶何時付款、資本支出多少、現金由哪裡來 |
| 公司簡報所列自由現金流 | 77.52 億元 | 57.83 億元 | −25.4% | 公司簡報所用現金流指標本季有多少 | 在沒有公式時，不能自行指定為哪幾個現金流量表科目 |
| 簡報管理摘要所列現金及約當現金 | 1,052.04 億元 | 2,000.78 億元 | +948.74 億元／+90.2% | 簡報在兩個季末呈現多少管理口徑存量 | IFRS 現金是多少，或增加額一定來自營運 |

### 第一帳：淨利與自由現金流要同期間、同公式對讀

正式季報第 9 頁列示 2026 上半年營業活動淨現金流入 164.78788 億元，購置不動產、廠房及
設備現金流出 29.43267 億元；兩者相減為 135.35521 億元。公司簡報第 8 頁的 Q1 與 Q2
自由現金流 77.52 億元加 57.83 億元，合計 135.35 億元。兩條路只差 0.00521 億元，也就是
52.1 萬元，落在簡報以百萬元顯示後的四捨五入範圍內。

| 上半年自由現金流調節 | 金額 | 這一步能證明什麼 |
| --- | ---: | --- |
| 正式季報營業活動淨現金流入 | 164.78788 億元 | IFRS 現金流量表的上半年累計期間流量 |
| 減：購置不動產、廠房及設備 | 29.43267 億元 | 正式季報的現金資本支出科目 |
| 機械重算結果 | 135.35521 億元 | 營業現金流減上述設備購置的確定性差額 |
| 簡報 Q1 加 Q2 自由現金流 | 135.35 億元 | 77.52 加 57.83 億元的顯示值合計 |
| 兩條路差額 | 0.00521 億元 | 與簡報百萬元顯示位數相容，不是經濟效果估計 |

因此，本輪可以把「公司簡報所列自由現金流」在上半年期間機械接回營業現金流減購置不動產、
廠房及設備；但公司沒有直接發布一條永久公式，仍不能假定它在下一季、收購或分類改變後保持
不變。正式現金流也是半年累計，沒有 Q2 單季各科目，所以 Q2 自由現金流除以合併淨利的
61.2%，以及 Q1 的 96.4%，仍只是簡報顯示值的教學比率，不能單獨指定季減原因。

### 第二帳：期末現金大增，不等於營運現金同額流入

正式季報第 8 至 10 頁把 2026 上半年期初 IFRS 現金 814.73484 億元接到期末
1,474.95485 億元。營業、投資、籌資與匯率四條流量的代數和正好等於 660.22001 億元淨增加：

| 正式季報上半年現金流量橋 | 金額 | 讀法 |
| --- | ---: | --- |
| 營業活動淨現金流入 | +164.78788 億元 | 本業、營運資金、稅息等合計後的現金流 |
| 投資活動淨現金流出 | −450.74871 億元 | 包含金融資產、設備與其他投資，不等於全數蓋廠 |
| 籌資活動淨現金流入 | +940.40886 億元 | 借款、短期票券、公司債、償債與其他籌資項目的淨額 |
| 匯率變動影響 | +5.77198 億元 | 外幣現金換算對存量的期間影響 |
| 現金淨增加 | +660.22001 億元 | 四條流量精確相加的結果 |
| 期初／期末 IFRS 現金 | 814.73484／1,474.95485 億元 | 存量增加同樣為 660.22001 億元 |

這張橋顯示，淨籌資流入不只高於營業現金流，也高於現金淨增加；它先抵銷 450.74871 億元的
投資淨流出，剩餘才進入期末現金。投資流出中，按攤銷後成本與透過損益按公允價值衡量的流動
金融資產，購置總額為 466.14651 億元、處分回收為 40.24926 億元；兩者淨流出 425.89725
億元，已占投資淨流出的主要部分。這不能寫成「450.75 億元全是擴廠資本支出」，也不能把購入
金融資產當成同額費用或永久損失。

反過來，籌資流入很大也不自動等於財務危機。簡報另列淨金融負債／過去 12 個月 EBITDA 由
32.8% 降至 22.4%，但該管理指標仍要和借款到期、利率、收購支付、金融資產可動用性及下一季
現金轉換一起看。正式現金流是 1 月 1 日至 6 月 30 日累計，不能用它硬拆簡報 3 月 31 日至
6 月 30 日的 948.74 億元管理口徑增量。

### 第三帳：同一句「現金及約當現金」竟有兩個數字

正式季報第 5 頁的 IFRS 現金及約當現金為 1,474.95485 億元；簡報第 13 頁同日、同名欄位卻是
2,000.78 億元，相差 525.82515 億元。這不是顯示位數或四捨五入差，而是口徑不同的警訊。

正式資產負債表另列流動的透過損益按公允價值衡量金融資產 310.79294 億元，以及按攤銷後成本
衡量金融資產 221.43004 億元。把這兩項與 IFRS 現金機械相加會得到 2,007.17783 億元，仍比
簡報數字多 6.39783 億元。三行相加「接近」不代表已找到公司公式；可能還涉及分類、抵減或
管理調整，在沒有公司逐項調節前，研究中心不替它補完。

### 同一個現金名詞，必須帶十欄護照

| 護照欄位 | 正式季報 IFRS 科目 | 法說簡報管理摘要 |
| --- | --- | --- |
| 文件版本 | 202602_2327_AI1.pdf | YAGEO 2Q26 Earnings Conference Presentation |
| 報導日 | 2026-06-30 | 2026-06-30 |
| 原始標籤 | 現金及約當現金 | 現金及約當現金 |
| 金額與單位 | 147,495,485 千元 | 200,078 百萬元 |
| 換算億元 | 1,474.95485 億元 | 2,000.78 億元 |
| 流量或存量 | 資產負債表時點存量 | 簡報資產負債表摘要時點存量 |
| 科目／公式 | IFRS 現金及約當現金科目 | 未揭露逐項公式 |
| 可否接回現金流 | 可接到正式期初、期末及四條現金流 | 只有 Q1／Q2 兩個摘要存量，無完整調節 |
| 審閱狀態 | 正式合併財報的一部分，經會計師核閱 | 公司法說管理摘要 |
| 使用邊界 | 可稱 IFRS 現金，不含另列金融資產 | 只能稱簡報管理口徑，不與 IFRS 科目互換 |

### 第四帳：營運資金要同時看絕對額與相對強度

用簡報期末應收帳款、存貨與應付帳款建立窄版代理值：應收帳款加存貨減應付帳款。Q1 為
29,913 加 33,379 減 19,548，等於 43,744 百萬元；Q2 為 33,619 加 35,597 減 20,942，
等於 48,274 百萬元，絕對額增加 45.30 億元。若停在這裡，很容易寫成
「營運資金惡化」；但同期營收與銷貨成本也成長，代理值除以單季營收反而由 114.6% 降至
108.6%。這表示「占用金額增加」與「相對本季營收的強度下降」可以同時成立。

| 期末存量／單季流量代理 | 2026Q1 | 2026Q2 | 本輪能讀到的方向 | 仍不能升格成 |
| --- | ---: | ---: | --- | --- |
| 應收帳款／營收 | 78.4% | 75.6% | 應收增速低於單季營收增速 | 正式 DSO、收款改善原因或客戶付款品質 |
| 存貨／銷貨成本 | 139.9% | 130.2% | 期末存貨增加，但相對本季成本強度下降 | 正式 DIO、每個產品去庫存或不存在跌價風險 |
| 應付帳款／銷貨成本 | 82.0% | 76.6% | 應付提供的短期資金強度也下降 | 正式 DPO、供應商條件改善或惡化 |
| 應收＋存貨−應付／營收 | 114.6% | 108.6% | 窄版淨營運資金代理強度下降 | 完整營運資金、營業現金流或自由現金流原因 |

這四個比率都以簡報摘要的期末存量除以單季流量，只是快速診斷，不是用期初期末平均餘額與
日數計算的正式周轉天數；正式季報科目與簡報管理摘要也不能混在同一條時間序列。外幣換算、
合併範圍、收購價格分攤、其他應收／應付、預付款與合約負債仍未納入。它們能阻止研究者只看
存貨增加 6.6% 就下結論，卻不能代替完整附註或現金流調節。

### 多空小作文必須共用同一組現金裁決欄位

- **多方可以寫到哪裡**：Q2 營收與淨利成長，H1 正式營業現金流為正，營業現金流減現金設備
  購置可接回簡報自由現金流，簡報所列淨金融負債／過去 12 個月 EBITDA 也下降。若下一季仍能
  用同一公式重算、營運資金與債務到期沒有惡化，才會強化「成長具現金品質且槓桿可控」。
- **空方可以寫到哪裡**：Q2 淨利增加時簡報自由現金流反向下降，H1 現金淨增加又由
  940.40886 億元籌資淨流入支撐；簡報管理現金與 IFRS 現金還差 525.82515 億元。若後續顯示
  營業現金轉弱、融資持續擴大且無法由資產取得或收購交割解釋，才會強化「表面獲利沒有同步
  轉現且資金結構惡化」。
- **兩邊都不能偷渡的句子**：投資現金流出不能全寫成擴廠，因為本期大部分是金融資產購置；
  籌資流入也不能直接寫成財務危機，因為還要看債務用途、期限、利率、可動用金融資產與併購。
- **共同裁決資料**：公司自由現金流與管理現金的逐項公式、借款到期與利率、收購支付、受限
  現金、金融資產流動性、應收帳齡、存貨品類與備抵，以及至少下一季同口徑營業現金、設備購置、
  投資與籌資橋。沒有共同期間與公式，就不裁決多空。

### 分母、誤差與限制

本段是 N＝1 家發行人、N＝1 份上半年累計正式季報加 N＝2 個相鄰季度簡報顯示值的定向個案，
不是被動元件公司、景氣循環或投資報酬樣本，沒有 sampling SE／t。正式季報共 99 頁，MOPS
檔名為 202602_2327_AI1.pdf，2026 年 8 月 14 日 15:04:28 上傳，SHA-256 為
cf0bc1a51edb3fc3fc0160310c7c903b36e3766ce80fb3eaa8d949bc0c4d9561；實際引用第 5、8 至 10 頁及
前後頁第 4 至 11 頁已由 Poppler 逐頁渲染並目視核對。簡報 SHA-256 為
4ace6c4735abd1edfe2b015062bf5b125f741217aac3e9142185f34cbddbcc2c；引用第 8、13 頁及前後頁也已
逐頁核對。PDF 與 PNG 只留在 tmp，不進版控。

Python Decimal 與獨立 awk 兩條路徑均重算出 H1 自由現金流 135.35521 億元、與簡報合計差
0.00521 億元、現金流量橋 660.22001 億元、兩種現金口徑差 525.82515 億元，以及三個正式
流動科目合計比簡報多 6.39783 億元。確定性算術一致只證明科目換算可重現，不提供抽樣誤差，
也不消除管理公式、分類、合併範圍、下一季持續性與財務效果的不確定性；真實同業、客戶、產品、
價格、投資報酬與市場定價觀測 N＝0，因此不進跨公司 comparison ledger。

## 最後把公司總額、AI 題材與個股結論分開

**公司總額已經能對帳。** Q2 營收可由公司簡報與 TWSE 月營收交叉核對；這是本文最完整的
第二條官方驗證，但它只涵蓋營收，不會順帶驗證毛利率、EPS 或產品歸因。

**AI 題材仍停在公司層級。** 簡報提供 AI 終端占比與產品組合說法，卻沒有揭露單一產品、客戶、
認證、出貨量、價格與毛利分母，所以不能從 16% 直接算出某類元件的收入或獲利。

**個股結論還要等獨立簽核與後續期間。** 完整核閱季報已能重算現金流與資產負債，但 focused
evidence pack、不同 reviewer 離線複核、管理現金調節與下一季重複性仍未完成；後續法說也要補
價格範圍、交期、稼動率、通路庫存與客戶合約。

| 判讀層次 | 現在能說 | 尚未知道 | 下一份關鍵證據 |
|---|---|---|---|
| 公司總額 | Q2 營收 444.56 億元可由 TWSE 月營收重算；H1 現金流可由正式季報重建 | 管理現金差額、下一季現金轉換與債務用途能否延續 | focused evidence pack、管理現金調節與下一季同口徑財報 |
| AI 與產品歸因 | 公司揭露 AI 終端占比、產品成長與價格／組合說法 | 哪個料號、客戶與產品線實際貢獻收入及毛利 | 可重建的產品、價格、產能與毛利橋接 |
| 個股判斷 | 新資料足以觸發正式筆記與既有假說複核 | 全面漲價、滿載、長交期、長約與可持續高毛利是否成立 | 正式筆記 evidence pack 與不同 reviewer 獨立複核 |

這三層不能跳級：公司總額對得上，不等於 AI 題材已能精確歸因；題材占比提高，也不等於
訂單、毛利與投資結論已被證明。

## 為何值得進佇列

國巨在 7 月 29 日法說發布的官方簡報顯示，2026Q2 營收 444.56 億元，季增 16.5%、
年增 35.7%；毛利率 38.5%，季增 0.4 個百分點、年增 2.9 個百分點。公司並揭露 AI
終端占營收 16%，鉭質電容銷售額季增 14.1%、年增 44%，MLCC 與電阻的成長幅度高於
整體。這些資料直接命中 2327:H1、2327:H2 與既有多空小作文預先登錄的 Q2
毛利率、產品組合、AI 占比和價格效果驗證點，因此應列為 P1 更新，而非等到原訂
8 月 15 日或 8 月 31 日才處理。8 月 14 日正式季報上傳後，現金流與資產負債的第一輪研究核對
也已完成；正式公司筆記仍要走 frozen evidence pack 與不同 reviewer 簽核，不能把研究中心文章
直接當成 independently verified 筆記。

## 11月2日來源邊界勘誤：兩個入口，不一定是兩個證人

原本信心說明與圖譜把公司簡報和交易所個股報告稱為「兩條獨立官方鏈」，語意過強。
S2與S4確實提供不同表格與期間，可以重新加總、檢查季度營收是否對得上；但交易所刊登的
月營收仍來自公司申報，不能視為客戶或第三方重新驗證交易。重算的方法可以獨立，原始
經濟資訊的產生者卻未必獨立。這次只修正來源判讀，不撤銷已重算的公司營收，也不更新
舊C5、來源捕捉日、主命題時鐘或商業曝險。

舊來源block及群組名稱留作歷史，不暗改成當時已正確分組。方法快照的群組數目前仍是
結構檢查，不能當作全庫完成來源原始產生者審查；本例是明確的人工例外。
讀者可問：**如果公司原始申報有錯，另一個網站是否也會跟著錯？** 若會，應先找具不同
責任與資訊取得方式的原件，而不是多開幾個轉載入口。

## 來源與證據邊界

<!-- research_source
source_id: S1
role: company_release
publisher: YAGEO Group
title: YAGEO 2026Q2 Earnings Conference Resource Page
published_at: 2026-07-29
captured_at: 2026-07-30
accepted_at: 2026-07-30
status: active
url: https://yageogroup.com/SalesResources/ResourceLibrary/item/19061
locator: 2026Q2 法說事件頁與官方簡報下載入口
limitation: 事件頁只證實公司發布本次法說資料，不能單獨承擔財務數字或產品主張
-->

<!-- research_source
source_id: S2
role: company_release
publisher: YAGEO Group
title: YAGEO 2Q26 Earnings Conference Presentation Chinese
published_at: 2026-07-29
captured_at: 2026-07-30
accepted_at: 2026-07-30
status: active
url: https://www.yageogroup.com/content/Resource%20Library/Financial/YAGEO%202Q26_Earnings%20Conference%20Presentation_CH.pdf
locator: pp.4、6、11–14 的營運結果、產品組合與已檢閱摘要
limitation: 法說簡報不是含會計師核閱報告與完整附註的季度財務報告，也未揭露交期、稼動率、訂單覆蓋或客戶合約
-->

<!-- research_source
source_id: S3
role: exchange
source_kind: living_index
publisher: Taiwan Stock Exchange
title: 公開資訊觀測站公司申報查詢入口
published_at:
captured_at: 2026-07-30
accepted_at: 2026-07-30
status: active
url: https://mops.twse.com.tw/mops/web/index
locator: 2026-07-30 以 2327 查詢季度財報與法說重大訊息的入口
limitation: 查詢入口會持續更新；入口本身不證明完整 Q2 財報已發布，也不能支持任何財務數字
-->

<!-- research_source
source_id: S4
role: exchange
source_kind: living_index
publisher: Taiwan Stock Exchange
title: TWSE 個股資訊－國巨股份有限公司（2327）
published_at:
captured_at: 2026-08-09
accepted_at: 2026-08-09
status: active
url: https://www.twse.com.tw/pdf/ch/2327_ch.pdf
locator: 2026-08-09 產製版 p.4 的 2026/04、05、06 月營收與 p.5 的 2026-07-29 Q2 合併財務報告提報董事會公告列
limitation: 個股報告可獨立重算季度營收並確認公告存在，但不是含會計師核閱報告與完整附註的季度財報，也不交叉驗證毛利率、AI 組合、價格範圍、交期或稼動率
independence_group: twse-stock-profile
-->

<!-- research_source
source_id: S5
role: company_filing
publisher: YAGEO Corporation via Taiwan Stock Exchange MOPS
title: 國巨股份有限公司及子公司民國 115 年及 114 年 1 月 1 日至 6 月 30 日合併財務報告暨會計師核閱報告
published_at: 2026-08-14
captured_at: 2026-08-14
accepted_at: 2026-08-14
status: active
url: https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=2327&filename=202602_2327_AI1.pdf
locator: MOPS IFRSs 合併財務報告索引檔名 202602_2327_AI1.pdf、上傳時間 2026-08-14 15:04:28；PDF 第 5 頁資產負債表、第 8 至 10 頁現金流量表及相鄰頁
limitation: 正式季報提供 H1 累計現金流與 IFRS 科目，但不提供 Q2 單季現金流、法說簡報管理現金逐項公式、產品價格範圍、交期、稼動率、客戶合約或下一季持續性；研究文章核對不等同 focused evidence pack 的獨立 reviewer 簽核
independence_group: twse-mops-formal-filing
-->

- [國巨官方 2026Q2 法說頁](https://yageogroup.com/SalesResources/ResourceLibrary/item/19061)
- [國巨官方中文法說簡報](https://www.yageogroup.com/content/Resource%20Library/Financial/YAGEO%202Q26_Earnings%20Conference%20Presentation_CH.pdf)
- [TWSE 2327 個股資訊](https://www.twse.com.tw/pdf/ch/2327_ch.pdf)（2026-08-09 產製版）列示 4、5、6 月營收分別為 140.39098、150.58220、153.59009 億元；全數加總為 444.56327 億元，與公司簡報 444.56 億元的差異只來自億元顯示位數四捨五入。
- [MOPS 國巨 2026Q2 合併財務報告](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=2327&filename=202602_2327_AI1.pdf)於 2026-08-14 15:04:28 上傳；第 5、8 至 10 頁可重算 IFRS 現金、上半年營業／投資／籌資／匯率現金流與設備購置。
- 簡報第 4 頁表示，毛利率改善主要受惠於價格調整與 AI 產品組合優化，但投入成本
  上升及標準品需求增加抵銷部分效益；這能更新獲利品質判讀，不能直接推成特定 MLCC
  料號已全面漲價。
- 簡報第 6 頁確認 AI 相關需求帶動多個產品類別，卻沒有揭露交期、稼動率、訂單覆蓋率、
  客戶合約或單一料號收入；因此尚不能把 `2327:H1` 的產業交期敘事升格為公司事實。
- 第 8 頁列公司定義自由現金流，第 11 至 13 頁標示為「國巨合併（已檢閱）」摘要；官方簡報
  SHA-256 為 4ace6c4735abd1edfe2b015062bf5b125f741217aac3e9142185f34cbddbcc2c。正式季報
  SHA-256 為 cf0bc1a51edb3fc3fc0160310c7c903b36e3766ce80fb3eaa8d949bc0c4d9561。兩份文件的
  實際引用頁與相鄰頁均已渲染目視核對，但正式筆記的 latest_quarterly_report 仍須把同一版本
  放入 frozen evidence pack，交由不同 reviewer 離線重算，研究文章不能代替 independently_verified 簽核。
- 現有正式筆記仍以 2024 年報與 2026Q1 為基準；這次重展開時須納入已發布的 2025
  年報，不能只在舊筆記補兩行 Q2 數字。

## Claim–evidence ledger

<!-- research_claim
claim_id: C1
label: verified
status: active
claim: 國巨官方簡報列示 2026Q2 營收 444.56 億元、季增 16.5%、年增 35.7%，毛利率 38.5%，並列示 EPS、AI 終端占比與鉭質電容銷售變化
supporting_source_ids: S1,S2
contrary_source_ids:
as_of: 2026-07-30
basis: S1 提供官方文件入口，S2 的 Q2 營運與產品組合頁可直接定位上述數字
boundary: verified 表示公司簡報直接支持精確數字，不表示完整 Q2 財務報告已取得，也不證明後續季度會延續
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C2
label: verified
status: active
claim: 公司簡報表示毛利率改善主要受惠價格調整與 AI 產品組合優化，同時受到投入成本上升及標準品需求增加的部分抵銷
supporting_source_ids: S2
contrary_source_ids:
as_of: 2026-07-30
basis: S2 p.4 的管理層說明直接包含改善因素與抵銷因素
boundary: 這證實公司做出該歸因，不證明特定 MLCC 料號全面漲價，也未量化各因素的橋接貢獻
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C3
label: inference
status: active
claim: 這批 Q2 資料已足以提前觸發 2327 正式筆記與 H1／H2 複核，但尚不能直接完成正式簽核或假說終態轉移
supporting_source_ids: S1,S2
contrary_source_ids:
as_of: 2026-07-30
basis: 新數字直接命中預先登錄的毛利率、AI 占比與產品組合節點，但完整季度財報、現金流及部分商業化證據仍缺
boundary: 這是研究工作優先級與證據成熟度判斷，不是對股價、估值或未來獲利的結論
verification_needed: 完整 2026Q2 核閱財報、focused evidence pack 與獨立 reviewer 重算
resolution:
-->

<!-- research_claim
claim_id: C4
label: unverified
status: active
claim: 國巨已對所有 MLCC 全面漲價，且 AI 需求已轉成滿載、長交期、長期合約與可持續高毛利
supporting_source_ids:
contrary_source_ids:
as_of: 2026-07-30
basis: S2 僅提供整體價格調整、產品組合與當季結果，沒有上述產品範圍及商業條件
boundary: 不得把此敘事寫成正式公司事實或用來裁決 H1／H2
verification_needed: 公司須揭露價格調整範圍、交期、稼動率、訂單覆蓋、客戶合約及後續毛利橋接
resolution:
-->

<!-- research_claim
claim_id: C5
label: verified
status: active
claim: TWSE 2026-08-09 個股報告列示國巨 2026 年 4、5、6 月營收合計 444.56327 億元，與公司 Q2 簡報的 444.56 億元在四捨五入後一致
supporting_source_ids: S2,S4
contrary_source_ids:
as_of: 2026-08-09
basis: S4 三個月的原始元數字相加為 44,456,327,000 元；換算億元後為 444.56327 億元，與 S2 顯示至小數點後兩位的 444.56 億元一致
boundary: 這只獨立交叉驗證合併營收；不代表 TWSE 個股報告已提供完整核閱附註，也不交叉驗證毛利率、EPS、AI 終端占比、價格、交期、稼動率或長約
verification_needed: 取得完整 2026Q2 核閱財務報告與附註，另以公司後續文件驗證產品與價格主張
resolution:
-->

<!-- research_claim
claim_id: C6
label: verified
status: active
claim: 國巨官方簡報列示 Q2 合併淨利 94.55 億元、公司定義自由現金流 57.83 億元與期末現金 2,000.78 億元；相較 Q1，三者分別為增加 17.6%、減少 25.4%與增加 948.74 億元
supporting_source_ids: S2
contrary_source_ids:
as_of: 2026-07-29
basis: S2 pp.8、11、13 直接列示 Q1／Q2 自由現金流、損益與資產負債表摘要；2026-08-14 下載官方 PDF 後以引用頁及相鄰頁目視核對
boundary: verified 只代表公司簡報的三組顯示值與方向可定位；自由現金流公式、營業／投資／融資現金流及期末現金增加原因仍未由完整 Q2 財報驗證
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C7
label: inference
status: active
claim: 依簡報顯示值重算，公司定義自由現金流除以合併淨利的教學比率由 Q1 96.4%降至 Q2 61.2%，期末現金增加額與 Q2 自由現金流的機械差額為 890.91 億元
supporting_source_ids: S2
contrary_source_ids:
as_of: 2026-08-14
basis: Python Decimal 與 awk 兩條獨立路徑重算 7752／8038、5783／9455 及 200078−105204−5783，結果一致
boundary: 這是研究中心的確定性教學比率與機械差額，不是公司 KPI、GAAP 現金轉換率或會計調節；不得據此指定差額來源
verification_needed: 完整 Q2 現金流量表、自由現金流公式、投資／融資／匯率／合併範圍與受限現金附註
resolution:
-->

<!-- research_claim
claim_id: C8
label: inference
status: active
claim: 依期末應收加存貨減應付的窄版代理，營運資金由 Q1 437.44 億元增至 Q2 482.74 億元，但除以單季營收的代理強度由 114.6%降至 108.6%
supporting_source_ids: S2
contrary_source_ids:
as_of: 2026-08-14
basis: S2 pp.11、13 的營收、銷貨成本與期末應收／存貨／應付顯示值，經 Python Decimal 與 awk 兩條路徑重算
boundary: 期末存量除以單季流量不是正式 DSO／DIO／DPO，也未納入平均餘額、其他營運項目、外幣換算、合併範圍與收購價格分攤；只供同一發行人相鄰季度診斷
verification_needed: 完整季報的營運資金科目、帳齡／品類／備抵、現金流調節與合併範圍附註
resolution:
-->

<!-- research_claim
claim_id: C9
label: unverified
status: active
claim: 國巨 Q2 期末現金大增主要由本業自由現金流形成，且當季自由現金流下降只是短期時點差、後續會自動回升
supporting_source_ids:
contrary_source_ids:
as_of: 2026-08-14
basis: S2 的摘要同時出現自由現金流下降、現金與總負債大增，但沒有完整現金流與附註可指定來源或持續性
boundary: 不得把期末現金存量、正自由現金流與可持續現金轉換畫上等號，也不得在缺少後續同口徑資料時預測自動回升
verification_needed: 完整 2026Q2 現金流與附註、公司自由現金流公式，以及至少下一季同口徑的營業現金、CapEx、營運資金與融資變化
resolution:
-->

<!-- research_claim
claim_id: C10
label: verified
status: active
claim: 國巨正式季報列示 2026 上半年營業活動淨現金流入 164.78788 億元、投資活動淨現金流出 450.74871 億元、籌資活動淨現金流入 940.40886 億元及匯率正影響 5.77198 億元
supporting_source_ids: S5
contrary_source_ids:
as_of: 2026-08-14
basis: S5 第 8 至 10 頁的合併現金流量表直接列示四條 H1 累計現金流，並以千元換算為億元
boundary: 這是單一發行人 H1 累計現金流，不是 Q2 單季、被動元件族群、產品或客戶現金流，也不自動表示融資改善或惡化
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C11
label: inference
status: active
claim: 依正式季報重算，H1 營業現金流 164.78788 億元減購置不動產、廠房及設備 29.43267 億元為 135.35521 億元，與簡報 Q1 加 Q2 自由現金流 135.35 億元只差 0.00521 億元
supporting_source_ids: S2,S5
contrary_source_ids:
as_of: 2026-08-14
basis: Python Decimal 與 awk 分別對 S5 的 H1 科目及 S2 的兩季顯示值獨立重算，差額在簡報百萬元顯示後的四捨五入範圍內
boundary: 這是同一 H1 期間的機械調節，不是公司直接公布的永久 FCF 定義；不得由此推定下一季分類不變，或把 Q2 單季 FCF 下降歸因特定科目
verification_needed: 公司正式揭露自由現金流公式，並在下一季以相同科目與期間重算
resolution:
-->

<!-- research_claim
claim_id: C12
label: verified
status: active
claim: 正式季報的營業、投資、籌資與匯率四條 H1 現金流相加為 660.22001 億元，精確接回 IFRS 現金由期初 814.73484 億元增至期末 1,474.95485 億元
supporting_source_ids: S5
contrary_source_ids:
as_of: 2026-08-14
basis: S5 第 8 至 10 頁的四條流量及期初期末存量由 Python Decimal 與 awk 兩條路徑獨立重算，代數差額為零
boundary: 這只調節 IFRS 現金的 H1 變化；不能調節簡報 Q1 到 Q2 的管理現金增量，也不能單憑籌資流入判定財務壓力
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C13
label: inference
status: active
claim: 同一 2026-06-30，正式季報 IFRS 現金 1,474.95485 億元與簡報同名管理摘要 2,000.78 億元相差 525.82515 億元；即使加上兩類流動金融資產得到 2,007.17783 億元，仍無法精確調節簡報口徑
supporting_source_ids: S2,S5
contrary_source_ids:
as_of: 2026-08-14
basis: S5 p.5 的現金、流動透過損益按公允價值及流動攤銷後成本金融資產，與 S2 p.13 同日顯示值經 Python Decimal 與 awk 獨立換算；三個正式科目合計仍比簡報多 6.39783 億元
boundary: 接近不等於公式；在公司揭露逐項調節前，不得把簡報管理現金改名為 IFRS 現金，也不得自行決定哪些金融資產納入或排除
verification_needed: 公司提供簡報管理現金的逐項科目、抵減與分類調節，並在後續季度一致揭露
resolution:
-->

## 影響路由

<!-- impact
group_id: passive
stock_ids: 2327
direction: mixed
hypothesis_refs: 2327:H1,2327:H2
note_action: update_required
action_due: 2026-07-31
rationale: Q2 毛利率、AI 營收占比、MLCC 與特殊品成長及價格效果已直接命中既有 H1/H2 與多空小作文的預先登錄勝負手
evidence_boundary: 官方簡報支持 Q2 結果與管理層產品組合說法，但未提供交期、稼動率、訂單覆蓋率、客戶合約或特定 MLCC 全面漲價證據
-->

## 持續驗證帳本

<!-- monitoring_item
monitor_id: T1
status: retired
retired_at: 2026-08-09
retirement_reason: TWSE 個股報告已提供獨立季度營收對帳與 Q2 報告提報董事會公告，但完整核閱報告及附註仍待可下載版本，後續由 T3 接續
claim_ids: C1,C3
metric: 完整 Q2 核閱財報的現金流、存貨、應收、借款與併購後資產負債
source_ids: S1,S2
watch_source_ids: S3
frequency: event_driven
next_check: 2026-07-31
trigger: 公司或交易所發布含會計師核閱報告及完整附註的 2026Q2 財務報告
invalidation: 完整財報與法說摘要出現重大差異，或現金流與資產負債不支持表面獲利改善
-->

<!-- monitoring_item
monitor_id: T2
status: active
claim_ids: C2,C3,C4
metric: 價格調整產品範圍、AI 組合、交期、稼動率、通路庫存與毛利橋接
source_ids: S1,S2
watch_source_ids: S3
frequency: quarterly
next_check: 2026-08-15
trigger: 公司法說或正式文件提供可重建的產品、價格、產能與毛利資料
invalidation: 後續毛利回落、標準品需求抵銷擴大，或公司仍未證實全面漲價與長約主張
-->

<!-- monitoring_item
monitor_id: T3
status: retired
retired_at: 2026-08-14
retirement_reason: MOPS 已提供可下載、含會計師核閱報告與完整附註的 2026Q2 合併財務報告，T3 文件取得 trigger 命中；內容的 frozen pack 與不同 reviewer 簽核改由 T5 接續
claim_ids: C5
metric: 完整 Q2 核閱財報的現金流、存貨、應收、借款與併購後資產負債
source_ids: S2,S4
watch_source_ids: S3
frequency: event_driven
next_check: 2026-08-15
trigger: 公司或交易所提供可下載、含會計師核閱報告及完整附註的 2026Q2 財務報告
invalidation: 完整財報與已交叉驗證的季度營收出現重大差異，或現金流與資產負債不支持表面獲利改善
-->

<!-- monitoring_item
monitor_id: T4
status: retired
retired_at: 2026-08-14
retirement_reason: 正式季報已補上 H1 營業／投資／籌資／匯率現金流並讓自由現金流完成第一輪機械調節；尚未解決的管理現金公式與後續季度持續性由 T6 接續
claim_ids: C6,C7,C8,C9
metric: 2026Q2 營業／投資／融資現金流、公司自由現金流公式、現金與金融負債橋接、完整營運資金與後續季度現金轉換
source_ids: S2
watch_source_ids: S3
frequency: event_driven
next_check: 2026-08-15
trigger: 公司或交易所發布完整 2026Q2 核閱財報，或下一季文件提供同口徑自由現金流與資產負債橋接
invalidation: 完整文件顯示公司自由現金流公式、合併範圍或摘要科目不足以支持本文教學對讀，或後續現金流與暫時性回升敘事相反
-->

<!-- monitoring_item
monitor_id: T5
status: active
claim_ids: C3,C10,C11,C12,C13
metric: 2026Q2 正式季報 frozen evidence pack、引用頁、完整 SHA 與不同 reviewer 對期間、單位、現金流及附註的離線重算狀態
source_ids: S2,S5
watch_source_ids: S3
frequency: weekly
next_check: 2026-08-21
trigger: 同版本完整季報完成 frozen evidence pack、引用頁規劃與 offline_evidence_pack_independent_recalculation 簽核
invalidation: 只有研究文章、單一 drafter 核對或重新下載的不同版本時，正式筆記不得升為 independently_verified；機械現金橋也不得改名為產品或客戶財務歸因
-->

<!-- monitoring_item
monitor_id: T6
status: active
claim_ids: C6,C7,C8,C9,C11,C12,C13
metric: 簡報管理現金逐項調節、下一季營業現金與現金設備購置、金融資產、融資、借款到期及營運資金的同口徑橋接
source_ids: S2,S5
watch_source_ids: S1,S3
frequency: quarterly
next_check: 2026-10-31
trigger: 公司正式揭露管理現金與 IFRS 現金的逐項調節，或下一季文件足以用相同公式重算自由現金流、現金、金融資產與融資變化
invalidation: 後續文件顯示自由現金流分類改變、營業現金轉負或融資持續增加且無資產取得／收購／到期結構可調節；只見同名摘要數字不算完成
-->

<!-- research_source
source_id: S6
role: company_release
source_kind: document
publisher: YAGEO Group
title: YAGEO 2026Q3 Earnings Conference Presentation Chinese
published_at: 2026-10-29
captured_at: 2026-11-09
accepted_at: 2026-11-09
status: active
url: https://yageogroup.com/content/Resource%20Library/Financial/YAGEO%203Q26_Earnings%20Conference%20Presentation_CH.pdf
locator: PDF pp4、6、8、13及相鄰頁；p8圖表FCF9236與5783、p13九月底125047及六月底200718，均百萬新台幣
limitation: 簡報不是完整季報；未揭產品價格/產能/毛利調節與管理現金定義；新舊簡報六月底現金比較欄不同尚未解釋，不能代稱重編或錯誤
independence_group: yageo
-->

<!-- research_claim
claim_id: C14
label: verified
status: active
claim: 國巨第三季簡報列營收49532百萬新台幣、毛利率41.0%、AI終端占總營收19.8%與鉭質電容銷售季增10.0%
supporting_source_ids: S6
contrary_source_ids:
as_of: 2026-10-29
basis: p4與p6核對各自公司總額、毛利、應用占比與產品成長分母
boundary: 不是同一產品級分子，也沒有完整價格/產能/毛利貢獻調節
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C15
label: verified
status: active
claim: 國巨第三季簡報圖表列當季自由現金流9236、第二季5783，資產負債摘要列九月底現金125047與六月底比較數200718，單位百萬新台幣
supporting_source_ids: S6
contrary_source_ids:
as_of: 2026-10-29
basis: 目視p8圖表與p13表格，分開期間流量與期末存量
boundary: 沒有完整現金流量表，不能自行歸因變動或認定與IFRS現金定義一致
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C16
label: unverified
status: active
claim: 新舊國巨簡報的2026年六月底管理摘要現金相差640百萬新台幣，原因與管理現金對IFRS的逐項調節仍待正式說明
supporting_source_ids: S2,S6
contrary_source_ids:
as_of: 2026-10-29
basis: 舊S2值200078、新S6比較欄200718；相減640，保留兩個文件版本
boundary: 差額不等實際現金增加；未指定為重編/誤植/收購，不覆寫舊claim與snapshot
verification_needed: 完整季報、比較欄變動原因與管理現金調節
resolution:
-->

## 11 月 9 日回查：新一季改善，仍要保留舊版本的分母

**先讀本季已公布的結果。** 10 月 29 日第三季簡報列營收 495.32 億元、毛利率 41.0%，
AI 終端占總營收 19.8%；鉭質電容銷售季增 10.0%。這分別是公司總額、公司毛利、應用占比
與產品成長，不能把它們相加成同一筆受惠。公司仍把價格調整與 AI 產品組合列為毛利改善
因素，但沒有足以拆出各因素貢獻的價格、產能與毛利調節表。[S6]

**自由現金流改善，不等於季末現金增加。** 簡報第 8 頁圖表列第三季自由現金流
92.36 億元，第二季 57.83 億元；第 13 頁卻列第三季管理摘要現金 1,250.47 億元，
比較欄六月底為 2,007.18 億元。期間流量與期末存量不同，差額不能自行歸因為收購、還款
或營運變差。這輪 MOPS 第三季查詢未找到匹配附件，因此還沒有正式季報的完整調節。[S6]

**比較欄有差異，就把差異留下。** 舊第二季簡報的六月底摘要現金是 2,000.78 億元；
新第三季簡報的同日期比較欄是 2,007.18 億元，相差 6.40 億元。本輪未取得原因說明，
不能默默覆寫舊數，也不能自行稱為會計重編、誤植或新增現金。第 8 頁的負債比圖亦由
第二季約 22% 升到第三季約 24%，不能把「較去年第四季高點改善」讀成每季都下降。

接下來取得新季完整現金流及附註，分開核對管理現金定義、比較欄差異與融資變化，再判定
是否能延續上半年公式。想一想：如果前一期數字在新簡報變了，你會先重算成長率，還是
先問為什麼分母變了？本輪沒有把原第二季主命題或正式筆記重新簽核。

來源：[國巨第三季官方簡報](https://yageogroup.com/content/Resource%20Library/Financial/YAGEO%203Q26_Earnings%20Conference%20Presentation_CH.pdf)，
引用第 4、6、8、13 頁並核對相鄰頁；第 8 頁數字來自實際圖表，不只依賴文字抽取。

## 11月17日補充：第三季自由現金流對得上，現金存量卻下降

這次取得11月16日上傳的[第三季完整財報](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=2327&filename=202603_2327_AI1.pdf)。新手先分清「存量」與「流量」：期末現金是某一天剩下多少錢，自由現金流是某段期間依特定公式留下多少錢。兩者方向不同並不矛盾，因為借還款、股利、金融資產交易及匯率也會改變銀行裡的錢。

以下均為國巨合併報表、新台幣千元；第三季單季以2026年前九月累計減同年上半年累計，沒有把九個月當一季。這是同一發行人兩份報表的確定性調節，不是抽樣估計，也不適合拿來排名其他公司的現金品質。

| 項目 | 前九月累計 | 上半年累計 | 第三季差額 |
| --- | ---: | ---: | ---: |
| 營業活動淨現金流 | 27,891,320 | 16,478,788 | 11,412,532 |
| 購置不動產、廠房及設備的現金支出 | 5,119,877 | 2,943,267 | 2,176,610 |
| 上列營業現金減設備支出的研究計算值 | 22,771,443 | 13,535,521 | 9,235,922 |
| 投資活動淨現金流 | -36,085,641 | -45,074,871 | 8,989,230 |
| 籌資活動淨現金流 | 8,627,481 | 94,040,886 | -85,413,405 |
| 匯率對現金的影響 | 416,902 | 577,198 | -160,296 |

**已證實的原表與研究推論分開。** 第三季計算值9,235,922千元，即9,235.922百萬元，四捨五入對上簡報的9,236百萬元。這延續上半年「營業現金減現金設備購置」的機械吻合，仍不是公司正式宣告永久適用的自由現金流定義。另四條現金流的第三季差額合計-65,171,939千元，精確接回IFRS現金由六月底147,495,485降至九月底82,323,546千元；不能把下降全歸因於營運惡化，也不能只看正自由現金流就忽略籌資流出。

**仍待驗證的是管理現金的定義與舊比較欄。** 九月底IFRS現金82,323,546，加兩類流動金融資產6,908,595與35,815,046，合計125,047,187千元，換成百萬元四捨五入可對上新簡報125,047。但這只是科目相加吻合，未證明公司排除非流動、受限或其他項目的政策，更沒有解釋舊Q2簡報200,078與新Q3比較欄200,718的640百萬元差異。C16仍待驗，兩版原數字均保留。

兩類流動金融資產也須分開看。以下按原表完整數字調節，不能將帳面餘額差直接當成買賣現金流。

| 流動資產科目（新台幣千元） | 2026/6/30 | 2026/9/30 | 期末減期初 |
| --- | ---: | ---: | ---: |
| IFRS現金及約當現金 | 147,495,485 | 82,323,546 | -65,171,939 |
| 透過損益按公允價值衡量金融資產 | 31,079,294 | 6,908,595 | -24,170,699 |
| 按攤銷後成本衡量金融資產 | 22,143,004 | 35,815,046 | +13,672,042 |
| 三項機械合計，非公司正式定義 | 200,717,783 | 125,047,187 | -75,670,596 |

這些是時點餘額；期間的購入、處分、評價及重分類仍要另讀附註，不能把某科目下降直接說成已收到等額現金。[C19]

讀完可以問自己：同一期公式算得出來，是否就代表公司定義已確認？下一步先取得公司對640百萬元差異的說明，再核對後續季報分類是否一致。產品漲價、AI組合與毛利橋仍是另一個問題，本次現金調節不替它背書，也沒有重新簽核正式個股筆記。

<!-- research_source
source_id: S7
role: company_filing
source_kind: document
publisher: YAGEO Corporation / MOPS
title: 國巨115年前三季合併財務報告
published_at: 2026-11-16
captured_at: 2026-11-17
accepted_at: 2026-11-17
status: active
url: https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=2327&filename=202603_2327_AI1.pdf
locator: MOPS索引上傳115/11/16 16:55:07；PDF p5及pp8–10，引用頁與相鄰頁目視；101頁原件SHA256 3544cf33d6789fb6d6a6e979db700573c54494075fc6bdcc473116f017c62f99
limitation: 截至9/30的累計報表不是Q3單季；單季需減H1。同公司申報與簡報同源，不代表已完成focused正式筆記簽核，也未提供管理現金政策或舊比較欄差異說明。
independence_group: yageo
-->

<!-- research_claim
claim_id: C17
label: verified
status: active
claim: 國巨2026年前九月合併營業現金淨流入27891320、現金設備購置5119877、投資淨流出36085641、籌資淨流入8627481與匯率正影響416902，單位均新台幣千元
supporting_source_ids: S7
contrary_source_ids:
as_of: 2026-11-16
basis: S7 pp8–10的115年1/1至9/30欄逐項核對符號與單位
boundary: 單一公司累計原表，不是Q3單季、AI產品現金或跨公司比較
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C18
label: inference
status: active
claim: 同口徑累計相減，國巨Q3營業現金減設備現金支出為9235922千元，四捨五入對上簡報9236百萬元；四條現金流差額合計-65171939千元，接回六月至九月底IFRS現金減少額
supporting_source_ids: S5,S6,S7
contrary_source_ids:
as_of: 2026-11-17
basis: (27891320−16478788)−(5119877−2943267)=9235922；11412532+8989230−85413405−160296=-65171939=82323546−147495485
boundary: 確定性單公司算術，不是因果歸因或公司永久FCF政策；不把現金存量下降等同本業惡化
verification_needed: 公司正式公式與後續季度相同分類，另查融資流出各組成及到期用途
resolution:
-->

<!-- research_claim
claim_id: C19
label: inference
status: active
claim: 九月底IFRS現金與兩類流動金融資產合計125047187千元，較六月三項合計減少75670596千元，四捨五入可對上Q3簡報125047百萬元，但仍不能解除六月比較欄640百萬元差異的待驗狀態
supporting_source_ids: S2,S5,S6,S7
contrary_source_ids:
as_of: 2026-11-17
basis: S7第5頁：82323546+6908595+35815046=125047187；S6與S2各自第13頁的六月比較欄200718−200078=640百萬元；再以九月底三項合計減六月200717783得-75670596千元
boundary: 加總吻合不是管理定義或公司更正聲明；C16不變，不倒改舊版顯示值
verification_needed: 取得管理現金逐項公式、限制條件及640百萬元差異原因
resolution:
-->

## 11 月 28 日對讀：同一季的產品占比，也要先確認分類相同

**新手先抓一個原則：總營收對得上，不代表每個產品的分子也對得上。** 本輪離線對讀既有
第三季完整季報第 70 頁與第三季簡報第 6 頁。期間都是 2026 年 7 月 1 日至 9 月 30 日，
但「法定財報產品收入除以總營收」與簡報產品組合圖，有三個類別不能僅以顯示位數的
四捨五入解釋。這是本輪新辨識的可比性缺口，不是新取得一季營收，也不刷新原 Q2 主命題時計。

| 產品類別 | 季報 Q3 收入（新台幣千元） | 季報收入／49,531,537，重算占比 | Q3 簡報占比 | 顯示位數可否對上 |
| --- | ---: | ---: | ---: | --- |
| 鉭質電容 | 11,745,798 | 23.71% | 23.7% | 可以 |
| 磁性元件 | 11,052,916 | 22.31% | 22.3% | 可以 |
| 積層陶瓷電容（MLCC） | 10,307,980 | 20.81% | 21.5% | 不可以 |
| 電阻器／簡報 Resistor | 7,401,238 | 14.94% | 15.3% | 不可以 |
| 感測器 | 5,254,184 | 10.61% | 10.6% | 可以 |
| 其他 | 3,769,421 | 7.61% | 6.6% | 不可以 |

**證實的是原表；推論是算術；待驗證的是原因。** 季報六類收入加總為 49,531,537 千元，
簡報六類比例加總為 100%。若先假定兩份文件的產品分類與總營收分母相同，簡報占比減去
季報重算占比，MLCC、電阻與其他依序相差約 +0.69、+0.36、−1.01 個百分點；這已超過
簡報一位小數的四捨五入誤差。尚無公司提供的類別對應與調節表，因此不能自行判定哪一份
有錯，也不能命名為會計重列、誤植或產品重新分類。[S6][S7]

**研究結論因此要收窄。** 法定季報可支持各類別收入及按其分母重算的占比，簡報可支持
「公司曾報告這些比例」；兩組數字暫不混接為同一條產品占比時間序列。AI 終端 19.8%
又是另一種應用分類，不能拿來分配這三類差額，或補成 AI 產品收入／毛利。原本六月底
管理現金比較欄差 640 百萬元也仍未解釋；新的產品對讀不解除舊現金缺口。[S2][S6][S6][S7]

本輪採同一發行人的兩份原件，並非兩條獨立經濟來源。算術以 Windows、Python 3.12.10
及 Decimal 重算六類，分別核對季度欄、分母與單位；屬完整列示數字的確定性對帳，不是
抽樣估計，無適用的 SE、t 值或支持率。另一位讀者已用同一 PDF 與引用頁離線核對雜湊、
目視原圖表並重算本節數字；這只驗證本節算術，不代表分類原因已釐清或正式筆記已簽核。

下一個證據節點是公司提供 **產品分類對照、排除／納入項目及差額調節**。每次法說或季報
更新時，以同期間、同合併分母重做對讀；若分類有變，需重建比較序列，不能延續舊占比。
想一想：看到兩張各自加總正確的表，你會先選較符合敘事的一張，還是先問「每一格究竟裝了
哪些產品」？本輪不更新正式個股筆記簽核，不順延原已到期的完整複核工作。

<!-- research_claim
claim_id: C20
label: verified
status: active
claim: 國巨2026Q3法定季報列鉭質電容11745798、磁性元件11052916、積層陶瓷電容10307980、電阻器7401238、感測器5254184及其他3769421，合計49531537，單位新台幣千元
supporting_source_ids: S7
contrary_source_ids:
as_of: 2026-11-16
basis: S7 PDF第70頁的115年7月1日至9月30日欄逐列核對；第11頁為附註金額千元總則，不混用同頁前九月累計欄
boundary: 單一公司法定產品分類，不是AI應用收入、毛利或跨公司同類產品的可比收入
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C21
label: inference
status: active
claim: 同以國巨Q3法定總營收49531537千元為分母，MLCC、電阻器及其他重算占比20.81%、14.94%、7.61%，與簡報21.5%、15.3%、6.6%不在一位小數四捨五入範圍內
supporting_source_ids: S6,S7
contrary_source_ids:
as_of: 2026-11-28
basis: S7第70頁分子10307980、7401238、3769421各除49531537乘100；S6第6頁圖表3Q26欄目視；未四捨五入前的簡報減重算差為0.68905686、0.35752406、-1.01014341百分點
boundary: 對比以分類相同為待驗前提；算術差異可重現，不證明公司分類一致，也不證明誤植、重編或AI歸因
verification_needed: 公司提供同一季度產品分類與合併分母的調節
resolution:
-->

<!-- research_claim
claim_id: C22
label: unverified
status: active
claim: 國巨Q3簡報與法定季報的產品分類差異原因尚未取得公司逐項調節，產品占比不能混接為已一致的時間序列
supporting_source_ids: S6,S7
contrary_source_ids:
as_of: 2026-11-28
basis: S6第6頁與S7第70頁各保留原數字；鉭質電容、磁性與感測器可在一位小數對上，MLCC、電阻器、其他不可
boundary: 不挑有利版本，不以三項差額互抵就宣稱找到重分類，也不解除C16管理現金比較欄差異
verification_needed: 公司正式類別對照、各項納入排除及差額說明；若定義改變需重建可比序列
resolution:
-->

<!-- monitoring_item
monitor_id: T7
status: active
claim_ids: C20,C21,C22
metric: 同一季度法定產品收入與簡報產品占比的分類對照、分母及差額調節
source_ids: S6,S7
watch_source_ids: S1,S3
frequency: monthly
frequency_detail: 12/11先補查本次差異的公司更正或說明，之後每月查正式索引；新法說或季報發布時提前對讀，不把工作日期當公司承諾
next_check: 2026-12-11
trigger: 公司或交易所公開同季產品分類對照、分母定義與差額調節，或正式更正其中一份原文件使六類可按同口徑重算
invalidation: 兩份文件分類定義不同或合併範圍改變時，停止拼接原時間序列；總額各自加總正確、差額互抵或簡報重刊都不能代替逐類調節，沒有說明不判造假或會計重列
-->

## 後續驗證工作

- 把已取得的 2026Q2 核閱財務報告建立 frozen evidence pack，交由不同 reviewer 離線重算
  會計師核閱範圍、期間、單位、現金流、併購後資產負債與附註，再決定正式筆記是否簽核。
- 追公司對簡報管理現金與 IFRS 現金的逐項調節；下一季用同一公式重算自由現金流、金融資產、
  借款、債務到期與營運資金，不因本期機械對上就假定定義永久不變。
- 複核法說問答或公司後續正式說明，確認價格調整的產品範圍、交期、稼動率與通路庫存；
  若沒有一手揭露，保留為未驗證，不把簡報用語擴寫成 MLCC 全面漲價。
- 更新 2327 多空小作文的量化背景與 Q2 證據；正式筆記完成獨立 reviewer 簽核後，再決定
  `H1`、`H2` 的生命週期是否轉移。

<!-- transition
date: 2026-11-02
from: triaged
to: triaged
reason: corrected_acquisition_channel_vs_economic_source_independence_without_rewriting_historical_source_groups_or_evidence_clock
evidence: sources:S2,S4
-->

<!-- transition
date: 2026-11-09
from: triaged
to: triaged
reason: added_q3_reported_results_and_unresolved_comparative_cash_difference_without_overwriting_q2_or_refreshing_thesis_clock
evidence: sources:S2,S6
-->

<!-- transition
date: 2026-11-17
from: triaged
to: triaged
reason: added_q3_cash_reconciliation_without_resolving_management_cash_definition_or_refreshing_thesis_clock
evidence: sources:S7
-->

<!-- transition
date: 2026-11-28
from: triaged
to: triaged
reason: identified_q3_product_mix_comparability_gap_from_existing_frozen_primary_pdfs_without_refreshing_q2_thesis_clock_or_resolving_prior_cash_difference
evidence: sources:S6,S7
-->

## 12 月 28 日｜把兩項合起來，差距還在嗎？

先把積層陶瓷電容和電阻合併，排除只在兩者之間重分的解釋。第三季原表的兩項收入
合計 17,709,218 千元，除以同季合併收入 49,531,537 千元為 35.75%。簡報兩欄相加
是 36.8%，兩項各取一位小數合計最多差 0.1 個百分點，仍不足以解釋差距。
這是 C20–C22 的延伸檢算（S6 p.6、S7 p.70），並未找到公司調節，T7 保留。

<!-- transition
date: 2026-12-28
from: triaged
to: triaged
reason: test_combined_product_share_against_existing_tables_without_clock_reset
evidence: sources:S6,S7
-->
