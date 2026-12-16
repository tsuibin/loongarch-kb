---
id: reference/vector/intrinsics-memory-shuffle
type: reference
title: LSX/LASX 访存与重排 intrinsics 速查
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

# LSX/LASX 访存与重排 intrinsics 速查

向量加载/存储、字节重排、打包、奇偶交错/抽取、符号/零扩展、元素复制与位计数的 C 内建函数速查。

## 命名规则

`__lsx_` 为 128 位（LSX），`__lasx_x` 为 256 位（LASX，函数名在指令名前多一个 `x`）。同一操作族的后缀 `b/h/w/d/q` 与 `bu/hu/wu/du` 表示元素宽度与符号性。下表列出操作族前缀、元素类型后缀示例，以及 LSX/LASX 各一个真实函数名。

| 操作族前缀 | 元素后缀示例 | LSX 函数 | LASX 函数 |
|---|---|---|---|
| `vext2xv` | ext2xv_d_b, ext2xv_d_h, ext2xv_d_w, ext2xv_du_bu, ext2xv_du_hu, ext2xv_du_wu, ext2xv_h_b, ext2xv_hu_bu… | `—` | `__lasx_vext2xv_d_b` |
| `vexth` | vexth_d_w, vexth_du_wu, vexth_h_b, vexth_hu_bu, vexth_q_d, vexth_w_h, vexth_wu_hu | `__lsx_vexth_d_w` | `__lasx_xvexth_d_w` |
| `vexth_qu` | vexth_qu_du | `__lsx_vexth_qu_du` | `__lasx_xvexth_qu_du` |
| `vextl` | vextl_q_d | `__lsx_vextl_q_d` | `__lasx_xvextl_q_d` |
| `vextl_qu` | vextl_qu_du | `__lsx_vextl_qu_du` | `__lasx_xvextl_qu_du` |
| `vilvh` | vilvh_b, vilvh_d, vilvh_h, vilvh_w | `__lsx_vilvh_b` | `__lasx_xvilvh_b` |
| `vilvl` | vilvl_b, vilvl_d, vilvl_h, vilvl_w | `__lsx_vilvl_b` | `__lasx_xvilvl_b` |
| `vldx` | vldx | `__lsx_vldx` | `__lasx_xvldx` |
| `vpackev` | vpackev_b, vpackev_d, vpackev_h, vpackev_w | `__lsx_vpackev_b` | `__lasx_xvpackev_b` |
| `vpackod` | vpackod_b, vpackod_d, vpackod_h, vpackod_w | `__lsx_vpackod_b` | `__lasx_xvpackod_b` |
| `vpcnt` | vpcnt_b, vpcnt_d, vpcnt_h, vpcnt_w | `__lsx_vpcnt_b` | `__lasx_xvpcnt_b` |
| `vpickev` | vpickev_b, vpickev_d, vpickev_h, vpickev_w | `__lsx_vpickev_b` | `__lasx_xvpickev_b` |
| `vpickod` | vpickod_b, vpickod_d, vpickod_h, vpickod_w | `__lsx_vpickod_b` | `__lasx_xvpickod_b` |
| `vreplgr2vr` | vreplgr2vr_b, vreplgr2vr_d, vreplgr2vr_h, vreplgr2vr_w | `__lsx_vreplgr2vr_b` | `__lasx_xvreplgr2vr_b` |
| `vreplve` | vreplve_b, vreplve_d, vreplve_h, vreplve_w | `__lsx_vreplve_b` | `__lasx_xvreplve_b` |
| `vreplve0` | vreplve0_b, vreplve0_d, vreplve0_h, vreplve0_q, vreplve0_w | `—` | `__lasx_xvreplve0_b` |
| `vshuf` | vshuf_b, vshuf_d, vshuf_h, vshuf_w | `__lsx_vshuf_b` | `__lasx_xvshuf_b` |
| `vstx` | vstx | `__lsx_vstx` | `__lasx_xvstx` |

## 使用要点

- `vldx`/`vstx` 为带地址模式的向量访存，参数含基址与偏移。
- `vilvl`/`vilvh` 按低/半交错两个向量，`vpackev`/`vpackod` 按偶/奇抽取打包。
- `vexth`/`vextl` 为符号/零扩展到更宽元素；`vreplgr2vr` 把通用寄存器标量广播成向量。

- 表中每个函数名都取自 GCC 12.3 的 `lsxintrin.h` / `lasxintrin.h` 并在本机编译验证；LASX 名多一个 `x`，元素宽度类型（如 `__m128i`/`__m256i`）由头文件定义。
- 语义、伪代码与异常行为回原文手册 `reference/vector/02`～`09`（族名+页码）查证；本表只解决"按操作找函数名"。
