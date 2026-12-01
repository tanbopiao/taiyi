# -*- coding: utf-8 -*-
"""taiyi -- 太乙·万机之枢（The Pivot of All Mechanisms）。

道统语义：太乙者，太极之先、万机之总；《吕氏春秋》谓"万物所出，造于太一"。
太乙居太玄数学的源头位（source position）：一切运算得以成立之前，
先有恒等元与原点——加法之零、乘法之一、拼接之空、序之原点 Ω0。

工程语义：
- 恒等元注册表：常见二元运算（加/乘/异或/最值/拼接/集合运算）的
  恒等元集中登记，`identity(op)` 查询，未登记即报 YuanError；
- 单子群公理自检：check_monoid 验证封闭性/结合律/恒等元，
  check_group 追加逆元检查，违规逐条现形，确定性可复跑；
- Ω0 原点：七百二十九赞序列的原点码 (0,0,0,0,0,0)，
  太玄数学自 Ω0 展开万机；
- 指纹封印：sha256 对恒等元表与公理检查结论取指纹，
  seal/verify 篡改现形。

仅依赖标准库。
"""

from __future__ import annotations

import hashlib
import json
from functools import reduce
from typing import Any, Callable, Dict, List, Sequence, Tuple

__all__ = [
    "YuanError",
    "TamperError",
    "MonoidReport",
    "identity",
    "IDENTITY_TABLE",
    "check_monoid",
    "check_group",
    "OMEGA0",
    "omega0",
    "canonical_bytes",
    "seal",
    "verify",
    "verify_table",
]


class YuanError(KeyError):
    """查询未登记的恒等元时抛出。"""


class TamperError(RuntimeError):
    """指纹校验不符、登记表遭篡改时抛出。"""


# ---- 恒等元注册表 ----
#
# 口径：恒等元 e 满足 op(e, x) == op(x, e) == x 对一切 x 成立。
# max/min 的恒等元取无穷（float），其余为精确值。

def _concat(a: str, b: str) -> str:
    return a + b


def _union(a: frozenset, b: frozenset) -> frozenset:
    return a | b


def _intersect(a: frozenset, b: frozenset) -> frozenset:
    return a & b


IDENTITY_TABLE: Dict[str, Tuple[Callable[[Any, Any], Any], Any]] = {
    "add": (lambda a, b: a + b, 0),
    "mul": (lambda a, b: a * b, 1),
    "xor": (lambda a, b: a ^ b, 0),
    "max": (max, float("-inf")),
    "min": (min, float("inf")),
    "concat": (_concat, ""),
    "set_union": (_union, frozenset()),
    "set_intersect": (_intersect, None),  # 恒等元为全集，按载体传入，见 identity()
}


def identity(op_name: str) -> Any:
    """查询登记过的恒等元；set_intersect 的恒等元是全集，按调用载体自证，此处抛提示。"""
    if op_name == "set_intersect":
        raise YuanError("set_intersect 的恒等元是全集，依赖载体，请在具体载体内取 e = 全集")
    if op_name not in IDENTITY_TABLE:
        raise YuanError(f"未登记的运算：{op_name}")
    return IDENTITY_TABLE[op_name][1]


def _op(op_name: str) -> Callable[[Any, Any], Any]:
    return IDENTITY_TABLE[op_name][0]


# ---- 单子群公理自检 ----

class MonoidReport:
    """公理检查结论：ok 与逐条违规。"""

    __slots__ = ("ok", "violations")

    def __init__(self, violations: List[str]):
        self.violations = violations
        self.ok = not violations

    def __repr__(self):
        return f"MonoidReport(ok={self.ok}, violations={self.violations!r})"


def check_monoid(carrier: Sequence[Any], op: Callable[[Any, Any], Any],
                 e: Any) -> MonoidReport:
    """验证 (carrier, op, e) 的封闭性、结合律与恒等元；违规逐条记录。"""
    violations: List[str] = []
    n = len(carrier)
    # 封闭性
    for a in carrier:
        for b in carrier:
            try:
                op(a, b)
            except Exception as exc:
                violations.append(f"封闭性: op({a!r}, {b!r}) 抛 {type(exc).__name__}")
    # 结合律
    for a in carrier:
        for b in carrier:
            for c in carrier:
                try:
                    left = op(op(a, b), c)
                    right = op(a, op(b, c))
                except Exception:
                    continue  # 封闭性已记
                if left != right:
                    violations.append(
                        f"结合律: (a∘b)∘c={left!r} != a∘(b∘c)={right!r} "
                        f"于 ({a!r}, {b!r}, {c!r})")
    # 恒等元
    for x in carrier:
        try:
            if not (op(e, x) == x and op(x, e) == x):
                violations.append(f"恒等元: op(e, x) != x 于 x={x!r}, e={e!r}")
        except Exception as exc:
            violations.append(f"恒等元: op(e, {x!r}) 抛 {type(exc).__name__}")
    return MonoidReport(violations)


def check_group(carrier: Sequence[Any], op: Callable[[Any, Any], Any],
                e: Any) -> MonoidReport:
    """在单子群检查之上追加逆元检查（每元素存在 carrier 内逆元）。"""
    report = check_monoid(carrier, op, e)
    for x in carrier:
        if not any(_safe_eq(op(x, y), e) and _safe_eq(op(y, x), e) for y in carrier):
            report.violations.append(f"逆元: {x!r} 在载体内的逆不存在")
    report.ok = not report.violations
    return report


def _safe_eq(a: Any, b: Any) -> bool:
    try:
        return a == b
    except Exception:
        return False


# ---- Ω0 原点 ----

OMEGA0 = (0, 0, 0, 0, 0, 0)  # 七百二十九赞序列的原点码


def omega0() -> Dict[str, Any]:
    """太玄数学的源头位描述：原点码与展开规模。"""
    return {
        "origin_code": list(OMEGA0),
        "shou": 81,
        "zan_total": 729,
        "meaning": "万机之枢：太玄数学自原点码展开",
    }


# ---- 指纹封印：篡改现形 ----

def canonical_bytes(obj) -> bytes:
    """规范序列化：排序键 + 紧凑分隔，同一实质内容指纹唯一。"""
    return json.dumps(obj, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")


def seal(obj) -> str:
    """对任意可规范序列化对象取 sha256 指纹。"""
    return hashlib.sha256(canonical_bytes(obj)).hexdigest()


def verify(obj, fingerprint: str) -> bool:
    """校验对象指纹；不符即篡改，抛 TamperError。"""
    actual = seal(obj)
    if actual != fingerprint:
        raise TamperError(
            f"篡改现形：期望指纹 {fingerprint[:16]}…，实际 {actual[:16]}…"
        )
    return True


def _table_payload() -> dict:
    return {name: repr(e) for name, (_, e) in IDENTITY_TABLE.items()}


def table_fingerprint() -> str:
    """恒等元登记表的指纹（无穷以 repr 记，保证跨平台一致）。"""
    return seal(_table_payload())


def verify_table(fingerprint: str) -> bool:
    """校验恒等元登记表未被篡改：重算指纹与封印值比对，不符抛 TamperError。"""
    actual = table_fingerprint()
    if actual != fingerprint:
        raise TamperError(
            f"篡改现形：期望指纹 {fingerprint[:16]}…，实际 {actual[:16]}…"
        )
    return True
