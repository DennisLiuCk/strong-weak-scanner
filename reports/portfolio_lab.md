# 同名單曝險與資金路徑實驗

資料迄日 2026-12-24；登錄 2026-12-28T13:43:50+08:00；版本 `risk-path-v4-20261228`。

配置更新與費用拆解另見 [allocation_research.md](allocation_research.md)。本頁保留完全等權的曝險對照。

用途是檢驗風險層，正式權重與 tier 不變。新設計的快照重播不是其 OOS；全部方案與成本均列示。

初始資金 1；前日確認的真強名單於隔日開盤等權調整，計算漂移、現金、買賣分項成本。
買費 0.1425%、賣費 0.4425%，另列單邊滑價 0／10bp；此為專案既有成本假設。
使用正規化報酬單位與期間內事件法，並非實體股數／現金股利結算。每日收盤估值，期末不強制賣出。
官方停牌鎖住持倉，沿用最後實價；復牌跳空一次認列。未經官方證明的缺價直接停止。
沿用舊市場 regime，不搜尋新門檻。現金目標遇停牌可能仍有曝險。

累積報酬／最大回撤只是已觀察模型路徑，沒有未來信賴區間；日均與差異用完整日曆配對 HAC。
主 lag=4，另列 lag=10／20。n/(lag+1) 是保守治理尺度、非量得獨立樣本；各方案不是獨立市場樣本。

## 現在能回答的問題

近期首次正式訊號重播共 4 個資金日；新資金設計仍是歷史探索。
少賠與擇時增量必須分開看。以下比較使用事後平均目標曝險相同的固定方案，只供機械拆解：

- REGIME_HALF 減 MATCH_REGIME_HALF：+0.000 (SE 不可估) pp／日；n=4，n/(lag+1)=0.80（啟發式），1 個連續段。
- REGIME_CASH 減 MATCH_REGIME_CASH：+0.000 (SE 不可估) pp／日；n=4，n/(lag+1)=0.80（啟發式），1 個連續段。

須結合誤差、所有成本／分段及新登錄前瞻判讀，不能以少賠直接認定旗標具有擇時能力。

## 歷史重播：現行母體、修訂後資料

訊號 144 日。

### 單邊滑價 0 bp

|方案|日數|累積 %（路徑）|最大回撤 %（路徑）|日均 pp ±HAC SE (t)|n/5／連續段|平均開盤曝險|雙向換手合計|成本／初始資金 pp|停牌持股日／未成交股日|
|---|---:|---:|---:|---|---|---:|---:|---:|---:|
|FULL|143|-39.258|-47.995|-0.284 ±0.301 (t=-0.9)|28.60／1|1.000|72.11|17.570|0／0|
|HALF|143|-19.577|-26.441|-0.136 ±0.150 (t=-0.9)|28.60／1|0.500|36.14|9.707|0／0|
|CASH|143|+0.000|0.000|+0.000 ±0.000 (t 不可估)|28.60／1|0.000|0.00|0.000|0／0|
|REGIME_HALF|143|-22.892|-28.561|-0.156 ±0.189 (t=-0.8)|28.60／1|0.720|54.64|14.520|0／0|
|REGIME_CASH|143|-6.919|-13.319|-0.037 ±0.126 (t=-0.3)|28.60／1|0.441|38.20|10.708|0／0|
|MATCH_REGIME_HALF|143|-28.370|-36.543|-0.200 ±0.217 (t=-0.9)|28.60／1|0.720|51.99|13.410|0／0|
|MATCH_REGIME_CASH|143|-17.198|-23.551|-0.120 ±0.132 (t=-0.9)|28.60／1|0.441|31.86|8.645|0／0|

配對日報酬差（左方案減右方案，pp／日）：

|比較|日別|lag|差異 ±SE (t)|日數|n/(lag+1)|連續段|
|---|---|---:|---|---:|---:|---:|
|HALF_minus_FULL|all|4|+0.148 ±0.151 (t=+1.0)|143|28.60|1|
|HALF_minus_FULL|all|10|+0.148 ±0.128 (t=+1.2)|143|13.00|1|
|HALF_minus_FULL|all|20|+0.148 ±0.127 (t=+1.2)|143|6.81|1|
|HALF_minus_FULL|full_up_days_ex_post|4|-1.287 ±0.151 (t=-8.5)|68|13.60|36|
|HALF_minus_FULL|full_up_days_ex_post|10|-1.287 ±0.154 (t=-8.4)|68|6.18|36|
|HALF_minus_FULL|full_up_days_ex_post|20|-1.287 ±0.145 (t=-8.9)|68|3.24|36|
|HALF_minus_FULL|full_down_days_ex_post|4|+1.449 ±0.161 (t=+9.0)|75|15.00|35|
|HALF_minus_FULL|full_down_days_ex_post|10|+1.449 ±0.188 (t=+7.7)|75|6.82|35|
|HALF_minus_FULL|full_down_days_ex_post|20|+1.449 ±0.217 (t=+6.7)|75|3.57|35|
|CASH_minus_FULL|all|4|+0.284 ±0.301 (t=+0.9)|143|28.60|1|
|CASH_minus_FULL|all|10|+0.284 ±0.254 (t=+1.1)|143|13.00|1|
|CASH_minus_FULL|all|20|+0.284 ±0.252 (t=+1.1)|143|6.81|1|
|CASH_minus_FULL|full_up_days_ex_post|4|-2.579 ±0.305 (t=-8.5)|68|13.60|36|
|CASH_minus_FULL|full_up_days_ex_post|10|-2.579 ±0.310 (t=-8.3)|68|6.18|36|
|CASH_minus_FULL|full_up_days_ex_post|20|-2.579 ±0.293 (t=-8.8)|68|3.24|36|
|CASH_minus_FULL|full_down_days_ex_post|4|+2.880 ±0.320 (t=+9.0)|75|15.00|35|
|CASH_minus_FULL|full_down_days_ex_post|10|+2.880 ±0.373 (t=+7.7)|75|6.82|35|
|CASH_minus_FULL|full_down_days_ex_post|20|+2.880 ±0.430 (t=+6.7)|75|3.57|35|
|REGIME_HALF_minus_FULL|all|4|+0.128 ±0.132 (t=+1.0)|143|28.60|1|
|REGIME_HALF_minus_FULL|all|10|+0.128 ±0.117 (t=+1.1)|143|13.00|1|
|REGIME_HALF_minus_FULL|all|20|+0.128 ±0.119 (t=+1.1)|143|6.81|1|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|4|-0.895 ±0.199 (t=-4.5)|68|13.60|36|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|10|-0.895 ±0.212 (t=-4.2)|68|6.18|36|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|20|-0.895 ±0.235 (t=-3.8)|68|3.24|36|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|4|+1.055 ±0.208 (t=+5.1)|75|15.00|35|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|10|+1.055 ±0.257 (t=+4.1)|75|6.82|35|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|20|+1.055 ±0.309 (t=+3.4)|75|3.57|35|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|4|+0.044 ±0.066 (t=+0.7)|143|28.60|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|10|+0.044 ±0.058 (t=+0.7)|143|13.00|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|20|+0.044 ±0.057 (t=+0.8)|143|6.81|1|
|REGIME_CASH_minus_FULL|all|4|+0.247 ±0.264 (t=+0.9)|143|28.60|1|
|REGIME_CASH_minus_FULL|all|10|+0.247 ±0.231 (t=+1.1)|143|13.00|1|
|REGIME_CASH_minus_FULL|all|20|+0.247 ±0.234 (t=+1.1)|143|6.81|1|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|4|-1.798 ±0.399 (t=-4.5)|68|13.60|36|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|10|-1.798 ±0.426 (t=-4.2)|68|6.18|36|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|20|-1.798 ±0.472 (t=-3.8)|68|3.24|36|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|4|+2.101 ±0.414 (t=+5.1)|75|15.00|35|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|10|+2.101 ±0.510 (t=+4.1)|75|6.82|35|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|20|+2.101 ±0.614 (t=+3.4)|75|3.57|35|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|4|+0.082 ±0.131 (t=+0.6)|143|28.60|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|10|+0.082 ±0.116 (t=+0.7)|143|13.00|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|20|+0.082 ±0.112 (t=+0.7)|143|6.81|1|

### 單邊滑價 10 bp

|方案|日數|累積 %（路徑）|最大回撤 %（路徑）|日均 pp ±HAC SE (t)|n/5／連續段|平均開盤曝險|雙向換手合計|成本／初始資金 pp|停牌持股日／未成交股日|
|---|---:|---:|---:|---|---|---:|---:|---:|---:|
|FULL|143|-43.494|-50.658|-0.335 ±0.302 (t=-1.1)|28.60／1|1.000|72.09|22.846|0／0|
|HALF|143|-22.435|-28.352|-0.162 ±0.150 (t=-1.1)|28.60／1|0.500|36.14|12.826|0／0|
|CASH|143|+0.000|0.000|+0.000 ±0.000 (t 不可估)|28.60／1|0.000|0.00|0.000|0／0|
|REGIME_HALF|143|-27.001|-31.921|-0.195 ±0.189 (t=-1.0)|28.60／1|0.720|54.63|18.999|0／0|
|REGIME_CASH|143|-10.416|-13.712|-0.064 ±0.126 (t=-0.5)|28.60／1|0.441|38.19|14.095|0／0|
|MATCH_REGIME_HALF|143|-32.005|-38.902|-0.236 ±0.217 (t=-1.1)|28.60／1|0.720|51.98|17.590|0／0|
|MATCH_REGIME_CASH|143|-19.797|-25.304|-0.142 ±0.132 (t=-1.1)|28.60／1|0.441|31.86|11.446|0／0|

配對日報酬差（左方案減右方案，pp／日）：

|比較|日別|lag|差異 ±SE (t)|日數|n/(lag+1)|連續段|
|---|---|---:|---|---:|---:|---:|
|HALF_minus_FULL|all|4|+0.173 ±0.151 (t=+1.1)|143|28.60|1|
|HALF_minus_FULL|all|10|+0.173 ±0.128 (t=+1.3)|143|13.00|1|
|HALF_minus_FULL|all|20|+0.173 ±0.128 (t=+1.4)|143|6.81|1|
|HALF_minus_FULL|full_up_days_ex_post|4|-1.280 ±0.153 (t=-8.4)|67|13.40|35|
|HALF_minus_FULL|full_up_days_ex_post|10|-1.280 ±0.158 (t=-8.1)|67|6.09|35|
|HALF_minus_FULL|full_up_days_ex_post|20|-1.280 ±0.154 (t=-8.3)|67|3.19|35|
|HALF_minus_FULL|full_down_days_ex_post|4|+1.454 ±0.159 (t=+9.2)|76|15.20|34|
|HALF_minus_FULL|full_down_days_ex_post|10|+1.454 ±0.184 (t=+7.9)|76|6.91|34|
|HALF_minus_FULL|full_down_days_ex_post|20|+1.454 ±0.209 (t=+7.0)|76|3.62|34|
|CASH_minus_FULL|all|4|+0.335 ±0.302 (t=+1.1)|143|28.60|1|
|CASH_minus_FULL|all|10|+0.335 ±0.254 (t=+1.3)|143|13.00|1|
|CASH_minus_FULL|all|20|+0.335 ±0.252 (t=+1.3)|143|6.81|1|
|CASH_minus_FULL|full_up_days_ex_post|4|-2.564 ±0.308 (t=-8.3)|67|13.40|35|
|CASH_minus_FULL|full_up_days_ex_post|10|-2.564 ±0.318 (t=-8.1)|67|6.09|35|
|CASH_minus_FULL|full_up_days_ex_post|20|-2.564 ±0.311 (t=-8.2)|67|3.19|35|
|CASH_minus_FULL|full_down_days_ex_post|4|+2.890 ±0.316 (t=+9.1)|76|15.20|34|
|CASH_minus_FULL|full_down_days_ex_post|10|+2.890 ±0.366 (t=+7.9)|76|6.91|34|
|CASH_minus_FULL|full_down_days_ex_post|20|+2.890 ±0.414 (t=+7.0)|76|3.62|34|
|REGIME_HALF_minus_FULL|all|4|+0.140 ±0.133 (t=+1.1)|143|28.60|1|
|REGIME_HALF_minus_FULL|all|10|+0.140 ±0.118 (t=+1.2)|143|13.00|1|
|REGIME_HALF_minus_FULL|all|20|+0.140 ±0.121 (t=+1.2)|143|6.81|1|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|4|-0.897 ±0.200 (t=-4.5)|67|13.40|35|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|10|-0.897 ±0.216 (t=-4.2)|67|6.09|35|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|20|-0.897 ±0.241 (t=-3.7)|67|3.19|35|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|4|+1.054 ±0.206 (t=+5.1)|76|15.20|34|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|10|+1.054 ±0.254 (t=+4.1)|76|6.91|34|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|20|+1.054 ±0.304 (t=+3.5)|76|3.62|34|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|4|+0.042 ±0.066 (t=+0.6)|143|28.60|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|10|+0.042 ±0.060 (t=+0.7)|143|13.00|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|20|+0.042 ±0.059 (t=+0.7)|143|6.81|1|
|REGIME_CASH_minus_FULL|all|4|+0.271 ±0.265 (t=+1.0)|143|28.60|1|
|REGIME_CASH_minus_FULL|all|10|+0.271 ±0.234 (t=+1.2)|143|13.00|1|
|REGIME_CASH_minus_FULL|all|20|+0.271 ±0.239 (t=+1.1)|143|6.81|1|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|4|-1.802 ±0.402 (t=-4.5)|67|13.40|35|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|10|-1.802 ±0.434 (t=-4.2)|67|6.09|35|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|20|-1.802 ±0.485 (t=-3.7)|67|3.19|35|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|4|+2.098 ±0.410 (t=+5.1)|76|15.20|34|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|10|+2.098 ±0.505 (t=+4.2)|76|6.91|34|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|20|+2.098 ±0.603 (t=+3.5)|76|3.62|34|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|4|+0.078 ±0.132 (t=+0.6)|143|28.60|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|10|+0.078 ±0.118 (t=+0.7)|143|13.00|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|20|+0.078 ±0.116 (t=+0.7)|143|6.81|1|

## 首次正式快照連續段重播（2026-12-18 起，不跨歷史缺口）：新資金設計，非其 OOS

訊號 5 日。

### 單邊滑價 0 bp

|方案|日數|累積 %（路徑）|最大回撤 %（路徑）|日均 pp ±HAC SE (t)|n/5／連續段|平均開盤曝險|雙向換手合計|成本／初始資金 pp|停牌持股日／未成交股日|
|---|---:|---:|---:|---|---|---:|---:|---:|---:|
|FULL|4|-2.157|-3.926|-0.523 (SE 不可估)|0.80／1|1.000|2.33|0.529|0／0|
|HALF|4|-1.078|-1.972|-0.266 (SE 不可估)|0.80／1|0.500|1.16|0.263|0／0|
|CASH|4|+0.000|0.000|+0.000 (SE 不可估)|0.80／1|0.000|0.00|0.000|0／0|
|REGIME_HALF|4|-1.078|-1.972|-0.266 (SE 不可估)|0.80／1|0.500|1.16|0.263|0／0|
|REGIME_CASH|4|+0.000|0.000|+0.000 (SE 不可估)|0.80／1|0.000|0.00|0.000|0／0|
|MATCH_REGIME_HALF|4|-1.078|-1.972|-0.266 (SE 不可估)|0.80／1|0.500|1.16|0.263|0／0|
|MATCH_REGIME_CASH|4|+0.000|0.000|+0.000 (SE 不可估)|0.80／1|0.000|0.00|0.000|0／0|

配對日報酬差（左方案減右方案，pp／日）：

|比較|日別|lag|差異 ±SE (t)|日數|n/(lag+1)|連續段|
|---|---|---:|---|---:|---:|---:|
|HALF_minus_FULL|all|4|+0.258 (SE 不可估)|4|0.80|1|
|HALF_minus_FULL|all|10|+0.258 (SE 不可估)|4|0.36|1|
|HALF_minus_FULL|all|20|+0.258 (SE 不可估)|4|0.19|1|
|HALF_minus_FULL|full_up_days_ex_post|4|-0.462 (SE 不可估)|2|0.40|2|
|HALF_minus_FULL|full_up_days_ex_post|10|-0.462 (SE 不可估)|2|0.18|2|
|HALF_minus_FULL|full_up_days_ex_post|20|-0.462 (SE 不可估)|2|0.10|2|
|HALF_minus_FULL|full_down_days_ex_post|4|+0.978 (SE 不可估)|2|0.40|1|
|HALF_minus_FULL|full_down_days_ex_post|10|+0.978 (SE 不可估)|2|0.18|1|
|HALF_minus_FULL|full_down_days_ex_post|20|+0.978 (SE 不可估)|2|0.10|1|
|CASH_minus_FULL|all|4|+0.523 (SE 不可估)|4|0.80|1|
|CASH_minus_FULL|all|10|+0.523 (SE 不可估)|4|0.36|1|
|CASH_minus_FULL|all|20|+0.523 (SE 不可估)|4|0.19|1|
|CASH_minus_FULL|full_up_days_ex_post|4|-0.917 (SE 不可估)|2|0.40|2|
|CASH_minus_FULL|full_up_days_ex_post|10|-0.917 (SE 不可估)|2|0.18|2|
|CASH_minus_FULL|full_up_days_ex_post|20|-0.917 (SE 不可估)|2|0.10|2|
|CASH_minus_FULL|full_down_days_ex_post|4|+1.964 (SE 不可估)|2|0.40|1|
|CASH_minus_FULL|full_down_days_ex_post|10|+1.964 (SE 不可估)|2|0.18|1|
|CASH_minus_FULL|full_down_days_ex_post|20|+1.964 (SE 不可估)|2|0.10|1|
|REGIME_HALF_minus_FULL|all|4|+0.258 (SE 不可估)|4|0.80|1|
|REGIME_HALF_minus_FULL|all|10|+0.258 (SE 不可估)|4|0.36|1|
|REGIME_HALF_minus_FULL|all|20|+0.258 (SE 不可估)|4|0.19|1|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|4|-0.462 (SE 不可估)|2|0.40|2|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|10|-0.462 (SE 不可估)|2|0.18|2|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|20|-0.462 (SE 不可估)|2|0.10|2|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|4|+0.978 (SE 不可估)|2|0.40|1|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|10|+0.978 (SE 不可估)|2|0.18|1|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|20|+0.978 (SE 不可估)|2|0.10|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|4|+0.000 (SE 不可估)|4|0.80|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|10|+0.000 (SE 不可估)|4|0.36|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|20|+0.000 (SE 不可估)|4|0.19|1|
|REGIME_CASH_minus_FULL|all|4|+0.523 (SE 不可估)|4|0.80|1|
|REGIME_CASH_minus_FULL|all|10|+0.523 (SE 不可估)|4|0.36|1|
|REGIME_CASH_minus_FULL|all|20|+0.523 (SE 不可估)|4|0.19|1|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|4|-0.917 (SE 不可估)|2|0.40|2|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|10|-0.917 (SE 不可估)|2|0.18|2|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|20|-0.917 (SE 不可估)|2|0.10|2|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|4|+1.964 (SE 不可估)|2|0.40|1|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|10|+1.964 (SE 不可估)|2|0.18|1|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|20|+1.964 (SE 不可估)|2|0.10|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|4|+0.000 (SE 不可估)|4|0.80|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|10|+0.000 (SE 不可估)|4|0.36|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|20|+0.000 (SE 不可估)|4|0.19|1|

### 單邊滑價 10 bp

|方案|日數|累積 %（路徑）|最大回撤 %（路徑）|日均 pp ±HAC SE (t)|n/5／連續段|平均開盤曝險|雙向換手合計|成本／初始資金 pp|停牌持股日／未成交股日|
|---|---:|---:|---:|---|---|---:|---:|---:|---:|
|FULL|4|-2.385|-3.999|-0.582 (SE 不可估)|0.80／1|1.000|2.33|0.760|0／0|
|HALF|4|-1.193|-2.009|-0.295 (SE 不可估)|0.80／1|0.500|1.16|0.379|0／0|
|CASH|4|+0.000|0.000|+0.000 (SE 不可估)|0.80／1|0.000|0.00|0.000|0／0|
|REGIME_HALF|4|-1.193|-2.009|-0.295 (SE 不可估)|0.80／1|0.500|1.16|0.379|0／0|
|REGIME_CASH|4|+0.000|0.000|+0.000 (SE 不可估)|0.80／1|0.000|0.00|0.000|0／0|
|MATCH_REGIME_HALF|4|-1.193|-2.009|-0.295 (SE 不可估)|0.80／1|0.500|1.16|0.379|0／0|
|MATCH_REGIME_CASH|4|+0.000|0.000|+0.000 (SE 不可估)|0.80／1|0.000|0.00|0.000|0／0|

配對日報酬差（左方案減右方案，pp／日）：

|比較|日別|lag|差異 ±SE (t)|日數|n/(lag+1)|連續段|
|---|---|---:|---|---:|---:|---:|
|HALF_minus_FULL|all|4|+0.287 (SE 不可估)|4|0.80|1|
|HALF_minus_FULL|all|10|+0.287 (SE 不可估)|4|0.36|1|
|HALF_minus_FULL|all|20|+0.287 (SE 不可估)|4|0.19|1|
|HALF_minus_FULL|full_up_days_ex_post|4|-0.422 (SE 不可估)|2|0.40|2|
|HALF_minus_FULL|full_up_days_ex_post|10|-0.422 (SE 不可估)|2|0.18|2|
|HALF_minus_FULL|full_up_days_ex_post|20|-0.422 (SE 不可估)|2|0.10|2|
|HALF_minus_FULL|full_down_days_ex_post|4|+0.996 (SE 不可估)|2|0.40|1|
|HALF_minus_FULL|full_down_days_ex_post|10|+0.996 (SE 不可估)|2|0.18|1|
|HALF_minus_FULL|full_down_days_ex_post|20|+0.996 (SE 不可估)|2|0.10|1|
|CASH_minus_FULL|all|4|+0.582 (SE 不可估)|4|0.80|1|
|CASH_minus_FULL|all|10|+0.582 (SE 不可估)|4|0.36|1|
|CASH_minus_FULL|all|20|+0.582 (SE 不可估)|4|0.19|1|
|CASH_minus_FULL|full_up_days_ex_post|4|-0.838 (SE 不可估)|2|0.40|2|
|CASH_minus_FULL|full_up_days_ex_post|10|-0.838 (SE 不可估)|2|0.18|2|
|CASH_minus_FULL|full_up_days_ex_post|20|-0.838 (SE 不可估)|2|0.10|2|
|CASH_minus_FULL|full_down_days_ex_post|4|+2.001 (SE 不可估)|2|0.40|1|
|CASH_minus_FULL|full_down_days_ex_post|10|+2.001 (SE 不可估)|2|0.18|1|
|CASH_minus_FULL|full_down_days_ex_post|20|+2.001 (SE 不可估)|2|0.10|1|
|REGIME_HALF_minus_FULL|all|4|+0.287 (SE 不可估)|4|0.80|1|
|REGIME_HALF_minus_FULL|all|10|+0.287 (SE 不可估)|4|0.36|1|
|REGIME_HALF_minus_FULL|all|20|+0.287 (SE 不可估)|4|0.19|1|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|4|-0.422 (SE 不可估)|2|0.40|2|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|10|-0.422 (SE 不可估)|2|0.18|2|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|20|-0.422 (SE 不可估)|2|0.10|2|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|4|+0.996 (SE 不可估)|2|0.40|1|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|10|+0.996 (SE 不可估)|2|0.18|1|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|20|+0.996 (SE 不可估)|2|0.10|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|4|+0.000 (SE 不可估)|4|0.80|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|10|+0.000 (SE 不可估)|4|0.36|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|20|+0.000 (SE 不可估)|4|0.19|1|
|REGIME_CASH_minus_FULL|all|4|+0.582 (SE 不可估)|4|0.80|1|
|REGIME_CASH_minus_FULL|all|10|+0.582 (SE 不可估)|4|0.36|1|
|REGIME_CASH_minus_FULL|all|20|+0.582 (SE 不可估)|4|0.19|1|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|4|-0.838 (SE 不可估)|2|0.40|2|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|10|-0.838 (SE 不可估)|2|0.18|2|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|20|-0.838 (SE 不可估)|2|0.10|2|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|4|+2.001 (SE 不可估)|2|0.40|1|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|10|+2.001 (SE 不可估)|2|0.18|1|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|20|+2.001 (SE 不可估)|2|0.10|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|4|+0.000 (SE 不可估)|4|0.80|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|10|+0.000 (SE 不可估)|4|0.36|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|20|+0.000 (SE 不可估)|4|0.19|1|

## 資金設計登錄後前瞻

訊號 0 日。

### 單邊滑價 0 bp

|方案|日數|累積 %（路徑）|最大回撤 %（路徑）|日均 pp ±HAC SE (t)|n/5／連續段|平均開盤曝險|雙向換手合計|成本／初始資金 pp|停牌持股日／未成交股日|
|---|---:|---:|---:|---|---|---:|---:|---:|---:|
|FULL|0|—|—|SE 不可估|0／0|—|—|—|—|
|HALF|0|—|—|SE 不可估|0／0|—|—|—|—|
|CASH|0|—|—|SE 不可估|0／0|—|—|—|—|
|REGIME_HALF|0|—|—|SE 不可估|0／0|—|—|—|—|
|REGIME_CASH|0|—|—|SE 不可估|0／0|—|—|—|—|
|MATCH_REGIME_HALF|0|—|—|SE 不可估|0／0|—|—|—|—|
|MATCH_REGIME_CASH|0|—|—|SE 不可估|0／0|—|—|—|—|

配對日報酬差（左方案減右方案，pp／日）：

|比較|日別|lag|差異 ±SE (t)|日數|n/(lag+1)|連續段|
|---|---|---:|---|---:|---:|---:|

### 單邊滑價 10 bp

|方案|日數|累積 %（路徑）|最大回撤 %（路徑）|日均 pp ±HAC SE (t)|n/5／連續段|平均開盤曝險|雙向換手合計|成本／初始資金 pp|停牌持股日／未成交股日|
|---|---:|---:|---:|---|---|---:|---:|---:|---:|
|FULL|0|—|—|SE 不可估|0／0|—|—|—|—|
|HALF|0|—|—|SE 不可估|0／0|—|—|—|—|
|CASH|0|—|—|SE 不可估|0／0|—|—|—|—|
|REGIME_HALF|0|—|—|SE 不可估|0／0|—|—|—|—|
|REGIME_CASH|0|—|—|SE 不可估|0／0|—|—|—|—|
|MATCH_REGIME_HALF|0|—|—|SE 不可估|0／0|—|—|—|—|
|MATCH_REGIME_CASH|0|—|—|SE 不可估|0／0|—|—|—|—|

配對日報酬差（左方案減右方案，pp／日）：

|比較|日別|lag|差異 ±SE (t)|日數|n/(lag+1)|連續段|
|---|---|---:|---|---:|---:|---:|

## 推論邊界

FULL 上漲／下跌日是事後分桶，只用來揭露錯過反彈與避跌代價。MATCH 是事後平均「目標」曝險，
不是可事先交易的策略，也不是精確匹配實際曝險。不能只憑比滿倉少賠宣稱擇時有效。

歷史母體存活／修訂偏誤、看過行情才設計、單段壓力行情、停牌估值、漲跌停與容量均限制解讀。
前瞻固定檢視 10／20／40 日，保留全部方案及成本；僅分配下一輪研究資源，不自動採用風控。

完整現金／持倉／成交／估值來源在 `portfolio_lab_paths.json.gz`；精簡統計在 `portfolio_lab.json`。
獨立 Decimal 價格與分段線性資金重算結果在 `portfolio_lab_acceptance.json`。

執行環境：Python 3.12.10，Windows-11-10.0.26300-SP0；utf8_mode=1，PYTHONUTF8=None，PYTHONIOENCODING=None。
