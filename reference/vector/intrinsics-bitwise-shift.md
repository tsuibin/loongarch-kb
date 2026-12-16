---
id: reference/vector/intrinsics-bitwise-shift
type: reference
title: LSX/LASX 位运算与移位 intrinsics 速查
platform: loongarch64
chip: all
os: all
kernel: "n/a"
world: both
verified_at: 2026-12-17
status: verified
source: GCC 12.3 lsxintrin.h / lasxintrin.h（Loongnix Server 23.3 实装头文件，函数名逐条编译验证）
section: 向量扩展
tags: [LSX, LASX, intrinsics, 内建函数]
---

# LSX/LASX 位运算与移位 intrinsics 速查

按位与/或/异或/与非、逻辑与算术移位、舍入饱和移位、位域清除/置位/反转、前导零/一计数、位反转的 C 内建函数速查。

## 命名规则

`__lsx_` 为 128 位（LSX），`__lasx_x` 为 256 位（LASX，函数名在指令名前多一个 `x`）。同一操作族的后缀 `b/h/w/d/q` 与 `bu/hu/wu/du` 表示元素宽度与符号性。下表列出操作族前缀、元素类型后缀示例，以及 LSX/LASX 各一个真实函数名。

| 操作族前缀 | 元素后缀示例 | LSX 函数 | LASX 函数 |
|---|---|---|---|
| `vand_v` | vand_v | `__lsx_vand_v` | `__lasx_xvand_v` |
| `vandn_v` | vandn_v | `__lsx_vandn_v` | `__lasx_xvandn_v` |
| `vbitclr` | vbitclr_b, vbitclr_d, vbitclr_h, vbitclr_w | `__lsx_vbitclr_b` | `__lasx_xvbitclr_b` |
| `vbitrev` | vbitrev_b, vbitrev_d, vbitrev_h, vbitrev_w | `__lsx_vbitrev_b` | `__lasx_xvbitrev_b` |
| `vbitsel_v` | vbitsel_v | `__lsx_vbitsel_v` | `__lasx_xvbitsel_v` |
| `vbitset` | vbitset_b, vbitset_d, vbitset_h, vbitset_w | `__lsx_vbitset_b` | `__lasx_xvbitset_b` |
| `vclo` | vclo_b, vclo_d, vclo_h, vclo_w | `__lsx_vclo_b` | `__lasx_xvclo_b` |
| `vclz` | vclz_b, vclz_d, vclz_h, vclz_w | `__lsx_vclz_b` | `__lasx_xvclz_b` |
| `vnor_v` | vnor_v | `__lsx_vnor_v` | `__lasx_xvnor_v` |
| `vor_v` | vor_v | `__lsx_vor_v` | `__lasx_xvor_v` |
| `vorn_v` | vorn_v | `__lsx_vorn_v` | `__lasx_xvorn_v` |
| `vpcnt` | vpcnt_b, vpcnt_d, vpcnt_h, vpcnt_w | `__lsx_vpcnt_b` | `__lasx_xvpcnt_b` |
| `vrotr` | vrotr_b, vrotr_d, vrotr_h, vrotr_w | `__lsx_vrotr_b` | `__lasx_xvrotr_b` |
| `vsll` | vsll_b, vsll_d, vsll_h, vsll_w | `__lsx_vsll_b` | `__lasx_xvsll_b` |
| `vsra` | vsra_b, vsra_d, vsra_h, vsra_w | `__lsx_vsra_b` | `__lasx_xvsra_b` |
| `vsran` | vsran_b_h, vsran_h_w, vsran_w_d | `__lsx_vsran_b_h` | `__lasx_xvsran_b_h` |
| `vsrar` | vsrar_b, vsrar_d, vsrar_h, vsrar_w | `__lsx_vsrar_b` | `__lasx_xvsrar_b` |
| `vsrarn` | vsrarn_b_h, vsrarn_h_w, vsrarn_w_d | `__lsx_vsrarn_b_h` | `__lasx_xvsrarn_b_h` |
| `vsrl` | vsrl_b, vsrl_d, vsrl_h, vsrl_w | `__lsx_vsrl_b` | `__lasx_xvsrl_b` |
| `vsrln` | vsrln_b_h, vsrln_h_w, vsrln_w_d | `__lsx_vsrln_b_h` | `__lasx_xvsrln_b_h` |
| `vsrlr` | vsrlr_b, vsrlr_d, vsrlr_h, vsrlr_w | `__lsx_vsrlr_b` | `__lasx_xvsrlr_b` |
| `vsrlrn` | vsrlrn_b_h, vsrlrn_h_w, vsrlrn_w_d | `__lsx_vsrlrn_b_h` | `__lasx_xvsrlrn_b_h` |
| `vssran` | vssran_b_h, vssran_bu_h, vssran_h_w, vssran_hu_w, vssran_w_d, vssran_wu_d | `__lsx_vssran_b_h` | `__lasx_xvssran_b_h` |
| `vssrarn` | vssrarn_b_h, vssrarn_bu_h, vssrarn_h_w, vssrarn_hu_w, vssrarn_w_d, vssrarn_wu_d | `__lsx_vssrarn_b_h` | `__lasx_xvssrarn_b_h` |
| `vssrln` | vssrln_b_h, vssrln_bu_h, vssrln_h_w, vssrln_hu_w, vssrln_w_d, vssrln_wu_d | `__lsx_vssrln_b_h` | `__lasx_xvssrln_b_h` |
| `vssrlrn` | vssrlrn_b_h, vssrlrn_bu_h, vssrlrn_h_w, vssrlrn_hu_w, vssrlrn_w_d, vssrlrn_wu_d | `__lsx_vssrlrn_b_h` | `__lasx_xvssrlrn_b_h` |
| `vxor_v` | vxor_v | `__lsx_vxor_v` | `__lasx_xvxor_v` |

## 使用要点

- `vsll`/`vsrl` 为逻辑左/右移，`vsra` 为算术右移（保留符号）。
- `vsran`/`vsrln` 等为带舍入的窄化右移，成组用于定点数运算。
- `vand`/`vor`/`vxor` 等后辍 `_v` 表示整向量操作（`vand_v`），无后缀的类型化版本按元素操作。

- 表中每个函数名都取自 GCC 12.3 的 `lsxintrin.h` / `lasxintrin.h` 并在本机编译验证；LASX 名多一个 `x`，元素宽度类型（如 `__m128i`/`__m256i`）由头文件定义。
- 语义、伪代码与异常行为回原文手册 `reference/vector/02`～`09`（族名+页码）查证；本表只解决"按操作找函数名"。
