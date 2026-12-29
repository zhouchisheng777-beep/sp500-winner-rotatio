import unittest
from decimal import Decimal
from backtest import read_rows, simulate


class BacktestTests(unittest.TestCase):
    def test_full_reinvestment(self):
        trades = simulate(read_rows())
        self.assertEqual(len(trades), 10)
        for prev, curr in zip(trades, trades[1:]):
            self.assertEqual(curr["start"], prev["end"])
        self.assertLess(trades[7]["pnl"], 0)
        self.assertEqual(round(trades[8]["start"], 2), Decimal("285262.49"))
        self.assertEqual(round(trades[-1]["end"], 2), Decimal("1814636.55"))
        self.assertEqual(round(trades[-1]["spy_end"], 2), Decimal("33661.08"))

    def test_custom_initial(self):
        result = simulate(read_rows(), 5000)
        self.assertEqual(round(result[-1]["end"], 2), Decimal("907318.27"))

    def test_bad_input(self):
        rows = read_rows()
        for bad in ([], rows[::2], [rows[0], rows[0]],
                    [dict(rows[0], signal_year="2016")], [dict(rows[0], open="0")]):
            with self.assertRaises(ValueError):
                simulate(bad)
        with self.assertRaises(ValueError):
            simulate(rows, -1)


if __name__ == "__main__":
    unittest.main()
