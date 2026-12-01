# taiyi
[Taixuan Sequence] Taiyi - The Pivot of All Mechanisms, source position of Taixuan math | Ω0 sub infinity sub Omega

定名语义：太乙——太极之先、万机之总，《吕氏春秋》谓"万物所出，造于太一"；居太玄数学的源头位（source position）：一切运算成立之前，先有恒等元与原点 Ω0。

## 定名语义与工程映射

| 道统语义 | 工程语义 |
| --- | --- |
| 太乙居先，万机之总 | 恒等元注册表 `IDENTITY_TABLE`：加/乘/异或/最值/拼接/集合运算的恒等元集中登记，`identity(op)` 查询 |
| 万物所出，造于太一 | 公理自检 `check_monoid`/`check_group`：封闭性、结合律、恒等元、逆元逐条验证，违规现形 |
| 玄之原点，万赞自兹展开 | Ω0 原点码 `(0,0,0,0,0,0)`：七百二十九赞序列的源头位，`omega0()` 返回原点描述 |
| 太一不可窥，窥者形迹败 | sha256 指纹封印恒等元值表，`table_fingerprint`/`verify_table` 篡改现形抛 TamperError |

## 快速开始

```bash
python -m unittest discover        # 17 项单元测试
python taiyi_cli.py self           # 六断言自检
python taiyi_cli.py demo           # 演示
python examples/demo.py            # 路径自举演示
```

```python
from taiyi import identity, check_group, OMEGA0, table_fingerprint, verify_table

print(identity("add"))                                  # 0，加法源头位
report = check_group([1, 2, 3, 4], lambda a, b: (a * b) % 5, 1)
print(report.ok)                                        # True，模5乘法群公理全过
fp = table_fingerprint()
verify_table(fp)                                        # True；恒等元值被改即抛 TamperError
```

## 六件套清单

- `taiyi.py`：核心（恒等元注册表＋单子群公理自检＋Ω0 原点＋指纹封印）
- `test_taiyi.py`：17 项单元测试
- `taiyi_cli.py`：CLI（self 六断言自检＋demo）
- `examples/demo.py`：路径自举演示
- `tests/regression.md`：R1 禁止二次封印签名、R2 封印范围与篡改面一致、R3 载体口径三项回归
- `README.md`＋`.gitignore`

## 保存价值与利用方案

保存价值：太乙是 Taixuan 序列的源头位——任何确定性数学构件（taichu 振荡、taishi 形量、taisu 成分、taixuan 三元核心）在定义运算之前，先要回答"恒等元是什么、公理是否成立"。本仓把恒等元登记与单子群/群公理自检做成可复用件，公理违规逐条现形而非静默通过，是序列中"先立源头、后展万机"的那一环。

利用方案：①新运算构件入谱系前的公理准入检查（封闭性/结合律/恒等元/逆元四道闸）；②算法教学中演示"恒等元依赖载体"（set_intersect 的恒等元是全集）与"减法不结合"等反例，违规清单即讲义；③恒等元值表指纹可作为配置漂移检测件：登记表被误改即现形。
