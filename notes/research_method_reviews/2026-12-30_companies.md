# 公司原件核對｜2026-12-30

## 先修正解讀：閎康的負營收來自跨口徑相減

[閎康 115 年第三季合併財報](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=3587&filename=202603_3587_AI1.pdf)第 6 頁及附註十、二三（第 17、30 頁），單位均為新台幣千元。這份報告把停業單位另列。前九個月的表頭和先前半年的表頭看似都叫營收，計算範圍已改變。

- **證實**：同一份季報的繼續營業單季欄，2026 年 7–9 月營收 1,062,813、毛利 338,735，2025 年同期比較欄 938,705、238,403。以同版報表比較，不拿舊季的原列值當分母。
- **驗算**：今年前三季營收 3,045,205 減原列第一季 1,424,420 及第二季 1,643,622，等於系統的 −22,837。停業單位前三季營收 1,719,790 減第三季 634,140，為上半年的 1,085,650。加回後剛好是 1,062,813。毛利同樣不能拿 896,813 減舊上半年 996,329，當成第三季虧損 99,516。
- **推論與待核**：累計能加回原數，不代表每季都對。維持單季不可比、停止舊分母推論。下一步需讓資料管線辨認停業、同版重列與單季欄，核對跨期影響後另行驗收。本班不覆寫資料庫、正式評分或歷史頁面。

## 八個來源差異：原期報表與反證

沿用[上輪爭點](2026-12-28_conflicts.md)。除德微為 2026 第三季，其他為 2026 第二季合併財報；金額為新台幣千元，每股為元、股數千股。以下為同公司算式與原欄位核對，不是正式證據包簽核。沒有同一份更正或調節，不採用爭議數字。

|原件|本班可核到哪裡|保留衝突的理由及所需反證|
|---|---|---|
|[2344 華邦電](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=2344&filename=202602_2344_AI1.pdf)|第 5 頁集團單季稅前淨利 30,018,406|集團數不能裁決法說第 12 頁新唐的稅項符號；以原表頭重算與表列損失方向相反。需新唐同期間調節。資安公告另案。|
|[2472 立隆電](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=2472&filename=202602_2472_AI1.pdf)|第 35 頁半年其他綜合損益合計仍以括號列 571,449；−251＋571,700＝571,449|明細與第 7 頁合計方向一致，與附註合計相反；不能自行定為排版錯誤。|
|[3675 德微](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=3675&filename=202603_3675_AI1.pdf)|第 5 頁單季收入 908,022；第 25 頁附註 908,222|差 200。兩邊均為千元，不是換算差；等退折或勘誤，九月累計對上也不解決。|
|[1560 中砂](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=1560&filename=202602_1560_AI1.pdf)|第 9 頁上半年購置不動產、廠房及設備現金流出 850,949|不等於法說資本支出圖的定義，更不能調節月產能。追季平均、六月底及爬坡日。|
|[2421 建準](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=2421&filename=202602_2421_AI1.pdf)|第 36 頁單季 690,102 ÷ 286,040 約 2.413，表列 2.42|按兩位取整為 2.41。需歸屬調整與加權股數原算式。|
|[6643 M31](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=6643&filename=202602_6643_AI1.pdf)|第 28 頁單季 −2,738 ÷ 41,791 約 −0.06552，表列 −0.06|兩位四捨五入為 −0.07。不能自行假定截尾。|
|[2428 興勤](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=2428&filename=202602_2428_AI1.pdf)|首次連線 502，重取第 5 頁成功。兩期依次為 684,782 ÷ 2,697,707 約 25.38%、283,753 ÷ 2,055,068 約 13.81%|表列 26%、13%，兩期都不等於一般四捨五入。追分母及百分比規則。|
|[2478 大毅](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=2478&filename=202602_2478_AI1.pdf)|第 60 頁單季部門利益 312,554，以原損益表營收 1,709,822 重算約 18.28%|與 19% 不符；需部門轉合併及取位調節，法說重複相同值不算獨立證據。|

## 12 個季度線索與 5 份欠件的下一期對照

逐份讀 2026 第三季合併損益表的兩個單季比較欄（旺宏為影像頁，另目讀）。每列依序為 2026、2025 年 7–9 月原報表營收和毛利，新台幣千元，與資料庫換算後逐欄比對一致。毛利採各公司原列，台達電為毛利淨額。只在同家公司同張表作方向比較，不跨公司比較毛利率或推論因果。最後五列對應兩個內部追蹤事項，第三季資料可讀不會補上第二季驗收。

|原件|實體頁|營收26|營收25|毛利26|毛利25|判讀與缺口|
|---|---:|---:|---:|---:|---:|---|
|[3131 弘塑](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=3131&filename=202603_3131_AI1.pdf)|8|2,221,360|1,493,596|812,736|608,481|收入、毛利同增，查設備驗收與服務成本|
|[3324 雙鴻](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=3324&filename=202603_3324_AI1.pdf)|8|9,786,929|5,957,567|2,510,320|1,773,321|毛利額增加；冷板與其他產品須分列|
|[3443 創意](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=3443&filename=202603_3443_AI1.pdf)|5|18,754,500|8,613,108|3,860,335|2,086,067|代工轉售與設計服務不能合算單價|
|[3532 台勝科](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=3532&filename=202603_3532_AI1.pdf)|5|3,984,383|3,088,467|406,741|475,701|毛利額也下降，先核成本與產能利用|
|[3661 世芯-KY](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=3661&filename=202603_3661_AI1.pdf)|6|26,050,940|6,569,860|4,699,260|1,840,917|毛利額增加，不可用成長率反推單案抽成|
|[3706 神達](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=3706&filename=202603_3706_AI1.pdf)|7|45,303,659|24,761,874|4,328,773|3,285,463|伺服器組合、合併範圍與成本先分開|
|[6282 康舒](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=6282&filename=202603_6282_AI1.pdf)|6|10,805,438|8,070,817|2,392,984|2,035,351|查產品別組合與成本，不能歸因單一電源案|
|[6451 訊芯-KY](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=6451&filename=202603_6451_AI1.pdf)|5|2,185,678|1,697,442|311,903|405,326|毛利額也下降，查封裝別良率及認列時點|
|[8210 勤誠](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=8210&filename=202603_8210_AI1.pdf)|8|7,395,012|5,664,598|1,910,440|1,774,671|追機殼產品及折舊，非單一平台證據|
|[3289 宜特](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=3289&filename=202603_3289_AI1.pdf)|6|1,130,266|1,275,701|337,469|311,854|收入降而毛利額增；驗服務組合，不推定量子量測營收|
|[3583 辛耘](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=3583&filename=202603_3583_AI1.pdf)|6|3,080,473|2,831,280|1,271,663|909,208|毛利用 5900，非含關聯企業調整的 5950|
|[6284 佳邦](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=6284&filename=202603_6284_AI1.pdf)|6|2,008,373|1,981,095|356,903|487,664|收入接近但毛利額減，追品項及成本|
|[2327 國巨](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=2327&filename=202603_2327_AI1.pdf)|6|49,531,537|33,086,712|20,307,913|11,974,482|新季旁查，不能替第二季簽核|
|[2308 台達電](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=2308&filename=202603_2308_AI1.pdf)|9|197,058,804|150,317,577|67,154,634|52,416,077|新季旁查，不能替第二季簽核|
|[2337 旺宏](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=2337&filename=202603_2337_AI1.pdf)|6|24,237,272|8,214,162|17,085,612|1,111,999|新季旁查，不能替第二季簽核|
|[6488 環球晶](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=6488&filename=202603_6488_AI1.pdf)|5|14,870,753|14,493,434|2,970,421|2,662,333|新季旁查，不能替第二季簽核|
|[8261 富鼎](https://doc.twse.com.tw/server-java/t57sb01?step=9&kind=A&co_id=8261&filename=202603_8261_AI1.pdf)|5|843,517|830,116|299,766|305,078|新季旁查，不能替第二季簽核|

## 121 家逐戶盤點

12/30 出表，民國 115 年第 3 季。[上市損益](https://openapi.twse.com.tw/v1/opendata/t187ap06_L_ci)、[上櫃損益](https://www.tpex.org.tw/openapi/v1/mopsfin_t187ap06_O_ci)的前九月營業收入、營業毛利（毛損）與資料庫單季加總除以千逐戶比對。另核[上市資產負債](https://openapi.twse.com.tw/v1/opendata/t187ap07_L_ci)、[上櫃資產負債](https://www.tpex.org.tw/openapi/v1/mopsfin_t187ap07_O_ci)有同公司同期列，未驗所有科目。上市 77、上櫃 44；兩個累計欄均相符。期間對齊只問筆記是否已讀到第三季，並非品質結論。分類以衝突優先；日期有空格依原筆記。下列連結回申報查詢，數值為前九月新台幣千元，非第三季單季。

|公司|筆記期間|分流|營業收入|毛利|
|---|---|---|---:|---:|
|[1560 中砂](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=1560&year=115&seamon=3&mtype=A)|2026 Q2|來源衝突|7,479,569|2,938,147|
|[2344 華邦電](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2344&year=115&seamon=3&mtype=A)|2026 Q2|來源衝突|180,427,134|118,160,992|
|[2421 建準](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2421&year=115&seamon=3&mtype=A)|2026Q2|來源衝突|16,580,627|5,290,854|
|[2428 興勤](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2428&year=115&seamon=3&mtype=A)|2026Q2|來源衝突|7,652,980|2,743,705|
|[2472 立隆電](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2472&year=115&seamon=3&mtype=A)|2026 Q2|來源衝突|10,601,946|3,367,230|
|[2478 大毅](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2478&year=115&seamon=3&mtype=A)|2026Q2|來源衝突|5,018,552|1,424,840|
|[3675 德微](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3675&year=115&seamon=3&mtype=A)|2026Q3|來源衝突|2,393,524|955,626|
|[6643 M31](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6643&year=115&seamon=3&mtype=A)|2026Q2|來源衝突|1,311,820|1,311,820|
|[3587 閎康](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3587&year=115&seamon=3&mtype=A)|2026Q1|缺少可比資料|3,045,205|896,813|
|[1773 勝一](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=1773&year=115&seamon=3&mtype=A)|2026Q1|優先核對|10,672,806|3,851,481|
|[1785 光洋科](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=1785&year=115&seamon=3&mtype=A)|2026Q2|優先核對|45,624,481|7,069,114|
|[1815 富喬](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=1815&year=115&seamon=3&mtype=A)|2026 Q2|優先核對|6,717,952|2,856,764|
|[2059 川湖](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2059&year=115&seamon=3&mtype=A)|2026Q1|優先核對|33,622,345|29,000,157|
|[2301 光寶科](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2301&year=115&seamon=3&mtype=A)|2026Q1|優先核對|153,513,764|38,618,088|
|[2308 台達電](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2308&year=115&seamon=3&mtype=A)|2026Q1|優先核對|539,667,536|191,423,455|
|[2327 國巨](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2327&year=115&seamon=3&mtype=A)|2026 Q1|優先核對|132,153,512|51,965,997|
|[2337 旺宏](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2337&year=115&seamon=3&mtype=A)|2026 Q1|優先核對|53,830,664|33,676,986|
|[2356 英業達](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2356&year=115&seamon=3&mtype=A)|2026Q1|優先核對|742,261,384|32,926,438|
|[2368 金像電](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2368&year=115&seamon=3&mtype=A)|2026 Q1|優先核對|73,159,351|26,578,313|
|[2369 菱生](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2369&year=115&seamon=3&mtype=A)|2026Q2|優先核對|5,412,746|475,420|
|[2375 凱美](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2375&year=115&seamon=3&mtype=A)|2026 Q2|優先核對|4,975,962|996,666|
|[2376 技嘉](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2376&year=115&seamon=3&mtype=A)|2026Q1|優先核對|403,983,007|48,149,172|
|[2382 廣達](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2382&year=115&seamon=3&mtype=A)|2026Q1|優先核對|2,961,358,288|143,800,264|
|[2383 台光電](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2383&year=115&seamon=3&mtype=A)|2026 Q1|優先核對|141,226,994|48,682,931|
|[2408 南亞科](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2408&year=115&seamon=3&mtype=A)|2026Q2 自結；2026Q1 核閱|優先核對|265,284,971|213,436,377|
|[2441 超豐](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2441&year=115&seamon=3&mtype=A)|2026Q1|優先核對|16,003,969|4,201,428|
|[2449 京元電子](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2449&year=115&seamon=3&mtype=A)|2026Q1|優先核對|33,475,818|13,010,534|
|[2451 創見](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2451&year=115&seamon=3&mtype=A)|2026Q1|優先核對|48,511,347|33,983,073|
|[2457 飛宏](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2457&year=115&seamon=3&mtype=A)|2026Q1|優先核對|6,829,108|1,502,923|
|[2481 強茂](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2481&year=115&seamon=3&mtype=A)|2026Q1|優先核對|11,726,386|4,055,501|
|[2492 華新科](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2492&year=115&seamon=3&mtype=A)|2026Q1|優先核對|34,669,238|7,888,855|
|[3006 晶豪科](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3006&year=115&seamon=3&mtype=A)|2026Q1|優先核對|43,363,345|30,187,981|
|[3016 嘉晶](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3016&year=115&seamon=3&mtype=A)|2026Q1|優先核對|3,869,165|882,827|
|[3017 奇鋐](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3017&year=115&seamon=3&mtype=A)|2026 Q2|優先核對|157,248,258|50,606,235|
|[3026 禾伸堂](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3026&year=115&seamon=3&mtype=A)|2026 Q1|優先核對|12,254,222|3,300,256|
|[3035 智原](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3035&year=115&seamon=3&mtype=A)|2026Q2|優先核對|9,566,239|4,280,258|
|[3037 欣興](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3037&year=115&seamon=3&mtype=A)|2026Q2 法說；2026Q1 核閱|優先核對|132,986,108|32,553,648|
|[3044 健鼎](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3044&year=115&seamon=3&mtype=A)|2026Q1|優先核對|76,515,848|23,731,966|
|[3078 僑威](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3078&year=115&seamon=3&mtype=A)|2026Q1|優先核對|4,667,106|853,883|
|[3131 弘塑](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3131&year=115&seamon=3&mtype=A)|2026Q2|優先核對|5,544,268|2,022,961|
|[3189 景碩](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3189&year=115&seamon=3&mtype=A)|2026 Q2|優先核對|38,140,960|10,545,555|
|[3211 順達](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3211&year=115&seamon=3&mtype=A)|2026Q1|優先核對|10,517,443|1,865,601|
|[3231 緯創](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3231&year=115&seamon=3&mtype=A)|2026Q1|優先核對|2,890,836,071|162,557,954|
|[3236 千如](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3236&year=115&seamon=3&mtype=A)|2026Q1|優先核對|1,862,985|466,026|
|[3260 威剛](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3260&year=115&seamon=3&mtype=A)|2026Q2|優先核對|117,235,826|49,640,569|
|[3264 欣銓](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3264&year=115&seamon=3&mtype=A)|2026 Q2|優先核對|13,853,941|5,773,467|
|[3289 宜特](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3289&year=115&seamon=3&mtype=A)|2026Q1|優先核對|3,397,245|833,849|
|[3324 雙鴻](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3324&year=115&seamon=3&mtype=A)|2026 Q2|優先核對|27,038,707|7,519,314|
|[3338 泰碩](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3338&year=115&seamon=3&mtype=A)|2026Q1|優先核對|3,195,976|585,054|
|[3413 京鼎](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3413&year=115&seamon=3&mtype=A)|2026Q1|優先核對|18,631,309|4,373,118|
|[3443 創意](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3443&year=115&seamon=3&mtype=A)|2026Q2|優先核對|44,098,869|9,967,659|
|[3483 力致](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3483&year=115&seamon=3&mtype=A)|2026Q1|優先核對|6,161,793|946,140|
|[3529 力旺](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3529&year=115&seamon=3&mtype=A)|2026 Q2|優先核對|3,400,810|3,400,810|
|[3532 台勝科](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3532&year=115&seamon=3&mtype=A)|2026Q1|優先核對|10,903,288|683,302|
|[3583 辛耘](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3583&year=115&seamon=3&mtype=A)|2026Q1|優先核對|9,195,838|3,525,216|
|[3653 健策](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3653&year=115&seamon=3&mtype=A)|2026Q1|優先核對|22,072,958|10,365,169|
|[3661 世芯-KY](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3661&year=115&seamon=3&mtype=A)|2026 Q2|優先核對|37,877,562|9,462,133|
|[3680 家登](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3680&year=115&seamon=3&mtype=A)|2026Q1|優先核對|6,885,241|3,051,216|
|[3693 營邦](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3693&year=115&seamon=3&mtype=A)|2026Q1|優先核對|8,125,368|2,277,632|
|[3706 神達](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3706&year=115&seamon=3&mtype=A)|2026Q1|優先核對|118,121,853|11,009,685|
|[3707 漢磊](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3707&year=115&seamon=3&mtype=A)|2026Q1|優先核對|5,300,189|544,659|
|[3711 日月光投控](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3711&year=115&seamon=3&mtype=A)|2026Q2|優先核對|608,886,833|128,931,477|
|[4770 上品](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=4770&year=115&seamon=3&mtype=A)|2026Q1|優先核對|3,960,979|1,388,192|
|[4967 十銓](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=4967&year=115&seamon=3&mtype=A)|2026Q1|優先核對|26,772,275|11,679,146|
|[5269 祥碩](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=5269&year=115&seamon=3&mtype=A)|2026Q1|優先核對|8,881,048|4,518,091|
|[5274 信驊](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=5274&year=115&seamon=3&mtype=A)|2026Q1|優先核對|11,804,447|8,289,807|
|[5289 宜鼎](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=5289&year=115&seamon=3&mtype=A)|2026Q1|優先核對|61,513,750|35,188,020|
|[5328 華容](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=5328&year=115&seamon=3&mtype=A)|2026Q1|優先核對|810,620|191,227|
|[5351 鈺創](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=5351&year=115&seamon=3&mtype=A)|2026Q1|優先核對|14,425,997|7,483,725|
|[5425 台半](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=5425&year=115&seamon=3&mtype=A)|2026Q1|優先核對|14,715,446|4,551,230|
|[6147 頎邦](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6147&year=115&seamon=3&mtype=A)|2026 Q1|優先核對|19,968,972|5,716,290|
|[6173 信昌電](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6173&year=115&seamon=3&mtype=A)|2026Q1|優先核對|3,998,460|1,215,571|
|[6187 萬潤](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6187&year=115&seamon=3&mtype=A)|2026Q1|優先核對|7,089,735|3,631,297|
|[6213 聯茂](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6213&year=115&seamon=3&mtype=A)|2026 Q1|優先核對|36,290,498|8,944,079|
|[6223 旺矽](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6223&year=115&seamon=3&mtype=A)|2026Q2|優先核對|15,070,517|9,034,269|
|[6239 力成](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6239&year=115&seamon=3&mtype=A)|2026Q2|優先核對|69,764,228|15,259,595|
|[6257 矽格](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6257&year=115&seamon=3&mtype=A)|2026 Q2|優先核對|17,346,391|5,877,955|
|[6274 台燿](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6274&year=115&seamon=3&mtype=A)|2026 Q1|優先核對|42,303,815|13,406,240|
|[6282 康舒](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6282&year=115&seamon=3&mtype=A)|2026Q1|優先核對|28,901,388|6,506,829|
|[6284 佳邦](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6284&year=115&seamon=3&mtype=A)|2026Q1|優先核對|5,575,119|1,024,837|
|[6412 群電](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6412&year=115&seamon=3&mtype=A)|2026Q1|優先核對|23,641,068|3,233,618|
|[6415 矽力-KY](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6415&year=115&seamon=3&mtype=A)|2026Q1|優先核對|18,121,971|8,608,263|
|[6435 大中](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6435&year=115&seamon=3&mtype=A)|2026Q1|優先核對|2,879,239|783,244|
|[6449 鈺邦](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6449&year=115&seamon=3&mtype=A)|2026Q1|優先核對|3,975,531|1,426,281|
|[6451 訊芯-KY](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6451&year=115&seamon=3&mtype=A)|2026Q1|優先核對|5,754,308|836,754|
|[6510 精測](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6510&year=115&seamon=3&mtype=A)|2026Q2 法說；2026Q1 核閱|優先核對|4,901,661|2,804,197|
|[6515 穎崴](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6515&year=115&seamon=3&mtype=A)|2026 Q2|優先核對|11,060,037|4,479,720|
|[6525 捷敏-KY](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6525&year=115&seamon=3&mtype=A)|2026Q1|優先核對|4,827,266|1,358,568|
|[6531 愛普*](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6531&year=115&seamon=3&mtype=A)|2026Q1|優先核對|7,774,966|3,983,994|
|[6640 均華](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6640&year=115&seamon=3&mtype=A)|2026Q1|優先核對|3,307,175|1,391,916|
|[6669 緯穎](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6669&year=115&seamon=3&mtype=A)|2026Q1|優先核對|989,278,016|85,197,319|
|[6781 AES-KY](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6781&year=115&seamon=3&mtype=A)|2026Q1|優先核對|14,572,311|5,412,121|
|[6830 汎銓](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6830&year=115&seamon=3&mtype=A)|2026Q1|優先核對|1,973,272|546,200|
|[8028 昇陽半導體](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=8028&year=115&seamon=3&mtype=A)|2026Q1|優先核對|4,262,385|1,599,743|
|[8046 南電](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=8046&year=115&seamon=3&mtype=A)|2026 Q2|優先核對|41,130,983|9,931,948|
|[8081 致新](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=8081&year=115&seamon=3&mtype=A)|2026Q1|優先核對|6,820,407|2,745,277|
|[8109 博大](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=8109&year=115&seamon=3&mtype=A)|2026Q1|優先核對|1,683,493|854,578|
|[8131 福懋科](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=8131&year=115&seamon=3&mtype=A)|2026Q1|優先核對|9,561,131|1,985,107|
|[8150 南茂](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=8150&year=115&seamon=3&mtype=A)|2026 Q1|優先核對|22,719,487|4,101,569|
|[8155 博智](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=8155&year=115&seamon=3&mtype=A)|2026Q1|優先核對|4,811,398|1,200,401|
|[8210 勤誠](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=8210&year=115&seamon=3&mtype=A)|2026Q1|優先核對|22,323,344|6,796,827|
|[8271 宇瞻](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=8271&year=115&seamon=3&mtype=A)|2026Q1|優先核對|25,300,238|11,868,032|
|[8299 群聯](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=8299&year=115&seamon=3&mtype=A)|2026Q2|優先核對|194,931,541|121,207,529|
|[8358 金居](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=8358&year=115&seamon=3&mtype=A)|2026Q1|優先核對|8,505,957|2,342,047|
|[8996 高力](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=8996&year=115&seamon=3&mtype=A)|2026Q1|優先核對|9,470,912|2,651,220|
|[2329 華泰](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=2329&year=115&seamon=3&mtype=A)|2026Q2|例行核對|15,481,175|2,108,500|
|[3013 晟銘電](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3013&year=115&seamon=3&mtype=A)|2026Q1|例行核對|9,017,026|1,912,118|
|[3015 全漢](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3015&year=115&seamon=3&mtype=A)|2026Q1|例行核對|9,532,970|1,717,359|
|[3317 尼克森](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=3317&year=115&seamon=3&mtype=A)|2026Q1|例行核對|2,011,240|582,243|
|[4755 三福化](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=4755&year=115&seamon=3&mtype=A)|2026Q1|例行核對|3,703,665|854,913|
|[4966 譜瑞-KY](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=4966&year=115&seamon=3&mtype=A)|2026 Q2|例行核對|12,424,327|5,002,248|
|[5234 達興材料](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=5234&year=115&seamon=3&mtype=A)|2026Q1|例行核對|3,864,935|1,637,779|
|[5299 杰力](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=5299&year=115&seamon=3&mtype=A)|2026Q1|例行核對|1,139,395|382,550|
|[5439 高技](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=5439&year=115&seamon=3&mtype=A)|2026Q1|例行核對|8,801,806|1,967,282|
|[6138 茂達](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6138&year=115&seamon=3&mtype=A)|2026Q1|例行核對|6,017,241|2,312,662|
|[6182 合晶](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6182&year=115&seamon=3&mtype=A)|2026Q1|例行核對|8,186,016|1,769,781|
|[6488 環球晶](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6488&year=115&seamon=3&mtype=A)|2026Q1|例行核對|44,069,861|9,024,360|
|[6533 晶心科](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6533&year=115&seamon=3&mtype=A)|2026 Q2|例行核對|1,319,862|1,318,866|
|[8255 朋程](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=8255&year=115&seamon=3&mtype=A)|2026Q1|例行核對|6,033,250|1,626,037|
|[8261 富鼎](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=8261&year=115&seamon=3&mtype=A)|2026Q2 法說核閱數；2026Q1 核閱財報|例行核對|2,501,793|897,465|
|[6271 同欣電](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id=6271&year=115&seamon=3&mtype=A)|2026Q3|已對齊期間|9,464,532|2,945,210|

## 本班原件指紋

26 份原申報檔，供回查是否換檔。原件未入庫，不等於獨立驗收。入口及頁碼見上表；時間為 UTC。全數定點核對與台帳計數，非隨機抽樣，不估支持率或推論誤差。

|公司|取件時間|PDF SHA-256|
|---|---|---|
|3587|2026-12-30T14:11:34.281165+00:00|41c2f4225c70acd23b4e6e92d90c68aa40a88898c6b1736fc822df429e74033c|
|3675|2026-12-30T14:11:40.402460+00:00|d76b65eab22e8da3f0b3826e71364292286295bb112c1650854ed99612df7d2d|
|2344|2026-12-30T14:11:46.392185+00:00|de9e6a28b5af129620f25beb6cbebae439ccc23026d5617654b78618bf7ef5d5|
|2472|2026-12-30T14:11:53.148791+00:00|25d5798d6a3137c8f4847950fd7dd7937ed378ba16a83058e1e28d30f00d2c6c|
|2421|2026-12-30T14:11:57.092049+00:00|f7e79ec9a5d49b8aab0f5addc96354636ef826a7948f1c652ed5581fae0c2a39|
|2478|2026-12-30T14:12:07.333550+00:00|ad137c4fcbfd4727cd323860e158084a9c9fac4507135b2e46fcff9bb96e0ee2|
|1560|2026-12-30T14:12:13.490666+00:00|6f554b0e9180935ebab5ae90fc009884dec8fef4c1144fb475c175c33a0e8faa|
|6643|2026-12-30T14:12:19.748359+00:00|89926c0d17ccb8a1147b1e14221fb98a11bffa6805902fcd4a1f21a60df17898|
|2428|2026-12-30T14:15:38.569651+00:00|7d7696b86abae7c230f6905866556113e205e81b337a818c4f873c6bbc81e3be|
|3131|2026-12-30T14:15:45.104260+00:00|eba555929e238546445e7365fd74817f05664f32048a4dd1b84618935b7182a2|
|3324|2026-12-30T14:15:51.252541+00:00|6adf61a3db840379987e7b163fc72a09024448536a05cf0ad0a34480c8d5cc99|
|3443|2026-12-30T14:15:57.427001+00:00|daf04249d15115392dba82c1a883a80bd0bc65b481ac60c8355d2d5a52eeaf68|
|3532|2026-12-30T14:16:03.252488+00:00|969b88afbd7562a1d65ecca5a904386e02cba756ab9882ed48b9997a9075541a|
|3661|2026-12-30T14:16:08.758764+00:00|ac9fce650ad9ed7178cfa1c64500799af5062c23c5b463586e8f385a707744a3|
|3706|2026-12-30T14:16:16.110714+00:00|e87df95d9d943632844de1b4ca969666ca385b3cbf8a14da87b0e10de2d31bdb|
|6282|2026-12-30T14:16:20.737177+00:00|bc03ef37f0e2f3ed8882369092f9c0708ffe27eaefab749a52758cad123e7044|
|6451|2026-12-30T14:16:25.137478+00:00|f17c576493e22ebea58cea23ec0236442fbf8d65be3a0f94acc2289a2deabccd|
|8210|2026-12-30T14:16:29.322081+00:00|3da597e7fcb81be54423dd76e099b806d1afee28f24db8cd72d534d4cdbc9f28|
|3289|2026-12-30T14:16:35.389622+00:00|53c97b74d221766c215d3dca84242e56364fef87bccd6cb72e171cfe42f741e2|
|3583|2026-12-30T14:16:42.201355+00:00|440e382a82481c3f252e5efec2968c0e608a8484d6105ca6f3671b7930f01e2b|
|6284|2026-12-30T14:16:48.319347+00:00|8892256fec6f9e154adc3d3bd7afdb033090fb8f98511f552172f9d3f733b881|
|2327|2026-12-30T14:16:54.593861+00:00|3544cf33d6789fb6d6a6e979db700573c54494075fc6bdcc473116f017c62f99|
|2308|2026-12-30T14:17:04.878935+00:00|44cd29062fb7c9ca054f9f2943b0ef351d3c55dca2eaf45ff40f91920b985628|
|2337|2026-12-30T14:17:13.110436+00:00|d135c23006b36037cd38c7dc5426d4fbfe9e92364f6146f5d9d83936dd309efe|
|6488|2026-12-30T14:17:18.989188+00:00|abe8aa34ea65d7e2aa4ebc79e3d5d0f8c56ff55261ec212bd5160148b960acca|
|8261|2026-12-30T14:17:23.603497+00:00|1763fb013be8e43fbb825ebb83c71900f11358d3e11c942249e567476f6956c9|
