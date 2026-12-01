# 回归记录（regression）

## R1 指纹封印不得二次封印自身签名
- 现象：首版 `verify_table` 写成 `verify(table_fingerprint(), fingerprint)`——把指纹字符串本身当对象再 seal 一次，`actual = seal(指纹)` 永远不等于 `指纹`，自检必失败。
- 修正：`verify_table` 重算 `table_fingerprint()` 与封印值直接比对，不符抛 TamperError；`verify(obj, fp)` 只用于"对象 → 指纹"的一次封印校验。
- 教训：seal/verify 家族中，verify 的第一个参数必须是被封印的原始对象，绝不能传入指纹字符串本身；跨仓沿用 taisu/taixuan 经验时逐行核对调用形状。

## R2 指纹封印范围必须与篡改面一致
- 现象：篡改现形测试首版替换的是运算函数（op），而指纹封印的是恒等元值表（e），篡改后指纹不变，TamperError 未触发，测试反被拦。
- 修正：篡改测试改为改恒等元值（0→1），与封印范围对齐；README 与 docstring 明示"指纹封印恒等元值表，不含运算实现"。
- 教训：写篡改现形测试前先回答"封的是什么"，篡改面 ⊆ 封印面才可能现形。

## R3 恒等元完备性测试须按运算各用载体
- 现象：完备性测试首版用同一组混合类型值（int/str）遍历全部运算，concat 遇 int 抛 TypeError。
- 修正：每种运算配自己的载体（add/mul/xor/max/min 用整数，concat 用字符串，set_union 用 frozenset），逐运算验证左右恒等。
- 教训：泛型代数性质测试中，载体是性质的一部分，跨运算共享载体是口径错误。
