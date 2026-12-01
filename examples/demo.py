# -*- coding: utf-8 -*-
"""太乙核心演示：恒等元登记 + 公理自检 + Ω0 原点 + 指纹封印。"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from taiyi import (
    IDENTITY_TABLE,
    OMEGA0,
    check_group,
    check_monoid,
    identity,
    table_fingerprint,
    verify_table,
)


def main() -> None:
    fp = table_fingerprint()
    report = check_group([1, 2, 3, 4], lambda a, b: (a * b) % 5, 1)
    bad = check_monoid([1, 2, 3], lambda a, b: a - b, 0)
    print(f"[太乙] 恒等元登记：add→{identity('add')}，mul→{identity('mul')}，concat→{identity('concat')!r}")
    print(f"[太乙] 模5乘法群公理自检：{report.ok}；减法结合律违规 {len(bad.violations)} 条现形")
    print(f"[太乙] Ω0 原点码 {OMEGA0}，太玄 729 赞自原点展开")
    print(f"[太乙] 恒等元值表指纹：{fp[:16]}…，封印校验 {verify_table(fp)}")


if __name__ == "__main__":
    main()
