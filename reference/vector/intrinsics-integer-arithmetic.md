---
id: reference/vector/intrinsics-integer-arithmetic
type: reference
title: LSX/LASX 整数算术 intrinsics 速查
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

# LSX/LASX 整数算术 intrinsics 速查

整数加/减/乘/除/取模、饱和加减、绝对值差、平均、极值、宽化（偶/奇元素）与符号位掩码的 C 内建函数速查。

## 命名规则

`__lsx_` 为 128 位（LSX），`__lasx_x` 为 256 位（LASX，函数名在指令名前多一个 `x`）。同一操作族的后缀 `b/h/w/d/q` 与 `bu/hu/wu/du` 表示元素宽度与符号性。下表列出操作族前缀、元素类型后缀示例，以及 LSX/LASX 各一个真实函数名。

| 操作族前缀 | 元素后缀示例 | LSX 函数 | LASX 函数 |
|---|---|---|---|
| `vabsd` | vabsd_b, vabsd_bu, vabsd_d, vabsd_du, vabsd_h, vabsd_hu, vabsd_w, vabsd_wu | `__lsx_vabsd_b` | `__lasx_xvabsd_b` |
| `vadd` | vadd_b, vadd_d, vadd_h, vadd_q, vadd_w | `__lsx_vadd_b` | `__lasx_xvadd_b` |
| `vadda` | vadda_b, vadda_d, vadda_h, vadda_w | `__lsx_vadda_b` | `__lasx_xvadda_b` |
| `vaddwev` | vaddwev_d_w, vaddwev_d_wu, vaddwev_d_wu_w, vaddwev_h_b, vaddwev_h_bu, vaddwev_h_bu_b, vaddwev_q_d, vaddwev_q_du… | `__lsx_vaddwev_d_w` | `__lasx_xvaddwev_d_w` |
| `vaddwod` | vaddwod_d_w, vaddwod_d_wu, vaddwod_d_wu_w, vaddwod_h_b, vaddwod_h_bu, vaddwod_h_bu_b, vaddwod_q_d, vaddwod_q_du… | `__lsx_vaddwod_d_w` | `__lasx_xvaddwod_d_w` |
| `vavg` | vavg_b, vavg_bu, vavg_d, vavg_du, vavg_h, vavg_hu, vavg_w, vavg_wu | `__lsx_vavg_b` | `__lasx_xvavg_b` |
| `vavgr` | vavgr_b, vavgr_bu, vavgr_d, vavgr_du, vavgr_h, vavgr_hu, vavgr_w, vavgr_wu | `__lsx_vavgr_b` | `__lasx_xvavgr_b` |
| `vdiv` | vdiv_b, vdiv_bu, vdiv_d, vdiv_du, vdiv_h, vdiv_hu, vdiv_w, vdiv_wu | `__lsx_vdiv_b` | `__lasx_xvdiv_b` |
| `vhaddw` | vhaddw_d_w, vhaddw_du_wu, vhaddw_h_b, vhaddw_hu_bu, vhaddw_q_d, vhaddw_w_h, vhaddw_wu_hu | `__lsx_vhaddw_d_w` | `__lasx_xvhaddw_d_w` |
| `vhaddw_qu` | vhaddw_qu_du | `__lsx_vhaddw_qu_du` | `__lasx_xvhaddw_qu_du` |
| `vhsubw` | vhsubw_d_w, vhsubw_du_wu, vhsubw_h_b, vhsubw_hu_bu, vhsubw_q_d, vhsubw_w_h, vhsubw_wu_hu | `__lsx_vhsubw_d_w` | `__lasx_xvhsubw_d_w` |
| `vhsubw_qu` | vhsubw_qu_du | `__lsx_vhsubw_qu_du` | `__lasx_xvhsubw_qu_du` |
| `vmadd` | vmadd_b, vmadd_d, vmadd_h, vmadd_w | `__lsx_vmadd_b` | `__lasx_xvmadd_b` |
| `vmaddwev` | vmaddwev_d_w, vmaddwev_d_wu, vmaddwev_d_wu_w, vmaddwev_h_b, vmaddwev_h_bu, vmaddwev_h_bu_b, vmaddwev_q_d, vmaddwev_q_du… | `__lsx_vmaddwev_d_w` | `__lasx_xvmaddwev_d_w` |
| `vmaddwod` | vmaddwod_d_w, vmaddwod_d_wu, vmaddwod_d_wu_w, vmaddwod_h_b, vmaddwod_h_bu, vmaddwod_h_bu_b, vmaddwod_q_d, vmaddwod_q_du… | `__lsx_vmaddwod_d_w` | `__lasx_xvmaddwod_d_w` |
| `vmax` | vmax_b, vmax_bu, vmax_d, vmax_du, vmax_h, vmax_hu, vmax_w, vmax_wu | `__lsx_vmax_b` | `__lasx_xvmax_b` |
| `vmin` | vmin_b, vmin_bu, vmin_d, vmin_du, vmin_h, vmin_hu, vmin_w, vmin_wu | `__lsx_vmin_b` | `__lasx_xvmin_b` |
| `vmod` | vmod_b, vmod_bu, vmod_d, vmod_du, vmod_h, vmod_hu, vmod_w, vmod_wu | `__lsx_vmod_b` | `__lasx_xvmod_b` |
| `vmskgez` | vmskgez_b | `__lsx_vmskgez_b` | `__lasx_xvmskgez_b` |
| `vmskltz` | vmskltz_b, vmskltz_d, vmskltz_h, vmskltz_w | `__lsx_vmskltz_b` | `__lasx_xvmskltz_b` |
| `vmsknz` | vmsknz_b | `__lsx_vmsknz_b` | `__lasx_xvmsknz_b` |
| `vmsub` | vmsub_b, vmsub_d, vmsub_h, vmsub_w | `__lsx_vmsub_b` | `__lasx_xvmsub_b` |
| `vmuh` | vmuh_b, vmuh_bu, vmuh_d, vmuh_du, vmuh_h, vmuh_hu, vmuh_w, vmuh_wu | `__lsx_vmuh_b` | `__lasx_xvmuh_b` |
| `vmul` | vmul_b, vmul_d, vmul_h, vmul_w | `__lsx_vmul_b` | `__lasx_xvmul_b` |
| `vmulwev` | vmulwev_d_w, vmulwev_d_wu, vmulwev_d_wu_w, vmulwev_h_b, vmulwev_h_bu, vmulwev_h_bu_b, vmulwev_q_d, vmulwev_q_du… | `__lsx_vmulwev_d_w` | `__lasx_xvmulwev_d_w` |
| `vmulwod` | vmulwod_d_w, vmulwod_d_wu, vmulwod_d_wu_w, vmulwod_h_b, vmulwod_h_bu, vmulwod_h_bu_b, vmulwod_q_d, vmulwod_q_du… | `__lsx_vmulwod_d_w` | `__lasx_xvmulwod_d_w` |
| `vneg` | vneg_b, vneg_d, vneg_h, vneg_w | `__lsx_vneg_b` | `__lasx_xvneg_b` |
| `vsadd` | vsadd_b, vsadd_bu, vsadd_d, vsadd_du, vsadd_h, vsadd_hu, vsadd_w, vsadd_wu | `__lsx_vsadd_b` | `__lasx_xvsadd_b` |
| `vsigncov` | vsigncov_b, vsigncov_d, vsigncov_h, vsigncov_w | `__lsx_vsigncov_b` | `__lasx_xvsigncov_b` |
| `vssub` | vssub_b, vssub_bu, vssub_d, vssub_du, vssub_h, vssub_hu, vssub_w, vssub_wu | `__lsx_vssub_b` | `__lasx_xvssub_b` |
| `vsub` | vsub_b, vsub_d, vsub_h, vsub_q, vsub_w | `__lsx_vsub_b` | `__lasx_xvsub_b` |
| `vsubwev` | vsubwev_d_w, vsubwev_d_wu, vsubwev_h_b, vsubwev_h_bu, vsubwev_q_d, vsubwev_q_du, vsubwev_w_h, vsubwev_w_hu | `__lsx_vsubwev_d_w` | `__lasx_xvsubwev_d_w` |
| `vsubwod` | vsubwod_d_w, vsubwod_d_wu, vsubwod_h_b, vsubwod_h_bu, vsubwod_q_d, vsubwod_q_du, vsubwod_w_h, vsubwod_w_hu | `__lsx_vsubwod_d_w` | `__lasx_xvsubwod_d_w` |

## 使用要点

- 饱和运算 `vsadd`/`vssub` 溢出时截断到极值；普通 `vadd`/`vsub` 按元素宽度回绕。
- `vaddwev`/`vaddwod` 为偶数/奇数元素宽化加法，结果类型加宽（如 8×B→4×H）。
- `vmuh` 取乘法高位，`vmul` 取低位；`vmadd`/`vmsub` 为乘加/乘减。

- 表中每个函数名都取自 GCC 12.3 的 `lsxintrin.h` / `lasxintrin.h` 并在本机编译验证；LASX 名多一个 `x`，元素宽度类型（如 `__m128i`/`__m256i`）由头文件定义。
- 语义、伪代码与异常行为回原文手册 `reference/vector/02`～`09`（族名+页码）查证；本表只解决"按操作找函数名"。
