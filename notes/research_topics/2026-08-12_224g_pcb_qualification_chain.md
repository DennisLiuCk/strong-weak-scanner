# 材料表寫著低損耗，整板仍可能出錯：224G PCB 從 Dk／Df 到 BER 的七關資格鏈

<!-- research_topic
topic_id: MI-2026-08-12-224G-PCB-QUALIFICATION-CHAIN
schema_version: 3
status: triaged
priority: p2
captured_at: 2026-08-12
source_published_at: 2024-03-26
last_reviewed_at: 2026-08-12
review_due: 2026-09-15
source_type: mixed
publisher: OIF
publisher_domain: oiforum.com
canonical_url: https://www.oiforum.com/wp-content/uploads/OIF_CEI_Demo_OFC2024_Final.pdf
source_chain_id: 224g-pcb-material-to-ber-primary-scan-20260812
stock_ids: 6274
group_ids: pcb
trigger_type: 224g_pcb_material_channel_ber_qualification_chain
evidence_role: candidate_source
route: market_issue_watch
thesis_claim_id: C4
base_confidence: medium
confidence_basis: IPC 已把 Dk／Df 與成板高頻損耗列成不同測法，IEEE 802.3 貢獻把具名 M7N 材料、走線與 via 設計放進一組 224G PCB 研究，OIF 又把具名 ISI loss board、插入損耗與 BER 放進互通展示；三條獨立一手鏈足以建立七關資格框架。公開資料仍未把同一塊板的樹脂、玻纖、銅箔、stackup、coupon、via／connector、COM 與 BER 全部串起，也沒有本 universe 的 224G 量產與財務歸因
cross_company_numbers: false
-->

<!-- transition
date: 2026-08-12
from: initial
to: inbox
reason: captured_material_measurement_board_channel_and_ber_evidence_layers
evidence: source_chain:224g-pcb-material-to-ber-primary-scan-20260812
-->
<!-- transition
date: 2026-08-12
from: inbox
to: triaged
reason: separated_seven_qualification_gates_and_preserved_same_board_and_commercial_gaps
evidence: sources:S1,S2,S3,S4,S5,S6,S7,S8,S9
-->
<!-- transition
date: 2026-08-14
from: triaged
to: triaged
reason: db_reference_plane_fixture_removal_and_log_ratio_passport_added_without_thesis_or_clock_refresh
evidence: sources:S1,S4,S13,S14,S15
-->
<!-- transition
date: 2026-08-24
from: triaged
to: triaged
reason: added_link_up_pre_post_fec_counter_and_zero_event_passport_without_thesis_or_clock_refresh
evidence: sources:S4,S7,S16,S17,S18,S19
-->

<!-- research_source
source_id: S21
role: other_primary
source_kind: document
publisher: Kevin Mammenga／Wilder Technologies（IEEE P802.3dj 會議投稿）
title: MTF OSFP 1.6T Connector #1 Full Crosstalk Data and Remeasured Through
published_at: 2026-01-14
captured_at: 2026-12-21
accepted_at: 2026-12-21
status: active
url: https://www.ieee802.org/3/dj/public/26_01/mammenga_3dj_01_2601.pdf
locator: https://www.ieee802.org/3/dj/public/26_01/index.html 的 E5 表列 14-Jan，採會議文件日期，不採工具包上架日。原 PDF 1838290 bytes，SHA-256 dbe5d9797b60405f262ca903aae2ef87f1d86f32abe8a965c6744e66faf7ba40，目視 p.4 檔案與圖表的埠阻抗及截頻、p.5 兩端特性資料的來源
limitation: 個別廠商量測說明，非 IEEE 認證。未逐檔讀取工具包或重算曲線，不知道獨立板數、重複量測誤差或量產分布；不與 OIF 展示併成同一板
independence_group: wilder-osfp-connector1
-->

<!-- research_claim
claim_id: C22
label: verified
status: active
claim: Wilder 接合夾具簡報列 16 份量到 110 GHz 的檔案與 16 份截到 67 GHz 的檔案；網路參數檔保留每埠 50 Ω，作圖改用每埠 46.25 Ω。主機端特性取自接合量測原板，模組端特性由代表性試片抽取
supporting_source_ids: S21
contrary_source_ids:
as_of: 2026-01-14
basis: 逐欄核對 p.4 數量、檔頭與圖說及 p.5 左右兩種特性檔的來源；數字為文件列示的檔數和參考設定，非抽樣估計
boundary: 代表試片只涉及模組端的特性檔，不能說整組接合量測都用了替代板。截頻檔不另計為獨立實驗，未驗整包原始檔或推導材料品質
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C23
label: inference
status: active
claim: 要把同份簡報的圖與量測檔配對，除參考面外還要核對埠阻抗、共同頻段與夾具特性是否出自同一實體；否則曲線差異不足以歸因給板材
supporting_source_ids: S21
contrary_source_ids:
as_of: 2026-12-21
basis: 由 C22 中原始檔與作圖的不同基準、兩側特性檔的不同取樣對象，提出比對前置條件
boundary: 研究核對方法，不是新增標準或宣稱換算有誤；未重算，也未驗證兩套獨立配置的整板誤碼率
verification_needed: 取回對應線對的原始檔與換算程序，固定參考面、頻段和埠阻抗後重畫，再換入同板特性檔核對差異是否仍存在
resolution:
-->

## 新手先讀：這篇在講什麼

### 12 月 30 日｜核准後，還缺哪一張成績單？

核准的是乙太網路的共同規則。比方說，整條連線標示每秒 1.6 兆位元，不能倒過來說板上的一條線就能跑這麼快。也可能有一段改走銅線，根本沒經過你關心的板材。

- 證實：看[委員會核准日](https://standards.ieee.org/ieee/802.3dj/11115/)和[工作小組通知](https://www.ieee802.org/3/B400G/email/msg02026.html)，這一步已完成。兩頁說的是同一件事。[S22][S23]
- 推論：規則確定後，下一步是核對買方實際採用的測法。若走線換了，過去的錯誤率就不宜直接沿用。
- 待驗證：能否把同一塊板的材料編號、走線圖、傳了多少位元和錯了多少位元放在一起？先對上這四項，再查買方是否放行。

### 12 月 21 日｜同一份簡報的檔案和圖，為什麼不能直接疊在一起？

**證實**：想像你要看一個接頭會吃掉多少訊號，兩端卻得先接上測試板。要分清是哪一段造成損失，先得知道兩塊測試板本身的特性。[原簡報第 4、5 頁](https://www.ieee802.org/3/dj/public/26_01/mammenga_3dj_01_2601.pdf)說明，主機端用的就是原板，模組端卻用另一塊代表試片來估。再看刻度：檔案每個埠以 50 歐姆為基準，作者作圖時換成 46.25 歐姆。[C22]

**推論**：你用檔案畫出的線若和簡報不同，先別怪板材。找同一對訊號線，確認從哪裡量到哪裡、用了哪個阻抗基準，再比兩份資料都有的頻率。只把同一量測的高頻部分剪掉，也不會多出一次獨立實驗。[C23]

**待驗證**：如果模組端也改用原板，差距還在嗎？下一步要拿原始檔和換算步驟重畫，再找同一板號的錯誤位元數與總測試量。這份簡報沒有證明哪一家板廠通過整板驗收。[T2]

### 名詞小字典

- **TX／RX**：分別是訊號送出與接收的方向。先確定從哪一端看，再配對線路。
- **Python／Decimal**：文中用來重算的程式語言與十進位運算工具。多留小數只為方便複核，不會提高儀器精度。
- **埠參考阻抗**：描述訊號進出某個接點時選用的比較基準，以歐姆（Ω）表示；換了基準，不代表換了板材。
- **試片**：為量測特定結構製作的小樣品。要拿它代表另一塊板，得先核對兩者的結構。
- **CEI-224G-LR**：OIF 高速電氣介面中距離較長的通道類別，不是板廠的認證名稱。
- **HPP**：假定事件平均發生率固定、不同區段的事件數彼此獨立的模型。錯誤若成串出現，不能直接照套。
- **224G**：本文指每條高速電氣通道約 200 多 Gb/s 的世代名稱；不同文件可能寫 212、212.5 或 224 Gb/s，必須連同編碼、測試圖樣與介面草案一起讀，不能只比標題數字。
- **Gbps**：每秒傳送多少十億個位元；它描述原始位元速率，不等於扣除編碼、FEC 與協定負擔後的有效資料量。
- **PAM4**：每次用四個電壓層級傳送兩個位元；它提高單次傳輸資訊量，也縮小各層之間可容忍的雜訊空間。
- **56 GHz**：224G PAM4 文件常用的奈奎斯特頻率附近；這不是產品的時脈標籤，而是觀察通道損耗、反射與串擾的重要頻率點。
- **CCL（銅箔基板）**：由樹脂、玻纖等介質與銅箔組成、可再加工成多層電路板的基礎材料。
- **黏合片（prepreg）**：尚未完全固化的樹脂與補強材料，壓合後把各層電路黏成完整多層板；樹脂含量與壓合厚度會改變實際電性。
- **介電常數（Dk）**：訊號在介質中傳播速度與阻抗設計的重要輸入；同一材料用不同頻率、方向、樣品與測法得到的值可能不同。
- **介電損耗（Df）**：介質把部分訊號能量轉成熱的程度；數字較小通常代表介質損耗較低，但不包含所有導體、孔洞與連接器損耗。
- **測法與頻率**：Dk／Df 數字必須連同儀器、試片、頻率、方向、溫濕度與計算方式保存；只有一個小數不能直接跨產品比較。
- **SPDR**：用上下兩個介電共振器夾住試片、由共振變化求 Dk／Df 的方法；它和 stripline 成板方法觀察的試片與場型不同。
- **stackup（疊構）**：多層板中銅層、介質、玻纖、厚度、訊號層與參考平面的排列方式；同一材料換一個疊構，走線與孔洞表現也可能不同。
- **玻纖編織效應**：玻纖束與樹脂的 Dk 不同；差分線兩側若走過不同材料比例，可能產生延遲差與偏斜。
- **銅粗糙度**：銅面不是理想平面；高頻電流集中在表面時，較粗的路徑可能增加導體損耗。
- **coupon（測試片）**：與正式電路板用相同或相近製程一起製作、專門量測阻抗、損耗或可靠度的結構；測試片合格仍要確認它是否代表正式板的關鍵路徑。
- **插入損耗（insertion loss）**：訊號通過材料、走線、孔洞、連接器或線材後減少多少，常以 dB 表示；參考平面與去嵌入方式不同，數字不能直接相加比較。
- **S 參數（S-parameter／S-parameters）**：以頻率描述高速通道反射、傳輸與耦合的量測資料；它比一句「低損耗」更接近可重算的通道證據。
- **分貝（dB）**：用對數表示兩個同類量的比值；波幅類用 `20 log10`、功率類用 `10 log10`，必須交代被比的量與參考值，32 dB 不是 32%。
- **S21／SDD21**：S21 表示由 port 1 傳到 port 2 的傳輸係數；SDD21 則是差分輸入到差分輸出的 mixed-mode 傳輸係數，兩者不能只因都用 dB 就互換。
- **參考平面（reference plane）**：量測結果被定義在哪兩個電氣位置之間；平面移到 connector、fixture 或 DUT 端，包含的路徑就會改變。
- **治具（fixture）**：讓同軸儀器接上 PCB、connector 或元件的轉接結構；它自己也有 loss、phase shift 與 mismatch，可能比受測物更顯著。
- **校正（calibration）**：在量測前用已知標準修正儀器、線纜與指定參考平面以前的系統誤差；校正到哪裡不等於受測物已去嵌入到哪裡。
- **時間閘門（gating）**：在時域選出一段反射或不連續點並以數學方式移除／替換，再觀察頻域 S 參數如何改變；選窗本身也要保存。
- **Port extension**：用理想傳輸線假設把量測平面數學移到另一位置；它假設平坦幅度、線性相位與固定阻抗，不能自動取代完整 fixture model。
- **去嵌入（de-embedding）**：用量測或模型得到的 fixture S 參數，從「fixture＋DUT」總結果中數學移除 fixture；模型不準，去嵌入結果也會不準。
- **ISI loss board**：刻意用不同長度與損耗模擬通道衰減的測試板；ISI 是前後符號彼此干擾，板名不會自動揭露材料與疊構。
- **BGA**：晶片封裝底部以陣列焊球連接電路板的結構；訊號從封裝焊球展開到板內走線的區域叫 BGA breakout。
- **AIC**：插在主機板插槽上的附加卡；一組 standard AIC stackup 是參考板型，不代表所有伺服器板都採相同疊構。
- **PCIe**：主機與附加卡、儲存或加速器常用的高速連線規格；IEEE 文件引用 PCIe AIC 板型，不表示本文在驗證 PCIe 世代合規。
- **via 與 via stub**：via 是讓訊號跨電路板層的金屬孔；未被訊號使用的殘留孔段叫 stub，可能在高頻形成共振與額外損耗。
- **連接器不連續點**：訊號從板路進入接頭時，幾何與阻抗突然改變；連得上不表示反射、串擾與長時間錯誤率都合格。
- **loss budget（損耗預算）**：把封裝、板路、孔洞、連接器、線材與其他路徑的允許損耗分配到同一參考平面；它是設計限制，不是單一材料的成績。
- **COM**：Channel Operating Margin，以通道模型、發射端、接收端、雜訊與等化假設估算操作餘裕；模型通過仍須用實體硬體驗證。
- **BERT**：位元錯誤率測試儀，產生已知資料圖樣並比較接收結果；要交代圖樣、資料率、錯誤門檻、測試長度、FEC 與儀器配置。
- **PRBS**：用固定規則產生、看似隨機的已知位元序列，供 BERT 重現與比較；PRBS13Q 與 PRBS31Q 等圖樣的壓力條件不同。
- **BER（位元錯誤率）**：錯誤位元數除以總傳輸位元數；若沒有總位元數、錯誤數、測試期間與信賴界線，就不能把「零錯誤」當成零風險。
- **FEC（前向錯誤更正）**：接收端用額外編碼修復一定範圍的錯誤；FEC 後通過不代表原始通道沒有錯，也不能和 FEC 前 BER 混為同一指標。
- **Pre-FEC BER**：FEC 解碼前的錯誤負擔；CMIS 的可選模組觀測值是由解碼器估計被修正的錯誤位元，再除以同一 sampling interval 收到的位元數，特定 histogram 路徑還可能排除不可修正 frame 的未知錯誤。
- **Post-FEC BER**：FEC 解碼後仍殘留的錯誤位元率；必須在指定解碼後位置直接定義事件與有效位元分母，不能由 FERC 無條件換算。
- **FERC**：Frame Errors Counted，報告一個 sampling interval 內不可修正 FEC frame 的 RS(544,514) equivalent count；實際 FEC frame 大小不同時會縮放，所以它不是原始 physical-frame 數，也不是 post-FEC bit BER。
- **SEWmax**：Maximum FEC Symbol Error Weight，表示 sampling interval 內最壞 frame 的可修正 symbol／bit error weight；它不能照 FERC 的 5440-bit equivalent 方法縮放，對部分 FEC 只宜當 relative measure，也不是平均 BER。
- **Sampling interval**：模組累積一次 BER、FERC 或 SEWmax 樣本的時間窗；CMIS 明示它由供應商定義，實際長度可能略有變動。
- **有效位元暴露量（valid-bit exposure）**：儀器在指定 link state、rate、lane、方向與量測層真正納入判定的位元總數；標稱速率乘牆上時間不能自動替代它。
- **零事件單側上界**：沒有觀察到預先定義事件時，在明示固定率與獨立性假設下，替真實事件率報一個仍可能成立的上限；它不是「真實錯誤率等於零」。
- **Counter semantics（計數器語意）**：計數器究竟累積 bit、symbol、frame、retrain 還是 transaction，何時 reset、是否 overflow、如何跨 lane 聚合；名稱相似不能視為同一分子。
- **link establishment（建立連線）**：兩端成功協商並開始傳輸；它早於完整 BER、壓力、環境、可靠度與量產資格。
- **互通展示（interoperability demo）**：多家公司元件在指定組合與條件下共同工作；它只支持公開的那組拓撲、儀器與測項。
- **資格驗證（qualification）**：客戶或標準組織依明定條件確認材料、電路板或系統可採用；材料合格、板廠製程合格與整機通道合格是三張不同證書。
- **QPL**：標準組織維護的合格產品清單；每一列只支持列出的公司、料號、規格段落、場址與有效日期。
- **IPC-4103**：IPC 的高速／高頻基材規格家族；slash sheet 17、在製 C 版與整板 224G 資格不是同一件事。
- **M7N**：IEEE contribution 對一組 reference PCB 使用的具名材料代號；它只屬該設計研究，不能替其他材料或量產板背書。
- **TU-1300N／TU-1300E**：台燿列在 IPC-4103/17 QPL 的兩個基材料號；列名範圍不包含本文尚缺的同板 224G BER。
- **CEI-224G**：OIF 推進的 224G class 電氣介面系列，依封裝內、模組、晶片間或背板距離分成 XSR、VSR、MR、LR 等類別；2026-11-13 的 CEI-06.0 已納入 MR／LR 正式條款，本輪不概括其他類別。
- **SerDes**：把平行資料轉成高速串列訊號並在另一端還原的收發器；它的等化與雜訊能力會影響同一通道的 BER。
- **MR／LR**：OIF 的中距與長距電氣介面類別；不同 reach 與 connector 數會改變材料與通道要求。
- **P802.3dj**：乙太網路修訂專案名；2026 年 12 月 9 日獲核准的編號是 IEEE 802.3dj-2026。
- **D3.2**：P802.3dj 的一個 ballot draft 版本；草案編號不是正式標準版本，也不證明產品通過。
- **ILT**：在兩端建立高速連線時交換訓練資訊、調整通道參數的機制；少量實作表示生態系尚不能假設所有組合都支援。
- **IPC-4103C**：IPC-4103 正在修訂的 C 版 working draft；它和現行 QPL 的 IPC-4103/17 列項不能互換。
- **MEGTRON 9**：Panasonic 對高速低損耗電路板材料使用的產品系列名稱；event page 的 224G readiness 仍要由同板資格資料驗證。
- **OFC**：光纖通訊產業的年度會議與展覽，OIF 在此進行互通展示；展場 demo 不等於量產 qualification。
- **CEI-06.0**：OIF 在 2026-11-13 核准的共同電氣介面第 6.0 版實作協議，本輪核對其 224G MR／LR 正式條款，不概括其他 reach。

### 三句話抓重點

- 材料規格表的 Dk／Df，只是高速連線的第一組輸入；玻纖、銅面、疊構、走線、孔洞、連接器與收發器仍會共同決定通道結果。
- IPC、IEEE 與 OIF 的公開資料已分別提供材料／成板測法、224G 板路設計，以及含插入損耗與 BER 的互通展示，但本輪沒有一份公開資料把它們串成同一塊板的完整病歷。
- 台燿兩個料號列入 IPC-4103/17 QPL，只能證明該規格段落的基材資格；它不能改寫成 224G 整板 BER、具名客戶量產、份額、價格或收入。

### 為什麼重要

**材料表像食材標籤，不是整桌菜的驗收單。** Dk／Df 可以幫工程師選料與建模，但正式板還要
決定樹脂含量、玻纖樣式、銅面、壓合厚度、走線幾何、孔洞與連接器。任何一項改變，都可能讓
規格表上的材料數字和實際通道出現距離。

**損耗合格也不是錯誤率證書。** 接收端能否正確判斷資料，還取決於發射端、接收端、等化、
雜訊、串擾、測試圖樣與 FEC。研究時如果只看到「低損耗」或「224G ready」，下一個問題應是
「在哪個測法、哪塊板、哪個參考平面、哪組收發器、跑了多少位元」。

**把關卡拆開，才知道公司證據缺在哪裡。** 材料商可以證明料號與基材資格，板廠要證明指定
stackup 與量產一致性，系統端要證明完整通道與 BER。只有同一產品與同一期間能由客戶、公司及
財務文件雙向核對，才有資格討論訂單、單價、份額與獲利。

### 接下來怎麼追

- 先取得同一 reference board 的材料料號、樹脂與玻纖結構、銅箔等級、層數、介質厚度、線寬／線距、via stub 與連接器型號。
- 再保存 Dk／Df 的測法與頻率、coupon 的 S 參數、去嵌入參考平面，以及 package-to-package 完整 loss budget。
- BER 測試要同時記錄收發器、資料率、PRBS 圖樣、FEC 前後、總位元數、錯誤數、測試期間、溫度與供電條件。
- 最後要求至少兩個獨立元件組合與量產板重現結果，再由平台端與台灣公司端對上料號、認證、出貨與財務分母。

### 想一想

- 兩張材料表都寫 Df 0.002，若一張在 10 GHz 量、一張在其他頻率與試片量，它們真的是同一成績嗎？
- 一塊測試片的直線走線損耗合格，能替正式板上的 BGA breakout、via、連接器與較長路徑背書嗎？
- 一場展示讓連線建立並量到 BER，若沒有公開 laminate、stackup 與總位元分母，能反推哪一家材料的規格與市占嗎？
- 若更好的收發器等化或 FEC 吸收了通道損耗，材料升級需求會增加、延後，還是只轉移到特定 reach？

## 主張與證據帳本

本文的「證實」只涵蓋指定測法、設計貢獻、展示配置、標準進度與 QPL 列項。七關資格鏈是跨來源
推論；同板完整鏈、量產多來源重現與公司財務仍是待驗證主張。

<!-- research_source
source_id: S1
role: standard
source_kind: living_index
publisher: IPC
title: IPC TM-650 Test Methods Manual
published_at:
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.ipc.org/test-methods
locator: 2026-08-12 的 Electrical Test Methods；TM 2.5.5.14 為成板高頻訊號損耗與傳播的頻域方法，TM 2.5.5.15 為 SPDR Dk／Df，並另列 stripline、TDR 與其他 Dk／Df 方法
limitation: 方法索引證明測項與方法不同，不提供任何 224G 料號、同板 stackup、測試結果、BER、量產資格或公司財務；動態頁可能隨方法版本更新
independence_group: ipc-test-methods
-->

<!-- research_source
source_id: S2
role: standard
source_kind: living_index
publisher: IPC
title: IPC Status of Standardization
published_at:
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.ipc.org/Status
locator: 2026-08-12 的 Working Draft 區；IPC-4103C 高速／高頻基材、IPC-4414 超低 Dk 玻纖及 IPC-4562C 金屬箔仍列 working draft
limitation: 工作草案狀態不代表正式版內容、通過日期、任何公司料號符合新版本，或新版本必然改變價格與份額
independence_group: ipc-standards-status
-->

<!-- research_source
source_id: S3
role: standard
source_kind: document
publisher: IEEE 802.3
title: 224G Package and PCB Investigations and COM Reference Model
published_at: 2022-03-17
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.ieee802.org/3/df/public/22_03/mli_3df_01_220316.pdf
locator: PDF pp.20–27；package-PCB co-modeling、M7N standard PCIe AIC stackup、56 GHz trace loss、skip-layer trade-off、via stub effects與 PCB design summary
limitation: 這是一份 2022 task-force contribution，不是 2026 最終標準、量產 qualification 或跨公司統計；公開頁沒有同一板的完整 Dk／Df 測法、玻纖、銅箔、連接器、實測 BER 與公司財務
independence_group: ieee-8023-pcb-study
-->

<!-- research_source
source_id: S4
role: standard
source_kind: document
publisher: OIF
title: OIF CEI-112G and CEI-224G Demonstrations at OFC 2024
published_at: 2024-03-26
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.oiforum.com/wp-content/uploads/OIF_CEI_Demo_OFC2024_Final.pdf
locator: PDF pp.8–10；CEI-224G reach／BER 目標、VSR 的 Cadence silicon、Wilder／MultiLane ISI board、Keysight BERT、PRBS31Q PAM4 212.5 Gbps、32 dB die-to-die insertion loss at 56 GHz，以及 LR multi-vendor connector／cabling 配置
limitation: 單次展示只支持公開拓撲與儀器；沒有公開 laminate 料號、Dk／Df 測法、玻纖、銅箔、完整 stackup、總傳輸位元分母、長期可靠度、量產良率或台灣公司財務
independence_group: oif-ofc2024-demo
-->

<!-- research_source
source_id: S5
role: standard
source_kind: living_index
publisher: OIF
title: Current OIF Work
published_at:
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.oiforum.com/technical-work/current-work/
locator: 2026-08-12 的 CEI-224G XSR／VSR／MR／LR project；MR 目標至少 500 mm 與一個 connector，LR 目標至少 1000 mm 與兩個 connectors，均為 advanced materials 上的在製 IA project
limitation: Project objective 不是完成 IA、產品通過或客戶部署；advanced materials 沒有指定本 universe 料號、供應商、stackup、成本或份額
independence_group: oif-cei-current-work
-->

<!-- research_source
source_id: S6
role: standard
source_kind: living_index
publisher: IEEE 802.3
title: IEEE 802.3 Ballot and Task Force Review Announcements
published_at:
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.ieee802.org/3/ballots/announce.html
locator: 2026-08-12 查得 P802.3dj D3.2 為第二次 Standards Association recirculation ballot，期間 2026-07-31 至 2026-08-15 AOE
limitation: Ballot 進度只描述標準程序；在正式發布前內容仍可修改，也不證明任何材料、板、連接器或系統已通過量產資格
independence_group: ieee-p8023dj-ballot
-->

<!-- research_source
source_id: S7
role: standard
source_kind: document
publisher: Ethernet Alliance
title: From Plugfest to Progress - Key Lessons from the 2025 HSN Plugfest
published_at: 2026-03-31
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://ethernetalliance.org/blog/2026/03/31/from-plugfest-to-progress-key-lessons-from-the-2025-hsn-plugfest/
locator: 224G-focused plugfest 段落；約 90% link establishment、約 10% failure，並明示 ILT 尚屬 minimally implemented 及仍有 untested areas
limitation: 文章沒有公布組合總數 N、逐配置分母、信賴區間、完整 BER、壓力條件、材料與 stackup；因此不能重算不確定度、比較供應商或把 link-up 率當量產良率
independence_group: ethernet-alliance-plugfest
-->

<!-- research_source
source_id: S8
role: company_release
source_kind: document
publisher: Panasonic Industry
title: Panasonic Industry Electronic Materials is Enabling the 224 Gbps Revolution with MEGTRON 9
published_at: 2025-01-15
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://na.industrial.panasonic.com/whats-new/panasonic-industry-electronic-materials-enabling-224-gbps-revolution-megtron-9
locator: 2025-01-15 event page；公司稱其高速低損耗 laminate 已準備面對 224 Gbps，並邀請 DesignCon 來賓討論 MEGTRON 9 如何適用 future designs
limitation: 這是公司活動與產品路線主張；沒有同板 Dk／Df-to-BER data、multi-source qualification、具名客戶、量產分母、價格、份額或財務資料
independence_group: panasonic-megtron9
-->

<!-- research_source
source_id: S9
role: standard
source_kind: living_index
publisher: IPC
title: IPC-4103 Qualified Products List
published_at:
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.ipc.org/ipc-validation-services-qualified-products-list-qpl-ipc-4103
locator: 2026-08-12 的 Taiwan Union Technology Corp 列；TU-1300N 與 TU-1300E 共兩個料號列為 IPC-4103/17，listing 2022-08-30，expiration 2027-08-30
limitation: N=2 是該頁具名 QPL 列項數，不是抽樣或市場份額；IPC-4103/17 基材資格不等於 IPC-4103C、224G reference board、BER、客戶量產或收入
independence_group: ipc-qpl
-->

<!-- research_source
source_id: S10
role: company_release
source_kind: living_index
publisher: Taiwan Union Technology Corp
title: TUC Product Portfolio
published_at:
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.tuc.com.tw/products2
locator: 2026-08-12 的產品表；包含 ThunderClad 400G／TU-885 Sp、ThunderClad 3+／TU-933+ 與其他低損耗產品，供未來追料號、datasheet 與應用更新
limitation: 產品分類與應用欄不是 224G 整板 qualification、客戶採用、出貨、價格、份額或財務證據；動態目錄不能替代正式附件
independence_group: tuc-product-catalog
-->

<!-- research_source
source_id: S11
role: standard
source_kind: living_index
publisher: OIF
title: OIF Interoperability Demos and Showcase Displays
published_at:
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.oiforum.com/meetings-events/oif-interoperability-demos-showcase-displays/
locator: 2026-08-12 可見 2024、2025、2026 的 CEI-224G 展示索引，以及 2026-09-21 至 09-23 ECOC 的 224G／448G demo 入口
limitation: 活動索引只供找新展示附件；不能替代測試矩陣、完整材料／stackup、BER 分母、正式 IA、量產板資格或公司財務
independence_group: oif-demo-index
-->

<!-- research_source
source_id: S12
role: exchange
source_kind: living_index
publisher: Taiwan Stock Exchange
title: 公開資訊觀測站公司申報查詢入口
published_at:
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://mops.twse.com.tw/mops/web/index
locator: 2026-08-12 起追蹤 PCB／CCL 族群法說、季報、重大訊息、具名高速料號、客戶資格、量產與財務分母
limitation: 查詢入口本身不證明任何公司有 224G qualification、訂單、收入、價格、份額或毛利
independence_group: twse-mops
-->

<!-- research_source
source_id: S13
role: standard
source_kind: living_index
publisher: IEEE 802.3
title: P802.3dj Tools and Channel Data
published_at:
captured_at: 2026-08-12
accepted_at: 2026-08-12
status: active
url: https://www.ieee802.org/3/dj/public/tools/index.html
locator: 2026-08-12 的 P802.3dj tools、COM code、test fixture 與 channel S-parameter data 入口，供未來查找 reference channel 與重算資料
limitation: 工具與通道檔存在不表示其包含完整 laminate／stackup／製程病歷，也不代表任何公司產品通過 qualification 或量產
independence_group: ieee-p8023dj-tools
-->

<!-- research_source
source_id: S14
role: standard
source_kind: living_index
publisher: NIST
title: NIST Guide to the SI, Chapter 8
published_at:
captured_at: 2026-08-14
accepted_at: 2026-08-14
status: active
url: https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-8
locator: §8.7 Logarithmic quantities and units；波幅類 level 為 20 lg(F／F0) dB、功率類為 10 lg(P／P0) dB，且報告時必須給定 quantity nature 與 reference level
limitation: NIST 只定義對數量與單位，不定義 224G channel、S-parameter port／mode、fixture、reference plane、合規門檻或任何產品結果；本文把公式用於 insertion-loss 教材時仍需額外明示匹配與參考平面條件
independence_group: nist
-->

<!-- research_source
source_id: S15
role: other_primary
source_kind: living_index
publisher: Keysight Technologies
title: Removing Unwanted Effects from the Measurement
published_at:
captured_at: 2026-08-14
accepted_at: 2026-08-14
status: active
url: https://helpfiles.keysight.com/csg/N1930xB/ToolsAndUtilities/Removing_Unwanted_Effects_from_the_Measurement.html
locator: Calibration to the reference plane、Gating、Port Rotation／Extension 與 De-embedding 段落；fixtures／probes 會加入 loss 與 discontinuity，port extension 假設理想傳輸線，de-embedding 以準確線性模型或實測 S 參數移除 fixture 的 loss／phase／mismatch
limitation: 這是量測儀器供應商對其 PLTS 流程的技術文件，支持方法責任與限制，不是 IPC／IEEE／OIF 共同合規規範，也沒有 224G board、材料、測試不確定度、客戶 qualification 或財務結果
independence_group: keysight-measurement-method
-->

<!-- research_source
source_id: S16
role: standard
source_kind: document
publisher: OIF
title: 448G Architectures for AI - Addressing the Challenges, Enabling the Future
published_at: 2025-10-01
captured_at: 2026-08-24
accepted_at: 2026-08-24
status: active
url: https://www.oiforum.com/wp-content/uploads/OIF_448Gbps_Presentation_MarketFocus_FinalMK.pdf
locator: PDF file p.6 的 OIF CEI project comparison table；CEI-224G-LR 欄列 224 Gbps PAM4、40 dB at 56 GHz bump-to-bump、1 m copper cable 與 Pre-FEC BER target 1e-4；published_at 取 OIF 官方 ECOC 2025 agenda 的 2025-10-01 session date，原檔 SHA-256 3ac80130bad5abb12f9d650ff59a1a7a5854f31ba84852b22e2be0be92c61b04，引用頁與相鄰 file pp.5–7 已渲染核對
limitation: 這是 ECOC 2025 market-focus project comparison 的 target wording，不是觀測 BER、正式 CEI-224G-LR IA、產品 pass report 或本題 OIF 2024 demo 的量測附件；沒有 measurement point、FEC／test method、DUT、錯誤事件、有效位元分母、confidence、post-FEC 結果、板材病歷或公司財務
independence_group: oif-ecoc2025-market-focus
-->

<!-- research_source
source_id: S17
role: standard
source_kind: document
publisher: OIF
title: Common Management Interface Specification Revision 5.3
published_at: 2024-09-04
captured_at: 2026-08-24
accepted_at: 2026-08-24
status: active
url: https://www.oiforum.com/wp-content/uploads/OIF-CMIS-05.3.pdf
locator: PDF file pp.97–98 的 optional VDM、vendor-defined sampling interval／host-defined statistics interval 與 counter saturation 邊界；§7.1.5 file pp.102–103 的 pre-FEC BER、Frame Errors Counted（FERC）、SEWmax 與統計語意；file p.326 的跨 lane 假設／not-supported 選項；file p.335 的 histogram-derived pre-FEC BER 排除不可修正 frame 未知 bit errors；原檔 SHA-256 631c76d0c8292021e61128dd94ed231679ab0703a9070cdd6d125d1f48c00d64，所有引用頁及相鄰 file pp.96–99、101–104、325–327、334–336 已渲染核對
limitation: CMIS 定義的是模組 optional 管理介面 observable；pre-FEC BER 是解碼器估計，特定 histogram 路徑排除不可修正 frame 的未知 bit errors；FERC 可按 binary frame size／5440 報 RS(544,514) equivalent count，SEWmax 不可同樣縮放。Sampling interval 與 host statistics interval 不同，counter 未規定 saturation，不同長度 sample 也不能無權重平均。跨 lane FEC 還可假設同 data path 各 lane BER 相同或拒絕支援。它不是 CEI-224G 通用 BERT、PCB qualification、直接 post-FEC bit BER 或產品 pass criterion
independence_group: oif-cmis
-->

<!-- research_source
source_id: S18
role: other_primary
source_kind: living_index
publisher: National Institute of Standards and Technology
title: Constant repair rate HPP exponential model
published_at:
captured_at: 2026-08-24
accepted_at: 2026-08-24
status: active
url: https://www.itl.nist.gov/div898/handbook/apr/section4/apr451.htm
locator: §8.4.5.1 Confidence Interval Equation and Zero Fails Case；零事件時一側 MTBF 下限為 T／−ln(alpha)，等價的一側事件率上界為 −ln(alpha)／T，並列 fixed-time repairable system 或失效後替換新單位的 exact 情境
limitation: 這是通用固定率 HPP／exponential 模型，不是 CEI／BER 合格公式；fixed-time repairable system 或失效後替換單位的 non-repairable test 才是文件所列 exact 情境，其他情境可能只是 approximate。本文把 T 類比成預先定義事件的 bit exposure E，另需 Poisson-per-bit、固定 lambda／exponential interarrival 與相依性假設；burst error、共同 clock／power、lane correlation、狀態切換與變動錯誤率都可能使模型失效
independence_group: nist-engineering-statistics
-->

<!-- research_source
source_id: S19
role: standard
source_kind: document
publisher: OIF
title: 448G, 224G Common Electrical I/O (CEI) Interoperability Demo - OFC 2026
published_at: 2026-03-17
captured_at: 2026-08-24
accepted_at: 2026-08-24
status: active
url: https://www.oiforum.com/wp-content/uploads/CEI-Rolling-Deck.pdf
locator: PDF file p.3 的 OIF CEI-224G Project Status 仍把 MR／LR draft specifications 標成 OIF member review，並對 XSR／VSR／MR／LR 重複 1e-15 or lower（FEC is allowed），但該欄沒有標 metric 或 measurement plane；file p.17 的 CEI-224G-Linear／EEI-224G-RTLR demo 使用 PRBS13Q PAM4 212 Gbps、BERT，並定性寫 sufficient BER for the link to close effectively。published_at 取 OIF 官方 OFC 2026 展示首日 2026-03-17；原檔 SHA-256 3f88266a02787436cc2ac9c00148a7670c3cce7dcfe988e95d6d5bb9bbe2250b，引用頁與相鄰 file pp.2–4、16–18 已渲染核對
limitation: Project Status 的 1e-15 or lower 是未標 metric、pre／post-FEC 或 measurement plane 的 threshold／target-style wording，不是可重算量測值；sufficient BER 是定性 demo outcome，沒有 BER 數字、錯誤事件、有效分母、測試時間、confidence 或 pass threshold。Demo 的 multi-vendor 拓撲不能替同板材料病歷、正式 IA、量產資格、可靠度或公司財務背書
independence_group: oif-ofc2026-cei-demo
-->

<!-- research_claim
claim_id: C1
label: verified
status: active
claim: IPC TM-650 將材料 Dk／Df 與成板高頻損耗列成不同方法：2.5.5.15 使用 SPDR 求 Dk／Df，2.5.5.14 則用頻域方法量測 printed board 的高頻訊號損耗與傳播；同一索引還列出 stripline、TDR 與其他 Dk／Df 方法
supporting_source_ids: S1
contrary_source_ids:
as_of: 2026-08-12
basis: S1 Electrical Test Methods 列表直接列出各方法編號、測量對象、方法名稱與版本月份
boundary: 方法清單不表示不同方法的數字可直接互換，也不證明任何 224G 材料、板或系統通過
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
claim: 一份 2022 IEEE 802.3 task-force contribution 在 standard PCIe AIC stackup 上具名 M7N 材料，列出 56 GHz 下 regular stripline 2.8 dB/in、skip-layer stripline 1.9 dB/in，並建議 224G PAM4 設計的 via stub 小於 8 mil
supporting_source_ids: S3
contrary_source_ids:
as_of: 2022-03-17
basis: S3 PDF pp.21–23 直接列出 stackup、材料、兩種 routing loss 及 via stub 建議
boundary: 這是一個設計研究配置與 task-force contribution，沒有統計樣本或 SE，也不是最終標準、同板實測 BER、量產規格或任何材料商的普遍成績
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
claim: OIF OFC 2024 的 CEI-224G-VSR 展示把 Cadence test silicon、Wilder／MultiLane ISI loss channel board 與 Keysight BERT 放在同一配置，讓 PRBS31Q PAM4 212.5 Gbps 訊號通過 56 GHz 時 die-to-die insertion loss 32 dB 的板路並量測 BER
supporting_source_ids: S4
contrary_source_ids:
as_of: 2024-03-26
basis: S4 PDF pp.8–9 的拓撲圖與文字直接列出參與元件、圖樣、速率、loss 與 BER measurement
boundary: 這是一組 demo 拓撲；未公布 laminate、Dk／Df 方法、玻纖、銅箔、stackup、總位元分母與長期環境結果，不能反推單一材料或量產良率
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C4
label: inference
status: active
claim: 對本輪公開來源而言，224G PCB 至少要分成材料數字、測法、reference stackup、coupon／板級不連續點、完整通道 loss budget、BER／FEC，以及跨廠量產與公司歸因七關；通過任一關都不能替下一關背書，因為 IPC、IEEE 與 OIF 分別公開了不同相鄰關卡，卻沒有一條來源完成同板全鏈
supporting_source_ids: S1,S3,S4,S5,S7,S8,S9
contrary_source_ids:
as_of: 2026-08-12
basis: S1 分開材料與成板測法，S3 把材料、stackup、trace 與 via 放在設計研究中，S4 把 loss board 與 BER 放在展示中，S5／S7 縮窄標準與互通成熟度，S8／S9 顯示公司 roadmap 與 QPL 又是不同證據時鐘
boundary: 這是對已審閱來源集合的責任分層，不宣稱窮盡全球所有私有 qualification，也不推導材料升級幅度、供應商勝負、價格、份額、收入、股價或市場是否反映
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C5
label: verified
status: active
claim: 截至 2026-08-12，IPC-4103C、IPC-4414 與 IPC-4562C 仍列 working draft；OIF CEI-224G MR／LR 仍以 project 形式描述 reach objective；IEEE P802.3dj D3.2 正在第二次 Standards Association recirculation ballot，預定 2026-08-15 AOE 結束
supporting_source_ids: S2,S5,S6
contrary_source_ids:
as_of: 2026-08-12
basis: 三個標準組織的現行 status、current work 與 ballot 頁直接列出草案／project／ballot 狀態與日期
boundary: 進入後段 ballot 不等於內容不再修改、正式發布或產品自動符合；working draft 也不能用來宣稱公司已完成新版本認證
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C6
label: verified
status: active
claim: Ethernet Alliance 對 2025 首場 224G-focused HSN plugfest 的公開摘要稱所有互通組合約有 90% 成功建立連線，同時指出約 10% 的失敗、ILT 僅少量實作且仍有未測區域
supporting_source_ids: S7
contrary_source_ids:
as_of: 2026-03-31
basis: S7 224G plugfest lessons 段落直接提供約略結果與未完成項目
boundary: 來源未揭露組合總數 N、逐配置結果或統計不確定度，故本文不計 SE、不比較公司，也不把 link establishment 改寫成 BER、量產良率或生態系完成率
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C7
label: verified
status: active
claim: Panasonic Industry 於 2025-01-15 以 MEGTRON 9 表示其高速低損耗 laminate 已準備面對 224 Gbps，並邀請 DesignCon 參觀者討論該材料如何適用未來設計
supporting_source_ids: S8
contrary_source_ids:
as_of: 2025-01-15
basis: S8 標題、日期與正文直接支持公司 224 Gbps readiness／future design 的精確主張
boundary: 公司活動頁不是同板 Dk／Df-to-BER、multi-source qualification、具名客戶、量產分母、份額、價格或財務證據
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
claim: 截至 2026-08-12，IPC-4103 QPL 對 Taiwan Union Technology Corp 列出 TU-1300N 與 TU-1300E 兩個 IPC-4103/17 基材料號，listing date 為 2022-08-30、expiration date 為 2027-08-30
supporting_source_ids: S9
contrary_source_ids:
as_of: 2026-08-12
basis: S9 同一 QPL 表列直接提供公司、兩個料號、slash sheet 與日期
boundary: 兩個列項是完整頁面列示、不是抽樣；IPC-4103/17 資格不等於在製 IPC-4103C、224G reference stackup、整板 BER、具名客戶量產、訂單或收入
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C9
label: unverified
status: active
claim: 有一塊可公開重算的 224G reference board，同時揭露 laminate 料號、Dk／Df 測法與頻率、樹脂／玻纖、銅箔粗糙度、完整 stackup、coupon S 參數、via／connector、COM、FEC 前後 BER 與 multi-vendor 重現結果
supporting_source_ids:
contrary_source_ids:
as_of: 2026-08-12
basis: S3 完成材料／stackup／trace／via 的部分鏈但沒有同板 BER；S4 完成 loss board／BER 的部分鏈但沒有材料與 stackup；其餘來源也未補齊同一 board identity
boundary: 本輪未找到不等於全球不存在；在可重算資料出現前，不把不同板、不同年份或不同測法的數字拼成同板結果
verification_needed: 系統商或標準組織發布固定 board ID、材料與製程 manifest、原始 S-parameter／COM 檔、BERT 配置、總位元數、錯誤數、FEC、環境條件與至少兩個獨立組合的重現資料
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C10
label: unverified
status: active
claim: universe 內任何 CCL、玻纖、銅箔或 PCB 公司已由 224G board qualification 取得可辨識料號採用、量產份額、ASP、訂單、收入或毛利
supporting_source_ids:
contrary_source_ids:
as_of: 2026-08-12
basis: S9 只支持台燿兩個 IPC-4103/17 QPL 料號；IPC、IEEE、OIF、Panasonic 與台燿產品頁沒有完成同一 224G board、客戶、量產與財務的雙向核對
boundary: 一般高速材料能力、400G 產品分類、QPL、roadmap、demo 或產業需求只形成搜尋入口，不構成 224G 受惠事實
verification_needed: 具名平台或客戶與台灣公司同時對上相同料號、reference stackup、224G channel／BER qualification、量產板分母、出貨期間、單價及可辨識收入或毛利
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C11
label: verified
status: active
claim: NIST 對 dB 的定義把波幅類量寫成 20 lg(F／F0) dB、功率類量寫成 10 lg(P／P0) dB，並要求報告 logarithmic level 時交代 quantity nature 與 reference level
supporting_source_ids: S14
contrary_source_ids:
as_of: 2026-08-14
basis: S14 §8.7 直接列出 field quantity、power quantity、bel／decibel 公式與 reference level 報告規則
boundary: 這只定義 dB 的數學與表達，不替任何 224G S-parameter 選擇 port、mixed mode、頻率、reference plane、fixture removal 或 pass threshold
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C12
label: verified
status: active
claim: Keysight 的量測文件把 calibration、gating、port extension 與 de-embedding 分成不同操作：fixture／probe 會加入 loss 與 discontinuity；port extension 假設 fixture 是理想傳輸線，de-embedding 則需用準確線性模型或實測 fixture S 參數移除其 loss、phase shift 與 mismatch
supporting_source_ids: S15
contrary_source_ids:
as_of: 2026-08-14
basis: S15 的 opening、Gating、Port Rotation／Extension 與 De-embedding 段落直接列出各方法用途、假設與資料需求
boundary: 儀器方法文件不證明任一公開 224G demo 已採某方法或去嵌入正確，也不替 board、material、SerDes、BER、客戶 qualification 或財務背書
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C13
label: inference
status: active
claim: 每筆 224G PCB dB 證據應保存 quantity／sign、S-parameter 與 mixed-mode direction、frequency sweep、reference impedance、measurement／device planes、fixture-removal method／model、segment identity／length normalization，以及 raw complex data／重複量測與不確定度；缺任一欄都不能把不同報告的 dB 直接相加、相減或排名
supporting_source_ids: S1,S3,S4,S13,S14,S15
contrary_source_ids:
as_of: 2026-08-14
basis: S1 分開材料與成板 loss 方法，S3／S4 的 dB 位於不同 board 與目的，S13 保存 channel／tool data 入口，S14 要求 quantity／reference 明確，S15 顯示 reference plane 與 fixture-removal 操作會改變所報 DUT 範圍；合併形成本文的 dB 參考面護照
boundary: 護照是研究中心的可比性框架，不是 IPC／IEEE／OIF 新增的共同表單；本輪沒有同一 board 的 raw／de-embedded pair、方法間偏差分布或供應商比較樣本
verification_needed: 同一 224G board 公開 calibrated raw S-parameters、fixture model／measurement、gating／port-extension／de-embedding settings、reference planes、重複量測、不確定度、COM 與 BER，讓獨立 reviewer 可重建每一步
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C14
label: inference
status: active
claim: 若把 OIF demo 公開的 56 GHz die-to-die insertion loss 32 dB 依標準傳輸係數記成 -32 dB，則 transmitted／incident wave amplitude ratio 為 10^(-32／20)=0.0251188643150958；只在 matched power-wave 條件下，其平方對應 power ratio 10^(-32／10)=0.000630957344480193，即 0.0630957344480193%，而不是 32%
supporting_source_ids: S4,S14
contrary_source_ids:
as_of: 2026-08-14
basis: S4 提供 32 dB at 56 GHz 的具名 demo quantity；依 S14 的 20 lg amplitude／10 lg power 定義，以 Python Decimal 50 位精度與獨立 awk 路徑重算，兩路分別一致到顯示精度
boundary: 這是 N=1 個既有 demo dB 值的條件式確定性單位展開，沒有 sampling SE／t；它不是 PCB efficiency、熱耗散比例、寬頻資料能量、BER、材料貢獻、另一配置比較或公司財務證據，且公開來源沒有足夠欄位重建完整 fixture／reference-plane 處理
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C15
label: verified
status: active
claim: OIF 2025 market-focus 比較頁明標 CEI-224G-LR 的 Pre-FEC BER target 為 1e-4；OIF 2024 New Project Starts 與 2026 Project Status 都只寫 1e-15 or lower 且 FEC is allowed，其中 2026 頁面未標 metric 或 measurement plane。兩年的 demo 頁又只說有 BER measurement 或 sufficient BER，未公布可重算的 BER 數值、錯誤事件與有效位元分母，因此兩個數字是不同脈絡的 target／target-style wording，不是可比較結果
supporting_source_ids: S4,S16,S19
contrary_source_ids:
as_of: 2026-08-24
basis: S16 PDF file p.6 直接把 1e-4 放在 Pre-FEC BER target 列；S4 file pp.8–9 與 S19 file pp.3、17 的 1e-15 or lower／BER measurement／sufficient BER 均未提供可重算的 BER 數值、pre／post-FEC、counter 與 exposure
boundary: 三份 OIF 簡報分屬不同年份與目的，不是同一 DUT、board、reach、FEC、量測層或試驗；S19 的 1e-15 頁甚至沒有標 metric 或 plane。不得把 target-style wording 或定性 outcome 當成數值 result、相除成 10^11 倍改善，也不能歸因材料、PCB 或公司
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
claim: CMIS 5.3 把 optional pre-FEC BER、FERC 與 SEWmax 分開：pre-FEC BER 是解碼器估計修正錯誤位元除以同期接收位元，FERC 是 sampling interval 內不可修正 FEC frame 的 RS(544,514) equivalent count，SEWmax 是單一 frame 的最高可修正 symbol／bit error weight
supporting_source_ids: S17
contrary_source_ids:
as_of: 2024-09-04
basis: S17 file pp.97–98 與 §7.1.5.1 定義 optional VDM、兩種 interval 及三個 sampled observable；file pp.326、335 再揭露跨 lane 假設與 histogram-derived BER 的排除範圍
boundary: CMIS observable 不等於通用 224G BERT；FERC 可能是依 frame size 縮放的 equivalent count 而不是 physical-frame count，更不是 post-FEC bit BER；SEWmax 不可同樣縮放。Sampling interval 由供應商定義且實際長度可變，無權重平均、counter saturation、跨 lane 與 uncorrectable-frame unknown bits 都可能影響可比性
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
claim: NIST 的固定率 HPP／exponential 模型在零事件時給出一側 MTBF 下限 T／−ln(alpha)；取倒數後，一側事件率上界為 −ln(alpha)／T
supporting_source_ids: S18
contrary_source_ids:
as_of: 2026-08-24
basis: S18 §8.4.5.1 Zero Fails Case 直接給公式、confidence 解讀與 exact／approximate 適用情境
boundary: 這是通用模型，不是 OIF／CMIS 的 BER pass rule；套到 bit exposure 前要預先固定事件層與有效分母，並檢查固定率、獨立增量、burst 與共同原因相依性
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
claim: 224G 證據應把 link-up、pre-FEC BER、corrected activity／SEWmax、FERC、直接 post-FEC BER、recovery／application outcome 與 zero-event confidence 分成七張成績單，再以同一 DUT、FEC、counter 與有效暴露護照串接
supporting_source_ids: S4,S7,S16,S17,S18,S19
contrary_source_ids:
as_of: 2026-08-24
basis: S7 證明 link establishment 是獨立結果且 N 未揭露；S16 固定 pre-FEC target；S17 分開三種 FEC observable；S4／S19 顯示 FEC allowed、BER measurement 或 sufficient BER 卻未公開層與分母；S18 提供零事件模型邊界，本文據此整合七層與十欄護照
boundary: 七張成績單與十欄護照是研究中心的查核框架，不是 OIF、CMIS、Ethernet Alliance 或 NIST 的共同表單；本輪沒有同一 224G PCB 公開完整七層、材料病歷、客戶資格與財務共同鍵
verification_needed: 同一 DUT／board revision 固定 topology、link state、rate、lane、direction、pattern、環境、FEC／decoder、counter 語意、有效 exposure、獨立單位、排除時段與所有七層結果
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

<!-- research_claim
claim_id: C19
label: inference
status: active
claim: 若零事件且採固定率 HPP 模型，E=10^15 valid bits 的 95% 一側錯誤率上界為 2.995732273553991×10^-15；欲使上界不高於 10^-15，至少需 2.995732273553991×10^15 valid bits，若儀器真的連續以 212.5 Gb/s 累積有效位元，理想下約 3.91598990007 小時
supporting_source_ids: S4,S18
contrary_source_ids:
as_of: 2026-08-24
basis: 依 S18 的 −ln(alpha)／E，固定 alpha=0.05、E=10^15、target=10^-15 與 S4 的 212.5 Gbps；系統 Python 3.11.11 Decimal 50 位與獨立 awk log 路徑重算，在顯示精度內一致
boundary: 這是 N=1 個假想配置的確定性算術，不是產品、board、lane 或 run 樣本，沒有 sampling SE／t；牆上時間與標稱線速只有在儀器 valid-bit counter 沒有排除 retrain、idle、downshift 或 invalid interval 時才可作分母，且 burst／共同原因會破壞固定率模型
verification_needed:
correction_kind:
corrects_claim_id:
corrected_by_claim_id:
resolution:
-->

## 先用七關看懂：一個「低損耗」標籤還缺什麼

| 本文七關 | 這一關真正要證明 | 本輪可確認到哪裡 | 下一份證據 | 不能外推 |
|---|---|---|---|---|
| 1. 材料身分 | 料號、樹脂系統、玻纖、銅箔與版本可辨認 | Panasonic 具名 MEGTRON 9；IPC QPL 具名台燿 TU-1300N／E | 同一 reference board 的完整 material manifest | 產品名或 QPL 不等於 224G 整板合格 |
| 2. 測法對齊 | Dk／Df 的試片、頻率、方向、溫濕度與計算方式相同或可換算 | IPC 分別列出 SPDR、stripline 與其他 Dk／Df 方法 | 料號的原始量測條件、重複測量與不確定度 | 只看一個 Df 小數不能跨產品排名 |
| 3. reference stackup | 層數、介質厚度、樹脂／玻纖比例、銅面與線路幾何固定 | IEEE contribution 具名 M7N 與 standard PCIe AIC stackup | 可製造的 Gerber／stackup、材料 lot 與 coupon 對照 | 同材料換疊構仍可能得到不同通道 |
| 4. coupon 與板級不連續點 | 走線、BGA breakout、via、connector 的 S 參數與參考平面可重算 | IEEE 有 trace／via 設計；OIF 有 ISI loss board | 同板原始 S 參數、去嵌入方法與製程 lot | 直線 coupon 合格不能替正式板所有路徑背書 |
| 5. 完整通道 loss budget | package、PCB、via、connector、cable 在同一參考平面閉合 | OIF 公布部分 die-to-die loss；IEEE 提供 COM reference model 研究 | package-to-package channel manifest 與 COM input／output | 一個 dB 數字不表示損耗來自哪個元件 |
| 6. BER 與 FEC | 收發器、圖樣、總位元、錯誤數、FEC 前後、環境與門檻完整 | OIF 展示有 BERT／BER measurement；未公布完整分母 | 原始 error counter、測試時間、FEC 與環境條件 | 建立連線、眼圖或 FEC 後 pass 不等於 raw BER 相同 |
| 7. 跨廠量產與公司歸因 | 多個組合、量產 lot、客戶 qualification、出貨與財務可雙向核對 | Plugfest 有廣泛組合但 N 未揭露；台燿只有相鄰 QPL 證據 | 至少兩組獨立硬體、量產板與買賣雙方文件 | 展示、roadmap 或 QPL 不等於份額、價格、收入與獲利 |

七關不是固定要依序排隊的專案流程：板廠可能在標準定稿前先做客戶板，收發器也可能用更強等化
補償既有通道。這個框架只要求每一關各有自己的證據，不讓一張證書跨級使用。

## 為什麼同一材料會出現不同 Dk／Df

Dk／Df 不是貼在材料上的永恆常數。實際量測至少要回答五件事：

| 問題 | 會改變什麼 | 讀者要保存的欄位 |
|---|---|---|
| 用什麼試片與場型？ | 電場落在樹脂、玻纖與空氣的比例不同 | SPDR、stripline 或其他方法，以及試片厚度與方向 |
| 在什麼頻率量？ | 材料與導體損耗都可能隨頻率改變 | 完整頻率點或掃頻範圍，不只一個代表值 |
| 銅還在不在試片上？ | 銅粗糙度與導體損耗可能混入有效 Dk／Df | 銅箔型態、粗糙度、蝕刻與去嵌入方法 |
| 玻纖與樹脂比例為何？ | 局部有效 Dk、阻抗與差分 skew 會改變 | 玻纖 style、樹脂含量、壓合後厚度與走線位置 |
| 在什麼環境與製程後量？ | 溫度、濕度、壓合與回焊可能改變實際電性 | 材料 lot、製程條件、溫濕度、重複次數與量測不確定度 |

IPC 同時維護材料 Dk／Df 與成板 loss 方法，正是因為兩者回答不同問題。研究中心不把不同測法的
數字塞進同一排行榜；若來源沒有完整條件，就只保存為供應商自述，不做小數點勝負。

## 三組公開證據，為何還拼不成「同一塊板」

| 公開證據 | 材料料號 | stackup／走線 | via／connector | loss | BER | 還缺什麼 |
|---|---|---|---|---|---|---|
| IEEE 2022 PCB contribution | 有，M7N | 有，standard PCIe AIC 與 regular／skip-layer | 有 via stub 與 package-PCB co-modeling；connector 未完整 | 有 56 GHz trace loss | 無同板 BER | Dk／Df 測法、玻纖、銅箔、完整連接器與 BERT 結果 |
| OIF OFC 2024 VSR demo | 未公開 | 只公開 ISI loss channel board 名稱 | 拓撲為 chip-to-module；材料與完整幾何未公開 | 有 32 dB die-to-die at 56 GHz | 有 BER measurement，但總位元分母未公開 | laminate、stackup、coupon、製程 lot、原始 BER 與環境 |
| IPC-4103 QPL | 有，台燿 TU-1300N／E | 無特定 224G board | 無 | 無同板 loss | 無 | reference board、通道與客戶量產資格 |

這張表的結論不是「資料不存在」，而是**本輪公開資料的 board identity 無法對齊**。研究者不能把
IEEE 的 M7N 板、OIF 的 ISI 板與 IPC 的台燿 QPL 料號當成同一塊板，再拼出一條看似完整的證據鏈。

## loss budget 不是把幾個 dB 隨手相加

概念上，完整電氣通道可拆成：

`封裝 → BGA breakout → PCB 走線 → via → connector／cable → PCB 走線 → 封裝`

工程模型常把各段損耗放進共同參考平面，但實際相加前要先確認：

1. 各 S 參數是否使用相同頻率網格、阻抗與端口定義。
2. 測試治具、探針與連接器是否已用一致方法去嵌入。
3. return loss、crosstalk、mode conversion 與 timing skew 是否也在模型內，而不只看 insertion loss。
4. package、PCB 與 connector 的界面是否重複計算或留下缺口。
5. COM 使用的 transmitter、receiver、equalization、noise 與 FEC 假設是否符合實際矽晶片。

IEEE contribution 的兩條走線 loss 是一組特定設計比較，OIF 的 32 dB 是另一組 die-to-die demo。
它們的參考平面、材料與目的不同，不能拿來相減後宣稱某一材料節省了多少 dB。

## 32 dB 不是 32%：先建立 dB 與參考面護照

同樣寫「插入損耗 32 dB」，可能是在 connector 外側量完整 link，也可能已把 probe、launch、
fixture 或 package 移除；可能指單端 S21，也可能指差分 SDD21；可能是 56 GHz 的單一點，
也可能是整段頻率 sweep 或每 inch 的線性擬合。數字相同，不代表量到同一段路。

### 八欄 dB 護照

| dB 護照欄位 | 每筆結果至少要寫什麼 | 缺少時會誤讀成什麼 |
|---|---|---|
| 1. Quantity 與正負號 | 正值 insertion loss 32 dB，或傳輸係數 `SDD21 = -32 dB`；不能混寫成單純 `32 dB` | 把 loss 和 gain／傳輸係數方向顛倒，甚至誤讀為 32% |
| 2. Port、mode 與方向 | S21、SDD21、SCD21 等；port 1／2 對應哪個物理端，single-ended／differential 如何轉換 | 把差分傳輸、mode conversion、return loss 與串擾當成同一數字 |
| 3. Frequency contract | 單點 56 GHz、完整 sweep 起訖、frequency grid、IF bandwidth 與平滑／擬合 | 用低頻或單點結果替整個 224G 頻帶背書 |
| 4. Reference impedance | 每個 port 的阻抗、renormalization 與 mixed-mode convention | 同一 raw network 在不同正規化下被誤當成材料或製程差異 |
| 5. Measurement／device planes | 儀器校正在哪裡、想報告的 DUT 兩端在哪裡、package／connector／launch 是否包含 | 把 probe-to-probe、die-to-die、package-to-package 與 trace-only 混在一起 |
| 6. Fixture-removal chain | calibration、gating window、port extension assumptions、fixture model／S-parameter file、de-embedding software／version | 把數學移除的路徑當成從未存在，或把模型誤差歸給 DUT |
| 7. Segment 與長度 | board ID、route、coupon、via／connector、實際長度；是 total dB、dB/in 還是兩長度差分 | 把完整通道 loss 和單位長度 trace loss直接相加、相減或排名 |
| 8. Raw data 與量測品質 | complex S-parameters、原始與處理後 pair、repeat count、校正狀態、不確定度與異常處理 | 只剩一張曲線截圖，無法重跑、檢查去嵌入或估計量測變異 |

NIST 要求 dB 報告先說明 quantity nature 與 reference level；對高速板路，這個要求還要延伸到
port、mode、frequency 與物理 reference plane。研究中心不以 `dB` 這個共同單位替不同量測
自動建立可比性。[S14]

### 校正、時間閘門、port extension 與去嵌入不是同一個按鈕

| 操作 | 它做什麼 | 它需要／假設什麼 | 不能替代什麼 |
|---|---|---|---|
| Calibration | 修正儀器、線纜與已知 standards，把可量測平面固定下來 | 可追溯的 calibration standards、頻率與 port 設定 | 不能自動移除 calibration plane 後方的 PCB launch／fixture |
| Gating | 在時域選一段不連續點並數學移除或替換，再看頻域 S 參數改變 | 明示 time window、電氣延遲、替換方式及 before／after data | 不能把複雜 fixture 無條件變成理想線，也不能隱藏被裁掉的物理問題 |
| Port extension | 把 measurement plane 延伸到 DUT 端 | fixture 近似 flat magnitude、linear phase、constant impedance 的理想傳輸線 | 不能處理所有 mismatch、frequency-dependent loss 與 mode conversion |
| De-embedding | 用模型或實測 fixture S 參數，從 fixture＋DUT 總結果移除 fixture 的 loss、phase 與 mismatch | 準確 fixture model／measurement、正確方向、port／mode 與穩定數學處理 | 不能讓錯誤模型變正確，也不能替代 raw data、repeatability 與 uncertainty |

Keysight 把這四種操作明確分開，並提醒 probe／fixture 本身會加入 loss 與 discontinuity。
因此一張 `de-embedded` 曲線必須附上「移除了什麼、用哪一份模型、平面從哪裡移到哪裡」；
只保存處理後圖片，不能讓另一位 reviewer 判斷改善來自 DUT 還是 fixture model。[S15]

### 把 OIF 的 32 dB 展開一次，但不把它改寫成效率

OIF 的 2024 VSR demo 公開一個 `32 dB die-to-die insertion loss at 56 GHz` 配置。[S4]
若只為教學，把正值 loss 改寫成傳輸係數 `-32 dB`，依 NIST 的對數定義可得：

- transmitted／incident wave amplitude ratio：`10^(-32/20) = 0.0251188643150958`。
- 只有在 matched power-wave 條件下，power ratio 才可寫成其平方：`10^(-32/10) = 0.000630957344480193 = 0.0630957344480193%`。

這不表示「有 99.9369% 的資料消失」或全部變成 PCB 熱。S 參數是在特定頻率、port、阻抗與
reference plane 下的線性傳輸比；反射、mode conversion、等化、寬頻波形、FEC 與接收判定
仍在別的帳。32 dB 也不是 32%，因為 dB 是對數比值。

樣本與誤差邊界：這是 **N=1 個既有 demo dB 值**的確定性條件換算，沒有 sampling SE／t。
Python Decimal 50 位精度重算的 wave ratio 為
`0.025118864315095801110850320677993273941585181007825`、matched power ratio 為
`0.00063095734448019324943436013662234386467294525718823`；獨立 awk 路徑分別為
`0.025118864315096` 與 `0.000630957344480`。兩路一致只證明代數，沒有補齊 OIF 未公開的
fixture model、完整 frequency data、BER 分母或材料病歷。

### 多空小作文必須先固定同一個 plane

| 敘事 | 合理假說 | 必須再看到的共同證據 | 什麼會讓敘事失效 |
|---|---|---|---|
| 偏多：高頻量測與低損耗內容增加 | 224G loss budget 變緊，可能增加高階 CCL／銅箔／玻纖、coupon、VNA／BERT 與去嵌入驗證的技術與工時需求 | 同一 board／route 的 raw＋de-embedded data、fixture chain、材料 A／B、COM／BER、量產 lot、工具／材料用量、價格與財務分母 | 只有 dB headline 或儀器處理後曲線，沒有新增材料內容、測試工時、qualification、出貨或毛利 |
| 偏空：看似改善只是邊界或架構轉移 | 平面、fixture、長度正規化、SerDes 等化、較短 electrical reach 或光學化，可能吸收板材升級需求 | 同一 DUT 在固定 planes、同一 Tx／Rx 與同一 fixture model 下的 before／after，以及實際 BOM／reach 變化 | 拿不同 board、不同 planes 或 total dB 對 dB/in 比較，卻把差額全歸因材料 |
| 共同底線 | dB 可比性與公司獲利是兩個問題 | 量測護照、客戶 pass、具名料號、量產板分母、出貨期間與公司財務雙向核對 | 用單一 32 dB、QPL 或 roadmap 直接替代 224G design win、份額與收入 |

本輪只有 OIF demo、NIST 單位定義與 Keysight 方法文件三條定向消息鏈（N=3），不是 board、
材料 lot、產品、客戶、供應商或台灣 121 檔樣本；沒有同板 A／B effect size，也沒有可估的
sampling SE／t。因此這張護照只改善閱讀與查證，不形成公司排名或投資動作。

## 為什麼 Df 不能直接換算 BER

BER 是整條收發系統的結果，不是材料的單變數函數。即使材料與走線完全不變，下列項目仍可讓
BER 改變：

- 發射端輸出振幅、jitter 與預加重。
- 接收端類比前端、時鐘恢復與等化能力。
- 鄰近通道的串擾、電源雜訊與溫度。
- PRBS 圖樣、資料率、lane 數、測試期間與錯誤判定。
- FEC 類型、interleaving、pre-FEC 與 post-FEC 的計算位置。
- 連線訓練是否能依每條通道調整參數，以及失敗時是否降速或重試。

因此最有用的資料不是「材料通過 BER」，而是固定同一 board ID 與同一收發器後，逐步替換材料、
銅箔或 stackup，保存原始 S 參數、COM 與 BER。若沒有這種受控對照，就只能說某個完整配置通過，
不能把結果全歸功於材料。

## 連得上，不等於錯得少：把 link-up、FEC 前後與「零錯誤」拆成七張成績單

**Link-up 只證明兩端完成這次連線。** Pre-FEC 看解碼前的錯誤負擔，corrected activity 看
FEC 做了多少工作；FERC、直接 post-FEC BER、recovery 與 application outcome 又是後面的不同層。
即使最後寫著「zero error」，仍要問零的是哪種事件、儀器真正數了多少有效分母。

**第一個退件邊界：任何 224G 結果若沒有同時標明量測層、事件分子與儀器實計的有效分母，
第一關就退件，不得稱為 BER 證據。** 只寫 link-up 或 zero error，也不得推論材料、整板
qualification、量產良率或公司受惠。

| 七張成績單 | 事件分子 | 有效分母 | 可以回答 | 不能回答 |
|---|---|---|---|---|
| 1. Link-up | 成功建立連線的組合 | 實際嘗試組合 | 這批組合能否開始傳輸 | BER、量產良率、長時間穩定度 |
| 2. Pre-FEC BER | 解碼前錯誤位元，或解碼器估計修正的位元 | 同期收到的有效位元 | FEC 前的錯誤負擔 | 解碼後還剩多少錯誤 |
| 3. Corrected activity／SEWmax | corrected bit／symbol，或最壞 frame 的可修正 symbol 數 | bit、frame 或 sampling interval | 解碼器工作量與最壞可修正 frame | 沒分母時不能稱 rate；SEWmax 也不是平均 BER |
| 4. FERC | 不可修正 FEC frame 的 reported RS-equivalent count | actual sampling interval 或已解碼 frame | 指定換算口徑的 decoder frame failure count／rate | physical-frame count、post-FEC bit BER |
| 5. Direct post-FEC BER | 解碼後仍殘留的 bad bit | 解碼後有效位元 | 指定位置的殘餘 bit error rate | 不能由 FERC 無條件換算 |
| 6. Recovery／application | retrain、link-down、replay、timeout 或 data mismatch | transition、active time、transaction 或 job | 錯誤是否影響服務與答案 | 不能倒推材料是根因 |
| 7. Zero-event bound | 零個預先定義事件 | 儀器實計 valid exposure `E` | 模型條件下仍可能成立的一側率上界 | 真實錯誤率等於零 |

### 同為 224G，10^-4 與 10^-15 可能不是同一題

OIF 2025 market-focus 表在 CEI-224G-LR 欄明寫 `Pre-FEC BER target 1e-4`；OIF 2024 的
New Project Starts／拓撲條帶與最新的 OIF OFC 2026 Project Status 都寫
`1e-15 or lower (FEC is allowed)`；2026 頁面甚至沒有標 metric 或 measurement plane，只能保守
視為 threshold／target-style wording。2024 demo 頁只補充有 BER measurement；2026 的
212 Gbps Linear demo 則定性寫 BERT 顯示「足以讓 link 有效閉合的 BER」。兩者都沒有公布
可重算的 BER 數值、pre／post-FEC、錯誤事件或有效位元分母。**`1e-4` 與 `1e-15` 是不同脈絡的
target／target-style wording，不是兩次實測結果；`sufficient BER` 是定性 outcome，不是數值結果。**
兩個數字不能相除後宣稱錯誤率改善 `10^11` 倍，也不能把差額歸功於材料或 PCB。

CMIS 5.3 進一步示範為何要先看名稱後面的定義。它把 optional pre-FEC BER、FERC 與 SEWmax
分列；FERC 可是 sampling interval 內不可修正 FEC frame 的 RS-equivalent count，**不是原始
physical-frame 數，也不是 post-FEC bit BER**。同一
規格還把 vendor-defined sampling interval 與 host-defined statistics interval 分開，沒有規定所有
counter 都會 saturation；跨 lane 與 histogram-derived BER 另有假設或排除。兩個看似相同的
counter 仍要先對齊支援範圍、時間窗、unit、equivalent scaling、reset、overflow 與 aggregation；
不同長度的 sample 也不能直接做無權重平均。

### 十欄 BER 暴露護照

| 護照欄位 | 至少要保存什麼 | 缺少時先拒絕什麼 |
|---|---|---|
| 1. DUT 與版本 | device、board ID、revision、part／lot | 不比較不同硬體 |
| 2. 拓撲與參考平面 | reach、connector、cable、reference planes | 不把局部路徑當整條 link |
| 3. Link state | 實際 rate、lane、direction、training／downshift 狀態 | 不用標稱線速替真實狀態 |
| 4. 圖樣與環境 | PRBS／workload、溫度、供電、干擾條件 | 不比較不同壓力題目 |
| 5. FEC 合約 | scheme、codeword、interleaving、decoder location | 不混 pre／post-FEC |
| 6. 量測層與事件 | link、bit、symbol、frame、retrain、transaction 或 job | 不讓同名 error 跨層互換 |
| 7. 分子與 counter | unit、reset、overflow、lane aggregation、raw count | 不把累積值當 rate |
| 8. 有效分母 | instrument-counted valid bits／frames／intervals 與 window | 不用牆上時間直接代替 exposure |
| 9. 獨立單位與相依性 | board、lane、lot、run、共同 clock／power | 不把相關重跑當獨立樣本 |
| 10. 結果與模型 | pass／fail、排除時段、alpha、模型、recovery／application outcome | 不把零事件當零風險 |

### 零次不是零率：先算單側上界

若先把事件層與有效暴露 `E` 固定，並暫時把 NIST 的固定率 HPP／exponential 時間模型類比成
Poisson-per-bit 模型，零事件的一側事件率上界是 `−ln(alpha)／E`。這不是 NIST 制定的 BER
合格公式；fixed-time repairable system 或失效後替換單位的試驗才是該文件所列 exact 情境，
其他情境可能只是 approximate。取 95% 一側界線時，`alpha=0.05`，分子約為 2.995732。

- `E=10^15` valid bits 且零事件，上界是 `2.995732273553991×10^-15`，不是 0。
- 要讓上界不高於 `10^-15`，至少要有 `2.995732273553991×10^15` valid bits。
- 若儀器真的連續以 212.5 Gb/s 累積這些有效位元，理想下約需 `3.91598990007` 小時。

最後一行不是拿標稱 lane rate 乘牆上時間就成立。Retrain、idle、downshift、counter reset 或 invalid
interval 都可能使有效分母變小；burst error、共同 clock／power 與 lane correlation 也可能破壞
固定 lambda、exponential interarrival 或獨立增量假設。這組計算是 N=1 個假想配置的確定性算術，不是 `10^15` 個獨立產品樣本，沒有可報的
sampling SE／t。

### 多空小作文先共用同一層與同一分母

| 敘事 | 較強版本 | 第一個反證 | 還缺的商業橋 |
|---|---|---|---|
| 偏多 | 更嚴 raw margin、FEC counter 與暴露護照可能增加高階材料、PCB、BERT 與驗證內容 | 固定同一 board／Tx／Rx 後，通道或 BER 沒有可重現差異，或新增工時不形成瓶頸 | 同板材料 A／B、qualification 時間／成本／良率、客戶採用與財務分母 |
| 偏空 | 更強 SerDes、equalization 與 FEC 可能吸收部分 channel 差異 | 固定相同 FEC 與受控環境後，raw margin／pre-FEC 負擔仍穩定指向材料或板路差異 | 實際 BOM、reach、量產 lot、供應商份額與公司收入／毛利 |
| 共同底線 | link-up、pre-FEC、FERC、post-FEC 與 zero-event 只能在同層同分母比較 | 任一結果缺量測層、事件分子或 instrument-counted exposure 即退件 | 技術護照完整仍不等於 material identity、客戶 qualification 或公司受惠 |

本段核對 N=6 份公開文件／頁面，來自 OIF、Ethernet Alliance 與 NIST 三個發布組織；其中四份
OIF 文件不能算四條完全獨立消息鏈。它們不是同一 board、產品或測試 run。本輪文件中，同一
224G PCB 的完整七層、材料病歷、儀器有效暴露、客戶資格與公司財務共同觀測 N=0；因此不新增
metric comparison，不估 link-up 到 BER 的轉換率、產品良率、材料效果、收入或毛利。

## 標準、展示與量產各有自己的時鐘

下表保留8月截點；OIF MR／LR的現行進度請接續本文11/30更新：正式CEI-06.0已核准，
但同板資格與客戶部署仍須另外驗證。[S20]

| 證據時鐘 | 截至 2026-08-12 的公開狀態 | 它能證明什麼 | 它不能證明什麼 |
|---|---|---|---|
| IPC 材料與製程標準 | 4103C、4414、4562C 仍是 working draft | 產業正在定義高速基材、超低 Dk 玻纖與金屬箔規格 | 新版內容已定稿、任何公司已符合或價格必升 |
| IEEE Ethernet amendment | 8 月時為 D3.2 表決，12 月 9 日已核准 802.3dj-2026 [S22][S23] | 核准程序完成 | 全文刊日或任何產品合格 |
| OIF CEI-224G project | MR／LR 等 reach objective 仍在 current work | 可定位不同 reach 與 connector 目標 | 正式 IA、量產板與客戶部署 |
| OIF interoperability demo | 有具名矽晶片、loss board、儀器、速率與 BER measurement | 指定展示配置可以實際運作並量測 | 材料病歷、全市場互通率、長期可靠度或量產 |
| Ethernet Alliance plugfest | 公開摘要稱約 90% link establishment；N 未揭露，ILT 仍少量實作 | 生態系已有廣泛組合，仍能觀察失敗與未測區域 | 可重算成功率不確定度、完整 BER、量產良率或供應商排名 |
| 公司產品與 QPL | Panasonic 有 224G roadmap；台燿有 IPC-4103/17 QPL | 公司具名產品方向與基材資格可定位 | 224G 同板資格、客戶採用、份額、ASP、收入或毛利 |

越接近標準定稿與互通活動，不代表所有公司證據會自動同步。材料、板廠、系統商與客戶可能各自
維護私有 qualification；研究中心只在公開文件能對上同一 board、料號與客戶時升級主張。

## 台燿的 QPL 應該怎麼讀

IPC QPL 對台燿列出 TU-1300N 與 TU-1300E，兩個料號都對應 IPC-4103/17，現行頁面到期日為
2027-08-30。這是**具名、可定位、有效期明確的基材資格證據**，比「公司有高速材料能力」更具體。

但它仍停在七關中的第一至第二關附近：

- QPL 沒有說兩個料號就是 224G reference board 的材料。
- slash sheet 與 QPL 沒有替特定 stackup、via、connector 或完整通道背書。
- QPL 沒有提供 BERT 配置、總傳輸位元、FEC 前後 BER 或 multi-vendor 結果。
- QPL 沒有提供具名客戶、出貨量、價格、份額、收入或毛利。

因此圖譜會建立 `6274 台燿 → IPC-4103 基材資格` 的具名相鄰線，但邊界明寫「不是 224G 系統
資格」。若未來取得同板與客戶證據，再追加新 claim；不回頭改寫今天的 QPL 範圍。

## 用七個欄位建立可重算的 qualification 記錄

| 記錄欄 | 最低必要內容 | 缺少時的風險 |
|---|---|---|
| 1. Board identity | board ID、revision、fab site、lot、日期 | 不同板結果被錯拼在一起 |
| 2. Material manifest | laminate／prepreg 料號、resin、glass style、copper type／roughness | 無法知道 loss 改善來自哪個材料或製程 |
| 3. Stackup geometry | 層序、介質厚度、線寬／線距、參考平面、via／stub、connector | datasheet 無法轉成實際阻抗與通道 |
| 4. Material methods | Dk／Df 方法、頻率、方向、溫濕度、重複次數與不確定度 | 小數看似可比，實際量測條件不同 |
| 5. Channel data | coupon 與完整通道 S 參數、治具、去嵌入、reference plane、COM 版本 | dB 無法閉合，也不能重跑模型 |
| 6. BER contract | Tx／Rx、PRBS、rate、lane、FEC、總位元、錯誤數、時間、環境 | pass／fail 無法比較或重現 |
| 7. Qualification outcome | 測試主體、multi-vendor 組合、量產 lot、客戶簽核、失敗與修正 | 展示被誤讀成量產與公司收入 |

這七欄不是要求公司公開機密配方。材料可以用受控代碼表示，但 board identity、測法、參考平面與
結果分母至少要足以讓獨立 reviewer 確認「比較的是同一題」。

## 誰負責，誰不能替別人背書

| 角色 | 應拿出的證據 | 不能替誰背書 |
|---|---|---|
| 材料供應商 | 料號、Dk／Df 方法與頻率、樹脂／玻纖／銅箔選項、lot 一致性與 QPL | 不能單獨替板廠製程、connector、SerDes 或整板 BER 背書 |
| 玻纖與銅箔供應商 | style／粗糙度、批次、與 CCL 組合後的受控比較 | 不能由單一原料數字推成客戶 stackup 或份額 |
| CCL 廠 | laminate／prepreg 組合、壓合窗口、有效 Dk／Df 與可製造性 | 不能替所有板廠、走線幾何與系統拓撲背書 |
| PCB 廠 | 固定 stackup、coupon、阻抗、S 參數、via／connector 與量產 lot | 不能替收發器、FEC、客戶部署或材料商收入背書 |
| Connector／cable 廠 | 端口、loss／return loss／crosstalk 與機械重複性 | 不能把自己一段通道當成整條 link 結果 |
| SerDes／系統商 | COM 假設、BERT、BER、FEC、link training、環境與整機驗收 | 不能用更強等化反向證明每種材料都合格 |
| 標準組織與 plugfest | 規格、測試程序、參考通道、參與組合與結果邊界 | 不能替私有量產資格、供應商份額或財務背書 |
| 投資研究 | 對齊料號、板、客戶、量產分母與公司財務 | 不能用 roadmap、QPL 或展示補出訂單、ASP、毛利與股價方向 |

## 這篇對公司判斷的用處與界線

這篇把 PCB／CCL 研究從「誰的 Df 更低」改成「哪家公司能提供可重算的同板資格鏈」。真正能讓
公司主張升級的證據，至少要包含：

1. 具名 224G 平台或客戶與固定 board／stackup。
2. 公司具名料號、供應場址與 qualification 範圍。
3. 同板 S 參數、COM 與 FEC 前後 BER，且至少兩個獨立組合重現。
4. 量產 lot、出貨期間與客戶驗收，而非一次 demo 或 sample。
5. 同期間公司總收入分母，以及該料號可辨識的收入、單價、份額或毛利。

目前只有台燿 IPC-4103/17 QPL 形成具名相鄰證據；沒有 224G board identity、客戶與財務閉環。
所以本題適合繼續深研，不構成個股方向、價格、份額、營收、毛利、估值或交易建議。

## 來源與證據邊界

- [IPC TM-650 Test Methods Manual](https://www.ipc.org/test-methods)（材料 Dk／Df 與成板 loss 的不同測法）。
- [IPC Status of Standardization](https://www.ipc.org/Status)（4103C、4414、4562C working draft）。
- [IEEE 224G Package and PCB Investigations](https://www.ieee802.org/3/df/public/22_03/mli_3df_01_220316.pdf)（M7N、trace、via 與 COM 設計研究）。
- [OIF CEI-224G OFC 2024 demo](https://www.oiforum.com/wp-content/uploads/OIF_CEI_Demo_OFC2024_Final.pdf)（ISI loss board、BERT 與 BER measurement）。
- [OIF Current Work](https://www.oiforum.com/technical-work/current-work/)（MR／LR reach objective 與 project 狀態）。
- [IEEE 802.3 ballot announcements](https://www.ieee802.org/3/ballots/announce.html)（P802.3dj D3.2 ballot 狀態）。
- [Ethernet Alliance 2025 HSN plugfest lessons](https://ethernetalliance.org/blog/2026/03/31/from-plugfest-to-progress-key-lessons-from-the-2025-hsn-plugfest/)（link establishment 與未測邊界；N 未揭露）。
- [Panasonic MEGTRON 9 224 Gbps event page](https://na.industrial.panasonic.com/whats-new/panasonic-industry-electronic-materials-enabling-224-gbps-revolution-megtron-9)（公司 roadmap／future design 主張）。
- [IPC-4103 QPL](https://www.ipc.org/ipc-validation-services-qualified-products-list-qpl-ipc-4103)（台燿 TU-1300N／E 的具名基材資格）。
- [台燿產品目錄](https://www.tuc.com.tw/products2)（未來追料號更新的 living index）。
- [NIST Guide to the SI, Chapter 8](https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-8)（dB 的 amplitude／power 對數定義與 reference level 規則）。
- [Keysight：Removing Unwanted Effects from the Measurement](https://helpfiles.keysight.com/csg/N1930xB/ToolsAndUtilities/Removing_Unwanted_Effects_from_the_Measurement.html)（calibration、gating、port extension 與 de-embedding 的責任、假設及 fixture 邊界）。
- [OIF：448G Architectures for AI](https://www.oiforum.com/wp-content/uploads/OIF_448Gbps_Presentation_MarketFocus_FinalMK.pdf)（比較頁明標 CEI-224G-LR 的 pre-FEC BER target）。
- [OIF：CMIS 5.3](https://www.oiforum.com/wp-content/uploads/OIF-CMIS-05.3.pdf)（optional pre-FEC BER、FERC、SEWmax、sampling／statistics interval 與 counter 邊界）。
- [NIST：Constant repair rate HPP／exponential model](https://www.itl.nist.gov/div898/handbook/apr/section4/apr451.htm)（零事件一側 rate bound 的模型與適用限制）。
- [OIF：448G、224G CEI Interoperability Demo — OFC 2026](https://www.oiforum.com/wp-content/uploads/CEI-Rolling-Deck.pdf)（最新 project target／draft 狀態與只寫 sufficient BER 的 demo 邊界）。

本文沒有把 IEEE、OIF 或供應商的 dB、Dk／Df、link establishment 與 BER 數字做跨配置比較；
測法、參考平面、board identity、收發器與分母不同。Plugfest 約 90% 的來源沒有公布 N，故不估計
SE 或信賴區間。IEEE 與 OIF 的數字是各自完整設計／展示配置，不是抽樣市場統計。

## 影響路由

<!-- impact
group_id: pcb
stock_ids: 6274
direction: uncertain
hypothesis_refs:
note_action: watch
action_due: 2026-09-15
rationale: IPC QPL 直接列出台燿 TU-1300N／E 的 IPC-4103/17 基材資格，足以建立具名產品查找入口；下一步要對上 224G reference board、stackup、BER、客戶量產與財務
evidence_boundary: QPL 是相鄰基材資格，不是 IPC-4103C、224G 整板 qualification、份額、ASP、訂單、收入或毛利
-->

## 持續驗證清單

<!-- monitoring_item
monitor_id: T1
status: active
claim_ids: C5,C9
metric: IPC／IEEE／OIF 正式版本、reach、channel／test method 與可下載 reference data
source_ids: S2,S5,S6
watch_source_ids: S2,S5,S6
frequency: monthly
frequency_detail: 每月核對 IPC status、OIF current work 與 IEEE ballot；新版本只在正式文件可定位後另加 document source
next_check: 2026-09-15
trigger: IPC 正式發布相關新版、IEEE P802.3dj 正式核准／發布，或 OIF 發布 CEI-224G IA 並附可重算 channel／test contract
invalidation: 草案持續修改、reach 或測法顯著改變，或正式版本未提供材料到成板測試的可對齊欄位
-->

<!-- monitoring_item
monitor_id: T2
status: active
claim_ids: C2,C3,C4,C9
metric: 同一 224G reference board 的 material manifest、stackup、S 參數、COM、BER／FEC 與 multi-vendor 重現
source_ids: S3,S4
watch_source_ids: S11,S13
frequency: event_driven
frequency_detail: OIF／IEEE 新 demo、channel file 或 tool 出現時，先核對 board identity 與材料 manifest，再重算 reference plane、COM 與 BER contract
next_check: 2026-09-15
trigger: 固定 board ID 同時公開 laminate／glass／copper／stackup、raw S-parameters、via／connector、COM、總位元與 FEC 前後 BER，且至少兩個獨立組合重現
invalidation: 新展示仍只有 loss board 或 link-up、不同文件無法對上同一 board，或結果只在單一 vendor 私有配置成立
-->

<!-- monitoring_item
monitor_id: T3
status: active
claim_ids: C7,C8,C10
metric: 台灣 PCB／CCL 公司的具名 224G 料號、買方 qualification、量產板分母與可辨識財務貢獻
source_ids: S8,S9
watch_source_ids: S10,S12
frequency: monthly
frequency_detail: 每月檢查台燿產品與 MOPS；只有平台／客戶與公司端對上同一料號、板與期間才升級
next_check: 2026-09-15
trigger: 具名客戶與公司雙向確認相同 224G board／material qualification、量產 lot、出貨期間、數量或單價，並可對公司收入或毛利分母重算
invalidation: 只有 roadmap、一般高速／400G 產品、QPL、sample 或產業需求，沒有 224G board identity、客戶與財務閉環
-->

## 下一個可證明／否定的節點

- OIF 的中、長距契約與 IEEE 802.3dj-2026 已各自核准。分別追勘誤與正式條文，再核同板測試。[S20][S22][S23]
- 一塊具名 reference board 同時公開 material manifest、stackup、raw S 參數、COM 與 BER／FEC 分母。
- 同一 board 同時保存 calibrated raw、gated／port-extended／de-embedded S 參數、fixture model、reference planes、重複量測與不確定度，讓第三方能重建 dB 處理鏈。
- 至少兩個獨立 SerDes／connector／board 組合用同一 test contract 重現，而不是只建立一次連線。
- 台燿或其他 universe 公司由客戶端與公司端同時對上具名 224G 料號、量產板、出貨與財務分母。
- 若標準長期修改、ILT／互通失敗未收斂，或收發器／光學路徑縮短板級 reach，使高階材料只限少數拓撲，C4 的適用範圍必須下修。
- 若仍找不到同板完整鏈，保留本文作為證據判讀框架；不得把不同板的數字拼成材料升級、份額或價格結論。

## 11 月 30 日更新：OIF 已有正式 224G MR／LR 契約，接下來驗的是實物

**證實：** OIF 正式文件 **CEI-06.0** 的封面日期為 **2026-11-13**，明示已由 OIF
建立及核准。第 32／33 章分別納入 224G 的中距離 MR 與長距離 LR，列出通道參考平面、
COM 計算程序與參數，以及收發器要求。因此，C5 記錄的「8 月仍是 project」是歷史狀態，
不能再當成今天的 OIF 狀態；這也不等於 IEEE 或 IPC 的另一套程序已完成。[S20]

以下是同一正式版本的**規範要求**，不是兩家公司的測試結果或抽樣數據：[S20]

| 介面 | 規範描述的連接能力 | 每 lane、FEC 前的 raw BER 要求 |
| --- | --- | --- |
| CEI-224G-MR-PAM4 | 最多 500 mm PCB，最多 1 個 connector | 5×10⁻⁶ 或更好 |
| CEI-224G-LR-PAM4 | 最多 1000 mm backplane，最多 2 個 connectors | 10⁻⁴ 或更好 |

兩者均假設系統使用 FEC（前向錯誤更正）以達成每 lane 更正後 10⁻¹⁵ 或更好；
FEC 定義本身不在此 IA 範圍內。符合條件仍須核對所宣告的速率、封裝、收發器與通道，
不是把任意板材裁成表中長度就能保證通過。[S20]

### 新手抓重點：有共同考卷，不等於任何材料已及格

IA 是讓不同廠商照同一介面要求設計的實作協議；COM 是把通道與收發器假設放在一起，
計算能否保留足夠訊號餘裕的方法。現在的進步是「考什麼」有了正式版本，接下來要追的
才是「哪塊板、哪個配置，用這個版本考過」。不要因 LR 的容許錯誤率不同，就判定其板材
較差或成本較低：距離、封裝與更正條件都不同。

**推論：** 正式契約縮小了標準狀態的不確定性，但沒有替任何台廠提供量產驗收或收入證據。
**待驗證：** 同一 board ID 的材料表、疊構、原始 S 參數、COM 設定、位元與錯誤分母，
以及跨廠重現仍須補齊，C9 不升格、C4 主命題時鐘不變。12/30 回查正式更正與受測板資料；
若更正改變測法或封裝假設，重算結果，不沿用舊通過結論。讀者可以問：供應商給的是
「遵循這份規格」，還是「同一塊板在完整條件下的測試紀錄」？[S20]

<!-- research_source
source_id: S20
role: standard
source_kind: document
publisher: Optical Internetworking Forum
title: OIF-CEI-06.0 Common Electrical I/O Implementation Agreement
published_at: 2026-11-13
captured_at: 2026-11-30
accepted_at: 2026-11-30
status: active
url: https://www.oiforum.com/wp-content/uploads/OIF-CEI-06.0.pdf
locator: PDF與印刷頁碼相同；p.1日期及created and approved，pp.695–697第32章MR requirements、BER、reference model、COM程序與Table32-1；pp.715–717第33章LR對應條款與Table33-1。734頁原件20020254 bytes，SHA-256 4a5b04454048ab490d5affaaafef221991c2856cb6b75d9e9f078eee28eb3f21，2026-11-30T12:42:03.514406Z直接HTTP200取得；引用頁及相鄰頁已渲染，另查Table32-1／33-1續頁，不由PDF建立時間推發布日
limitation: 只核對指定正式條款，不聲稱全734頁完成版本差異稽核；表內數值是規範而非實測樣本，不能計支持率或推量產良率。COM引用IEEE Annex178A並不自動證明IEEE正式核准；本次未重算任何實體board的COM，也未得到材料清單、完整原始量測、跨廠重現或公司財務
independence_group: oif
-->

<!-- research_claim
claim_id: C20
label: verified
status: active
claim: OIF於2026-11-13核准的CEI-06.0正式IA已納入第32章224G MR與第33章224G LR，包含通道參考平面、COM程序與參數及收發器要求
supporting_source_ids: S20
contrary_source_ids:
as_of: 2026-11-13
basis: 直接保存官方原PDF並核對SHA；p.1核准與日期，pp.695–697及715–717的章名、requirements、channel compliance和COM表；不是用current work索引或搜尋摘要代替正式文本
boundary: 僅更新OIF分支，C5的8月歷史不改寫；不推IEEE／IPC也完成，不等於任何公司或固定board通過，更不刷新C4主命題時鐘
verification_needed:
resolution:
-->

<!-- research_claim
claim_id: C21
label: verified
status: active
claim: CEI-06.0的MR規範連接能力為最多500mm PCB與1個connector、每lane raw BER 5×10⁻⁶或更好；LR為最多1000mm backplane與2個connectors、每lane raw BER 10⁻⁴或更好；兩者均假設FEC達更正後10⁻¹⁵或更好
supporting_source_ids: S20
contrary_source_ids:
as_of: 2026-11-13
basis: 視覺與文字逐一核對PDF pp.695／715第32.1／33.1的第2、3項，並回查pp.696／716 BER及pp.697／717 COM；同一版本的規範數字，無抽樣N或SE，不是實測達成率
boundary: 原文允許宣告速率範圍的子集合，且要求完整符合條款；不同reach、封裝、收發器和FEC假設下不能把兩BER數值當材料優劣或同板比較，FEC定義不在本IA範圍，沒有台灣供應商資格或財務含意
verification_needed:
resolution:
-->

<!-- transition
date: 2026-11-30
from: triaged
to: triaged
reason: append_formal_oif_cei6_mr_lr_contract_as_t1_narrow_support_preserve_board_and_financial_uncertainty
evidence: sources:S20
-->

<!-- transition
date: 2026-12-21
from: triaged
to: triaged
reason: compare_fixture_provenance_and_port_reference_without_thesis_clock_refresh
evidence: sources:S21
-->

<!-- research_source
source_id: S22
role: standard
source_kind: document
publisher: IEEE SA
title: IEEE 802.3dj-2026｜工作小組主席通知
published_at: 2026-12-09
captured_at: 2026-12-30
accepted_at: 2026-12-30
status: active
url: https://www.ieee802.org/3/B400G/email/msg02026.html
locator: 12 月 9 日郵件主旨及議決項目 Amendment 13；主席轉述標準委員會當日決議。
limitation: 一次決議、同一來源群。頁名仍含 Approved Draft；未取得定稿全文、參考通道或產品合格報告。
independence_group: ieee
-->

<!-- research_source
source_id: S23
role: standard
source_kind: living_index
publisher: IEEE SA
title: IEEE SA｜IEEE 802.3dj-2026
published_at:
captured_at: 2026-12-30
accepted_at: 2026-12-30
status: active
url: https://standards.ieee.org/ieee/802.3dj/11115/
locator: Status、Board Approval、標題及摘要。日期是核准日，沒有以查閱日推定出版。
limitation: 一次決議、同一來源群。頁名仍含 Approved Draft；未取得定稿全文、參考通道或產品合格報告。
independence_group: ieee
-->

<!-- research_claim
claim_id: C24
label: verified
status: active
claim: IEEE 標準委員會於 2026 年 12 月 9 日核准 802.3dj-2026。登錄頁列為有效標準，摘要包括 1.6 Tb/s 的媒體存取控制參數。
supporting_source_ids: S22,S23
contrary_source_ids:
as_of: 2026-12-30
basis: 12 月 9 日郵件主旨及議決項目 Amendment 13；主席轉述標準委員會當日決議。Status、Board Approval、標題及摘要。日期是核准日，沒有以查閱日推定出版。
boundary: 一次決議、同一來源群。頁名仍含 Approved Draft；未取得定稿全文、參考通道或產品合格報告。
verification_needed:
resolution:
-->

<!-- transition
date: 2026-12-30
from: triaged
to: triaged
reason: record_ieee_qualification_scope_without_extending_core_clock
evidence: sources:S22,S23
-->
