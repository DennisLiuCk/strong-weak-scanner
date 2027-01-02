# 同名單曝險與資金路徑實驗

資料迄日 2026-12-31；登錄 2026-12-28T13:43:50+08:00；版本 `risk-path-v4-20261228`。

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

近期首次正式訊號重播共 8 個資金日；新資金設計仍是歷史探索。
少賠與擇時增量必須分開看。以下比較使用事後平均目標曝險相同的固定方案，只供機械拆解：

- REGIME_HALF 減 MATCH_REGIME_HALF：+0.000 (SE 不可估) pp／日；n=8，n/(lag+1)=1.60（啟發式），1 個連續段。
- REGIME_CASH 減 MATCH_REGIME_CASH：+0.000 (SE 不可估) pp／日；n=8，n/(lag+1)=1.60（啟發式），1 個連續段。

須結合誤差、所有成本／分段及新登錄前瞻判讀，不能以少賠直接認定旗標具有擇時能力。

## 歷史重播：現行母體、修訂後資料

訊號 148 日。

### 單邊滑價 0 bp

|方案|日數|累積 %（路徑）|最大回撤 %（路徑）|日均 pp ±HAC SE (t)|n/5／連續段|平均開盤曝險|雙向換手合計|成本／初始資金 pp|停牌持股日／未成交股日|
|---|---:|---:|---:|---|---|---:|---:|---:|---:|
|FULL|147|-39.198|-47.995|-0.275 ±0.293 (t=-0.9)|29.40／1|1.000|73.39|17.796|0／0|
|HALF|147|-19.528|-26.441|-0.132 ±0.146 (t=-0.9)|29.40／1|0.500|36.78|9.856|0／0|
|CASH|147|+0.000|0.000|+0.000 ±0.000 (t 不可估)|29.40／1|0.000|0.00|0.000|0／0|
|REGIME_HALF|147|-22.845|-28.561|-0.152 ±0.184 (t=-0.8)|29.40／1|0.714|55.28|14.663|0／0|
|REGIME_CASH|147|-6.919|-13.319|-0.036 ±0.123 (t=-0.3)|29.40／1|0.429|38.20|10.708|0／0|
|MATCH_REGIME_HALF|147|-28.075|-36.281|-0.192 ±0.209 (t=-0.9)|29.40／1|0.714|52.47|13.504|0／0|
|MATCH_REGIME_CASH|147|-16.674|-22.960|-0.113 ±0.125 (t=-0.9)|29.40／1|0.429|31.54|8.560|0／0|

配對日報酬差（左方案減右方案，pp／日）：

|比較|日別|lag|差異 ±SE (t)|日數|n/(lag+1)|連續段|
|---|---|---:|---|---:|---:|---:|
|HALF_minus_FULL|all|4|+0.143 ±0.147 (t=+1.0)|147|29.40|1|
|HALF_minus_FULL|all|10|+0.143 ±0.125 (t=+1.1)|147|13.36|1|
|HALF_minus_FULL|all|20|+0.143 ±0.125 (t=+1.1)|147|7.00|1|
|HALF_minus_FULL|full_up_days_ex_post|4|-1.292 ±0.149 (t=-8.7)|69|13.80|37|
|HALF_minus_FULL|full_up_days_ex_post|10|-1.292 ±0.151 (t=-8.5)|69|6.27|37|
|HALF_minus_FULL|full_up_days_ex_post|20|-1.292 ±0.143 (t=-9.0)|69|3.29|37|
|HALF_minus_FULL|full_down_days_ex_post|4|+1.413 ±0.158 (t=+8.9)|78|15.60|37|
|HALF_minus_FULL|full_down_days_ex_post|10|+1.413 ±0.185 (t=+7.6)|78|7.09|37|
|HALF_minus_FULL|full_down_days_ex_post|20|+1.413 ±0.212 (t=+6.7)|78|3.71|37|
|CASH_minus_FULL|all|4|+0.275 ±0.293 (t=+0.9)|147|29.40|1|
|CASH_minus_FULL|all|10|+0.275 ±0.248 (t=+1.1)|147|13.36|1|
|CASH_minus_FULL|all|20|+0.275 ±0.246 (t=+1.1)|147|7.00|1|
|CASH_minus_FULL|full_up_days_ex_post|4|-2.587 ±0.300 (t=-8.6)|69|13.80|37|
|CASH_minus_FULL|full_up_days_ex_post|10|-2.587 ±0.305 (t=-8.5)|69|6.27|37|
|CASH_minus_FULL|full_up_days_ex_post|20|-2.587 ±0.288 (t=-9.0)|69|3.29|37|
|CASH_minus_FULL|full_down_days_ex_post|4|+2.808 ±0.315 (t=+8.9)|78|15.60|37|
|CASH_minus_FULL|full_down_days_ex_post|10|+2.808 ±0.367 (t=+7.6)|78|7.09|37|
|CASH_minus_FULL|full_down_days_ex_post|20|+2.808 ±0.421 (t=+6.7)|78|3.71|37|
|REGIME_HALF_minus_FULL|all|4|+0.124 ±0.129 (t=+1.0)|147|29.40|1|
|REGIME_HALF_minus_FULL|all|10|+0.124 ±0.114 (t=+1.1)|147|13.36|1|
|REGIME_HALF_minus_FULL|all|20|+0.124 ±0.116 (t=+1.1)|147|7.00|1|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|4|-0.905 ±0.196 (t=-4.6)|69|13.80|37|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|10|-0.905 ±0.210 (t=-4.3)|69|6.27|37|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|20|-0.905 ±0.232 (t=-3.9)|69|3.29|37|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|4|+1.034 ±0.201 (t=+5.2)|78|15.60|37|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|10|+1.034 ±0.248 (t=+4.2)|78|7.09|37|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|20|+1.034 ±0.297 (t=+3.5)|78|3.71|37|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|4|+0.041 ±0.063 (t=+0.6)|147|29.40|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|10|+0.041 ±0.056 (t=+0.7)|147|13.36|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|20|+0.041 ±0.055 (t=+0.7)|147|7.00|1|
|REGIME_CASH_minus_FULL|all|4|+0.239 ±0.257 (t=+0.9)|147|29.40|1|
|REGIME_CASH_minus_FULL|all|10|+0.239 ±0.226 (t=+1.1)|147|13.36|1|
|REGIME_CASH_minus_FULL|all|20|+0.239 ±0.229 (t=+1.0)|147|7.00|1|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|4|-1.817 ±0.393 (t=-4.6)|69|13.80|37|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|10|-1.817 ±0.421 (t=-4.3)|69|6.27|37|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|20|-1.817 ±0.468 (t=-3.9)|69|3.29|37|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|4|+2.058 ±0.399 (t=+5.2)|78|15.60|37|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|10|+2.058 ±0.493 (t=+4.2)|78|7.09|37|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|20|+2.058 ±0.590 (t=+3.5)|78|3.71|37|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|4|+0.076 ±0.126 (t=+0.6)|147|29.40|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|10|+0.076 ±0.111 (t=+0.7)|147|13.36|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|20|+0.076 ±0.107 (t=+0.7)|147|7.00|1|

### 單邊滑價 10 bp

|方案|日數|累積 %（路徑）|最大回撤 %（路徑）|日均 pp ±HAC SE (t)|n/5／連續段|平均開盤曝險|雙向換手合計|成本／初始資金 pp|停牌持股日／未成交股日|
|---|---:|---:|---:|---|---|---:|---:|---:|---:|
|FULL|147|-43.511|-50.658|-0.325 ±0.294 (t=-1.1)|29.40／1|1.000|73.37|23.127|0／0|
|HALF|147|-22.437|-28.352|-0.157 ±0.146 (t=-1.1)|29.40／1|0.500|36.77|13.019|0／0|
|CASH|147|+0.000|0.000|+0.000 ±0.000 (t 不可估)|29.40／1|0.000|0.00|0.000|0／0|
|REGIME_HALF|147|-27.003|-31.921|-0.189 ±0.184 (t=-1.0)|29.40／1|0.714|55.27|19.180|0／0|
|REGIME_CASH|147|-10.416|-13.712|-0.062 ±0.123 (t=-0.5)|29.40／1|0.429|38.19|14.095|0／0|
|MATCH_REGIME_HALF|147|-31.758|-38.630|-0.228 ±0.209 (t=-1.1)|29.40／1|0.714|52.46|17.711|0／0|
|MATCH_REGIME_CASH|147|-19.264|-24.679|-0.134 ±0.125 (t=-1.1)|29.40／1|0.429|31.54|11.335|0／0|

配對日報酬差（左方案減右方案，pp／日）：

|比較|日別|lag|差異 ±SE (t)|日數|n/(lag+1)|連續段|
|---|---|---:|---|---:|---:|---:|
|HALF_minus_FULL|all|4|+0.168 ±0.147 (t=+1.1)|147|29.40|1|
|HALF_minus_FULL|all|10|+0.168 ±0.125 (t=+1.3)|147|13.36|1|
|HALF_minus_FULL|all|20|+0.168 ±0.125 (t=+1.3)|147|7.00|1|
|HALF_minus_FULL|full_up_days_ex_post|4|-1.285 ±0.151 (t=-8.5)|68|13.60|36|
|HALF_minus_FULL|full_up_days_ex_post|10|-1.285 ±0.156 (t=-8.3)|68|6.18|36|
|HALF_minus_FULL|full_up_days_ex_post|20|-1.285 ±0.152 (t=-8.5)|68|3.24|36|
|HALF_minus_FULL|full_down_days_ex_post|4|+1.419 ±0.156 (t=+9.1)|79|15.80|36|
|HALF_minus_FULL|full_down_days_ex_post|10|+1.419 ±0.182 (t=+7.8)|79|7.18|36|
|HALF_minus_FULL|full_down_days_ex_post|20|+1.419 ±0.206 (t=+6.9)|79|3.76|36|
|CASH_minus_FULL|all|4|+0.325 ±0.294 (t=+1.1)|147|29.40|1|
|CASH_minus_FULL|all|10|+0.325 ±0.249 (t=+1.3)|147|13.36|1|
|CASH_minus_FULL|all|20|+0.325 ±0.247 (t=+1.3)|147|7.00|1|
|CASH_minus_FULL|full_up_days_ex_post|4|-2.573 ±0.303 (t=-8.5)|68|13.60|36|
|CASH_minus_FULL|full_up_days_ex_post|10|-2.573 ±0.313 (t=-8.2)|68|6.18|36|
|CASH_minus_FULL|full_up_days_ex_post|20|-2.573 ±0.306 (t=-8.4)|68|3.24|36|
|CASH_minus_FULL|full_down_days_ex_post|4|+2.820 ±0.310 (t=+9.1)|79|15.80|36|
|CASH_minus_FULL|full_down_days_ex_post|10|+2.820 ±0.361 (t=+7.8)|79|7.18|36|
|CASH_minus_FULL|full_down_days_ex_post|20|+2.820 ±0.407 (t=+6.9)|79|3.76|36|
|REGIME_HALF_minus_FULL|all|4|+0.136 ±0.130 (t=+1.1)|147|29.40|1|
|REGIME_HALF_minus_FULL|all|10|+0.136 ±0.115 (t=+1.2)|147|13.36|1|
|REGIME_HALF_minus_FULL|all|20|+0.136 ±0.118 (t=+1.2)|147|7.00|1|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|4|-0.907 ±0.197 (t=-4.6)|68|13.60|36|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|10|-0.907 ±0.213 (t=-4.3)|68|6.18|36|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|20|-0.907 ±0.239 (t=-3.8)|68|3.24|36|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|4|+1.034 ±0.199 (t=+5.2)|79|15.80|36|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|10|+1.034 ±0.245 (t=+4.2)|79|7.18|36|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|20|+1.034 ±0.293 (t=+3.5)|79|3.76|36|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|4|+0.039 ±0.064 (t=+0.6)|147|29.40|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|10|+0.039 ±0.057 (t=+0.7)|147|13.36|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|20|+0.039 ±0.056 (t=+0.7)|147|7.00|1|
|REGIME_CASH_minus_FULL|all|4|+0.263 ±0.258 (t=+1.0)|147|29.40|1|
|REGIME_CASH_minus_FULL|all|10|+0.263 ±0.229 (t=+1.1)|147|13.36|1|
|REGIME_CASH_minus_FULL|all|20|+0.263 ±0.233 (t=+1.1)|147|7.00|1|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|4|-1.822 ±0.397 (t=-4.6)|68|13.60|36|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|10|-1.822 ±0.429 (t=-4.2)|68|6.18|36|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|20|-1.822 ±0.481 (t=-3.8)|68|3.24|36|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|4|+2.058 ±0.396 (t=+5.2)|79|15.80|36|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|10|+2.058 ±0.488 (t=+4.2)|79|7.18|36|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|20|+2.058 ±0.581 (t=+3.5)|79|3.76|36|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|4|+0.072 ±0.127 (t=+0.6)|147|29.40|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|10|+0.072 ±0.114 (t=+0.6)|147|13.36|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|20|+0.072 ±0.111 (t=+0.6)|147|7.00|1|

## 首次正式快照連續段重播（2026-12-18 起，不跨歷史缺口）：新資金設計，非其 OOS

訊號 9 日。

### 單邊滑價 0 bp

|方案|日數|累積 %（路徑）|最大回撤 %（路徑）|日均 pp ±HAC SE (t)|n/5／連續段|平均開盤曝險|雙向換手合計|成本／初始資金 pp|停牌持股日／未成交股日|
|---|---:|---:|---:|---|---|---:|---:|---:|---:|
|FULL|8|-2.060|-4.529|-0.241 (SE 不可估)|1.60／1|1.000|3.60|0.892|0／0|
|HALF|8|-1.018|-2.281|-0.123 (SE 不可估)|1.60／1|0.500|1.80|0.447|0／0|
|CASH|8|+0.000|0.000|+0.000 (SE 不可估)|1.60／1|0.000|0.00|0.000|0／0|
|REGIME_HALF|8|-1.018|-2.281|-0.123 (SE 不可估)|1.60／1|0.500|1.80|0.447|0／0|
|REGIME_CASH|8|+0.000|0.000|+0.000 (SE 不可估)|1.60／1|0.000|0.00|0.000|0／0|
|MATCH_REGIME_HALF|8|-1.018|-2.281|-0.123 (SE 不可估)|1.60／1|0.500|1.80|0.447|0／0|
|MATCH_REGIME_CASH|8|+0.000|0.000|+0.000 (SE 不可估)|1.60／1|0.000|0.00|0.000|0／0|

配對日報酬差（左方案減右方案，pp／日）：

|比較|日別|lag|差異 ±SE (t)|日數|n/(lag+1)|連續段|
|---|---|---:|---|---:|---:|---:|
|HALF_minus_FULL|all|4|+0.118 (SE 不可估)|8|1.60|1|
|HALF_minus_FULL|all|10|+0.118 (SE 不可估)|8|0.73|1|
|HALF_minus_FULL|all|20|+0.118 (SE 不可估)|8|0.38|1|
|HALF_minus_FULL|full_up_days_ex_post|4|-0.838 (SE 不可估)|3|0.60|3|
|HALF_minus_FULL|full_up_days_ex_post|10|-0.838 (SE 不可估)|3|0.27|3|
|HALF_minus_FULL|full_up_days_ex_post|20|-0.838 (SE 不可估)|3|0.14|3|
|HALF_minus_FULL|full_down_days_ex_post|4|+0.691 (SE 不可估)|5|1.00|3|
|HALF_minus_FULL|full_down_days_ex_post|10|+0.691 (SE 不可估)|5|0.45|3|
|HALF_minus_FULL|full_down_days_ex_post|20|+0.691 (SE 不可估)|5|0.24|3|
|CASH_minus_FULL|all|4|+0.241 (SE 不可估)|8|1.60|1|
|CASH_minus_FULL|all|10|+0.241 (SE 不可估)|8|0.73|1|
|CASH_minus_FULL|all|20|+0.241 (SE 不可估)|8|0.38|1|
|CASH_minus_FULL|full_up_days_ex_post|4|-1.667 (SE 不可估)|3|0.60|3|
|CASH_minus_FULL|full_up_days_ex_post|10|-1.667 (SE 不可估)|3|0.27|3|
|CASH_minus_FULL|full_up_days_ex_post|20|-1.667 (SE 不可估)|3|0.14|3|
|CASH_minus_FULL|full_down_days_ex_post|4|+1.385 (SE 不可估)|5|1.00|3|
|CASH_minus_FULL|full_down_days_ex_post|10|+1.385 (SE 不可估)|5|0.45|3|
|CASH_minus_FULL|full_down_days_ex_post|20|+1.385 (SE 不可估)|5|0.24|3|
|REGIME_HALF_minus_FULL|all|4|+0.118 (SE 不可估)|8|1.60|1|
|REGIME_HALF_minus_FULL|all|10|+0.118 (SE 不可估)|8|0.73|1|
|REGIME_HALF_minus_FULL|all|20|+0.118 (SE 不可估)|8|0.38|1|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|4|-0.838 (SE 不可估)|3|0.60|3|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|10|-0.838 (SE 不可估)|3|0.27|3|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|20|-0.838 (SE 不可估)|3|0.14|3|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|4|+0.691 (SE 不可估)|5|1.00|3|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|10|+0.691 (SE 不可估)|5|0.45|3|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|20|+0.691 (SE 不可估)|5|0.24|3|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|4|+0.000 (SE 不可估)|8|1.60|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|10|+0.000 (SE 不可估)|8|0.73|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|20|+0.000 (SE 不可估)|8|0.38|1|
|REGIME_CASH_minus_FULL|all|4|+0.241 (SE 不可估)|8|1.60|1|
|REGIME_CASH_minus_FULL|all|10|+0.241 (SE 不可估)|8|0.73|1|
|REGIME_CASH_minus_FULL|all|20|+0.241 (SE 不可估)|8|0.38|1|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|4|-1.667 (SE 不可估)|3|0.60|3|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|10|-1.667 (SE 不可估)|3|0.27|3|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|20|-1.667 (SE 不可估)|3|0.14|3|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|4|+1.385 (SE 不可估)|5|1.00|3|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|10|+1.385 (SE 不可估)|5|0.45|3|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|20|+1.385 (SE 不可估)|5|0.24|3|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|4|+0.000 (SE 不可估)|8|1.60|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|10|+0.000 (SE 不可估)|8|0.73|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|20|+0.000 (SE 不可估)|8|0.38|1|

### 單邊滑價 10 bp

|方案|日數|累積 %（路徑）|最大回撤 %（路徑）|日均 pp ±HAC SE (t)|n/5／連續段|平均開盤曝險|雙向換手合計|成本／初始資金 pp|停牌持股日／未成交股日|
|---|---:|---:|---:|---|---|---:|---:|---:|---:|
|FULL|8|-2.413|-4.695|-0.286 (SE 不可估)|1.60／1|1.000|3.60|1.246|0／0|
|HALF|8|-1.196|-2.365|-0.145 (SE 不可估)|1.60／1|0.500|1.80|0.625|0／0|
|CASH|8|+0.000|0.000|+0.000 (SE 不可估)|1.60／1|0.000|0.00|0.000|0／0|
|REGIME_HALF|8|-1.196|-2.365|-0.145 (SE 不可估)|1.60／1|0.500|1.80|0.625|0／0|
|REGIME_CASH|8|+0.000|0.000|+0.000 (SE 不可估)|1.60／1|0.000|0.00|0.000|0／0|
|MATCH_REGIME_HALF|8|-1.196|-2.365|-0.145 (SE 不可估)|1.60／1|0.500|1.80|0.625|0／0|
|MATCH_REGIME_CASH|8|+0.000|0.000|+0.000 (SE 不可估)|1.60／1|0.000|0.00|0.000|0／0|

配對日報酬差（左方案減右方案，pp／日）：

|比較|日別|lag|差異 ±SE (t)|日數|n/(lag+1)|連續段|
|---|---|---:|---|---:|---:|---:|
|HALF_minus_FULL|all|4|+0.140 (SE 不可估)|8|1.60|1|
|HALF_minus_FULL|all|10|+0.140 (SE 不可估)|8|0.73|1|
|HALF_minus_FULL|all|20|+0.140 (SE 不可估)|8|0.38|1|
|HALF_minus_FULL|full_up_days_ex_post|4|-0.811 (SE 不可估)|3|0.60|3|
|HALF_minus_FULL|full_up_days_ex_post|10|-0.811 (SE 不可估)|3|0.27|3|
|HALF_minus_FULL|full_up_days_ex_post|20|-0.811 (SE 不可估)|3|0.14|3|
|HALF_minus_FULL|full_down_days_ex_post|4|+0.711 (SE 不可估)|5|1.00|3|
|HALF_minus_FULL|full_down_days_ex_post|10|+0.711 (SE 不可估)|5|0.45|3|
|HALF_minus_FULL|full_down_days_ex_post|20|+0.711 (SE 不可估)|5|0.24|3|
|CASH_minus_FULL|all|4|+0.286 (SE 不可估)|8|1.60|1|
|CASH_minus_FULL|all|10|+0.286 (SE 不可估)|8|0.73|1|
|CASH_minus_FULL|all|20|+0.286 (SE 不可估)|8|0.38|1|
|CASH_minus_FULL|full_up_days_ex_post|4|-1.613 (SE 不可估)|3|0.60|3|
|CASH_minus_FULL|full_up_days_ex_post|10|-1.613 (SE 不可估)|3|0.27|3|
|CASH_minus_FULL|full_up_days_ex_post|20|-1.613 (SE 不可估)|3|0.14|3|
|CASH_minus_FULL|full_down_days_ex_post|4|+1.425 (SE 不可估)|5|1.00|3|
|CASH_minus_FULL|full_down_days_ex_post|10|+1.425 (SE 不可估)|5|0.45|3|
|CASH_minus_FULL|full_down_days_ex_post|20|+1.425 (SE 不可估)|5|0.24|3|
|REGIME_HALF_minus_FULL|all|4|+0.140 (SE 不可估)|8|1.60|1|
|REGIME_HALF_minus_FULL|all|10|+0.140 (SE 不可估)|8|0.73|1|
|REGIME_HALF_minus_FULL|all|20|+0.140 (SE 不可估)|8|0.38|1|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|4|-0.811 (SE 不可估)|3|0.60|3|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|10|-0.811 (SE 不可估)|3|0.27|3|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|20|-0.811 (SE 不可估)|3|0.14|3|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|4|+0.711 (SE 不可估)|5|1.00|3|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|10|+0.711 (SE 不可估)|5|0.45|3|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|20|+0.711 (SE 不可估)|5|0.24|3|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|4|+0.000 (SE 不可估)|8|1.60|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|10|+0.000 (SE 不可估)|8|0.73|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|20|+0.000 (SE 不可估)|8|0.38|1|
|REGIME_CASH_minus_FULL|all|4|+0.286 (SE 不可估)|8|1.60|1|
|REGIME_CASH_minus_FULL|all|10|+0.286 (SE 不可估)|8|0.73|1|
|REGIME_CASH_minus_FULL|all|20|+0.286 (SE 不可估)|8|0.38|1|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|4|-1.613 (SE 不可估)|3|0.60|3|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|10|-1.613 (SE 不可估)|3|0.27|3|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|20|-1.613 (SE 不可估)|3|0.14|3|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|4|+1.425 (SE 不可估)|5|1.00|3|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|10|+1.425 (SE 不可估)|5|0.45|3|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|20|+1.425 (SE 不可估)|5|0.24|3|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|4|+0.000 (SE 不可估)|8|1.60|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|10|+0.000 (SE 不可估)|8|0.73|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|20|+0.000 (SE 不可估)|8|0.38|1|

## 資金設計登錄後前瞻

訊號 3 日。

### 單邊滑價 0 bp

|方案|日數|累積 %（路徑）|最大回撤 %（路徑）|日均 pp ±HAC SE (t)|n/5／連續段|平均開盤曝險|雙向換手合計|成本／初始資金 pp|停牌持股日／未成交股日|
|---|---:|---:|---:|---|---|---:|---:|---:|---:|
|FULL|2|-0.382|-0.465|-0.191 (SE 不可估)|0.40／1|1.000|1.30|0.229|0／0|
|HALF|2|-0.186|-0.228|-0.093 (SE 不可估)|0.40／1|0.500|0.65|0.115|0／0|
|CASH|2|+0.000|0.000|+0.000 (SE 不可估)|0.40／1|0.000|0.00|0.000|0／0|
|REGIME_HALF|2|-0.186|-0.228|-0.093 (SE 不可估)|0.40／1|0.500|0.65|0.115|0／0|
|REGIME_CASH|2|+0.000|0.000|+0.000 (SE 不可估)|0.40／1|0.000|0.00|0.000|0／0|
|MATCH_REGIME_HALF|2|-0.186|-0.228|-0.093 (SE 不可估)|0.40／1|0.500|0.65|0.115|0／0|
|MATCH_REGIME_CASH|2|+0.000|0.000|+0.000 (SE 不可估)|0.40／1|0.000|0.00|0.000|0／0|

配對日報酬差（左方案減右方案，pp／日）：

|比較|日別|lag|差異 ±SE (t)|日數|n/(lag+1)|連續段|
|---|---|---:|---|---:|---:|---:|
|HALF_minus_FULL|all|4|+0.098 (SE 不可估)|2|0.40|1|
|HALF_minus_FULL|all|10|+0.098 (SE 不可估)|2|0.18|1|
|HALF_minus_FULL|all|20|+0.098 (SE 不可估)|2|0.10|1|
|HALF_minus_FULL|full_up_days_ex_post|4|-0.042 (SE 不可估)|1|0.20|1|
|HALF_minus_FULL|full_up_days_ex_post|10|-0.042 (SE 不可估)|1|0.09|1|
|HALF_minus_FULL|full_up_days_ex_post|20|-0.042 (SE 不可估)|1|0.05|1|
|HALF_minus_FULL|full_down_days_ex_post|4|+0.238 (SE 不可估)|1|0.20|1|
|HALF_minus_FULL|full_down_days_ex_post|10|+0.238 (SE 不可估)|1|0.09|1|
|HALF_minus_FULL|full_down_days_ex_post|20|+0.238 (SE 不可估)|1|0.05|1|
|CASH_minus_FULL|all|4|+0.191 (SE 不可估)|2|0.40|1|
|CASH_minus_FULL|all|10|+0.191 (SE 不可估)|2|0.18|1|
|CASH_minus_FULL|all|20|+0.191 (SE 不可估)|2|0.10|1|
|CASH_minus_FULL|full_up_days_ex_post|4|-0.084 (SE 不可估)|1|0.20|1|
|CASH_minus_FULL|full_up_days_ex_post|10|-0.084 (SE 不可估)|1|0.09|1|
|CASH_minus_FULL|full_up_days_ex_post|20|-0.084 (SE 不可估)|1|0.05|1|
|CASH_minus_FULL|full_down_days_ex_post|4|+0.465 (SE 不可估)|1|0.20|1|
|CASH_minus_FULL|full_down_days_ex_post|10|+0.465 (SE 不可估)|1|0.09|1|
|CASH_minus_FULL|full_down_days_ex_post|20|+0.465 (SE 不可估)|1|0.05|1|
|REGIME_HALF_minus_FULL|all|4|+0.098 (SE 不可估)|2|0.40|1|
|REGIME_HALF_minus_FULL|all|10|+0.098 (SE 不可估)|2|0.18|1|
|REGIME_HALF_minus_FULL|all|20|+0.098 (SE 不可估)|2|0.10|1|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|4|-0.042 (SE 不可估)|1|0.20|1|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|10|-0.042 (SE 不可估)|1|0.09|1|
|REGIME_HALF_minus_FULL|full_up_days_ex_post|20|-0.042 (SE 不可估)|1|0.05|1|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|4|+0.238 (SE 不可估)|1|0.20|1|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|10|+0.238 (SE 不可估)|1|0.09|1|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|20|+0.238 (SE 不可估)|1|0.05|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|4|+0.000 (SE 不可估)|2|0.40|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|10|+0.000 (SE 不可估)|2|0.18|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|20|+0.000 (SE 不可估)|2|0.10|1|
|REGIME_CASH_minus_FULL|all|4|+0.191 (SE 不可估)|2|0.40|1|
|REGIME_CASH_minus_FULL|all|10|+0.191 (SE 不可估)|2|0.18|1|
|REGIME_CASH_minus_FULL|all|20|+0.191 (SE 不可估)|2|0.10|1|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|4|-0.084 (SE 不可估)|1|0.20|1|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|10|-0.084 (SE 不可估)|1|0.09|1|
|REGIME_CASH_minus_FULL|full_up_days_ex_post|20|-0.084 (SE 不可估)|1|0.05|1|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|4|+0.465 (SE 不可估)|1|0.20|1|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|10|+0.465 (SE 不可估)|1|0.09|1|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|20|+0.465 (SE 不可估)|1|0.05|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|4|+0.000 (SE 不可估)|2|0.40|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|10|+0.000 (SE 不可估)|2|0.18|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|20|+0.000 (SE 不可估)|2|0.10|1|

### 單邊滑價 10 bp

|方案|日數|累積 %（路徑）|最大回撤 %（路徑）|日均 pp ±HAC SE (t)|n/5／連續段|平均開盤曝險|雙向換手合計|成本／初始資金 pp|停牌持股日／未成交股日|
|---|---:|---:|---:|---|---|---:|---:|---:|---:|
|FULL|2|-0.511|-0.511|-0.256 (SE 不可估)|0.40／1|1.000|1.30|0.358|0／0|
|HALF|2|-0.251|-0.251|-0.126 (SE 不可估)|0.40／1|0.500|0.65|0.180|0／0|
|CASH|2|+0.000|0.000|+0.000 (SE 不可估)|0.40／1|0.000|0.00|0.000|0／0|
|REGIME_HALF|2|-0.251|-0.251|-0.126 (SE 不可估)|0.40／1|0.500|0.65|0.180|0／0|
|REGIME_CASH|2|+0.000|0.000|+0.000 (SE 不可估)|0.40／1|0.000|0.00|0.000|0／0|
|MATCH_REGIME_HALF|2|-0.251|-0.251|-0.126 (SE 不可估)|0.40／1|0.500|0.65|0.180|0／0|
|MATCH_REGIME_CASH|2|+0.000|0.000|+0.000 (SE 不可估)|0.40／1|0.000|0.00|0.000|0／0|

配對日報酬差（左方案減右方案，pp／日）：

|比較|日別|lag|差異 ±SE (t)|日數|n/(lag+1)|連續段|
|---|---|---:|---|---:|---:|---:|
|HALF_minus_FULL|all|4|+0.130 (SE 不可估)|2|0.40|1|
|HALF_minus_FULL|all|10|+0.130 (SE 不可估)|2|0.18|1|
|HALF_minus_FULL|all|20|+0.130 (SE 不可估)|2|0.10|1|
|HALF_minus_FULL|full_down_days_ex_post|4|+0.130 (SE 不可估)|2|0.40|1|
|HALF_minus_FULL|full_down_days_ex_post|10|+0.130 (SE 不可估)|2|0.18|1|
|HALF_minus_FULL|full_down_days_ex_post|20|+0.130 (SE 不可估)|2|0.10|1|
|CASH_minus_FULL|all|4|+0.256 (SE 不可估)|2|0.40|1|
|CASH_minus_FULL|all|10|+0.256 (SE 不可估)|2|0.18|1|
|CASH_minus_FULL|all|20|+0.256 (SE 不可估)|2|0.10|1|
|CASH_minus_FULL|full_down_days_ex_post|4|+0.256 (SE 不可估)|2|0.40|1|
|CASH_minus_FULL|full_down_days_ex_post|10|+0.256 (SE 不可估)|2|0.18|1|
|CASH_minus_FULL|full_down_days_ex_post|20|+0.256 (SE 不可估)|2|0.10|1|
|REGIME_HALF_minus_FULL|all|4|+0.130 (SE 不可估)|2|0.40|1|
|REGIME_HALF_minus_FULL|all|10|+0.130 (SE 不可估)|2|0.18|1|
|REGIME_HALF_minus_FULL|all|20|+0.130 (SE 不可估)|2|0.10|1|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|4|+0.130 (SE 不可估)|2|0.40|1|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|10|+0.130 (SE 不可估)|2|0.18|1|
|REGIME_HALF_minus_FULL|full_down_days_ex_post|20|+0.130 (SE 不可估)|2|0.10|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|4|+0.000 (SE 不可估)|2|0.40|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|10|+0.000 (SE 不可估)|2|0.18|1|
|REGIME_HALF_minus_MATCH_REGIME_HALF|all|20|+0.000 (SE 不可估)|2|0.10|1|
|REGIME_CASH_minus_FULL|all|4|+0.256 (SE 不可估)|2|0.40|1|
|REGIME_CASH_minus_FULL|all|10|+0.256 (SE 不可估)|2|0.18|1|
|REGIME_CASH_minus_FULL|all|20|+0.256 (SE 不可估)|2|0.10|1|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|4|+0.256 (SE 不可估)|2|0.40|1|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|10|+0.256 (SE 不可估)|2|0.18|1|
|REGIME_CASH_minus_FULL|full_down_days_ex_post|20|+0.256 (SE 不可估)|2|0.10|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|4|+0.000 (SE 不可估)|2|0.40|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|10|+0.000 (SE 不可估)|2|0.18|1|
|REGIME_CASH_minus_MATCH_REGIME_CASH|all|20|+0.000 (SE 不可估)|2|0.10|1|

## 推論邊界

FULL 上漲／下跌日是事後分桶，只用來揭露錯過反彈與避跌代價。MATCH 是事後平均「目標」曝險，
不是可事先交易的策略，也不是精確匹配實際曝險。不能只憑比滿倉少賠宣稱擇時有效。

歷史母體存活／修訂偏誤、看過行情才設計、單段壓力行情、停牌估值、漲跌停與容量均限制解讀。
前瞻固定檢視 10／20／40 日，保留全部方案及成本；僅分配下一輪研究資源，不自動採用風控。

完整現金／持倉／成交／估值來源在 `portfolio_lab_paths.json.gz`；精簡統計在 `portfolio_lab.json`。
獨立 Decimal 價格與分段線性資金重算結果在 `portfolio_lab_acceptance.json`。

執行環境：Python 3.12.16，Linux-7.0.0-1024-azure-x86_64-with-glibc2.43；utf8_mode=0，PYTHONUTF8=None，PYTHONIOENCODING=None。
