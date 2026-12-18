import io
import os
import sqlite3
import sys
import tempfile
import unittest
from contextlib import ExitStack, closing, redirect_stderr, redirect_stdout
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import fetch_daily as fd
import daily_schedule
import ranking_views as rv


class TokenPoolTest(unittest.TestCase):
    def setUp(self):
        self.old_tokens = fd._TOKENS
        self.old_token_i = fd._TOK_I
        self.old_disabled = fd._TOK_DISABLED
        fd._TOKENS = []
        fd._TOK_I = 0
        fd._TOK_DISABLED = set()

    def tearDown(self):
        fd._TOKENS = self.old_tokens
        fd._TOK_I = self.old_token_i
        fd._TOK_DISABLED = self.old_disabled

    def test_loads_three_distinct_tokens_and_deduplicates(self):
        env = {
            "FINMIND_TOKEN": " token-1 ",
            "FINMIND_TOKEN2": "\ufefftoken-2",
            "FINMIND_TOKEN3": "token-1",
        }
        # Replace the Python mapping, not the native process environment. On
        # Windows, clearing/restoring an empty value can delete it for Git children.
        with mock.patch.object(fd.os, "environ", env):
            self.assertEqual(fd.get_tokens(), ["token-1", "token-2"])

    def test_402_rotation_reaches_third_token(self):
        seen = []

        def fake_urlopen(req, timeout):
            seen.append(req.get_header("Authorization"))
            if len(seen) < 3:
                raise HTTPError(req.full_url, 402, "Payment Required", None, None)
            return io.BytesIO(b'{"data":[{"value":3}]}')

        env = {
            "FINMIND_TOKEN": "token-1",
            "FINMIND_TOKEN2": "token-2",
            "FINMIND_TOKEN3": "token-3",
        }
        with mock.patch.object(fd.os, "environ", env), \
                mock.patch("fetch_daily.urllib.request.urlopen", side_effect=fake_urlopen):
            data = fd.api_get("dataset", "2330", "2026-07-17", "2026-07-17", "unused")
            again = fd.api_get("dataset", "2330", "2026-07-17", "2026-07-17", "unused")

        self.assertEqual(data, [{"value": 3}])
        self.assertEqual(again, [{"value": 3}])
        self.assertEqual(seen, ["Bearer token-1", "Bearer token-2",
                                "Bearer token-3", "Bearer token-3"])
        self.assertEqual(fd._TOK_DISABLED, {0, 1})

    def test_all_failed_tokens_stop_immediately_without_reuse(self):
        seen = []

        def always_402(req, timeout):
            seen.append(req.get_header("Authorization"))
            raise HTTPError(req.full_url, 402, "Payment Required", None, None)

        env = {
            "FINMIND_TOKEN": "token-1",
            "FINMIND_TOKEN2": "token-2",
            "FINMIND_TOKEN3": "token-3",
        }
        with mock.patch.object(fd.os, "environ", env), \
                mock.patch("fetch_daily.urllib.request.urlopen", side_effect=always_402):
            with self.assertRaises(fd.TokenPoolExhausted):
                fd.api_get("dataset", "2330", "2026-07-17", "2026-07-17", "unused")

        self.assertEqual(seen, ["Bearer token-1", "Bearer token-2", "Bearer token-3"])
        self.assertEqual(fd._TOK_DISABLED, {0, 1, 2})


class SchemaMigrationTest(unittest.TestCase):
    def test_legacy_raw_tables_are_upgraded_in_place_idempotently(self):
        con = sqlite3.connect(":memory:")
        con.executescript("""
            CREATE TABLE price(date TEXT, stock_id TEXT, open REAL, high REAL, low REAL,
              close REAL, volume INTEGER, amount REAL, PRIMARY KEY(date,stock_id));
            CREATE TABLE inst(date TEXT, stock_id TEXT, foreign_net INTEGER, trust_net INTEGER,
              dealer_net INTEGER, PRIMARY KEY(date,stock_id));
            CREATE TABLE margin(date TEXT, stock_id TEXT, margin_bal INTEGER, short_bal INTEGER,
              PRIMARY KEY(date,stock_id));
            CREATE TABLE holding(date TEXT, stock_id TEXT, foreign_pct REAL, shares_issued INTEGER,
              PRIMARY KEY(date,stock_id));
            CREATE TABLE sbl(date TEXT, stock_id TEXT, sbl_bal INTEGER,
              PRIMARY KEY(date,stock_id));
            CREATE TABLE market(date TEXT PRIMARY KEY, taiex REAL);
            CREATE TABLE market_index(date TEXT, market TEXT, index_key TEXT, index_name TEXT,
              index_type TEXT, close REAL, PRIMARY KEY(date,market,index_key));
            INSERT INTO price VALUES('2026-07-17','2330',1,2,1,2,100,200);
            INSERT INTO market VALUES('2026-07-16',100),('2026-07-17',200);
        """)
        con.executemany(
            "INSERT INTO market_index VALUES(?,?,?,?,?,?)", [
                ("2026-07-16", "TWSE", fd.TWSE_TOTAL_RETURN_KEY,
                 fd.TWSE_TOTAL_RETURN_KEY, "total_return", 100),
                ("2026-07-17", "TWSE", fd.TWSE_TOTAL_RETURN_KEY,
                 fd.TWSE_TOTAL_RETURN_KEY, "total_return", 201),
            ])

        fd.ensure_schema(con)
        fd.ensure_schema(con)

        for table, columns in fd.RAW_COLUMN_MIGRATIONS.items():
            actual = {row[1] for row in con.execute(f"PRAGMA table_info({table})")}
            self.assertTrue({name for name, _ in columns}.issubset(actual), table)
        self.assertEqual(con.execute(
            "SELECT close,volume,amount,trades FROM price WHERE stock_id='2330'"
        ).fetchone(), (2.0, 100, 200.0, None))
        self.assertIsNotNone(con.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='market_index'"
        ).fetchone())
        self.assertEqual(con.execute(
            "SELECT date,canonical_source,official_taiex,finmind_taiex,abs_diff "
            "FROM market_provenance ORDER BY date").fetchall(), [
                ("2026-07-16", fd.MARKET_SOURCE_TWSE, 100.0, 100.0, 0.0),
                ("2026-07-17", fd.MARKET_SOURCE_LEGACY, 201.0, 200.0, 1.0),
            ])
        self.assertEqual(con.execute(
            "SELECT date,taiex FROM market ORDER BY date").fetchall(), [
                ("2026-07-16", 100.0), ("2026-07-17", 200.0)])
        con.close()


class OfficialPriceBatchTest(unittest.TestCase):
    def test_parse_twse_filters_universe_and_normalizes_numbers(self):
        payload = {
            "stat": "OK",
            "date": "20260717",
            "tables": [{
                "fields": [
                    "證券代號", "證券名稱", "成交股數", "成交筆數", "成交金額",
                    "開盤價", "最高價", "最低價", "收盤價",
                ],
                "data": [
                    ["2330", "台積電", "12,345", "100", "12,345,000",
                     "1,000.00", "1,020.00", "995.00", "1,010.00"],
                    ["1101", "台泥", "200", "10", "8,000",
                     "40.00", "41.00", "39.50", "40.50"],
                ],
            }],
        }

        rows, has_market_data = fd.parse_twse_price(
            payload, "2026-07-17", {"2330"})

        self.assertTrue(has_market_data)
        self.assertEqual(rows, [{
            "date": "2026-07-17",
            "stock_id": "2330",
            "open": 1000.0,
            "max": 1020.0,
            "min": 995.0,
            "close": 1010.0,
            "Trading_Volume": 12345,
            "Trading_money": 12345000.0,
            "Trading_turnover": 100,
        }])

    def test_parse_twse_no_data_is_a_holiday_not_an_error(self):
        rows, has_market_data = fd.parse_twse_price(
            {"stat": "很抱歉，沒有符合條件的資料!", "date": ""},
            "2026-07-18", {"2330"})
        self.assertEqual(rows, [])
        self.assertFalse(has_market_data)

    def test_parse_tpex_empty_daily_tables_are_a_holiday(self):
        payload = {
            "stat": "ok",
            "date": "20260718",
            "tables": [{
                "fields": [
                    "代號", "收盤", "開盤", "最高", "最低", "成交股數", "成交金額(元)",
                    "成交筆數",
                ],
                "data": [],
            }],
        }
        rows, has_market_data = fd.parse_tpex_price(
            payload, "2026-07-18", {"2454"})
        self.assertEqual(rows, [])
        self.assertFalse(has_market_data)

    def test_parse_tpex_reads_all_matching_tables_and_handles_no_trade(self):
        fields = [
            "代號", "名稱", "收盤", "漲跌", "開盤", "最高", "最低", "均價",
            "成交股數", "成交金額(元)", "成交筆數",
        ]
        payload = {
            "stat": "ok",
            "date": "20260717",
            "tables": [
                {"fields": fields, "data": [
                    ["2454", "聯發科", "1,310.00", "+10", "1,300.00",
                     "1,320.00", "1,295.00", "1,308.00", "9,876", "12,345,678", "321"],
                ]},
                {"fields": fields, "data": [
                    ["9999", "測試", "--", "--", "--", "--", "--", "--", "0", "0", "0"],
                ]},
            ],
        }

        rows, has_market_data = fd.parse_tpex_price(
            payload, "2026-07-17", {"2454", "9999"})

        self.assertTrue(has_market_data)
        self.assertEqual(rows[0]["stock_id"], "2454")
        self.assertEqual(rows[0]["close"], 1310.0)
        self.assertEqual(rows[0]["Trading_Volume"], 9876)
        self.assertEqual(rows[0]["Trading_money"], 12345678.0)
        self.assertEqual(rows[0]["Trading_turnover"], 321)
        self.assertEqual(rows[1]["stock_id"], "9999")
        self.assertIsNone(rows[1]["open"])
        self.assertIsNone(rows[1]["close"])
        self.assertEqual(rows[1]["Trading_Volume"], 0)

    def test_market_index_parsers_keep_total_return_series(self):
        twse = {
            "stat": "OK", "date": "20260717", "tables": [
                {"fields": ["指數", "收盤指數"],
                 "data": [["發行量加權股價指數", "42,671.27"]]},
                {"fields": ["報酬指數", "收盤指數"],
                 "data": [[fd.TWSE_TOTAL_RETURN_KEY, "98,228.75"],
                          ["半導體類報酬指數", "12,345.67"]]},
            ],
        }
        rows = fd.parse_twse_market_indices(twse, "2026-07-17")
        self.assertEqual([(row["index_key"], row["close"]) for row in rows], [
            (fd.TWSE_TOTAL_RETURN_KEY, 98228.75), ("半導體類報酬指數", 12345.67)])
        self.assertTrue(all(row["index_type"] == "total_return" for row in rows))

        rows = fd.parse_tpex_market_indices([
            {"Date": "1150716", "TPExIndex": "390.00",
             "TPExTotalReturnIndex": "710.25"},
            {"Date": "1150717", "TPExIndex": "378.44",
             "TPExTotalReturnIndex": "699.92"},
        ])
        self.assertEqual([(row["date"], row["index_key"], row["close"]) for row in rows], [
            ("2026-07-16", fd.TPEX_TOTAL_RETURN_KEY, 710.25),
            ("2026-07-17", fd.TPEX_TOTAL_RETURN_KEY, 699.92),
        ])

    def test_missing_twse_index_subtable_does_not_block_price(self):
        payload = {
            "stat": "OK", "date": "20260717", "tables": [{
                "fields": ["證券代號", "成交股數", "成交筆數", "成交金額", "開盤價",
                           "最高價", "最低價", "收盤價"],
                "data": [["2330", "100", "9", "200", "1", "2", "1", "2"]],
            }],
        }
        with mock.patch.object(fd, "_request_json", return_value=payload), \
                mock.patch("sys.stderr", new_callable=io.StringIO) as stderr:
            rows, available, indices = fd.fetch_exchange_price_source(
                "TWSE", "2026-07-17", {"2330"}, retries=1)
        self.assertTrue(available)
        self.assertEqual(rows[0]["close"], 2.0)
        self.assertEqual(indices, [])
        self.assertIn("market_index 順手解析失敗", stderr.getvalue())

    def test_successful_market_is_committed_before_other_market_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "price-checkpoint.db"
            con = sqlite3.connect(db)
            con.executescript(fd.SCHEMA)
            calls = []

            def partial_fetch(source, day, wanted_ids):
                calls.append((source, day, set(wanted_ids)))
                if source == "TPEx":
                    raise OSError("temporary TPEx failure")
                return [{
                    "date": day, "stock_id": "2330", "open": 1000,
                    "max": 1020, "min": 995, "close": 1010,
                    "Trading_Volume": 12345, "Trading_money": 12345000,
                }], True, [{
                    "date": day, "market": "TWSE",
                    "index_key": fd.TWSE_TOTAL_RETURN_KEY,
                    "index_name": fd.TWSE_TOTAL_RETURN_KEY,
                    "index_type": "total_return", "close": 98228.75,
                }]

            try:
                with self.assertRaises(fd.ExchangePriceFetchError):
                    fd.fetch_exchange_prices(
                        con, ["2330", "2454"], {"2026-07-17"},
                        fetcher=partial_fetch)

                observer = sqlite3.connect(db)
                try:
                    self.assertEqual(observer.execute(
                        "SELECT stock_id,close FROM price WHERE date='2026-07-17'"
                    ).fetchall(), [("2330", 1010.0)])
                    self.assertEqual(observer.execute(
                        "SELECT index_key,close FROM market_index WHERE date='2026-07-17'"
                    ).fetchall(), [(fd.TWSE_TOTAL_RETURN_KEY, 98228.75)])
                finally:
                    observer.close()
            finally:
                con.close()

        self.assertEqual([call[0] for call in calls], ["TWSE", "TPEx"])

    def test_market_index_backfill_is_latest_only_and_idempotent(self):
        con = sqlite3.connect(":memory:")
        con.executescript(fd.SCHEMA)
        calls = []

        def twse_fetch(day):
            calls.append(("TWSE", day))
            return [{
                "date": day, "market": "TWSE", "index_key": fd.TWSE_TOTAL_RETURN_KEY,
                "index_name": fd.TWSE_TOTAL_RETURN_KEY, "index_type": "total_return",
                "close": 98228.75,
            }]

        def tpex_fetch():
            calls.append(("TPEx", None))
            return [{
                "date": day, "market": "TPEx", "index_key": fd.TPEX_TOTAL_RETURN_KEY,
                "index_name": fd.TPEX_TOTAL_RETURN_KEY, "index_type": "total_return",
                "close": close,
            } for day, close in (("2026-07-16", 710.25), ("2026-07-17", 699.92))]

        stats = fd.fetch_missing_market_indices(
            con, {"2026-07-16", "2026-07-17"},
            twse_fetcher=twse_fetch, tpex_fetcher=tpex_fetch)
        self.assertEqual(stats, {"rows": 3, "requests": 2, "errors": []})
        self.assertEqual(calls, [("TWSE", "2026-07-17"), ("TPEx", None)])
        self.assertEqual(con.execute("SELECT COUNT(*) FROM market_index").fetchone()[0], 3)

        calls.clear()
        repeat = fd.fetch_missing_market_indices(
            con, {"2026-07-16", "2026-07-17"},
            twse_fetcher=twse_fetch, tpex_fetcher=tpex_fetch)
        self.assertEqual(repeat, {"rows": 0, "requests": 0, "errors": []})
        self.assertEqual(calls, [])
        con.close()

    def test_market_index_source_failures_are_reported_but_not_raised(self):
        con = sqlite3.connect(":memory:")
        con.executescript(fd.SCHEMA)

        def fail_twse(day):
            raise OSError(f"TWSE unavailable {day}")

        def fail_tpex():
            raise OSError("TPEx unavailable")

        stats = fd.fetch_missing_market_indices(
            con, {"2026-07-17"}, twse_fetcher=fail_twse, tpex_fetcher=fail_tpex)
        self.assertEqual(stats["rows"], 0)
        self.assertEqual(stats["requests"], 2)
        self.assertEqual(len(stats["errors"]), 2)
        self.assertIn("TWSE 2026-07-17", stats["errors"][0])
        self.assertIn("TPEx 2026-07-17", stats["errors"][1])
        con.close()


class OfficialRawBatchTest(unittest.TestCase):
    @staticmethod
    def _nets(rows):
        return {row["name"]: row.get("net", row["buy"] - row["sell"]) for row in rows}

    def test_institutional_parsers_map_exact_net_columns(self):
        twse_fields = [
            "證券代號",
            "外陸資買進股數(不含外資自營商)",
            "外陸資賣出股數(不含外資自營商)",
            "外陸資買賣超股數(不含外資自營商)",
            "投信買進股數", "投信賣出股數", "投信買賣超股數",
            "自營商買賣超股數",
            "自營商買進股數(自行買賣)", "自營商賣出股數(自行買賣)",
            "自營商買賣超股數(自行買賣)",
            "自營商買進股數(避險)", "自營商賣出股數(避險)",
            "自營商買賣超股數(避險)",
        ]
        twse = {"stat": "OK", "date": "20260717", "fields": twse_fields,
                "data": [["2330", "2,000", "800", "1,200", "100", "400", "-300",
                          "45", "100", "80", "20", "50", "25", "25"]]}
        rows, available = fd.parse_twse_inst(twse, "2026-07-17", {"2330"})
        self.assertTrue(available)
        self.assertEqual(self._nets(rows), {
            "Foreign_Investor": 1200, "Investment_Trust": -300,
            "Dealer_self": 20, "Dealer_Hedging": 25, "Dealer_Total": 45})
        self.assertEqual((rows[0]["buy"], rows[0]["sell"], rows[0]["net"]),
                         (2000, 800, 1200))

        triplet = ["買進股數", "賣出股數", "買賣超股數"]
        tpex_fields = ["代號", "名稱"] + triplet * 7 + ["三大法人買賣超股數合計"]
        raw = ["2454", "聯發科"] + ["0"] * 22
        raw[2:5] = ["100", "1,000", "-900"]
        raw[11:14] = ["900", "200", "700"]
        raw[14:17] = ["30", "40", "-10"]
        raw[17:20] = ["20", "60", "-40"]
        raw[20:23] = ["50", "100", "-50"]
        tpex = {"stat": "ok", "date": "20260717",
                "tables": [{"fields": tpex_fields, "data": [raw]}]}
        rows, available = fd.parse_tpex_inst(tpex, "2026-07-17", {"2454"})
        self.assertTrue(available)
        self.assertEqual(self._nets(rows), {
            "Foreign_Investor": -900, "Investment_Trust": 700,
            "Dealer_self": -10, "Dealer_Hedging": -40, "Dealer_Total": -50})

    def test_margin_parsers_map_current_balances(self):
        self.assertIn(
            "/rwd/zh/marginTrading/MI_MARGN",
            fd._exchange_raw_url(
                "TaiwanStockMarginPurchaseShortSale", "TWSE", "2026-07-17"))
        twse_fields = ["代號", "名稱", "買進", "賣出", "現金償還", "前日餘額",
                       "今日餘額", "次一營業日限額", "買進", "賣出", "現券償還",
                       "前日餘額", "今日餘額", "次一營業日限額", "資券互抵", "註記"]
        twse_raw = ["2330", "台積電"] + ["0"] * 14
        twse_raw[2:8] = ["100", "80", "5", "12,330", "12,345", "20,000"]
        twse_raw[8:15] = ["7", "9", "1", "676", "678", "5,000", "4"]
        twse = {"stat": "OK", "date": "20260717",
                "tables": [{"fields": twse_fields, "data": [twse_raw]}]}
        rows, available = fd.parse_twse_margin(twse, "2026-07-17", {"2330"})
        self.assertTrue(available)
        self.assertEqual((rows[0]["MarginPurchaseTodayBalance"],
                          rows[0]["ShortSaleTodayBalance"]), (12345, 678))
        self.assertEqual((rows[0]["MarginPurchasePreviousDayBalance"],
                          rows[0]["ShortSalePreviousDayBalance"]), (12330, 676))
        self.assertEqual(
            [rows[0][key] for key in ("MarginPurchaseBuy", "MarginPurchaseSell",
                                      "MarginPurchaseCashRepayment", "MarginPurchaseLimit",
                                      "ShortSaleSell", "ShortSaleBuyback",
                                      "ShortSaleStockRepayment", "ShortSaleLimit",
                                      "MarginShortOffset")],
            [100, 80, 5, 20000, 9, 7, 1, 5000, 4])

        tpex_fields = [
            "代號", "名稱", "前資餘額(張)", "資買", "資賣", "現償", "資餘額",
            "資屬證金", "資使用率(%)", "資限額", "前券餘額(張)", "券賣", "券買",
            "券償", "券餘額", "券屬證金", "券使用率(%)", "券限額",
            "資券相抵(張)", "備註",
        ]
        tpex_raw = ["2454", "聯發科", "9,850", "40", "10", "4", "9,876", "0",
                    "1.2", "20,000", "50", "8", "3", "1", "54", "0", "0.1",
                    "5,000", "2", ""]
        tpex = {"stat": "ok", "date": "20260717", "tables": [{
            "fields": tpex_fields, "data": [tpex_raw],
        }]}
        rows, available = fd.parse_tpex_margin(tpex, "2026-07-17", {"2454"})
        self.assertTrue(available)
        self.assertEqual((rows[0]["MarginPurchaseTodayBalance"],
                          rows[0]["ShortSaleTodayBalance"]), (9876, 54))
        self.assertEqual((rows[0]["MarginPurchasePreviousDayBalance"],
                          rows[0]["ShortSalePreviousDayBalance"]), (9850, 50))
        self.assertEqual((rows[0]["MarginPurchaseBuy"], rows[0]["ShortSaleSell"],
                          rows[0]["ShortSaleBuyback"], rows[0]["MarginShortOffset"]),
                         (40, 8, 3, 2))

    def test_holding_parsers_map_percentage_and_issued_shares(self):
        twse_fields = ["證券代號", "發行股數", "外資及陸資尚可投資股數",
                       "全體外資及陸資持有股數", "外資及陸資尚可投資比率",
                       "全體外資及陸資持股比率", "外資及陸資共用法令投資上限比率"]
        twse = {"stat": "OK", "date": "20260717", "fields": twse_fields,
                "data": [["2330", "25,933,804,458", "1,944,000,000",
                          "18,815,000,000", "7.49", "72.54", "80.00"]]}
        rows, available = fd.parse_twse_holding(twse, "2026-07-17", {"2330"})
        self.assertTrue(available)
        self.assertEqual((rows[0]["ForeignInvestmentSharesRatio"],
                          rows[0]["NumberOfSharesIssued"]), (72.54, 25933804458))
        self.assertEqual((rows[0]["ForeignInvestmentShares"],
                          rows[0]["ForeignInvestmentAvailableShares"],
                          rows[0]["ForeignInvestmentAvailableRatio"],
                          rows[0]["ForeignInvestmentLimitRatio"]),
                         (18815000000, 1944000000, 7.49, 80.0))

        tpex_fields = ["代號", "發行股數(A)", "僑外資及陸資尚可投資股數B=A*F-C",
                       "僑外資及陸資持有股數(C)", "僑外資及陸資尚可投資比率(D=B/A)",
                       "僑外資及陸資持股比率(E=C/A)", "法令投資上限比率(F)"]
        tpex = {"stat": "ok", "date": "20260717", "tables": [{
            "fields": tpex_fields,
            "data": [["2454", "1,591,673,608", "348,000,000", "925,000,000",
                      "21.86%", "58.12%", "80.00%"]],
        }]}
        rows, available = fd.parse_tpex_holding(tpex, "2026-07-17", {"2454"})
        self.assertTrue(available)
        self.assertEqual((rows[0]["ForeignInvestmentSharesRatio"],
                          rows[0]["NumberOfSharesIssued"]), (58.12, 1591673608))
        self.assertEqual((rows[0]["ForeignInvestmentShares"],
                          rows[0]["ForeignInvestmentAvailableShares"],
                          rows[0]["ForeignInvestmentAvailableRatio"],
                          rows[0]["ForeignInvestmentLimitRatio"]),
                         (925000000, 348000000, 21.86, 80.0))

    def test_sbl_parsers_use_borrowed_short_sale_current_balance(self):
        fields = ["代號", "名稱", "前日餘額", "賣出", "買進", "現券", "今日餘額",
                  "次一營業日限額", "前日餘額", "當日賣出", "當日還券", "當日調整",
                  "當日餘額", "次一營業日可限額", "備註"]
        raw = ["2330", "台積電", "0", "0", "0", "0", "0", "0", "8,700,000",
               "100,000", "30,000", "-4,568", "8,765,432", "12,000,000", ""]
        twse = {"stat": "OK", "date": "20260717", "fields": fields, "data": [raw]}
        rows, available = fd.parse_twse_sbl(twse, "2026-07-17", {"2330"})
        self.assertTrue(available)
        self.assertEqual(rows[0]["SBLShortSalesCurrentDayBalance"], 8765432)
        self.assertEqual((rows[0]["SBLShortSalesPreviousDayBalance"],
                          rows[0]["SBLShortSalesCurrentDaySell"],
                          rows[0]["SBLShortSalesCurrentDayReturn"],
                          rows[0]["SBLShortSalesCurrentDayAdjustment"],
                          rows[0]["SBLShortSalesNextDayLimit"]),
                         (8700000, 100000, 30000, -4568, 12000000))

        tpex_fields = ["股票代號", "股票名稱", "前日餘額", "賣出", "買進", "現券",
                       "當日餘額", "限額", "前日餘額", "當日賣出", "當日還券",
                       "當日調整數額", "當日餘額", "次一營業日可借券賣出限額", "備註"]
        tpex_raw = ["2454", "聯發科", "0", "0", "0", "0", "0", "0", "120,000",
                    "10,000", "5,000", "-1,544", "123,456", "500,000", ""]
        tpex = {"stat": "ok", "date": "20260717",
                "tables": [{"fields": tpex_fields, "data": [tpex_raw]}]}
        rows, available = fd.parse_tpex_sbl(tpex, "2026-07-17", {"2454"})
        self.assertTrue(available)
        self.assertEqual(rows[0]["SBLShortSalesCurrentDayBalance"], 123456)

    def test_upserts_persist_all_expanded_raw_columns(self):
        con = sqlite3.connect(":memory:")
        con.executescript(fd.SCHEMA)
        day, sid = "2026-07-17", "2330"
        fd.up_price(con, [{
            "date": day, "stock_id": sid, "open": 1, "max": 2, "min": 1,
            "close": 2, "Trading_Volume": 100, "Trading_money": 200,
            "Trading_turnover": 9,
        }])
        fd.up_inst(con, [
            {"date": day, "stock_id": sid, "name": "Foreign_Investor",
             "buy": 100, "sell": 20, "net": 80},
            {"date": day, "stock_id": sid, "name": "Investment_Trust",
             "buy": 30, "sell": 10, "net": 20},
            {"date": day, "stock_id": sid, "name": "Dealer_self",
             "buy": 8, "sell": 3, "net": 5},
            {"date": day, "stock_id": sid, "name": "Dealer_Hedging",
             "buy": 7, "sell": 9, "net": -2},
            {"date": day, "stock_id": sid, "name": "Dealer_Total",
             "buy": 15, "sell": 12, "net": 3},
        ])
        fd.up_margin(con, [{
            "date": day, "stock_id": sid, "MarginPurchaseTodayBalance": 1000,
            "MarginPurchasePreviousDayBalance": 992,
            "ShortSaleTodayBalance": 50, "ShortSalePreviousDayBalance": 46,
            "MarginPurchaseBuy": 30,
            "MarginPurchaseSell": 20, "MarginPurchaseCashRepayment": 2,
            "MarginPurchaseLimit": 5000, "ShortSaleSell": 8,
            "ShortSaleBuyback": 3, "ShortSaleStockRepayment": 1,
            "ShortSaleLimit": 1000, "MarginShortOffset": 4,
        }])
        fd.up_holding(con, [{
            "date": day, "stock_id": sid, "ForeignInvestmentSharesRatio": 72.5,
            "NumberOfSharesIssued": 10000, "ForeignInvestmentShares": 7250,
            "ForeignInvestmentAvailableShares": 750,
            "ForeignInvestmentAvailableRatio": 7.5, "ForeignInvestmentLimitRatio": 80,
        }])
        fd.up_sbl(con, [{
            "date": day, "stock_id": sid, "SBLShortSalesCurrentDayBalance": 120,
            "SBLShortSalesPreviousDayBalance": 100, "SBLShortSalesCurrentDaySell": 30,
            "SBLShortSalesCurrentDayReturn": 8, "SBLShortSalesCurrentDayAdjustment": -2,
            "SBLShortSalesNextDayLimit": 500,
        }])

        self.assertEqual(con.execute(
            "SELECT trades FROM price WHERE date=? AND stock_id=?", (day, sid)).fetchone(), (9,))
        self.assertEqual(con.execute(
            "SELECT foreign_buy,foreign_sell,foreign_net,trust_buy,trust_sell,trust_net,"
            "dealer_self_buy,dealer_self_sell,dealer_self_net,dealer_hedge_buy,"
            "dealer_hedge_sell,dealer_hedge_net,dealer_net FROM inst"
        ).fetchone(), (100, 20, 80, 30, 10, 20, 8, 3, 5, 7, 9, -2, 3))
        self.assertEqual(con.execute(
            "SELECT margin_buy,margin_sell,margin_cash_repay,margin_limit,short_sell,"
            "short_buyback,short_stock_repay,short_limit,offset_volume,margin_prev_bal,"
            "short_prev_bal FROM margin"
        ).fetchone(), (30, 20, 2, 5000, 8, 3, 1, 1000, 4, 992, 46))
        self.assertEqual(con.execute(
            "SELECT foreign_shares,foreign_available_shares,foreign_available_pct,"
            "foreign_limit_pct FROM holding"
        ).fetchone(), (7250, 750, 7.5, 80.0))
        self.assertEqual(con.execute(
            "SELECT sbl_prev_bal,sbl_sell,sbl_return,sbl_adjustment,sbl_next_limit FROM sbl"
        ).fetchone(), (100, 30, 8, -2, 500))
        con.close()

    def test_wrong_response_date_is_rejected(self):
        payload = {"stat": "OK", "date": "20260716", "fields": [], "data": []}
        with self.assertRaises(ValueError):
            fd.parse_twse_inst(payload, "2026-07-17", {"2330"})

    def test_successful_market_is_committed_before_other_raw_market_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "raw-checkpoint.db"
            con = sqlite3.connect(db)
            con.executescript(fd.SCHEMA)

            def partial_fetch(dataset, source, day, wanted_ids):
                if source == "TPEx":
                    raise OSError("temporary TPEx failure")
                return [
                    {"date": day, "stock_id": "2330", "name": "Foreign_Investor",
                     "buy": 10, "sell": 2},
                ], True

            try:
                with self.assertRaises(fd.ExchangeRawFetchError):
                    fd.fetch_exchange_raw_dataset(
                        con, ["2330", "2454"],
                        "TaiwanStockInstitutionalInvestorsBuySell", {"2026-07-17"},
                        fetcher=partial_fetch)
                observer = sqlite3.connect(db)
                try:
                    self.assertEqual(observer.execute(
                        "SELECT stock_id,foreign_net FROM inst WHERE date='2026-07-17'"
                    ).fetchall(), [("2330", 8)])
                finally:
                    observer.close()
            finally:
                con.close()


class IncrementalFetchTest(unittest.TestCase):
    def setUp(self):
        self.con = sqlite3.connect(":memory:")
        self.con.executescript(fd.SCHEMA)
        self.ids = ["2330", "2454"]
        self.con.executemany("INSERT INTO universe(stock_id) VALUES(?)",
                             [(sid,) for sid in self.ids])
        for day in ("2026-07-08", "2026-07-09"):
            for sid in self.ids:
                self.con.execute(
                    "INSERT INTO price(date,stock_id,open,high,low,close,volume,amount) "
                    "VALUES(?,?,?,?,?,?,?,?)",
                                 (day, sid, 1, 2, 1, 2, 100, 200))
                self.con.execute(
                    "INSERT INTO inst(date,stock_id,foreign_net,trust_net,dealer_net) "
                    "VALUES(?,?,?,?,?)", (day, sid, 1, 2, 3))
                self.con.execute(
                    "INSERT INTO margin(date,stock_id,margin_bal,short_bal) VALUES(?,?,?,?)",
                    (day, sid, 10, 1))
                self.con.execute(
                    "INSERT INTO holding(date,stock_id,foreign_pct,shares_issued) VALUES(?,?,?,?)",
                    (day, sid, 20, 1000))
                self.con.execute(
                    "INSERT INTO sbl(date,stock_id,sbl_bal) VALUES(?,?,?)", (day, sid, 10))
        self.con.commit()
        self.calls = []
        self.price_calls = []

    def tearDown(self):
        self.con.close()

    def fake_fetch(self, dataset, source, day, wanted_ids):
        self.calls.append((dataset, source, day, set(wanted_ids)))
        sid = "2330" if source == "TWSE" else "2454"
        if sid not in wanted_ids:
            return [], True
        if dataset == "TaiwanStockInstitutionalInvestorsBuySell":
            return [{"date": day, "stock_id": sid, "name": "Foreign_Investor",
                     "buy": 10, "sell": 2}], True
        if dataset == "TaiwanStockMarginPurchaseShortSale":
            return [{"date": day, "stock_id": sid,
                     "MarginPurchaseTodayBalance": 10, "ShortSaleTodayBalance": 1}], True
        if dataset == "TaiwanStockShareholding":
            return [{"date": day, "stock_id": sid,
                     "ForeignInvestmentSharesRatio": 20, "NumberOfSharesIssued": 1000}], True
        if dataset == "TaiwanDailyShortSaleBalances":
            return [{"date": day, "stock_id": sid,
                     "SBLShortSalesCurrentDayBalance": 10}], True
        raise AssertionError(dataset)

    def fake_price_fetch(self, source, day, wanted_ids):
        self.price_calls.append((source, day, set(wanted_ids)))
        if day != "2026-07-10":
            return [], False
        sid = "2330" if source == "TWSE" else "2454"
        rows = [{
            "date": day, "stock_id": sid, "open": 2, "max": 3,
            "min": 2, "close": 3, "Trading_Volume": 100,
            "Trading_money": 300,
        }] if sid in wanted_ids else []
        return rows, True

    def expanded_price_fetch(self, source, day, wanted_ids):
        self.price_calls.append((source, day, set(wanted_ids)))
        sid = "2330" if source == "TWSE" else "2454"
        rows = [{
            "date": day, "stock_id": sid, "open": 2, "max": 3,
            "min": 2, "close": 3, "Trading_Volume": 100,
            "Trading_money": 300, "Trading_turnover": 9,
        }] if sid in wanted_ids else []
        return rows, True

    def expanded_raw_fetch(self, dataset, source, day, wanted_ids):
        self.calls.append((dataset, source, day, set(wanted_ids)))
        sid = "2330" if source == "TWSE" else "2454"
        if sid not in wanted_ids:
            return [], True
        if dataset == "TaiwanStockInstitutionalInvestorsBuySell":
            return [{"date": day, "stock_id": sid, "name": "Foreign_Investor",
                     "buy": 10, "sell": 2, "net": 8}], True
        if dataset == "TaiwanStockMarginPurchaseShortSale":
            return [{
                "date": day, "stock_id": sid,
                "MarginPurchasePreviousDayBalance": 10,
                "MarginPurchaseTodayBalance": 10,
                "ShortSalePreviousDayBalance": 0,
                "ShortSaleTodayBalance": 1,
                "MarginPurchaseBuy": 3, "MarginPurchaseSell": 2,
                "MarginPurchaseCashRepayment": 1, "MarginPurchaseLimit": 100,
                "ShortSaleSell": 2, "ShortSaleBuyback": 1,
                "ShortSaleStockRepayment": 0, "ShortSaleLimit": 50,
                "MarginShortOffset": 0,
            }], True
        if dataset == "TaiwanStockShareholding":
            return [{
                "date": day, "stock_id": sid,
                "ForeignInvestmentSharesRatio": 20,
                "NumberOfSharesIssued": 1000,
                "ForeignInvestmentShares": 200,
                "ForeignInvestmentAvailableShares": 600,
                "ForeignInvestmentAvailableRatio": 60,
                "ForeignInvestmentLimitRatio": 80,
            }], True
        if dataset == "TaiwanDailyShortSaleBalances":
            return [{
                "date": day, "stock_id": sid,
                "SBLShortSalesCurrentDayBalance": 10,
                "SBLShortSalesPreviousDayBalance": 8,
                "SBLShortSalesCurrentDaySell": 3,
                "SBLShortSalesCurrentDayReturn": 1,
                "SBLShortSalesCurrentDayAdjustment": 0,
                "SBLShortSalesNextDayLimit": 50,
            }], True
        raise AssertionError(dataset)

    def test_expanded_field_backfill_uses_known_dates_and_becomes_zero_request(self):
        stats = fd.fetch_missing_raw(
            self.con, self.ids, fd.DATASETS, "2026-07-08", "2026-07-10", None,
            sleep=0, fetcher=self.expanded_raw_fetch,
            price_fetcher=self.expanded_price_fetch,
            backfill_expanded_fields=True)

        # 只掃 DB 已知的 07-08/07-09，不探測尚未知的 07-10：5 表 × 2 日 × 2 市場。
        self.assertEqual(stats["requests"], 20)
        self.assertEqual(stats["probe_requests"], 0)
        self.assertEqual({call[1] for call in self.price_calls},
                         {"2026-07-08", "2026-07-09"})
        for table, columns in fd.RAW_EXPANDED_COLUMNS.items():
            null_sql = " OR ".join(f'"{column}" IS NULL' for column in columns)
            self.assertEqual(self.con.execute(
                f"SELECT COUNT(*) FROM {table} WHERE {null_sql}").fetchone()[0], 0, table)

        self.calls.clear()
        self.price_calls.clear()
        repeat = fd.fetch_missing_raw(
            self.con, self.ids, fd.DATASETS, "2026-07-08", "2026-07-10", None,
            sleep=0, fetcher=self.expanded_raw_fetch,
            price_fetcher=self.expanded_price_fetch,
            backfill_expanded_fields=True)
        self.assertEqual(repeat["requests"], 0)
        self.assertEqual(self.calls, [])
        self.assertEqual(self.price_calls, [])

    def test_expanded_field_backfill_resumes_after_source_checkpoint(self):
        def fail_tpex(dataset, source, day, wanted_ids):
            if source == "TPEx":
                raise OSError("temporary TPEx failure")
            return self.expanded_raw_fetch(dataset, source, day, wanted_ids)

        with self.assertRaises(fd.ExchangeRawFetchError):
            fd.fetch_missing_raw(
                self.con, self.ids, ["TaiwanStockMarginPurchaseShortSale"],
                "2026-07-08", "2026-07-08", None, sleep=0,
                fetcher=fail_tpex, backfill_expanded_fields=True)

        self.assertIsNotNone(self.con.execute(
            "SELECT margin_buy FROM margin WHERE date='2026-07-08' AND stock_id='2330'"
        ).fetchone()[0])
        self.assertIsNone(self.con.execute(
            "SELECT margin_buy FROM margin WHERE date='2026-07-08' AND stock_id='2454'"
        ).fetchone()[0])

        self.calls.clear()
        resumed = fd.fetch_missing_raw(
            self.con, self.ids, ["TaiwanStockMarginPurchaseShortSale"],
            "2026-07-08", "2026-07-08", None, sleep=0,
            fetcher=self.expanded_raw_fetch, backfill_expanded_fields=True)
        self.assertEqual(resumed["requests"], 2)
        self.assertTrue(all(call[3] == {"2454"} for call in self.calls))
        self.assertEqual(self.con.execute(
            "SELECT COUNT(*) FROM margin WHERE date='2026-07-08' AND margin_buy IS NULL"
        ).fetchone()[0], 0)

    def test_holiday_repeat_uses_one_daily_batch_per_market(self):
        def empty_fetch(dataset, source, day, wanted_ids):
            self.calls.append((dataset, source, day, set(wanted_ids)))
            return [], False

        def empty_price(source, day, wanted_ids):
            self.price_calls.append((source, day, set(wanted_ids)))
            return [], False

        stats = fd.fetch_missing_raw(
            self.con, self.ids, fd.DATASETS, "2026-07-08", "2026-07-10", "token",
            sleep=0, fetcher=empty_fetch, price_fetcher=empty_price)
        self.assertEqual(stats["requests"], 2)
        self.assertEqual(stats["finmind_requests"], 0)
        self.assertEqual(stats["exchange_requests"], 2)
        self.assertEqual(stats["probe_requests"], 2)
        self.assertEqual(stats["skipped_batches"], 4)
        self.assertEqual(stats["rows"], 0)

    def test_new_trading_day_expands_only_missing_pairs(self):
        stats = fd.fetch_missing_raw(
            self.con, self.ids, fd.DATASETS, "2026-07-08", "2026-07-10", "token",
            sleep=0, fetcher=self.fake_fetch, price_fetcher=self.fake_price_fetch)
        # 價格 + 其餘四張原始表，各自 TWSE/TPEx 各 1 次。
        self.assertEqual(stats["requests"], 10)
        self.assertEqual(stats["finmind_requests"], 0)
        self.assertEqual(stats["exchange_requests"], 10)
        self.assertEqual(stats["probe_requests"], 2)
        self.assertEqual(stats["skipped_batches"], 0)
        self.assertEqual(stats["new_dates"], {"2026-07-10"})
        for table in fd.DATASET_TABLE.values():
            n = self.con.execute(f"SELECT COUNT(*) FROM {table} WHERE date='2026-07-10'").fetchone()[0]
            self.assertEqual(n, 2, table)

    def test_official_zero_trade_row_exempts_only_institutional_report(self):
        def price_fetch(source, day, wanted_ids):
            self.price_calls.append((source, day, set(wanted_ids)))
            sid = "2330" if source == "TWSE" else "2454"
            if sid not in wanted_ids:
                return [], True
            if sid == "2454":
                return [{
                    "date": day, "stock_id": sid, "open": None, "max": None,
                    "min": None, "close": None, "Trading_Volume": 0,
                    "Trading_money": 0, "Trading_turnover": 0,
                }], True
            return [{
                "date": day, "stock_id": sid, "open": 2, "max": 3,
                "min": 2, "close": 3, "Trading_Volume": 100,
                "Trading_money": 300, "Trading_turnover": 9,
            }], True

        def raw_fetch(dataset, source, day, wanted_ids):
            self.calls.append((dataset, source, day, set(wanted_ids)))
            sid = "2330" if source == "TWSE" else "2454"
            if sid not in wanted_ids:
                return [], True
            return self.fake_fetch(dataset, source, day, wanted_ids)

        stats = fd.fetch_missing_raw(
            self.con, self.ids, fd.DATASETS, "2026-07-08", "2026-07-10", None,
            sleep=0, fetcher=raw_fetch, price_fetcher=price_fetch)

        self.assertEqual(stats["non_trading"], 1)
        self.assertEqual(self.con.execute(
            "SELECT stock_id,status,source FROM trading_status WHERE date='2026-07-10'"
        ).fetchall(), [("2454", "no_trade", "official_price_zero_trade")])
        self.assertEqual(self.con.execute(
            "SELECT COUNT(*) FROM inst WHERE date='2026-07-10'").fetchone()[0], 1)
        for table in ("price", "margin", "holding", "sbl"):
            self.assertEqual(self.con.execute(
                f"SELECT COUNT(*) FROM {table} WHERE date='2026-07-10'"
            ).fetchone()[0], 2, table)
        inst_calls = [call for call in self.calls
                      if call[0] == "TaiwanStockInstitutionalInvestorsBuySell"]
        self.assertTrue(inst_calls)
        self.assertTrue(all(call[3] == {"2330"} for call in inst_calls))

    def test_active_stock_missing_institutional_report_still_fails(self):
        def missing_inst(dataset, source, day, wanted_ids):
            if dataset == "TaiwanStockInstitutionalInvestorsBuySell" and source == "TPEx":
                return [], True
            return self.fake_fetch(dataset, source, day, wanted_ids)

        with self.assertRaisesRegex(fd.ExchangeRawFetchError, "inst=1/2;缺 2454"):
            fd.fetch_missing_raw(
                self.con, self.ids, fd.DATASETS, "2026-07-08", "2026-07-10", None,
                sleep=0, fetcher=missing_inst, price_fetcher=self.fake_price_fetch)

    def test_market_date_reveals_global_price_gap_without_probe(self):
        self.con.execute("INSERT INTO market VALUES('2026-07-10',100)")
        self.con.commit()
        stats = fd.fetch_missing_raw(
            self.con, self.ids, ["TaiwanStockPrice"], "2026-07-08", "2026-07-10", "token",
            sleep=0, fetcher=self.fake_fetch, price_fetcher=self.fake_price_fetch)
        self.assertEqual(stats["probe_requests"], 0)
        self.assertEqual(stats["requests"], 2)
        self.assertEqual(stats["finmind_requests"], 0)
        self.assertEqual(stats["exchange_requests"], 2)
        self.assertEqual(self.con.execute(
            "SELECT COUNT(*) FROM price WHERE date='2026-07-10'").fetchone()[0], 2)

    def test_only_existing_gap_is_requested(self):
        self.con.execute("DELETE FROM holding WHERE date='2026-07-09' AND stock_id='2454'")
        self.con.commit()
        stats = fd.fetch_missing_raw(
            self.con, self.ids, fd.DATASETS, "2026-07-08", "2026-07-09", "token",
            sleep=0, fetcher=self.fake_fetch, price_fetcher=self.fake_price_fetch)
        self.assertEqual(stats["requests"], 2)
        self.assertEqual(stats["probe_requests"], 0)
        self.assertEqual(stats["skipped_batches"], 3)
        self.assertEqual(self.price_calls, [])
        self.assertEqual(self.calls, [
            ("TaiwanStockShareholding", "TWSE", "2026-07-09", {"2454"}),
            ("TaiwanStockShareholding", "TPEx", "2026-07-09", {"2454"}),
        ])

    def test_subset_final_pass_does_not_complete_universe(self):
        dataset = "TaiwanStockShareholding"
        fd.fetch_missing_raw(
            self.con, self.ids[:1], [dataset], "2026-07-09", "2026-07-09",
            None, sleep=0, fetcher=self.fake_fetch, final_pass=True)
        self.assertEqual(len(self.calls), 2)
        self.assertIsNone(fd._coverage_get(self.con, "exchange_final", dataset))

        self.calls.clear()
        stats = fd.fetch_missing_raw(
            self.con, self.ids, [dataset], "2026-07-09", "2026-07-09",
            None, sleep=0, fetcher=self.fake_fetch, final_pass=True)
        self.assertEqual(stats["requests"], 2)
        self.assertEqual([call[3] for call in self.calls], [set(self.ids)] * 2)
        self.assertEqual(fd._coverage_get(self.con, "exchange_final", dataset),
                         "2026-07-09")

    def test_final_pass_refreshes_latest_holding_once(self):
        calls = []

        def final_holding(dataset, source, day, wanted_ids):
            calls.append((dataset, source, day, set(wanted_ids)))
            sid = "2330" if source == "TWSE" else "2454"
            pct = 30 if source == "TWSE" else 40
            return ([{"date": day, "stock_id": sid,
                      "ForeignInvestmentSharesRatio": pct,
                      "NumberOfSharesIssued": 2000}], True)

        stats = fd.fetch_missing_raw(
            self.con, self.ids, ["TaiwanStockShareholding"],
            "2026-07-09", "2026-07-09", None, sleep=0,
            fetcher=final_holding, final_pass=True)

        self.assertEqual(stats["requests"], 2)
        self.assertEqual(self.con.execute(
            "SELECT stock_id,foreign_pct,shares_issued FROM holding "
            "WHERE date='2026-07-09' ORDER BY stock_id").fetchall(),
            [("2330", 30.0, 2000), ("2454", 40.0, 2000)])
        self.assertEqual(fd._coverage_get(
            self.con, "exchange_final", "TaiwanStockShareholding"), "2026-07-09")

        calls.clear()
        repeat = fd.fetch_missing_raw(
            self.con, self.ids, ["TaiwanStockShareholding"],
            "2026-07-09", "2026-07-09", None, sleep=0,
            fetcher=final_holding, final_pass=True)
        self.assertEqual(repeat["requests"], 0)
        self.assertEqual(calls, [])

    def test_resumed_final_pass_rebuilds_same_date_correction_without_new_rows(self):
        day = "2026-07-09"
        indexes = [
            {"date": day, "market": market, "index_key": key, "index_name": key,
             "index_type": "total_return", "close": 100}
            for market, key in [("TWSE", fd.TWSE_TOTAL_RETURN_KEY),
                                ("TPEx", fd.TPEX_TOTAL_RETURN_KEY)]
        ]
        fd.up_market_index(self.con, indexes)
        self.con.execute("INSERT INTO market VALUES(?,100)", (day,))
        self.con.commit()

        def read_checkpoint(db):
            with closing(sqlite3.connect(db)) as con:
                return tuple(con.execute(
                    f"SELECT MAX(date), MAX(CASE WHEN date=? AND stock_id='2330' "
                    f"THEN close END) FROM {table}", (day,)).fetchone()
                    for table in ("price", "price_adj", "daily_metrics"))

        with tempfile.TemporaryDirectory() as tmp:
            db = str(Path(tmp) / "resumed-final-pass.db")
            con = sqlite3.connect(db)
            self.con.backup(con)
            con.close()
            argv = ["fetch_daily.py", "--final-pass", "--start", day, "--end", day,
                    "--sleep", "0", "--db", db]
            stdout = io.StringIO()
            connect = sqlite3.connect
            # CLI interruption is simulated in-process; release handles retained
            # by the mocked exception before TemporaryDirectory removes the DB.
            with ExitStack() as connections, \
                    mock.patch.object(fd.sqlite3, "connect", side_effect=lambda *a, **kw:
                        connections.enter_context(closing(connect(*a, **kw)))), \
                    mock.patch.object(sys, "argv", argv + ["--force"]), \
                    mock.patch.object(sys, "stdout", stdout), \
                    mock.patch.object(fd, "taipei_now", return_value=datetime(
                        2026, 7, 9, 23, 47, tzinfo=fd.TAIPEI_TZ)), \
                    mock.patch.object(fd, "load_universe", return_value=self.ids), \
                    mock.patch.object(fd, "get_token", return_value="token"), \
                    mock.patch.object(fd, "fetch_exchange_price_source", self.expanded_price_fetch), \
                    mock.patch.object(fd, "fetch_exchange_raw_source", self.fake_fetch), \
                    mock.patch.object(fd, "fetch_tpex_market_indices", return_value=indexes[1:]), \
                    mock.patch.object(fd, "api_get", return_value=([], True)), \
                    mock.patch.object(fd, "fetch_ref_series", side_effect=[
                        RuntimeError("interrupted after raw checkpoint"), (0, 0)]), \
                    mock.patch.object(fd, "fetch_risk_flags", return_value=0):
                with mock.patch.object(sys, "argv", ["fetch_daily.py", "--metrics-only", "--db", db]):
                    fd.main()
                with self.assertRaisesRegex(RuntimeError, "interrupted after raw checkpoint"):
                    fd.main()
                self.assertEqual(read_checkpoint(db), ((day, 3), (day, 2), (day, 2)))
                self.calls.clear()
                self.price_calls.clear()
                stdout.truncate(0)
                stdout.seek(0)
                with mock.patch.object(sys, "argv", argv):
                    fd.main()
                self.assertEqual(self.calls, [])
                self.assertEqual(self.price_calls, [])
                self.assertIn("官方批次 0 次", stdout.getvalue())
                self.assertIn("原始 0 rows 落地", stdout.getvalue())
                self.assertEqual(read_checkpoint(db), ((day, 3), (day, 3), (day, 3)))

    def test_observation_rebuild_preserves_concurrent_full_rebuild_marker(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "concurrent-rebuild.db"
            with closing(sqlite3.connect(db)) as rebuild, closing(sqlite3.connect(db)) as writer:
                fd.ensure_schema(rebuild)
                fd.rebuild_derived(rebuild, fd.REBUILD_ALL)
                observation_builder = fd.build_observation_metrics

                def build_then_write(*args):
                    result = observation_builder(*args)
                    self.assertEqual(writer.execute(
                        "SELECT level FROM derived_rebuild_state WHERE id=1").fetchone()[0],
                        fd.REBUILD_OBSERVATION)
                    fd.up_price(writer, [{"date": "2026-07-09", "stock_id": "2330", "close": 3}])
                    writer.commit()
                    return result

                with mock.patch.object(fd, "build_observation_metrics", side_effect=build_then_write):
                    fd.rebuild_derived(rebuild, fd.REBUILD_OBSERVATION)

                self.assertEqual(writer.execute(
                    "SELECT level FROM derived_rebuild_state WHERE id=1").fetchone()[0],
                    fd.REBUILD_ALL)

    def test_filtered_or_empty_final_pass_does_not_complete_universe(self):
        dataset = "TaiwanStockShareholding"
        for ids, filtered in ((self.ids, True), ([], False)):
            with self.subTest(ids=ids, filtered=filtered):
                fd.fetch_missing_raw(
                    self.con, ids, [dataset], "2026-07-09", "2026-07-09", None,
                    sleep=0, fetcher=self.fake_fetch, final_pass=True, filtered=filtered)
                self.assertIsNone(fd._coverage_get(self.con, "exchange_final", dataset))

    def test_failed_final_pass_does_not_complete_universe(self):
        dataset = "TaiwanStockShareholding"
        with self.assertRaises(fd.ExchangeRawFetchError):
            fd.fetch_missing_raw(
                self.con, self.ids, [dataset], "2026-07-09", "2026-07-09", None,
                sleep=0, fetcher=mock.Mock(side_effect=RuntimeError("offline")),
                final_pass=True)
        self.assertIsNone(fd._coverage_get(self.con, "exchange_final", dataset))

    def test_incomplete_price_batch_checkpoints_and_stops_before_other_raw_tables(self):
        def incomplete_price(source, day, wanted_ids):
            if source == "TWSE":
                return [{
                    "date": day, "stock_id": "2330", "open": 2, "max": 3,
                    "min": 2, "close": 3, "Trading_Volume": 100,
                    "Trading_money": 300,
                }], True
            return [], True

        with self.assertRaises(fd.ExchangePriceFetchError):
            fd.fetch_missing_raw(
                self.con, self.ids, fd.DATASETS,
                "2026-07-08", "2026-07-10", "token", sleep=0,
                fetcher=self.fake_fetch, price_fetcher=incomplete_price)
        self.assertEqual(self.con.execute(
            "SELECT COUNT(*) FROM price WHERE date='2026-07-10'").fetchone()[0], 1)
        self.assertEqual(self.calls, [])

    def test_coverage_migration_does_not_trust_legacy_empty_risk_flags(self):
        fd.initialize_fetch_coverage(self.con, self.ids, "2026-07-09")
        self.assertIsNone(fd._coverage_get(self.con, "risk_flags", "*"))
        self.assertEqual(fd._coverage_get(
            self.con, "TaiwanStockSplitPrice", "*"), "2026-07-09")

    def test_technical_windows_require_full_samples(self):
        values = list(range(1, 61))
        self.assertIsNone(fd._window_mean(values, 3, 5))
        self.assertEqual(fd._window_mean(values, 4, 5), 3)
        self.assertEqual(fd._window_mean(values, 59, 60), 30.5)
        values[58] = None
        self.assertIsNone(fd._window_mean(values, 59, 60))

    def test_metrics_pause_stock_clock_across_zero_trade_day(self):
        con = sqlite3.connect(":memory:")
        con.executescript(fd.SCHEMA)
        con.execute("INSERT INTO universe VALUES('2454','測試','g','biz')")
        for day, close, volume in (
                ("2026-07-08", 10.0, 100),
                ("2026-07-09", None, 0),
                ("2026-07-10", 11.0, 100)):
            con.execute(
                "INSERT INTO price(date,stock_id,open,high,low,close,volume,amount,trades) "
                "VALUES(?,?,?,?,?,?,?,?,?)",
                (day, "2454", close, close, close, close, volume,
                 0 if close is None else close * volume, 0 if close is None else 10))
        fd.build_price_adj(con)
        fd.build_metrics(con)

        self.assertIsNone(con.execute(
            "SELECT 1 FROM daily_metrics WHERE date='2026-07-09' AND stock_id='2454'"
        ).fetchone())
        resumed = con.execute(
            "SELECT ret1 FROM daily_metrics WHERE date='2026-07-10' AND stock_id='2454'"
        ).fetchone()[0]
        self.assertAlmostEqual(resumed, 0.10)
        con.close()

    def test_metrics_use_adjusted_close_across_ex_dividend_day(self):
        con = sqlite3.connect(":memory:")
        self.addCleanup(con.close)
        con.executescript(fd.SCHEMA)
        con.execute("INSERT INTO universe VALUES('2454','測試','g','biz')")
        con.executemany(
            "INSERT INTO price(date,stock_id,close,volume) VALUES(?,?,?,?)",
            (("2026-07-08", "2454", 100.0, 1000), ("2026-07-09", "2454", 95.0, 1000)))
        con.execute("INSERT INTO dividend_result VALUES('2026-07-09','2454',100.0,95.0)")
        fd.build_price_adj(con)
        fd.build_metrics(con)

        ret1 = con.execute(
            "SELECT ret1 FROM daily_metrics WHERE date='2026-07-09' AND stock_id='2454'"
        ).fetchone()[0]
        self.assertAlmostEqual(ret1, 0.0, places=6)

    def test_zero_margin_balance_is_ranked_in_lens_b(self):
        con = sqlite3.connect(":memory:")
        self.addCleanup(con.close)
        con.row_factory = sqlite3.Row
        con.executescript(fd.SCHEMA)
        days = ("2026-07-06", "2026-07-07", "2026-07-08", "2026-07-09")
        for sid, balance, shares in (
                ("A", 0, 1_000_000), ("B", 10, 1_000_000),
                ("C", None, 1_000_000), ("D", 0, 0)):
            con.execute("INSERT INTO universe VALUES(?,?,'g','biz')", (sid, sid))
            con.executemany("INSERT INTO price(date,stock_id,close,volume) VALUES(?,?,?,?)",
                            ((day, sid, 100 - i, 1000) for i, day in enumerate(days)))
            con.execute("INSERT INTO holding(date,stock_id,shares_issued) VALUES(?,?,?)",
                        (days[0], sid, shares))
            if balance is not None:
                con.execute("INSERT INTO margin(date,stock_id,margin_bal) VALUES(?,?,?)",
                            (days[-1], sid, balance))

        fd.build_metrics(con)
        rows = con.execute("SELECT * FROM daily_metrics WHERE date=?", (days[-1],)).fetchall()
        views = {row["stock_id"]: row for row in rv.compute_group_views(rows)}
        actual = {row["stock_id"]: (row["margin_util_pct"], views[row["stock_id"]]["lens_b"])
                  for row in rows}
        self.assertEqual(actual, {
            "A": (0.0, 100.0),
            "B": (1.0, 0.0),
            "C": (None, None),
            "D": (None, None),
        })

    def test_wilder_rsi_handles_trending_and_flat_prices(self):
        rising = fd._wilder_rsi(list(range(1, 17)), 14)
        flat = fd._wilder_rsi([10] * 16, 14)
        self.assertIsNone(rising[13])
        self.assertEqual(rising[14], 100.0)
        self.assertEqual(flat[14], 50.0)

    def test_dividend_progress_is_committed_before_pool_exhaustion(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "checkpoint.db"
            con = sqlite3.connect(db)
            con.executescript(fd.SCHEMA)

            def fake_api(dataset, sid, start, end, token, return_status=False):
                if sid == "2330":
                    return [], True
                raise fd.TokenPoolExhausted("all tokens disabled")

            try:
                with mock.patch.object(fd, "api_get", side_effect=fake_api):
                    with self.assertRaises(fd.TokenPoolExhausted):
                        fd.fetch_dividends(
                            con, ["2330", "2454"], "token",
                            "2026-07-10", "2026-07-10", sleep=0)

                # 用另一條連線驗證第一檔的 coverage 已真正 commit 到檔案，不只留在 transaction。
                observer = sqlite3.connect(db)
                try:
                    self.assertEqual(
                        fd._coverage_get(observer, "TaiwanStockDividendResult", "2330"),
                        "2026-07-10")
                    self.assertIsNone(
                        fd._coverage_get(observer, "TaiwanStockDividendResult", "2454"))
                finally:
                    observer.close()
            finally:
                con.close()


class RiskFlagFetchTest(unittest.TestCase):
    day = "2026-11-19"

    def setUp(self):
        self.con = sqlite3.connect(":memory:")
        self.addCleanup(self.con.close)
        self.con.executescript(fd.SCHEMA)
        self.con.executemany("INSERT INTO universe VALUES(?, '', '', '')",
                             [(sid,) for sid in ("3131", "3491", "3532", "6510")])
        self.con.execute("INSERT INTO risk_flags VALUES(?, '6510', '注意', '當日公告', NULL)",
                         (self.day,))

        self.con.executemany("INSERT INTO market VALUES(?,100)",
                             [(d,) for d in ("2026-11-18", self.day)])
        fd._coverage_set(self.con, "risk_flags", "*", "2026-11-17")
        self.con.commit()
        now = datetime.fromisoformat("2026-11-20").replace(tzinfo=fd.TAIPEI_TZ)
        clock = mock.patch.object(fd, "taipei_now", return_value=now)
        clock.start()
        self.addCleanup(clock.stop)

    def report(self, url):
        if "/notice?" in url:
            return dict(stat="OK", title="公布注意有價證券資訊 (115年11月06日 至 115年11月19日 全部上市有價證券)",
                        total=2, count=1, fields=["證券代號", "日期", "注意交易資訊"],
                        data=[["3532", "115.11.18", "當日"], ["3532", "115.11.19", "次日"]])
        if "/punish?" in url:
            self.assertIn("querytype=3", url)
            return dict(stat="OK", title="公布處置有價證券資訊 (115/11/06 至 115/11/19)",
                        total=1, fields=["證券代號", "公布日期", "處置條件", "處置起迄時間"],
                        data=[["6510", "115/11/17", "連續三次", "115/11/18～115/11/18"]])
        if "/attention?" in url:
            table = dict(title="上櫃公布注意有價證券", fields=["公告日期", "證券代號", "注意交易資訊"],
                         data=[["115/11/18", "0000", "外部"],
                               ["115/11/19", "3131", "甲"], ["115/11/19", "3131", "乙"],
                               ["115/11/19", "3131", "甲"]])
        else:
            table = dict(title="上櫃處置有價證券",
                         fields=["證券代號", "公布日期", "處置原因", "處置起訖時間", "處置內容"],
                         data=[["", "115/11/18", "", "", "本日無處置資料"],
                               ["3491", "115/11/19", "監管", "115/11/19~115/11/24", "處置"]])
        return dict(stat="ok", date="20261106~20261119", tables=[table])

    def flags(self):
        return self.con.execute(
            "SELECT date,stock_id,kind,reason FROM risk_flags ORDER BY date,stock_id").fetchall()

    def test_after_midnight_projects_each_day_once_and_preserves_covered_history(self):
        self.con.execute("INSERT INTO risk_flags VALUES('2026-11-17','6510','注意','舊',NULL)")
        with mock.patch.object(fd, "_request_json", side_effect=self.report) as req:
            self.assertEqual(fd.fetch_risk_flags(self.con, self.day), 5)
            self.assertEqual(fd.fetch_risk_flags(self.con, self.day), 0)
            self.assertEqual(fd.fetch_risk_flags(self.con, "2026-11-17"), 0)
            self.assertEqual(req.call_count, 4)
        self.assertEqual(self.flags(), [
            ("2026-11-17", "6510", "注意", "舊"),
            ("2026-11-18", "3532", "注意", "當日"),
            ("2026-11-18", "6510", "處置", "連續三次"),
            (self.day, "3131", "注意", "甲；乙"),
            (self.day, "3491", "處置", "監管"),
            (self.day, "3532", "注意", "次日")])
        self.assertEqual(fd._coverage_get(self.con, "risk_flags", "*"), self.day)

    def test_invalid_or_unavailable_report_leaves_flags_and_watermark_untouched(self):
        original = self.flags()
        for error in ("timeout", "wrong_range", "undated", "truncated", "invalid_date",
                      "future", "reversed", "blank", "schema", "empty_response"):
            def broken(url):
                obj = self.report(url)
                if "/disposal?" in url:
                    if error == "timeout":
                        raise OSError("timeout")
                    if error == "wrong_range":
                        obj["date"] = "20261106~20261118"
                    if error == "blank":
                        obj["tables"][0]["data"][0][-1] = ""
                    if error == "reversed":
                        obj["tables"][0]["data"][1][3] = "115/11/19~115/11/18"
                if "/notice?" in url:
                    if error == "truncated":
                        obj["total"] += 1
                    if error == "undated":
                        obj["title"] = ""
                    if error == "invalid_date":
                        obj["data"][0][1] = "115.11.31"
                    if error == "future":
                        obj["data"][0][1] = "115.11.20"
                    if error == "schema":
                        obj["fields"][0] = "未知欄"
                    if error == "empty_response":
                        return []
                return obj

            with self.subTest(error=error), mock.patch.object(fd, "_request_json", side_effect=broken):
                with self.assertRaises(RuntimeError):
                    fd.fetch_risk_flags(self.con, self.day)
                self.assertEqual(self.flags(), original)
                self.assertEqual(fd._coverage_get(self.con, "risk_flags", "*"), "2026-11-17")

    def test_empty_dated_report_can_confirm_no_flags_but_future_is_rejected(self):
        with mock.patch.object(fd, "_risk_report", return_value=[]):
            with self.assertRaises(ValueError):
                fd.fetch_risk_flags(self.con, "2026-11-21")
            fd.fetch_risk_flags(self.con, self.day)
            self.assertEqual(self.flags(), [])
            self.assertEqual(fd._coverage_get(self.con, "risk_flags", "*"), self.day)

    def test_intraday_preview_cannot_mark_the_day_complete(self):
        now = datetime.fromisoformat(self.day + "T23:39:00+08:00")
        with mock.patch.object(fd, "taipei_now", return_value=now), \
                mock.patch.object(fd, "_risk_report") as report:
            self.assertEqual(fd.fetch_risk_flags(self.con, self.day), 0)
            report.assert_not_called()
        self.assertEqual(fd._coverage_get(self.con, "risk_flags", "*"), "2026-11-17")

    def test_interrupted_second_chunk_resumes_without_replacing_first(self):
        fd._coverage_set(self.con, "risk_flags", "*", "2026-10-13")
        self.con.execute("INSERT INTO market VALUES('2026-10-14',100)")
        self.con.commit()
        with mock.patch.object(fd, "_risk_report", side_effect=[[], [], [], [], OSError("timeout")]):
            with self.assertRaisesRegex(RuntimeError, "TWSE 注意"):
                fd.fetch_risk_flags(self.con, self.day)
        self.assertEqual(fd._coverage_get(self.con, "risk_flags", "*"), "2026-10-14")
        self.assertEqual(self.flags(), [(self.day, "6510", "注意", "當日公告")])
        with mock.patch.object(fd, "_request_json", side_effect=self.report) as req:
            self.assertEqual(fd.fetch_risk_flags(self.con, self.day), 5)
            self.assertEqual(req.call_count, 4)

    def test_storage_failure_rolls_back_replacement_and_watermark(self):
        original = self.flags()
        self.con.execute("""CREATE TRIGGER abort_update BEFORE UPDATE ON fetch_coverage
                            BEGIN SELECT RAISE(ABORT, 'storage failure'); END""")
        with mock.patch.object(fd, "_request_json", side_effect=self.report):
            with self.assertRaisesRegex(sqlite3.IntegrityError, "storage failure"):
                fd.fetch_risk_flags(self.con, self.day)
        self.assertEqual(self.flags(), original)
        self.assertEqual(fd._coverage_get(self.con, "risk_flags", "*"), "2026-11-17")

    def test_no_baseline_does_not_erase_historical_rows(self):
        self.con.execute("DELETE FROM fetch_coverage")
        original = self.flags()
        with mock.patch.object(fd, "_risk_report", return_value=[]):
            fd.fetch_risk_flags(self.con, self.day)
        self.assertEqual(self.flags(), original)

    def test_recovery_window_uses_only_official_runs_and_rechecks_interior_gap(self):
        self.con.execute("CREATE TABLE oos_snapshot_runs(data_date TEXT,is_official INTEGER)")
        self.con.executemany("INSERT INTO oos_snapshot_runs VALUES(?,?)",
                             [("2026-10-20", 1), ("2026-11-17", 0)])
        self.assertEqual(fd.final_window_start(self.con, "2026-11-04", self.day), "2026-10-21")
        with self.assertRaisesRegex(fd.ExchangePriceFetchError, "2026-11-17"):
            fd.fetch_missing_raw(self.con, [], ["TaiwanStockPrice"], "2026-11-17", self.day,
                                 None, required_dates={"2026-11-17", self.day},
                                 price_fetcher=lambda *args: ([], False), final_pass=True)


class WorkflowCheckpointTest(unittest.TestCase):
    def test_trigger_time_including_delays_retries_and_manual_runs(self):
        with closing(sqlite3.connect(":memory:")) as con:
            con.execute("CREATE TABLE oos_snapshot_runs(data_date TEXT, is_official INTEGER)")
            con.execute("INSERT INTO oos_snapshot_runs VALUES('2026-12-18',0)")
            for stamp, mode in (("18T10:07", "early"), ("18T15:39", "early"),
                                ("18T15:40", "complete"), ("18T19:17", "complete"),
                                ("19T01:07", "complete")):
                now = datetime.fromisoformat(f"2026-12-{stamp}:00+00:00")
                self.assertEqual(daily_schedule.plan(con, now, True), (mode, "2026-12-18"))
            con.execute("INSERT INTO oos_snapshot_runs VALUES('2026-12-18',1)")
            self.assertEqual(daily_schedule.plan(con, now, True), ("skip", "2026-12-18"))
            self.assertEqual(daily_schedule.plan(con, now, False, "early"), ("early", "2026-12-19"))

    def test_failed_fetch_checkpoints_data_before_blocking_publish(self):
        workflow = (ROOT / ".github" / "workflows" / "daily-fetch.yml").read_text(
            encoding="utf-8")

        fetch_at = workflow.index("- name: 抓取本階段原始資料")
        checkpoint_at = workflow.index("- name: 保存未完成抓取進度")
        stop_at = workflow.index("- name: 抓取未完成，停止後續發布")
        score_at = workflow.index("- name: 計算五元素分數與 tier")
        self.assertLess(fetch_at, checkpoint_at)
        self.assertLess(checkpoint_at, stop_at)
        self.assertLess(stop_at, score_at)

        fetch_block = workflow[fetch_at:checkpoint_at]
        checkpoint_block = workflow[checkpoint_at:stop_at]
        stop_block = workflow[stop_at:score_at]
        publish_block = workflow[workflow.index("- name: commit 回 repo(有變動才提交)"):]
        self.assertIn("id: fetch_daily", fetch_block)
        self.assertIn("continue-on-error: true", fetch_block)
        self.assertIn("steps.fetch_daily.outcome == 'failure'", checkpoint_block)
        self.assertIn("git add data/", checkpoint_block)
        self.assertIn("每日抓取進度（未完成）", checkpoint_block)
        self.assertNotIn("index.html", checkpoint_block)
        self.assertIn("steps.fetch_daily.outcome == 'failure'", stop_block)
        self.assertIn("exit 1", stop_block)
        self.assertIn('cron: "7 10 * * 1-5"', workflow)
        self.assertIn('cron: "7 11 * * 1-5"', workflow)
        self.assertIn('cron: "47 13 * * 1-5"', workflow)
        self.assertIn('cron: "47 15 * * 1-5"', workflow)
        self.assertIn('cron: "17 19 * * 1-5"', workflow)
        self.assertIn("python scripts/daily_schedule.py", workflow)
        self.assertIn("steps.mode.outputs.mode != 'skip'", fetch_block)
        self.assertIn("steps.mode.outputs.mode != 'skip'", publish_block)
        self.assertLess(workflow.index("id: raw_stage"), workflow.index("python scripts/audit_raw_data.py"))
        restore = workflow[workflow.index("- name: 下游失敗"):workflow.index("- name: commit 回 repo")]
        self.assertIn("failure() && steps.raw_stage.outcome == 'success'", restore)
        self.assertIn("git commit -m", restore)
        self.assertNotIn("git add", restore)
        self.assertIn("git push", restore)
        self.assertIn("exit 1", restore)
        self.assertIn('TARGET_DATE: ${{ steps.mode.outputs.target_date }}', workflow)
        self.assertIn("--raw-only", fetch_block)
        self.assertIn("--final-pass", fetch_block)
        self.assertIn('--final-pass --end "$TARGET_DATE"', fetch_block)
        self.assertIn("steps.mode.outputs.mode == 'complete'", workflow[score_at:])
        self.assertIn("git merge-base --is-ancestor", publish_block)
        self.assertIn("id: commit_push", workflow)
        self.assertIn("pages: read", workflow)
        self.assertIn("steps.commit_push.outputs.commit_sha", workflow)
        self.assertIn("pages/builds/latest", workflow)
        self.assertIn('page_commit" = "$COMMIT_SHA', workflow)
        conflict_at = publish_block.index("::error::rebase 衝突")
        self.assertIn("exit 1", publish_block[conflict_at:])

    def test_all_main_writers_serialize_and_checkout_fresh_main(self):
        workflows = ROOT / ".github" / "workflows"
        for name in ("daily-fetch.yml", "fetch-financials.yml", "weekly-validate.yml"):
            text = (workflows / name).read_text(encoding="utf-8")
            with self.subTest(workflow=name):
                self.assertIn("group: repo-main-writer", text)
                self.assertIn("queue: max", text)
                self.assertIn("uses: actions/checkout@v6", text)
                self.assertIn("ref: main", text)
                self.assertIn("fetch-depth: 0", text)
                self.assertIn("uses: actions/setup-python@v6", text)

        financial = (workflows / "fetch-financials.yml").read_text(encoding="utf-8")
        conflict_at = financial.index("::error::rebase 衝突")
        self.assertIn("exit 1", financial[conflict_at:])

        quality = (workflows / "qualitative-quality.yml").read_text(encoding="utf-8")
        self.assertIn("uses: actions/checkout@v6", quality)
        self.assertIn("uses: actions/setup-python@v6", quality)


class FetchWindowTest(unittest.TestCase):
    class StopBeforeFetch(Exception):
        pass

    def setUp(self):
        now = datetime(2026, 11, 21, 23, 50, tzinfo=fd.TAIPEI_TZ)
        self.enterContext(mock.patch.object(fd, "taipei_now", return_value=now))
        self.token = self.enterContext(mock.patch.object(fd, "get_token"))
        self.connect = self.enterContext(mock.patch.object(fd.sqlite3, "connect"))
        self.enterContext(mock.patch.object(fd, "ensure_schema"))
        self.enterContext(mock.patch.object(fd, "load_universe", return_value=[]))
        self.enterContext(mock.patch.object(fd, "initialize_fetch_coverage"))
        self.fetch_raw = self.enterContext(mock.patch.object(
            fd, "fetch_missing_raw", side_effect=self.StopBeforeFetch))
        self.stderr = self.enterContext(redirect_stderr(io.StringIO()))
        self.enterContext(redirect_stdout(io.StringIO()))

    def run_cli(self, *args):
        argv = ["fetch_daily.py", "--final-pass", *args]
        with mock.patch.object(sys, "argv", argv):
            fd.main()

    def assert_cli_error(self, message, *args):
        self.stderr.seek(0)
        self.stderr.truncate()
        with self.assertRaises(SystemExit) as raised:
            self.run_cli(*args)
        self.assertEqual(raised.exception.code, 2)
        self.assertIn(message, self.stderr.getvalue())
        self.token.assert_not_called()
        self.connect.assert_not_called()

    def test_end_only_recovery_anchors_default_start_to_end(self):
        self.connect.return_value.execute.return_value.fetchone.return_value = (None,)
        with self.assertRaises(self.StopBeforeFetch):
            self.run_cli("--end", "2026-10-07")
        self.assertEqual(self.fetch_raw.call_args.args[3:5], ("2026-09-22", "2026-10-07"))

    def test_cli_dates_are_normalized_before_dispatch(self):
        with self.assertRaises(self.StopBeforeFetch):
            self.run_cli("--start", "20261007", "--end", "2026-10-07")
        self.assertEqual(self.fetch_raw.call_args.args[3:5], ("2026-10-07", "2026-10-07"))

    def test_reversed_window_is_rejected(self):
        self.assert_cli_error("--start 2026-10-08 晚於 --end 2026-10-07",
                              "--start", "2026-10-08", "--end", "2026-10-07")

    def test_implicit_start_before_production_history_floor_is_rejected(self):
        self.assert_cli_error("--start 2025-10-17 早於 2026-03-02",
                              "--days", "400")

    def test_implicit_start_before_history_floor_is_allowed_with_separate_db(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = str(Path(tmp) / "history.db")
            with self.assertRaises(self.StopBeforeFetch):
                self.run_cli("--db", db, "--days", "400")
            self.connect.assert_called_once_with(db)
        self.token.assert_called_once_with()
        self.assertEqual(self.fetch_raw.call_args.args[3:5], ("2025-10-17", "2026-11-21"))
        self.assertTrue(self.fetch_raw.call_args.kwargs["final_pass"])

    def test_invalid_dates_are_rejected(self):
        for option in ("--start", "--end"):
            with self.subTest(option=option):
                self.assert_cli_error(f"{option} 不是有效日期", option, "2026-02-30")


class FinalPassReadinessTest(unittest.TestCase):
    def test_today_requires_taipei_2340_cutoff(self):
        before = datetime(2026, 7, 22, 15, 39, tzinfo=timezone.utc)
        ready = datetime(2026, 7, 22, 15, 40, tzinfo=timezone.utc)
        self.assertFalse(fd.final_pass_ready("2026-07-22", before))
        self.assertTrue(fd.final_pass_ready("2026-07-22", ready))

    def test_historical_backfill_is_allowed_but_future_date_is_not(self):
        now = datetime(2026, 7, 22, 15, 40, tzinfo=timezone.utc)
        self.assertTrue(fd.final_pass_ready("2026-07-21", now))
        self.assertFalse(fd.final_pass_ready("2026-07-23", now))

    def test_cli_rejects_same_day_final_pass_before_cutoff(self):
        before = datetime(2026, 7, 22, 15, 39, tzinfo=timezone.utc)
        argv = ["fetch_daily.py", "--final-pass", "--end", "2026-07-22"]
        with mock.patch.object(sys, "argv", argv), \
                mock.patch.object(fd, "taipei_now", return_value=before):
            with self.assertRaises(SystemExit) as raised:
                fd.main()
        self.assertIn("拒絕過早 final-pass", str(raised.exception))

    def test_final_pass_rejects_stale_market_before_derived_rebuild(self):
        stats = {
            "rows": 363, "market_index_rows": 0, "finmind_requests": 0,
            "exchange_requests": 6, "probe_requests": 0,
            "skipped_batches": 1, "expected_dates": {"2026-08-03"},
        }
        con = sqlite3.connect(":memory:")
        try:
            argv = [
                "fetch_daily.py", "--final-pass", "--start", "2026-08-03",
                "--end", "2026-08-03", "--db", "ignored-stale-market.db",
            ]
            with mock.patch.object(sys, "argv", argv), \
                    mock.patch.object(fd.sqlite3, "connect", return_value=con), \
                    mock.patch.object(
                        fd, "taipei_now",
                        return_value=datetime(2026, 8, 4, 0, 30, tzinfo=fd.TAIPEI_TZ)), \
                    mock.patch.object(fd, "load_universe", return_value=[]), \
                    mock.patch.object(fd, "get_token", return_value="token"), \
                    mock.patch.object(fd, "fetch_missing_raw", return_value=stats), \
                    mock.patch.object(
                        fd, "fetch_missing_market_indices",
                        return_value={"rows": 0, "requests": 0, "errors": []}), \
                    mock.patch.object(fd, "fetch_dividends", return_value=(0, 0)), \
                    mock.patch.object(fd, "fetch_splits", return_value=(0, 0)), \
                    mock.patch.object(fd, "fetch_index", return_value=(0, 1)), \
                    mock.patch.object(fd, "fetch_ref_series") as fetch_ref, \
                    mock.patch.object(fd, "build_metrics") as build_metrics:
                with self.assertRaisesRegex(
                        fd.MarketDataNotReadyError,
                        "大盤資料未同步 2026-08-03:TWSE/FinMind canonical=None"):
                    fd.main()

            fetch_ref.assert_not_called()
            build_metrics.assert_not_called()
        finally:
            con.close()


class MarketCanonicalSourceTest(unittest.TestCase):
    day = "2026-08-03"

    def setUp(self):
        self.con = sqlite3.connect(":memory:")
        fd.ensure_schema(self.con)

    def tearDown(self):
        self.con.close()

    def add_official(self, value):
        self.con.execute(
            "INSERT INTO market_index VALUES(?,?,?,?,?,?)",
            (self.day, "TWSE", fd.TWSE_TOTAL_RETURN_KEY,
             fd.TWSE_TOTAL_RETURN_KEY, "total_return", value))
        self.con.commit()

    @staticmethod
    def finmind(value):
        return [{"date": "2026-08-03", "stock_id": "TAIEX", "price": value}]

    def sync(self, fetcher):
        return fd.fetch_index(
            self.con, "token", self.day, self.day, 0,
            expected_dates={self.day}, finmind_fetcher=fetcher)

    def test_twse_is_primary_when_finmind_has_not_published(self):
        self.add_official(100027.02)
        self.assertEqual(self.sync(lambda _start, _end: ([], True)), (1, 1))
        self.assertEqual(self.con.execute(
            "SELECT date,taiex FROM market").fetchone(), (self.day, 100027.02))
        self.assertEqual(self.con.execute(
            "SELECT canonical_source,official_taiex,finmind_taiex,abs_diff "
            "FROM market_provenance").fetchone(),
            (fd.MARKET_SOURCE_TWSE, 100027.02, None, None))

    def test_finmind_error_does_not_block_official_primary(self):
        self.add_official(100027.02)

        def unavailable(_start, _end):
            raise fd.TokenPoolExhausted("測試 token 不可用")

        self.assertEqual(self.sync(unavailable), (1, 1))
        self.assertEqual(self.con.execute(
            "SELECT taiex FROM market").fetchone()[0], 100027.02)
        self.assertEqual(self.con.execute(
            "SELECT canonical_source,finmind_taiex FROM market_provenance").fetchone(),
            (fd.MARKET_SOURCE_TWSE, None))

    def test_finmind_crosscheck_is_stored_and_not_repeated(self):
        self.add_official(100027.02)
        self.assertEqual(self.sync(
            lambda _start, _end: (self.finmind(100027.02), True)), (1, 1))
        self.assertEqual(self.con.execute(
            "SELECT canonical_source,official_taiex,finmind_taiex,abs_diff "
            "FROM market_provenance").fetchone(),
            (fd.MARKET_SOURCE_TWSE, 100027.02, 100027.02, 0.0))
        fetcher = mock.Mock(side_effect=AssertionError("不應重抓已對帳日期"))
        changes_before = self.con.total_changes
        self.assertEqual(self.sync(fetcher), (0, 0))
        self.assertEqual(self.con.total_changes, changes_before)
        fetcher.assert_not_called()

    def test_finmind_is_fallback_when_official_is_missing(self):
        self.assertEqual(self.sync(
            lambda _start, _end: (self.finmind(100027.02), True)), (1, 1))
        self.assertEqual(self.con.execute(
            "SELECT taiex FROM market").fetchone()[0], 100027.02)
        self.assertEqual(self.con.execute(
            "SELECT canonical_source,official_taiex,finmind_taiex "
            "FROM market_provenance").fetchone(),
            (fd.MARKET_SOURCE_FINMIND, None, 100027.02))

    def test_official_replaces_fallback_even_within_crosscheck_tolerance(self):
        self.assertEqual(self.sync(
            lambda _start, _end: (self.finmind(100027.02), True)), (1, 1))
        official = 100027.0200005
        self.add_official(official)

        fetcher = mock.Mock(side_effect=AssertionError("已有 FinMind 原值，不應重抓"))
        self.assertEqual(self.sync(fetcher), (1, 0))
        fetcher.assert_not_called()
        self.assertEqual(self.con.execute(
            "SELECT taiex FROM market").fetchone()[0], official)
        source, stored_official, stored_finmind, diff = self.con.execute(
            "SELECT canonical_source,official_taiex,finmind_taiex,abs_diff "
            "FROM market_provenance").fetchone()
        self.assertEqual((source, stored_official, stored_finmind),
                         (fd.MARKET_SOURCE_TWSE, official, 100027.02))
        self.assertLess(diff, fd.MARKET_CROSSCHECK_TOLERANCE)

    def test_cross_source_mismatch_is_persisted_and_blocks_canonical(self):
        self.add_official(100027.02)
        with self.assertRaisesRegex(fd.MarketDataMismatchError, "來源對帳不一致"):
            self.sync(lambda _start, _end: (self.finmind(100027.03), True))
        self.assertIsNone(self.con.execute("SELECT 1 FROM market").fetchone())
        row = self.con.execute(
            "SELECT canonical_source,official_taiex,finmind_taiex,abs_diff "
            "FROM market_provenance").fetchone()
        self.assertEqual(row[:3],
                         (fd.MARKET_SOURCE_CONFLICT, 100027.02, 100027.03))
        self.assertAlmostEqual(row[3], 0.01, places=9)

    def test_conflict_rechecks_finmind_and_recovers_after_upstream_correction(self):
        self.add_official(100027.02)
        with self.assertRaises(fd.MarketDataMismatchError):
            self.sync(lambda _start, _end: (self.finmind(100027.03), True))

        fetcher = mock.Mock(return_value=(self.finmind(100027.02), True))
        self.assertEqual(self.sync(fetcher), (1, 1))
        fetcher.assert_called_once_with(self.day, self.day)
        self.assertEqual(self.con.execute(
            "SELECT canonical_source,official_taiex,finmind_taiex,abs_diff "
            "FROM market_provenance").fetchone(),
            (fd.MARKET_SOURCE_TWSE, 100027.02, 100027.02, 0.0))

    def test_final_pass_accepts_exact_market_date(self):
        con = sqlite3.connect(":memory:")
        try:
            con.executescript(fd.SCHEMA)
            con.execute("INSERT INTO market VALUES('2026-07-31',100)")
            with self.assertRaisesRegex(
                    fd.MarketDataNotReadyError, "canonical=2026-07-31"):
                fd.require_market_date(con, "2026-08-03")
            con.execute("INSERT INTO market VALUES('2026-08-03',101)")
            fd.require_market_date(con, "2026-08-03")
        finally:
            con.close()


class RawOnlyModeTest(unittest.TestCase):
    def test_raw_only_needs_no_token_and_skips_derived_rebuild(self):
        stats = {
            "rows": 0, "finmind_requests": 0, "exchange_requests": 0,
            "probe_requests": 0, "skipped_batches": 2, "expected_dates": set(),
        }
        with tempfile.TemporaryDirectory() as tmp:
            db = str(Path(tmp) / "raw-only.db")
            argv = [
                "fetch_daily.py", "--start", "2026-07-18", "--end", "2026-07-18",
                "--datasets",
                "TaiwanStockPrice,TaiwanStockInstitutionalInvestorsBuySell",
                "--raw-only",
            ]
            with mock.patch.object(fd, "DB", db), \
                    mock.patch.object(sys, "argv", argv), \
                    mock.patch.object(fd, "load_universe", return_value=[]), \
                    mock.patch.object(fd, "fetch_missing_raw", return_value=stats), \
                    mock.patch.object(fd, "get_token") as get_token, \
                    mock.patch.object(fd, "build_metrics") as build_metrics:
                fd.main()

            get_token.assert_not_called()
            build_metrics.assert_not_called()

    def test_expanded_field_backfill_is_automatically_raw_only(self):
        stats = {
            "rows": 0, "finmind_requests": 0, "exchange_requests": 0,
            "probe_requests": 0, "skipped_batches": 5, "expected_dates": set(),
        }
        with tempfile.TemporaryDirectory() as tmp:
            db = str(Path(tmp) / "expanded-backfill.db")
            argv = [
                "fetch_daily.py", "--backfill-expanded-fields",
                "--start", "2026-03-02", "--end", "2026-07-17",
            ]
            with mock.patch.object(fd, "DB", db), \
                    mock.patch.object(sys, "argv", argv), \
                    mock.patch.object(fd, "load_universe", return_value=[]), \
                    mock.patch.object(fd, "fetch_missing_raw", return_value=stats) as fetch_raw, \
                    mock.patch.object(fd, "get_token") as get_token, \
                    mock.patch.object(fd, "build_metrics") as build_metrics:
                fd.main()

            get_token.assert_not_called()
            build_metrics.assert_not_called()
            self.assertTrue(fetch_raw.call_args.kwargs["backfill_expanded_fields"])

    def test_expanded_field_backfill_requires_explicit_start(self):
        with mock.patch.object(sys, "argv", ["fetch_daily.py", "--backfill-expanded-fields"]):
            with self.assertRaises(SystemExit) as raised:
                fd.main()
        self.assertEqual(raised.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
