# 每日檢視 Runbook(盤後 agent session / 人工)

> 每日資料由 GitHub Actions 台灣 18:07 先保存價格/法人原始 checkpoint，19:07 重試，
> 21:47 再提前排隊吸收 Actions 延遲；23:47 終版安全網，次日 03:17 再查是否漏發。
> 當日 `final-pass` 在台北 23:40 前會被拒絕。Actions 延遲或要人工補跑時，
> 應在官方資料齊全後執行同一條 `scripts/run_daily.py` 正式管線。
> 晚間 Actions 以 UTC 日期鎖定原交易日；延遲跨過台北午夜仍應補前一個交易日。
> 本文件是盤後想「確認執行狀況 + 討論今日資料」時的標準開場。
> 策略調整**不在每日做**——那走 `WEEKLY_REVIEW.md` 的門檻;每日只做確認、討論、資料修復。

## 步驟

日常簡報現包含 `operational_health.py` 的整合摘要：原始表、正式訊號、A–D、TDCC
完整級距與研究時效分項顯示。新月份營收待收齊列為資訊，不能誤報抓取失敗；正式資料或
發布缺口 exit 1，研究過期／部分觀察層降級保留警示、不阻擋完整日資料落地。
要連遠端 Pages 一起確認，執行 `python scripts/operational_health.py --check-pages`；
省略時明示 Pages 未查詢，不能把本機資料完整當作部署成功。
整合檢查以 universe 價格／大盤／評分的最新日期為準；若只落地較新的 checkpoint，
會如實顯示該日原始表或正式發布尚未完整。盤中／早場的未完整不等於 final pass 已失敗，
需配合執行模式與時間判讀，不能退回前一個完整評分日宣稱最新資料正常。

1. **`git pull`**(最重要的一步:db 在 git 裡,不 pull 就是在看舊資料)。
2. **Actions 狀態**:`gh run list --workflow daily-fetch.yml -L 5`。正常每個交易日有三筆
   提前排隊、一筆終版與一筆凌晨重試；已發布的排程顯示 skip。手動 Run workflow 預設是 `complete`，
   23:40 前觸發會因終版門檻標紅。
   若跨午夜 run 的 log 顯示「資料目標日」不是原排程交易日，視為排程邏輯故障，
   不得把隔日空資料當作正常完成。
   - 紅 → `gh run view <run-id> --log-failed`。常見:FinMind 限流(retry 已內建,
     偶發整批失敗隔日自癒)、Pages 部署偶發 `Deployment failed`(GitHub 端暫時性,
     重跑即可)，以及 TWSE／TPEx 任一官方原始表端點暫時失敗。每日抓取中途失敗時，
     Action 會先把已落地的 `data/` 以
     `每日抓取進度（未完成）` commit 回 repo，再刻意標紅；不會發布未完成的分數、
     OOS 快照或儀表板。重新執行會依 SQLite 缺口與事件 coverage 從未完成處接續，
     可多次補完。若下游失敗，確認只提交「保留評分前資料」，不要把工作目錄裡的半成品快照推回。
     五張原始表都是來源別落地：一個交易所成功、另一個失敗時，成功市場
     的資料會先保存，下次仍會補齊整個資料日後才允許發布。修復管線問題 → 本地驗證
     → commit + push,隔天生效。
   - 即使綠的,也掃一眼 log 裡的 stderr 警告(`!` 開頭):price_adj 缺列、
     無事件大跳空(疑減資)、before_price 對帳不符、**TDCC 下載/解析失敗**
     (fetch_tdcc 失敗是 exit 0,綠燈看不出來;唯一硬警報是簡報品質快檢的
     「tdcc_holding 最新快照 >10 天」——TDCC 週檔滾動後只能另查[歷史表](https://www.tdcc.com.tw/portal/zh/smWeb/qryStock)，應在週內補跑);
     另確認最新資料日的 `oos_signal_snapshots` 檔數與 quality JSON 的 `eligible` 一致。
     正常交易時為 121；若有官方價格列可驗證的零交易股票，應顯示例如
     `universe=121、eligible=120、excluded=[3587]`，而不是把法人缺列補成 0。
     未附 exclusion 證據的 120/121 仍是錯誤，該日不得計入 OOS)。
     大盤正式值以 TWSE 官方含息報酬指數為主；FinMind 未發布只代表待交叉驗證，不阻擋
     TWSE 值。若儀表板／簡報顯示 `FinMind 備援`，表示該日 TWSE 官方值暫缺，需後續確認；
     雙邊同日值不一致會硬停。兩邊都缺時才會在衍生表重建前標紅，並先把已落地的五表／
     TDCC 當成「每日抓取進度（未完成）」保存。
3. **今日簡報**:`python scripts/daily_brief.py`
   (唯讀)——資料鮮度、市場 regime、族群雷達、tier 升降、蓄勢候補進出、
   綜合分大變動、資料品質快檢。這就是討論議程。
4. **深入討論**:儀表板 https://dennisliuck.github.io/strong-weak-scanner/ hover 看
   個股評分來源;要查數字直接讀 `data/findmind.db`(daily_scores / daily_metrics /
   group_metrics,唯讀查詢)。
5. **發現資料問題 / Actions 延遲**:23:40 後執行
   `python scripts/run_daily.py`。它會只補 SQLite 缺口,
   原始資料未齊時拒絕正式發布；資料齊全才建立本地正式快照與儀表板,之後自行 review、
   commit + push。**發現策略問題**:記下來,累積到週六按 WEEKLY_REVIEW.md
   的 OOS 門檻判斷——單日數據永遠不是調旋鈕的理由。

## 歷史欄位回補不是每日補跑

若問題是 schema 新增欄位後舊列仍為 `NULL`，不要用 `run_daily.py` 或 `--force` 反覆重打。
先執行唯讀 `scripts/audit_raw_data.py`，再用 `fetch_daily.py
--backfill-expanded-fields --start <基期> --end <資料日>`；中斷後重跑同一命令會依欄位缺口
接續。audit PASS 後才重建 metrics／score／首頁，且不得重發既有 OOS snapshot 或 archive。
完整指令、退出碼、請求量與分段方式見 [RAW_DATA_BACKFILL.md](RAW_DATA_BACKFILL.md)。

## 停牌整列缺席與延遲補發布

價格缺列時，管線會自動查兩市場的官方減資預告，保存日期限定的 `suspension_evidence`。
只對已核對起訖的股票豁免 price／inst；三張餘額表仍須完整。若仍標紅，先看缺股與公告
查核日誌：來源失敗可續跑；無公告、無復牌日或日期／成交衝突要補來源查證，不能人工標
`no_trade`、移除 universe 或補零放行。一般臨時停牌未納入此自動減資契約。

補過去交易日使用 `python scripts/run_daily.py --end YYYY-MM-DD`，避免意外抓到今日尚未
終版的資料。省略 `--start` 時，若從 `--end` 往前推 `--days` 早於 2026-03-02，正式 db 會拒絕；請指定不早於該日的 `--start` 或縮短 `--days`。
管線先稽核原始五表，再評分與快照；發布後執行
`python scripts/operational_health.py --check-pages`，核對部署 SHA。新快照如晚於資料日
次日台北 09:00，會保留真實時間並明示延遲補發布，不進 OOS 成效樣本；既有 archive／OOS
不改寫。此門檻對假日採保守處理。

## 環境備忘

- Python 一律 `python ...`(python.org 3.12,PSF 簽章;勿改用 uv 自帶的未簽章 Python,
  Smart App Control 會擋 `_socket.pyd`,`fetch_*.py` 起不來)。
- 中文在 console 可能亂碼,檔案輸出 UTF-8 正常。
- 手動重跑每日管線:Actions 頁 `daily-fetch` → Run workflow,或本地跑
  `scripts/run_daily.py` 後 review、commit + push。兩者建立的正式快照地位相同；source
  只記錄 provenance。需無條件重抓來源修正版時才加 `--force`。
- 正式 DB 全期稽核：
  `python scripts/audit_raw_data.py`（SQLite 唯讀）。
