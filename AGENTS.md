# strong-weak-scanner(台股汰弱留強掃描)

台股半導體與 AI 供應鏈族群(被動/功率/封測/記憶體/矽智財/設備/材料/散熱/PCB/電源/
伺服器組裝機構,約 121 檔)的兩層訊號系統:**個股層**族群內排名
選強汰弱、**族群層**籌碼聚合找被佈局的族群。每日 GitHub Actions 台灣 18:07
先抓價格/法人 checkpoint，19:07 重試，21:47 提前排隊，23:47 終版 → 評分 → 儀表板，次日 03:17 補漏；SQLite db 與報告都 commit 在 repo 裡。
儀表板:https://dennisliuck.github.io/strong-weak-scanner/

## 每個 session 開始前

- **先 `git pull`**——`data/findmind.db` 由 Actions 每日更新,不 pull 就是在看舊資料。
- Python 一律 `python ...`(python.org 3.12 user 安裝,PSF 簽章,user PATH 排在 MS Store
  stub 之前)。**不要改用 uv 自帶的 Python**——python-build-standalone 未簽章,
  Smart App Control 會擋 `_socket.pyd`;症狀是唯讀腳本(daily_brief/validate/audit)正常、
  `fetch_*.py` 一 import urllib 就死,很容易誤判成程式碼問題。
- 中文 stdout 在 console 會亂碼(cp950),寫檔 UTF-8 正常;必要時輸出到檔案再讀。
- **產生 append-only 帳本檔(method audit snapshot、scan log 等)不要用 shell 重導向**
  ——Windows 上 `python ... > file.json` 會把 `\n` 轉成 CRLF,git 以 LF 入庫後
  `--baseline-ref` 會逐行比對失敗、誤報「歷史 snapshot 不可改寫」。用 Python 直接
  `open(...,'wb')` 或寫完以 LF 正規化;既有檔案一律是 LF。
- **判斷「現在台灣時間」直接下 `date`(不要加 `TZ=Asia/Taipei` 前綴)**——這台機器系統
  本地時區就是 Asia/Taipei,但 git-bash 沒裝 tzdata,`TZ=Asia/Taipei date` 會轉換失敗、
  靜默印出系統原始值並貼錯時區標籤(曾把 23:32 台灣時間誤判成 15:31,少算 8 小時,
  差點在收盤資料還沒發布時就手動 trigger 排程)。要 UTC 時間才用 `date -u`。

## 依任務選 runbook

| 情境 | 文件 / 工具 |
|---|---|
| 盤後確認執行狀況、討論今日資料 | `DAILY_CHECK.md`;核心工具 `scripts/daily_brief.py`(唯讀) |
| 原始表 schema 新欄回補、正式 DB 全期稽核 | `RAW_DATA_BACKFILL.md` + `scripts/audit_raw_data.py`(唯讀) + `fetch_daily.py --backfill-expanded-fields` |
| 週六策略檢視(報告已自動產生) | `WEEKLY_REVIEW.md`(行動門檻表,照走) |
| 策略計算驗收、C1/C2/C3前瞻觀測與固定檢視 | `STRATEGY_VALIDATION_PROTOCOL.md` + `scripts/validation_progress.py` |
| 實驗性策略快速比較、增刪與短週期迭代 | `EXPERIMENT_LAB.md` + `scripts/experiment_lab.py` + `scripts/audit_experiment_lab.py`；5／10／20 日可安排下一輪，不等正式 F10 長期門檻 |
| 同名單資金淨值、曝險、配置與費用拆解 | `PORTFOLIO_LAB.md` + `scripts/portfolio_lab.py` + `scripts/audit_portfolio_lab.py`；獨立登錄與 10／20／40 日檢視，保留配置／成本全部方案，快照重播不是新風險設計 OOS |
| 綜合分／族群籌碼相對動能的增量診斷 | `INCREMENTAL_RESEARCH.md` + `scripts/incremental_research.py` + `scripts/audit_incremental_research.py`；同母體配對與條件 rank-IC，全部 H／分塊保留，不借用既有 OOS 時鐘 |
| **算任何新的統計量、或要對使用者宣稱一個結果** | `ANALYSIS_DISCIPLINE.md`(起飛前檢查表 + 宣稱時要附什麼 + 唯讀怎麼強制) |
| 季度 universe 調整、新增族群 | README「Universe 治理」+ `scripts/screen.py` |
| 個股質化筆記建立/維護、biz 對齊複核 | `QUALITATIVE_RESEARCH_RUNBOOK.md` + `QUALITATIVE_SOURCE_ACQUISITION.md` + README「質化研究筆記」+ `scripts/qual_notes.py` + `scripts/qual_evidence.py` + `scripts/qual_review.py`(複核 triage) |
| 領先假說收錄/複核/多空小作文 | `LEADING_HYPOTHESES.md` + `LEADING_HYPOTHESES_PHASE2_RUNBOOK.md` + `scripts/leading_hypotheses.py`(`--context` 產量化背景) |
| 研究更新盤點、定期時間表、市場議題掃描 | `RESEARCH_MAINTENANCE.md` + `MARKET_RESEARCH_METHOD.md` + `scripts/research_queue.py` + `notes/research_topics/` |
| 每季台積電法說會後,更新事件錨點與族群指引 | README「事件錨點與研究中心的台積電法說」+ `scripts/qual_notes.py --lint` |

## 鐵律

- **勿憑 in-sample 或單日/單週數據調策略**——一律走 `WEEKLY_REVIEW.md` 的 OOS 行動門檻;
  每次最多動 1~2 個旋鈕。
- 上述正式策略門檻不阻擋實驗候選迭代：專案不實盤，實驗旋鈕集中在
  `config/experiment_lab.json`，可用歷史重播與短期前瞻安排保留／簡化／重設。
  每輪另登錄 config／source SHA，完整保留候選與結果；不把探索稱為已證明效力。
- 改了權重或 tier 條件,**必須同步把 `scripts/validate.py` 的 `IS_CUTOFF` 改成當天**
  (否則舊 OOS 會被新規則重複當證據)。
- **數字必附誤差與樣本規模**(`±SE (t=…)`、有效獨立觀測、連續區段);只寫點估計等於
  沒有依據。宣稱測試/腳本結果要附執行環境——同一份測試在 `PYTHONUTF8=1` 下綠、
  預設 cp950 下紅過,而 CI 是 ubuntu 永遠綠。詳見 `ANALYSIS_DISCIPLINE.md`。
- **只斷言量過的性質**:唯讀一律 `db_ro.connect()`(mode=ro + query_only),
  不要說「全程唯讀」卻用 `sqlite3.connect`。臨時分析腳本同樣適用。
- 零第三方依賴(純 stdlib);策略旋鈕集中在 `score.py` CONFIG(個股層)與
  `fetch_daily.py` 頂部(族群/大盤層),不散落他處。
- 版本沿革與實證依據記 `CHANGELOG.md`;README 與網站只描述現行系統,不放版本敘事。
- commit 訊息用中文;策略變更需附依據數字(哪份報告、哪個指標)。
- **新建或重新展開完整研究的質化筆記一律使用 `research_profile: focused_v1`**;
  既有未標 profile 的 v2 筆記沿用原品質契約,不因 focused 規範回溯失效。
- focused 研究只選 3~5 份核心一手文件:年報、年度財報、最新季報、最新法說四種 role
  必備(年報含查核財報時可共用一份 PDF),股東會僅必要時選填;正文約 25~35 個真正重要
  claim block;
  找不到穩定來源時每份文件最多查找 10 分鐘,逾時就在 evidence manifest 記錄
  `source_search_timeout_minutes: 10` 與 `unverified_claims_removed: true`,並從正文刪除
  該主張,不可繼續追逐或以二手資料補洞。
- PDF 只渲染實際引用頁及前後各一頁。drafter 建立含完整 SHA、payload mode 唯讀且
  可離線偵測竄改的 evidence pack 後(不是不可繞過的 ACL 安全邊界),
  reviewer 必須使用同一 pack 離線重算檔案 SHA、數字、期間、單位與推論邊界,不得重下載。
  focused 簽核的 `review_method` 固定填 `offline_evidence_pack_independent_recalculation`。
- 每完成一篇 `independently_verified` 就只把該 note 與對應 evidence manifest 做成一個
  獨立 commit;不可累積三篇或多篇後一起提交。PDF/PNG pack 留在 `tmp/`,不得進版控。
- **`CLAUDE.md` 與 `AGENTS.md` 內容必須完全相同**——改任一檔就同步另一檔,改完
  `diff CLAUDE.md AGENTS.md` 確認為空(兩檔曾被不同 session 各自更新而分岔,
  導致後續 agent 讀到的入口文件缺關鍵規範)。
- 所有會寫回 `main` 的 Actions workflow 必須共用 `repo-main-writer` concurrency group、
  `queue: max`、實際開始時 checkout 最新 `main`；push/rebase 衝突必須標紅,不得 `exit 0`。
  Daily complete push 後必須確認 Pages latest build 已部署同一 commit。

## 架構速覽

```
fetch_tdcc.py    TDCC 股權分散週快照(opendata 直抓,免 token)→ tdcc_holding
                 ⚠ 自動下載僅供最新一週；缺週需另查集保歷史表，失敗 exit 0 不擋管線(Actions 綠≠成功)
fetch_daily.py   TWSE/TPEx 全市場批次五張原始表；FinMind 留事件/TAIEX 對帳備援/參考個股
                 → 還原價(除權息/分割自算)→ 五元素+觀察欄 → 族群層聚合
                 ⚠ 每張待補表每交易日各呼叫 TWSE/TPEx 一次；五表完整新日共 10 次免 token
                 ⚠ market_index:TWSE 報酬指數沿用價格 MI_INDEX，正式寫入 market/regime；
                   FinMind TAIEX 逐日交叉驗證、官方缺值才備援，雙邊不一致硬停；
                   TPEx 當月報酬指數 +1 req，仍屬非阻斷觀察層
                 ⚠ 往 2026-03-02(HISTORY_FLOOR)之前延伸歷史一律要 --db 指到別的檔案,
                   對正式 db 會被 argparse 擋下。實測接一個月 2026-02 上去,3~4 月既有
                   綜合分 51% 改變(rs20/dist_hi60 視窗一有更早資料就從 NULL 變有值)
                   → 會毀掉 as-seen 快照與重算歷史的可比性,且不可逆。score.py 同有 --db
                 ⚠ schema 新欄歷史回補用 --backfill-expanded-fields：只掃既有交易日與 NULL
                   欄位、自動 raw-only、可續跑；來源修正版才用 --force
                 ⚠ 18:07/19:07/21:47 在 23:40 前只落地價格/法人 checkpoint；
                   23:47 final pass 補三表、刷新 holding；次日 03:17 重試未發布日
                 ⚠ 官方 price 列若 OHLC 全空且量/額/筆數皆 0，衍生 trading_status=no_trade：
                   inst 只驗有效母體，其餘四表仍驗全 universe；該日不進 metrics/score/tier，
                   復牌後接續前一有效交易日，未被 price 嚴格驗證的缺口仍標紅
                 ⚠ 減資停牌整列缺席另查 TWSE/TPEx 官方預告：suspension_evidence 保存
                   日期限定 JSON/URL/取件時間/SHA，離線重算後只豁免 price/inst，三張
                   餘額表仍完整；無證據/無復牌日/衝突仍硬停，復牌日恢復必填。不可補零
                 ⚠ 本地與 Actions 評分前先 audit_raw_data；延遲補發布快照保留真實時間，
                   新快照晚於資料日次日台北09:00標 oos_eligible=false，不入成效樣本
                 ⚠ 當日 final pass 有台北 23:40 硬門檻；提前觸發不得凍結 OOS 或發布
                 ⚠ daily_schedule.py 以 UTC 日鎖定目標，跨 UTC 午夜至 10:00 前排程取前日；已發布則跳過
                 ⚠ 正式預設窗口回溯至上次發布後並核對交易日曆；下游失敗只推評分前暫存的 DB
                 ⚠ TWSE/TPEx 處置/注意依指定期間四表核對，整段通過才推進 coverage
                 日誌/API 次數/斷點續跑判讀見 README「Daily Fetch 日誌判讀與續跑語意」
                 另抓觀察層參考個股 REF_IDS(2330)收盤/外資持股 → ref_price/ref_holding 隔離表
audit_raw_data.py 唯讀稽核 current universe×price∪market 交易日的五表 grid、core/expanded
                 NULL、法人/借券公式、SQLite integrity、market canonical/provenance 與
                 market_index 覆蓋；exit 0/1/2
fetch_financials.py 財報四表(FinMind,月營收+損益表+資產負債表+現金流量表)
                 → month_revenue/financials/balance_sheet/cash_flow + fundamental_availability
                 first-seen 帳本;獨立月/季排程,不掛每日管線
                 範圍 = universe + REF_IDS(2330,供台積電觀察層研究)
                 月營收缺口以 TWSE/TPEx 官方 OpenAPI 補援;12 日首抓、每月 17 日
                 重驗(季報月由全抓順帶),並要求最新應公布月份完整,否則 workflow 標紅
score.py         族群內分位數排名(−2..+2,同分平均序位)→ 綜合分(3日平滑)→ tier(連2日確認)
ranking_views.py A領先/B風險/C籌碼/D基本面四個 tie-safe 族群內平行排名＋角色同儕、
                 peer sensitivity、Pareto；觀察層不改 Champion；C1/C2/C3 以同 spec 快照前瞻驗證
audit_ranking_views.py 唯讀檢查 A–D 覆蓋/tie/component/Pareto/peer sensitivity 與
                 append-only spec 進度；final pipeline 缺當日完整正式快照時硬停
build_dashboard.py → index.html + archive/日期.html(as-seen 快照,勿從 db 回填)
                 archive 同資料日首次建立後不覆寫;本地重跑只更新 index.html
                 台積電事件錨點發布到 research.html 市場議題；主頁不再重複事件 payload
db_ro.py         唯讀開啟 SQLite 的唯一入口(mode=ro + PRAGMA query_only)。
                 檔案不存在會報錯而非默默建空 db;validate.py 用它強制自己的
                 「讀 db 不寫 db」宣稱。分析腳本一律走這裡
hypotheses.py    事先登錄的可證偽假設(§⑪)。`spec_sha` 覆蓋規格欄位**與評估函式原始碼**
                 現行 H1v3／validation-v3 自 2026-11-07 後累積；原始端點＋期間內事件
                 計算報酬，不用四位還原價；H1／H1v2 的規格與程式均封存。
                 ——改任一邊即視為新假設、OOS 時鐘重新起算。登錄假設而非策略名單:
                 分辨兩個正交策略真差 ΔIC=0.02 需約 2.3 年,名次註定分不出來
validate.py      → reports/ 週報(§⑥=觀察因子 IC、§⑦=元素邊際貢獻、§⑧=tier 持續性、
                 §⑨=判讀強度、§⑩=淨成本下限、§⑪=登錄假設)。**§⑨⑩ 是讀其他節的前置**:
                 §⑨ 格數不是獨立樣本(前瞻窗重疊使日 IC 自相關 ≈ +0.6),配 Newey-West
                 後 composite_s 全期 t=+0.7 與 0 無法分辨;10 個成熟日 ≈ 1 個獨立觀測;
                 有效獨立觀測 <3 時刻意不報 SE/t,避免 OOS 剛成熟時吐出假精確的 t 值;
                 判讀門檻**不是 1.96**(MC 顯示那樣誤判率 10~24%),依有效獨立觀測分級
                 (<6→4.0、<12→3.0、<30→2.5、否則 2.4)。套上分級後全表只剩
                 s_resil 全期(t=−3.1)可分辨。
                 §⑩ 訊號 18:07 才產出 → close(d) 買不到,一律改隔日開盤並扣 0.585%
                 來回成本;真強固定持有 3 日(≈照 tier 進出)淨超額 −0.09%(t=−0.2)、
                 10 日 +1.41%(t=+1.4),**無一格 |t|>2 → 不得宣稱扣成本後仍有效**
config/          universe.csv(成員+主業)、groups.csv(族群定義)、candidates.csv(候選)
qual_notes.py    notes/qualitative/*.md(年報MD&A/法說會重點,人工撰寫)狀態追蹤+骨架建立
                 ⚠ 唯讀盤點工具,不抓資料;已有筆記的股票不會被要求重寫,除非模板版本升級
qual_evidence.py focused_v1 evidence pack 建立/渲染規劃/離線驗證;可提交 manifest
                 → notes/qualitative/evidence/,PDF/PNG → tmp/qualitative_evidence/(不進版控)
qual_review.py   focused_v1 機器輔助複核 triage(唯讀):claim 數字對 cited 頁全覆蓋比對
                 → tmp/qualitative_review/;HARD=缺頁/缺檔,未解決不得簽核;非簽核依據
research_queue.py 唯讀聚合正式筆記/H#/事件/財務覆蓋/候選議題與 A–D 四週輪掃;
                 notes/research_topics/ 是候選來源與路由,不自動改正式筆記、不進計分
knowledge_graph.py 將 topic claim/正式筆記 source 投影成研究中心雙視圖知識圖譜;
                 每條線 lint 證據層級、商業成熟度、材料性、集中度、期限與一跳邊界
```

資料表:原始 price(含成交筆數)/inst(買賣分項)/margin(流量與限額)/holding(持股股數、
可投資餘額與上限)/sbl(借券流量、調整、餘額與限額；單位=股)+ market(TAIEX canonical)+
market_provenance(逐日正式來源/TWSE/FinMind 原值/差異)+market_index(交易所官方報酬指數；
TWSE 為正式主來源、TPEx 為觀察層)+tdcc_holding(週頻)+
risk_flags(TWSE/TPEx 處置/注意公告)+trading_status(官方零交易 price 列的可重算衍生索引)
(依主鍵冪等 upsert；holding 當日初版只在 23:47
final pass 刷新一次)+ 衍生
price_adj/daily_metrics/daily_scores/group_metrics/market_daily(每次重建)。
舊制凍結:daily_scores_v1。**觀察層(TDCC 大戶/借券)未計分**,歸宿等 OOS 裁決
(WEEKLY_REVIEW §4-8「正式 as-seen 快照 ≥8 週」;快照自 2026-07-13 起算 →
約 2026-09-12 後,不是 TDCC 起始日 07-03 + 8 週)。**risk_flags(處置/注意)屬另一類**——
交易所官方認證的異常價量列管,設計上就是永久顯示用警示(儀表板紅框 badge),
不進 OOS 排程、不會變成計分項。**month_revenue/financials/balance_sheet/cash_flow/
fundamental_availability
(2026-07-09 起,`fetch_financials.py` 獨立填入)也是另一類**——FinMind 官方財報,
月/季頻、不進 daily_metrics/daily_scores,供 Universe 治理(R1 業務歸屬)等質化查證與
多視角 D 基本面觀察排名用;
financials/balance_sheet/cash_flow 是 FinMind 原生 type/value 窄表(EAV),非寬表；
fundamental_availability 只保存各資料期第一次被系統看見的時間,供 D 視角阻擋 look-ahead。
**`notes/qualitative/*.md`(2026-07-09 起)也是另一類**——年報 MD&A、法說會重點,人工
撰寫(非 FinMind、零自動抓取),供理解個股業務/商業模式用;`build_dashboard.py` 讀 meta
區塊把「最後更新/建議複核」狀態顯示成儀表板個股列的筆記 badge,點擊連到 GitHub 全文。
**ref_price/ref_holding 與 `notes/events/*.md`(2026-07-17 起)也是另一類**——台積電觀察層
(觀察層)的原料:前者是每日 FinMind 2330 收盤/外資持股隔離表(範圍旋鈕 =
`fetch_daily.py` 的 REF_IDS,不進任何衍生表、不併入 data_changed);後者是跨個股市場
事件錨點(法說會彙整,人工撰寫 + machine-readable meta,guidance 鍵逐一對應正式族群的
方向指引),`qual_notes.load_events()` 讀取、`build_dashboard.py` 將全文與結構化族群方向發布為
研究中心市場議題;每季法說後人工更新,`qual_notes.py --lint` 稽核格式(CI 同步跑)。
