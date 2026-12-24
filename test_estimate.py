import unittest
from importlib import import_module

estimate = import_module("skills.curtain-estimator.scripts.estimate").estimate

BASE = dict(width_m=3, height_m=2.5, usable_height_m=2.8,
            fullness=2, extra_width_m=0.2, extra_height_m=0.3)


class EstimateTests(unittest.TestCase):
    def test_exact_height_and_no_price(self):
        result = estimate(BASE)
        self.assertEqual(result["fabric_m"], "6.2")
        self.assertIsNone(result["fee"])

    def test_billing(self):
        for basis, amount in [("window", "1.01"), ("track_m", "3.02"), ("fabric_m", "6.23")]:
            fee = dict(basis=basis, currency="USD", rate=1.005)
            self.assertEqual(estimate(dict(BASE, fee=fee))["fee"]["amount"], amount)

    def test_rejections(self):
        for change in [dict(height_m=2.501), dict(width_m=False), dict(fullness=0.9),
                       dict(extra_width_m=-1), dict(width_m=float("nan")),
                       dict(pattern=True), dict(fee={}),
                       dict(fee=dict(rate=-1, basis="window", currency="CNY")),
                       dict(fee=dict(rate=1, basis="panel", currency="CNY"))]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                estimate(dict(BASE, **change))
