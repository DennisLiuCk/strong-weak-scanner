"""事先登錄假設的契約(§⑪)。

核心是**不可事後修改**:`spec_sha` 同時覆蓋規格欄位與評估函式原始碼。任何人動了操作
定義又想引用既有資料,這裡就會標紅——他必須改成登錄一個新假設、OOS 時鐘重新起算。

為什麼登錄假設而不是登錄策略名單:2026-07-26 的檢定力估算顯示,要分辨兩個正交策略的
真實 IC 差 0.02 需約 2.3 年;能快速分勝負的配對恰好是冗餘的(ρ≈0.86)。與其比一組
分不出高下的名次,不如驗一個方向、門檻、放棄條件都事先寫死的假設。
"""
import datetime
import hashlib
import inspect
import json
import re
import sys
import unittest
from unittest import mock
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import hypotheses as hyp


class HypothesisRegistryTest(unittest.TestCase):
    def test_spec_sha_matches_spec_and_evaluator_source(self):
        """規格或評估函式一被改動,雜湊就不符——這是整套紀律的執行機制。"""
        for h in hyp.REGISTRY:
            self.assertEqual(
                h["spec_sha"], hyp.spec_digest(h),
                f"{h['id']} 的規格或評估函式已被改動。要修操作定義請登錄新假設"
                f"(新 id、新 registered 日期),不可原地改寫後繼續引用既有資料。")

    def test_ids_unique_and_dates_well_formed(self):
        ids = [h["id"] for h in hyp.REGISTRY]
        self.assertEqual(len(ids), len(set(ids)), "假設 id 不可重複")
        for h in hyp.REGISTRY:
            self.assertRegex(h["registered"], r"^\d{4}-\d{2}-\d{2}$")
            datetime.date.fromisoformat(h["registered"])   # 必須是合法日期

    def test_every_hypothesis_declares_direction_thresholds_and_abandonment(self):
        """方向、門檻、放棄條件缺一個,就不是可證偽的假設。"""
        for h in hyp.REGISTRY:
            self.assertIn(h["direction"], ("positive", "negative"),
                          f"{h['id']} 必須事先宣告方向")
            self.assertGreater(h["min_eff_obs"], 0, f"{h['id']} 必須宣告最短評估窗")
            self.assertTrue(h["success"].strip(), f"{h['id']} 必須宣告成功條件")
            self.assertTrue(h["abandon"].strip(), f"{h['id']} 必須宣告放棄條件")
            self.assertIn(h["evaluator"], hyp.EVALUATORS)
            self.assertTrue(h["plain"].strip(), f"{h['id']} 要有白話說明")

    def test_prior_is_value_is_labelled_as_not_evidence(self):
        """登錄時的 in-sample 值只記錄出身;文件必須明寫它不得再被當證據。"""
        for h in hyp.REGISTRY:
            note = h["prior_is"]["note"]
            self.assertIn("不得", note, f"{h['id']} 的 prior_is 必須標明不可當證據")
            self.assertIn("in-sample", note.lower() + note)

    def test_status_never_declares_success_before_min_window(self):
        """有效獨立觀測不足時,即使 t 很大也只能是「累積中」。"""
        h = hyp.REGISTRY[0]
        early = {"t": 9.9, "se": 0.1, "mean": 1.0, "eff_obs": 1.0, "se_blocked": False}
        self.assertIn("累積中", hyp.status(h, early))
        blocked = {"t": None, "se": None, "mean": 1.0, "eff_obs": 1.0, "se_blocked": True}
        self.assertIn("累積中", hyp.status(h, blocked))
        self.assertIn("累積中", hyp.status(h, None))

    def test_status_honours_declared_direction(self):
        """宣告方向為正時,強烈的反向結果必須判成「依宣告放棄」,不能改口說也算成功。"""
        h = dict(hyp.REGISTRY[0])
        # 門檻隨 eff_obs 分級(eff=40 → 2.4),故用 t=±3.0 才確定過門檻
        ok = {"t": 3.0, "se": 0.1, "mean": 0.3, "eff_obs": 40.0, "se_blocked": False}
        bad = {"t": -3.0, "se": 0.1, "mean": -0.3, "eff_obs": 40.0, "se_blocked": False}
        self.assertIn("達探索門檻", hyp.status(h, ok))
        self.assertIn("探索性反向", hyp.status(h, bad))
        self.assertIn("待固定樣本", hyp.status(h, ok))
        self.assertIn("多重序列校準複核", hyp.status(h, bad))
        h["direction"] = "negative"
        self.assertIn("探索性反向", hyp.status(h, ok))
        self.assertIn("達探索門檻", hyp.status(h, bad))

    def test_no_signal_after_long_window_triggers_abandonment(self):
        h = hyp.REGISTRY[0]
        flat = {"t": 0.3, "se": 0.1, "mean": 0.03, "eff_obs": 31.0, "se_blocked": False}
        self.assertIn("探索性無訊號", hyp.status(h, flat))
        self.assertIn("待固定樣本", hyp.status(h, flat))

    def test_zero_se_does_not_mean_success_or_no_signal(self):
        h = hyp.REGISTRY[0]
        invalid = {"t": None, "se": 0.0, "mean": 1.0, "eff_obs": 31.0, "se_blocked": False}
        self.assertIn("累積中", hyp.status(h, invalid))
        self.assertNotIn("放棄", hyp.status(h, invalid))
        self.assertNotIn("達成", hyp.status(h, invalid))

    def test_calendar_hac_change_is_new_registration_with_frozen_legacy(self):
        current, legacy = hyp.H1V2_REGISTRY[0], hyp.LEGACY_REGISTRY[0]
        self.assertEqual(current["id"], "H1v2")
        self.assertEqual(current["registered"], "2026-10-09")
        self.assertEqual(current["oos_start_after"], "2026-10-09")
        self.assertEqual(current["planned_review_days"], [100, 200, 300])
        self.assertEqual(current["supersedes_spec_sha"], legacy["spec_sha"])
        self.assertEqual(legacy["id"], "H1")
        self.assertEqual(legacy["registered"], "2026-07-26")
        self.assertEqual(legacy["spec_sha"], "562d0d24199e7561")
        self.assertNotEqual(current["spec_sha"], legacy["spec_sha"])
        self.assertEqual(hyp.legacy_spec_digest(current), current['spec_sha'])
        self.assertEqual(hyp.legacy_spec_digest(legacy), legacy["spec_sha"])
        entry = hyp.LEGACY_ARCHIVES[legacy["id"]]
        blob = Path(entry["path"]).read_bytes()
        self.assertEqual(hashlib.sha256(blob.replace(b"\r\n", b"\n")).hexdigest(), entry["sha256_lf"])
        archive = json.loads(blob)
        original = hashlib.sha256("\n".join(archive["spec_digest_parts"]).encode("utf8")).hexdigest()[:16]
        self.assertEqual(original, legacy["spec_sha"])
        self.assertIn("scripts/stats_ci.py", archive["source_files"])
        self.assertIn("scripts/hypotheses.py", archive["source_files"])
        with self.assertRaises(ValueError):
            hyp.legacy_spec_digest({**legacy, "registered": "2026-10-09"})
        with mock.patch("builtins.open", mock.mock_open(read_data=blob.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))):
            self.assertEqual(hyp.legacy_spec_digest(legacy), legacy["spec_sha"])
        with mock.patch("builtins.open", mock.mock_open(read_data=blob + b" ")):
            with self.assertRaises(ValueError):
                hyp.legacy_spec_digest(legacy)

    def test_evaluation_enforces_new_clock_even_with_overbroad_snapshot_filter(self):
        current = hyp.REGISTRY[0]
        calendar = ["2026-07-26", "2026-10-09", "2026-11-07", "2026-11-09", "2026-11-10"]
        series = dict(zip(calendar, (999.0, 999.0, 999.0, 1.0, 3.0)))
        ctx = {'dates': calendar, 'outcomes': hyp.er.EventReturns({})}
        with mock.patch.dict(hyp.EVALUATORS, {current["evaluator"]: lambda ctx, hold: series}):
            result = hyp.evaluate(current, ctx, set(calendar))
            self.assertEqual(result["n_days"], 2)
            self.assertEqual(result["mean"], 2.0)
            self.assertTrue(result["se_blocked"])
            self.assertIsNone(hyp.evaluate(current, ctx, set(calendar[:3])))
            background = hyp.evaluate(current, ctx)
            self.assertEqual(background["n_days"], 5)
            with self.assertRaises(ValueError):
                hyp.evaluate(hyp.LEGACY_REGISTRY[0], {"dates": calendar}, set(calendar))

    def test_digest_covers_alignment_helpers_and_registration_filter(self):
        source = inspect.getsource(hyp.spec_digest)
        for required in ("sci._calendar_positions", "sci._aligned_values", "sci._lag_products",
                         "sci.effective_obs", "evaluate", "oos_start_after", "statistics_contract"):
            self.assertIn(required, source)
        current = hyp.REGISTRY[0]
        changed = {**current, "oos_start_after": "2026-10-08"}
        self.assertNotEqual(hyp.spec_digest(changed), hyp.spec_digest(current))

    def test_runtime_statistics_helper_or_constant_changes_the_digest(self):
        current = hyp.REGISTRY[0]
        before = hyp.spec_digest(current)

        def altered_lag_products(observed, lag):
            return {0: 999.0}, {0: len(observed)}

        with mock.patch.object(hyp.sci, "_lag_products", altered_lag_products):
            self.assertNotEqual(hyp.spec_digest(current), before)
        with mock.patch.object(hyp.sci, "MIN_EFF_OBS", 3.5):
            self.assertNotEqual(hyp.spec_digest(current), before)
        with mock.patch.object(hyp.sci, "T_THRESHOLD", ((6.0, 3.9), (12.0, 3.0), (30.0, 2.5))):
            self.assertNotEqual(hyp.spec_digest(current), before)
        self.assertEqual(hyp.spec_digest(current), before)

    def test_event_return_registration_keeps_old_spec_and_resets_hypothesis_clock(self):
        current, old = hyp.REGISTRY[0], hyp.H1V2_REGISTRY[0]
        self.assertEqual(current['id'], 'H1v3')
        self.assertEqual(current['registered'], '2026-11-07')
        self.assertEqual(current['oos_start_after'], '2026-11-07')
        self.assertEqual(current['return_method'], hyp.er.METHOD)
        self.assertEqual(current['supersedes_spec_sha'], old['spec_sha'])
        self.assertEqual(hyp.legacy_spec_digest(old), '176ec61328cccff3')
        with self.assertRaises(ValueError):
            hyp.evaluate(old, {}, set())
        with self.assertRaisesRegex(ValueError, 'window-event'):
            hyp.evaluate(current, {'dates': [], 'oret': lambda *args: 999}, set())

    def test_runtime_return_provider_or_method_change_changes_spec_digest(self):
        current = hyp.REGISTRY[0]
        before = hyp.spec_digest(current)
        def changed_return(self, *args, **kwargs):
            return .99
        with mock.patch.object(hyp.er.EventReturns, 'between', changed_return):
            self.assertNotEqual(hyp.spec_digest(current), before)
        with mock.patch.object(hyp.er, 'METHOD', 'unregistered-method'):
            self.assertNotEqual(hyp.spec_digest(current), before)

    def test_chip_weights_exclude_price_and_are_frozen(self):
        """籌碼分數不得含價格因子(否則假設就不是「價 vs 籌碼」了),
        且不得綁 score.WEIGHTS——策略旋鈕一動,假設的操作定義就漂移了。"""
        self.assertNotIn("s_price", hyp.CHIP_WEIGHTS)
        self.assertNotIn("s_resil", hyp.CHIP_WEIGHTS)
        src = (ROOT / "scripts" / "hypotheses.py").read_text(encoding="utf-8")
        self.assertNotIn("from score import", src)
        self.assertNotIn("import score", src)

    def test_operational_definition_has_no_order_dependence(self):
        """2026-07-26 審查發現:原本用「s_price 排名切前 1/3」,但 93% 的 (日,族群) 格
        在邊界有平手,穩定排序 → 選中誰取決於 db 列序,結果不可重現(t 由 1.4 掉到 0.2)。
        改用分數門檻後成員集合由分數唯一決定。這裡釘住「不得再出現排名切片」。"""
        src = inspect.getsource(hyp.eval_momentum_chip_agreement)
        self.assertIn("MOMENTUM_MIN_SCORE", src, "動能領先者要用分數門檻界定")
        self.assertNotIn("sorted(", src, "不得用排序切片——整數分數會平手,結果依列序而變")
        self.assertNotIn("// 3", src)

    def test_spec_sha_covers_the_code_that_actually_enforces_the_verdict(self):
        """主要判準是「NW t 是否過門檻」,所以 stats_ci 的實作與門檻表、以及 status()
        本身都會改變判定,必須一起入湊——否則改門檻表就能無聲換掉舊登錄的判準。"""
        src = inspect.getsource(hyp.spec_digest)
        for must in ("sci.nw_se", "sci.summarize", "sci.t_threshold",
                     "MIN_EFF_OBS", "T_THRESHOLD", "status", "prior_is",
                     "MOMENTUM_MIN_SCORE", "CHIP_WEIGHTS"):
            self.assertIn(must, src, f"spec_digest 必須覆蓋 {must}")

    def test_report_section_exists_and_is_wired(self):
        v = (ROOT / "scripts" / "validate.py").read_text(encoding="utf-8")
        self.assertIn("import hypotheses as hyp", v)
        self.assertIn("## ⑪ 事先登錄的假設", v)
        self.assertIn("hyp.spec_digest(h)", v, "報告必須每次重算雜湊並在漂移時標紅")
        self.assertIn("規格已被改動", v)


if __name__ == "__main__":
    unittest.main()
