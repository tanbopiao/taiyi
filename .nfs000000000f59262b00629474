# -*- coding: utf-8 -*-
"""taiyi 单元测试：13 项，覆盖恒等元登记、单子群公理自检、Ω0 原点与指纹封印。"""

import unittest
from functools import reduce

from taiyi import (
    IDENTITY_TABLE,
    MonoidReport,
    OMEGA0,
    TamperError,
    YuanError,
    check_group,
    check_monoid,
    identity,
    omega0,
    seal,
    table_fingerprint,
    verify,
    verify_table,
)


class TestIdentity(unittest.TestCase):
    def test_add_identity(self):
        self.assertEqual(identity("add"), 0)

    def test_mul_identity(self):
        self.assertEqual(identity("mul"), 1)

    def test_concat_identity(self):
        self.assertEqual(identity("concat"), "")

    def test_extrema_identity(self):
        self.assertEqual(identity("max"), float("-inf"))
        self.assertEqual(identity("min"), float("inf"))

    def test_unregistered_raises(self):
        with self.assertRaises(YuanError):
            identity("pow")

    def test_intersect_dependent(self):
        with self.assertRaises(YuanError):
            identity("set_intersect")

    def test_table_complete(self):
        carriers = {
            "add": [-5, 0, 3, 12],
            "mul": [-2, 1, 7],
            "xor": [0, 5, 9],
            "max": [-3, 0, 8],
            "min": [-3, 0, 8],
            "concat": ["", "玄", "枢机"],
            "set_union": [frozenset(), frozenset({1}), frozenset({2, 3})],
        }
        for name, carrier in carriers.items():
            op, e = IDENTITY_TABLE[name]
            for x in carrier:
                self.assertEqual(op(e, x), x, f"{name} 恒等元失效于 {x!r}")
                self.assertEqual(op(x, e), x, f"{name} 右恒等失效于 {x!r}")


class TestMonoidGroup(unittest.TestCase):
    def test_add_mod5_monoid_ok(self):
        carrier = list(range(5))
        report = check_monoid(carrier, lambda a, b: (a + b) % 5, 0)
        self.assertTrue(report.ok, report.violations)

    def test_group_ok(self):
        carrier = [1, 2, 3, 4]
        report = check_group(carrier, lambda a, b: (a * b) % 5, 1)
        self.assertTrue(report.ok, report.violations)

    def test_associativity_violation_found(self):
        # 减法不结合
        carrier = [1, 2, 3]
        report = check_monoid(carrier, lambda a, b: a - b, 0)
        self.assertFalse(report.ok)
        self.assertTrue(any(v.startswith("结合律") for v in report.violations))

    def test_identity_violation_found(self):
        # 误把 1 当加法恒等元
        carrier = [0, 1, 2]
        report = check_monoid(carrier, lambda a, b: a + b, 1)
        self.assertFalse(report.ok)
        self.assertTrue(any(v.startswith("恒等元") for v in report.violations))

    def test_inverse_violation_found(self):
        # 自然数加法：除 0 外无逆
        carrier = [0, 1, 2]
        report = check_group(carrier, lambda a, b: a + b, 0)
        self.assertFalse(report.ok)
        self.assertTrue(any(v.startswith("逆元") for v in report.violations))

    def test_nonclosure_found(self):
        # 载体含 0 的除法：op(1, 0) 抛异常
        carrier = [1, 2, 0]
        report = check_monoid(carrier, lambda a, b: a // b, 1)
        self.assertFalse(report.ok)
        self.assertTrue(any(v.startswith("封闭性") for v in report.violations))


class TestOmega0AndSeal(unittest.TestCase):
    def test_omega0_code(self):
        self.assertEqual(OMEGA0, (0, 0, 0, 0, 0, 0))
        info = omega0()
        self.assertEqual(info["shou"], 81)
        self.assertEqual(info["zan_total"], 729)

    def test_seal_deterministic(self):
        self.assertEqual(seal({"枢": "太乙"}), seal({"枢": "太乙"}))
        self.assertNotEqual(seal({"枢": "太乙"}), seal({"枢": "太一"}))

    def test_verify_tamper(self):
        obj = {"origin": list(OMEGA0)}
        fp = seal(obj)
        self.assertTrue(verify(obj, fp))
        with self.assertRaises(TamperError):
            verify({"origin": [0, 0, 0, 0, 0, 1]}, fp)

    def test_table_fingerprint_stable(self):
        fp1 = table_fingerprint()
        self.assertEqual(fp1, table_fingerprint())
        self.assertTrue(verify_table(fp1))
        # 篡改恒等元值（指纹封印的是值表）后必现形
        from taiyi import IDENTITY_TABLE as T
        old = T["add"]
        try:
            T["add"] = (old[0], 1)  # 恒等元 0 被改成 1
            with self.assertRaises(TamperError):
                verify_table(fp1)
        finally:
            T["add"] = old
        self.assertTrue(verify_table(fp1))


if __name__ == "__main__":
    unittest.main()
