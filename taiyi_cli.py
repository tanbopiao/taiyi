# -*- coding: utf-8 -*-
"""taiyi_cli -- 太乙·万机之枢命令行：self 六断言自检 + demo 演示。"""

import argparse
import sys

from taiyi import (
    IDENTITY_TABLE,
    OMEGA0,
    check_group,
    check_monoid,
    identity,
    omega0,
    seal,
    table_fingerprint,
    verify_table,
)


def run_self() -> int:
    """六断言自检：全部通过返回 0，任何一条失败抛异常返回 1。"""
    # 断言1：加法与乘法恒等元（源头位登记正确）
    assert identity("add") == 0 and identity("mul") == 1
    # 断言2：模 5 乘法群公理自检全过
    assert check_group([1, 2, 3, 4], lambda a, b: (a * b) % 5, 1).ok
    # 断言3：减法不结合被逐条现形
    bad = check_monoid([1, 2, 3], lambda a, b: a - b, 0)
    assert not bad.ok and any(v.startswith("结合律") for v in bad.violations)
    # 断言4：Ω0 原点码与展开规模
    assert OMEGA0 == (0, 0, 0, 0, 0, 0) and omega0()["zan_total"] == 729
    # 断言5：恒等元值表指纹稳定（sha256 前 16 位，实跑取得）
    assert table_fingerprint().startswith("ed6eca4141f76517"), table_fingerprint()
    # 断言6：封印校验通过、篡改恒等元值必现形
    assert verify_table(table_fingerprint()) is True
    old = IDENTITY_TABLE["add"]
    try:
        IDENTITY_TABLE["add"] = (old[0], 1)
        verify_table("ed6eca4141f76517" + table_fingerprint()[16:])
    except Exception:
        pass
    else:
        raise AssertionError("恒等元值表被篡改未现形")
    finally:
        IDENTITY_TABLE["add"] = old
    print("self: 6/6 断言通过")
    return 0


def run_demo() -> int:
    fp = table_fingerprint()
    report = check_group([1, 2, 3, 4], lambda a, b: (a * b) % 5, 1)
    bad = check_monoid([1, 2, 3], lambda a, b: a - b, 0)
    print(f"[太乙] 恒等元登记：add→{identity('add')}，mul→{identity('mul')}，concat→{identity('concat')!r}")
    print(f"[太乙] 模5乘法群公理自检：{report.ok}；减法结合律违规 {len(bad.violations)} 条现形")
    print(f"[太乙] Ω0 原点码 {OMEGA0}，太玄 729 赞自原点展开")
    print(f"[太乙] 恒等元值表指纹：{fp[:16]}…，封印校验 {verify_table(fp)}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="太乙·万机之枢 CLI")
    parser.add_argument("command", choices=["self", "demo"], help="self=六断言自检, demo=演示")
    args = parser.parse_args(argv)
    return run_self() if args.command == "self" else run_demo()


if __name__ == "__main__":
    sys.exit(main())
