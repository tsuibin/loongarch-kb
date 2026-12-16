---
id: reference/vector/intrinsics-float
type: reference
title: LSX/LASX 浮点 intrinsics 速查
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

# LSX/LASX 浮点 intrinsics 速查

单/双精度浮点四则运算、开方、倒数、乘加、舍入取整、极值、比较与整数/浮点转换的 C 内建函数速查。

## 命名规则

`__lsx_` 为 128 位（LSX），`__lasx_x` 为 256 位（LASX，函数名在指令名前多一个 `x`）。同一操作族的后缀 `b/h/w/d/q` 与 `bu/hu/wu/du` 表示元素宽度与符号性。下表列出操作族前缀、元素类型后缀示例，以及 LSX/LASX 各一个真实函数名。

| 操作族前缀 | 元素后缀示例 | LSX 函数 | LASX 函数 |
|---|---|---|---|
| `vfadd` | vfadd_d | `__lsx_vfadd_d` | `__lasx_xvfadd_d` |
| `vfadd_s` | vfadd_s | `__lsx_vfadd_s` | `__lasx_xvfadd_s` |
| `vfclass` | vfclass_d | `__lsx_vfclass_d` | `__lasx_xvfclass_d` |
| `vfclass_s` | vfclass_s | `__lsx_vfclass_s` | `__lasx_xvfclass_s` |
| `vfcmp_caf` | vfcmp_caf_d | `__lsx_vfcmp_caf_d` | `__lasx_xvfcmp_caf_d` |
| `vfcmp_caf_s` | vfcmp_caf_s | `__lsx_vfcmp_caf_s` | `__lasx_xvfcmp_caf_s` |
| `vfcmp_ceq` | vfcmp_ceq_d | `__lsx_vfcmp_ceq_d` | `__lasx_xvfcmp_ceq_d` |
| `vfcmp_ceq_s` | vfcmp_ceq_s | `__lsx_vfcmp_ceq_s` | `__lasx_xvfcmp_ceq_s` |
| `vfcmp_cle` | vfcmp_cle_d | `__lsx_vfcmp_cle_d` | `__lasx_xvfcmp_cle_d` |
| `vfcmp_cle_s` | vfcmp_cle_s | `__lsx_vfcmp_cle_s` | `__lasx_xvfcmp_cle_s` |
| `vfcmp_clt` | vfcmp_clt_d | `__lsx_vfcmp_clt_d` | `__lasx_xvfcmp_clt_d` |
| `vfcmp_clt_s` | vfcmp_clt_s | `__lsx_vfcmp_clt_s` | `__lasx_xvfcmp_clt_s` |
| `vfcmp_cne` | vfcmp_cne_d | `__lsx_vfcmp_cne_d` | `__lasx_xvfcmp_cne_d` |
| `vfcmp_cne_s` | vfcmp_cne_s | `__lsx_vfcmp_cne_s` | `__lasx_xvfcmp_cne_s` |
| `vfcmp_cor` | vfcmp_cor_d | `__lsx_vfcmp_cor_d` | `__lasx_xvfcmp_cor_d` |
| `vfcmp_cor_s` | vfcmp_cor_s | `__lsx_vfcmp_cor_s` | `__lasx_xvfcmp_cor_s` |
| `vfcmp_cueq` | vfcmp_cueq_d | `__lsx_vfcmp_cueq_d` | `__lasx_xvfcmp_cueq_d` |
| `vfcmp_cueq_s` | vfcmp_cueq_s | `__lsx_vfcmp_cueq_s` | `__lasx_xvfcmp_cueq_s` |
| `vfcmp_cule` | vfcmp_cule_d | `__lsx_vfcmp_cule_d` | `__lasx_xvfcmp_cule_d` |
| `vfcmp_cule_s` | vfcmp_cule_s | `__lsx_vfcmp_cule_s` | `__lasx_xvfcmp_cule_s` |
| `vfcmp_cult` | vfcmp_cult_d | `__lsx_vfcmp_cult_d` | `__lasx_xvfcmp_cult_d` |
| `vfcmp_cult_s` | vfcmp_cult_s | `__lsx_vfcmp_cult_s` | `__lasx_xvfcmp_cult_s` |
| `vfcmp_cun` | vfcmp_cun_d | `__lsx_vfcmp_cun_d` | `__lasx_xvfcmp_cun_d` |
| `vfcmp_cun_s` | vfcmp_cun_s | `__lsx_vfcmp_cun_s` | `__lasx_xvfcmp_cun_s` |
| `vfcmp_cune` | vfcmp_cune_d | `__lsx_vfcmp_cune_d` | `__lasx_xvfcmp_cune_d` |
| `vfcmp_cune_s` | vfcmp_cune_s | `__lsx_vfcmp_cune_s` | `__lasx_xvfcmp_cune_s` |
| `vfcmp_saf` | vfcmp_saf_d | `__lsx_vfcmp_saf_d` | `__lasx_xvfcmp_saf_d` |
| `vfcmp_saf_s` | vfcmp_saf_s | `__lsx_vfcmp_saf_s` | `__lasx_xvfcmp_saf_s` |
| `vfcmp_seq` | vfcmp_seq_d | `__lsx_vfcmp_seq_d` | `__lasx_xvfcmp_seq_d` |
| `vfcmp_seq_s` | vfcmp_seq_s | `__lsx_vfcmp_seq_s` | `__lasx_xvfcmp_seq_s` |
| `vfcmp_sle` | vfcmp_sle_d | `__lsx_vfcmp_sle_d` | `__lasx_xvfcmp_sle_d` |
| `vfcmp_sle_s` | vfcmp_sle_s | `__lsx_vfcmp_sle_s` | `__lasx_xvfcmp_sle_s` |
| `vfcmp_slt` | vfcmp_slt_d | `__lsx_vfcmp_slt_d` | `__lasx_xvfcmp_slt_d` |
| `vfcmp_slt_s` | vfcmp_slt_s | `__lsx_vfcmp_slt_s` | `__lasx_xvfcmp_slt_s` |
| `vfcmp_sne` | vfcmp_sne_d | `__lsx_vfcmp_sne_d` | `__lasx_xvfcmp_sne_d` |
| `vfcmp_sne_s` | vfcmp_sne_s | `__lsx_vfcmp_sne_s` | `__lasx_xvfcmp_sne_s` |
| `vfcmp_sor` | vfcmp_sor_d | `__lsx_vfcmp_sor_d` | `__lasx_xvfcmp_sor_d` |
| `vfcmp_sor_s` | vfcmp_sor_s | `__lsx_vfcmp_sor_s` | `__lasx_xvfcmp_sor_s` |
| `vfcmp_sueq` | vfcmp_sueq_d | `__lsx_vfcmp_sueq_d` | `__lasx_xvfcmp_sueq_d` |
| `vfcmp_sueq_s` | vfcmp_sueq_s | `__lsx_vfcmp_sueq_s` | `__lasx_xvfcmp_sueq_s` |
| `vfcmp_sule` | vfcmp_sule_d | `__lsx_vfcmp_sule_d` | `__lasx_xvfcmp_sule_d` |
| `vfcmp_sule_s` | vfcmp_sule_s | `__lsx_vfcmp_sule_s` | `__lasx_xvfcmp_sule_s` |
| `vfcmp_sult` | vfcmp_sult_d | `__lsx_vfcmp_sult_d` | `__lasx_xvfcmp_sult_d` |
| `vfcmp_sult_s` | vfcmp_sult_s | `__lsx_vfcmp_sult_s` | `__lasx_xvfcmp_sult_s` |
| `vfcmp_sun` | vfcmp_sun_d | `__lsx_vfcmp_sun_d` | `__lasx_xvfcmp_sun_d` |
| `vfcmp_sun_s` | vfcmp_sun_s | `__lsx_vfcmp_sun_s` | `__lasx_xvfcmp_sun_s` |
| `vfcmp_sune` | vfcmp_sune_d | `__lsx_vfcmp_sune_d` | `__lasx_xvfcmp_sune_d` |
| `vfcmp_sune_s` | vfcmp_sune_s | `__lsx_vfcmp_sune_s` | `__lasx_xvfcmp_sune_s` |
| `vfcvt_h_s` | vfcvt_h_s | `__lsx_vfcvt_h_s` | `__lasx_xvfcvt_h_s` |
| `vfcvt_s` | vfcvt_s_d | `__lsx_vfcvt_s_d` | `__lasx_xvfcvt_s_d` |
| `vfcvth_d_s` | vfcvth_d_s | `__lsx_vfcvth_d_s` | `__lasx_xvfcvth_d_s` |
| `vfcvth_s` | vfcvth_s_h | `__lsx_vfcvth_s_h` | `__lasx_xvfcvth_s_h` |
| `vfcvtl_d_s` | vfcvtl_d_s | `__lsx_vfcvtl_d_s` | `__lasx_xvfcvtl_d_s` |
| `vfcvtl_s` | vfcvtl_s_h | `__lsx_vfcvtl_s_h` | `__lasx_xvfcvtl_s_h` |
| `vfdiv` | vfdiv_d | `__lsx_vfdiv_d` | `__lasx_xvfdiv_d` |
| `vfdiv_s` | vfdiv_s | `__lsx_vfdiv_s` | `__lasx_xvfdiv_s` |
| `vffint_d_l` | vffint_d_l | `__lsx_vffint_d_l` | `__lasx_xvffint_d_l` |
| `vffint_d_lu` | vffint_d_lu | `__lsx_vffint_d_lu` | `__lasx_xvffint_d_lu` |
| `vffint_s` | vffint_s_w, vffint_s_wu | `__lsx_vffint_s_w` | `__lasx_xvffint_s_w` |
| `vffint_s_l` | vffint_s_l | `__lsx_vffint_s_l` | `__lasx_xvffint_s_l` |
| `vffinth` | vffinth_d_w | `__lsx_vffinth_d_w` | `__lasx_xvffinth_d_w` |
| `vffintl` | vffintl_d_w | `__lsx_vffintl_d_w` | `__lasx_xvffintl_d_w` |
| `vflogb` | vflogb_d | `__lsx_vflogb_d` | `__lasx_xvflogb_d` |
| `vflogb_s` | vflogb_s | `__lsx_vflogb_s` | `__lasx_xvflogb_s` |
| `vfmadd` | vfmadd_d | `__lsx_vfmadd_d` | `__lasx_xvfmadd_d` |
| `vfmadd_s` | vfmadd_s | `__lsx_vfmadd_s` | `__lasx_xvfmadd_s` |
| `vfmax` | vfmax_d | `__lsx_vfmax_d` | `__lasx_xvfmax_d` |
| `vfmax_s` | vfmax_s | `__lsx_vfmax_s` | `__lasx_xvfmax_s` |
| `vfmaxa` | vfmaxa_d | `__lsx_vfmaxa_d` | `__lasx_xvfmaxa_d` |
| `vfmaxa_s` | vfmaxa_s | `__lsx_vfmaxa_s` | `__lasx_xvfmaxa_s` |
| `vfmin` | vfmin_d | `__lsx_vfmin_d` | `__lasx_xvfmin_d` |
| `vfmin_s` | vfmin_s | `__lsx_vfmin_s` | `__lasx_xvfmin_s` |
| `vfmina` | vfmina_d | `__lsx_vfmina_d` | `__lasx_xvfmina_d` |
| `vfmina_s` | vfmina_s | `__lsx_vfmina_s` | `__lasx_xvfmina_s` |
| `vfmsub` | vfmsub_d | `__lsx_vfmsub_d` | `__lasx_xvfmsub_d` |
| `vfmsub_s` | vfmsub_s | `__lsx_vfmsub_s` | `__lasx_xvfmsub_s` |
| `vfmul` | vfmul_d | `__lsx_vfmul_d` | `__lasx_xvfmul_d` |
| `vfmul_s` | vfmul_s | `__lsx_vfmul_s` | `__lasx_xvfmul_s` |
| `vfnmadd` | vfnmadd_d | `__lsx_vfnmadd_d` | `__lasx_xvfnmadd_d` |
| `vfnmadd_s` | vfnmadd_s | `__lsx_vfnmadd_s` | `__lasx_xvfnmadd_s` |
| `vfnmsub` | vfnmsub_d | `__lsx_vfnmsub_d` | `__lasx_xvfnmsub_d` |
| `vfnmsub_s` | vfnmsub_s | `__lsx_vfnmsub_s` | `__lasx_xvfnmsub_s` |
| `vfrecip` | vfrecip_d | `__lsx_vfrecip_d` | `__lasx_xvfrecip_d` |
| `vfrecip_s` | vfrecip_s | `__lsx_vfrecip_s` | `__lasx_xvfrecip_s` |
| `vfrecipe` | vfrecipe_d | `__lsx_vfrecipe_d` | `__lasx_xvfrecipe_d` |
| `vfrecipe_s` | vfrecipe_s | `__lsx_vfrecipe_s` | `__lasx_xvfrecipe_s` |
| `vfrint` | vfrint_d | `__lsx_vfrint_d` | `__lasx_xvfrint_d` |
| `vfrint_s` | vfrint_s | `__lsx_vfrint_s` | `__lasx_xvfrint_s` |
| `vfrintrm` | vfrintrm_d | `__lsx_vfrintrm_d` | `__lasx_xvfrintrm_d` |
| `vfrintrm_s` | vfrintrm_s | `__lsx_vfrintrm_s` | `__lasx_xvfrintrm_s` |
| `vfrintrne` | vfrintrne_d | `__lsx_vfrintrne_d` | `__lasx_xvfrintrne_d` |
| `vfrintrne_s` | vfrintrne_s | `__lsx_vfrintrne_s` | `__lasx_xvfrintrne_s` |
| `vfrintrp` | vfrintrp_d | `__lsx_vfrintrp_d` | `__lasx_xvfrintrp_d` |
| `vfrintrp_s` | vfrintrp_s | `__lsx_vfrintrp_s` | `__lasx_xvfrintrp_s` |
| `vfrintrz` | vfrintrz_d | `__lsx_vfrintrz_d` | `__lasx_xvfrintrz_d` |
| `vfrintrz_s` | vfrintrz_s | `__lsx_vfrintrz_s` | `__lasx_xvfrintrz_s` |
| `vfrsqrt` | vfrsqrt_d | `__lsx_vfrsqrt_d` | `__lasx_xvfrsqrt_d` |
| `vfrsqrt_s` | vfrsqrt_s | `__lsx_vfrsqrt_s` | `__lasx_xvfrsqrt_s` |
| `vfrsqrte` | vfrsqrte_d | `__lsx_vfrsqrte_d` | `__lasx_xvfrsqrte_d` |
| `vfrsqrte_s` | vfrsqrte_s | `__lsx_vfrsqrte_s` | `__lasx_xvfrsqrte_s` |
| `vfsqrt` | vfsqrt_d | `__lsx_vfsqrt_d` | `__lasx_xvfsqrt_d` |
| `vfsqrt_s` | vfsqrt_s | `__lsx_vfsqrt_s` | `__lasx_xvfsqrt_s` |
| `vfsub` | vfsub_d | `__lsx_vfsub_d` | `__lasx_xvfsub_d` |
| `vfsub_s` | vfsub_s | `__lsx_vfsub_s` | `__lasx_xvfsub_s` |
| `vftint` | vftint_w_d | `__lsx_vftint_w_d` | `__lasx_xvftint_w_d` |
| `vftint_l` | vftint_l_d | `__lsx_vftint_l_d` | `__lasx_xvftint_l_d` |
| `vftint_lu` | vftint_lu_d | `__lsx_vftint_lu_d` | `__lasx_xvftint_lu_d` |
| `vftint_w_s` | vftint_w_s | `__lsx_vftint_w_s` | `__lasx_xvftint_w_s` |
| `vftint_wu_s` | vftint_wu_s | `__lsx_vftint_wu_s` | `__lasx_xvftint_wu_s` |
| `vftinth_l_s` | vftinth_l_s | `__lsx_vftinth_l_s` | `__lasx_xvftinth_l_s` |
| `vftintl_l_s` | vftintl_l_s | `__lsx_vftintl_l_s` | `__lasx_xvftintl_l_s` |
| `vftintrm` | vftintrm_w_d | `__lsx_vftintrm_w_d` | `__lasx_xvftintrm_w_d` |
| `vftintrm_l` | vftintrm_l_d | `__lsx_vftintrm_l_d` | `__lasx_xvftintrm_l_d` |
| `vftintrm_w_s` | vftintrm_w_s | `__lsx_vftintrm_w_s` | `__lasx_xvftintrm_w_s` |
| `vftintrmh_l_s` | vftintrmh_l_s | `__lsx_vftintrmh_l_s` | `__lasx_xvftintrmh_l_s` |
| `vftintrml_l_s` | vftintrml_l_s | `__lsx_vftintrml_l_s` | `__lasx_xvftintrml_l_s` |
| `vftintrne` | vftintrne_w_d | `__lsx_vftintrne_w_d` | `__lasx_xvftintrne_w_d` |
| `vftintrne_l` | vftintrne_l_d | `__lsx_vftintrne_l_d` | `__lasx_xvftintrne_l_d` |
| `vftintrne_w_s` | vftintrne_w_s | `__lsx_vftintrne_w_s` | `__lasx_xvftintrne_w_s` |
| `vftintrneh_l_s` | vftintrneh_l_s | `__lsx_vftintrneh_l_s` | `__lasx_xvftintrneh_l_s` |
| `vftintrnel_l_s` | vftintrnel_l_s | `__lsx_vftintrnel_l_s` | `__lasx_xvftintrnel_l_s` |
| `vftintrp` | vftintrp_w_d | `__lsx_vftintrp_w_d` | `__lasx_xvftintrp_w_d` |
| `vftintrp_l` | vftintrp_l_d | `__lsx_vftintrp_l_d` | `__lasx_xvftintrp_l_d` |
| `vftintrp_w_s` | vftintrp_w_s | `__lsx_vftintrp_w_s` | `__lasx_xvftintrp_w_s` |
| `vftintrph_l_s` | vftintrph_l_s | `__lsx_vftintrph_l_s` | `__lasx_xvftintrph_l_s` |
| `vftintrpl_l_s` | vftintrpl_l_s | `__lsx_vftintrpl_l_s` | `__lasx_xvftintrpl_l_s` |
| `vftintrz` | vftintrz_w_d | `__lsx_vftintrz_w_d` | `__lasx_xvftintrz_w_d` |
| `vftintrz_l` | vftintrz_l_d | `__lsx_vftintrz_l_d` | `__lasx_xvftintrz_l_d` |
| `vftintrz_lu` | vftintrz_lu_d | `__lsx_vftintrz_lu_d` | `__lasx_xvftintrz_lu_d` |
| `vftintrz_w_s` | vftintrz_w_s | `__lsx_vftintrz_w_s` | `__lasx_xvftintrz_w_s` |
| `vftintrz_wu_s` | vftintrz_wu_s | `__lsx_vftintrz_wu_s` | `__lasx_xvftintrz_wu_s` |
| `vftintrzh_l_s` | vftintrzh_l_s | `__lsx_vftintrzh_l_s` | `__lasx_xvftintrzh_l_s` |
| `vftintrzl_l_s` | vftintrzl_l_s | `__lsx_vftintrzl_l_s` | `__lasx_xvftintrzl_l_s` |

## 特性开关

部分倒数/倒数平方根近似指令（`vfrecipe*`、`vfrsqrte*`）在 GCC 头文件里由 `defined(__loongarch_frecipe)` 守护，只有在编译期定义了该宏（例如 `-D__loongarch_frecipe`）时才有对应内建函数；不定义时调用会报 undeclared。使用近似指令前先确认目标 CPU 支持该特性并在编译选项中启用。

## 使用要点

- `vfcmp_*` 有 `_s`（ signaling，发无效异常）与 `_d`/默认（quiet）两套，条件码 `ceq/cne/clt/cle/...`  IEEE 754 语义。
- `vffint` 整数转浮点，`vftint` 浮点转整数（按舍入模式 `vftintrz`/`vftintrne`/`vftintrp`/`vftintrm` 变体）。
- `vfcvt` 在单精度与双精度之间转换，`-s`/`-d` 后缀区分。

- 表中每个函数名都取自 GCC 12.3 的 `lsxintrin.h` / `lasxintrin.h` 并在本机编译验证；LASX 名多一个 `x`，元素宽度类型（如 `__m128i`/`__m256i`）由头文件定义。
- 语义、伪代码与异常行为回原文手册 `reference/vector/02`～`09`（族名+页码）查证；本表只解决"按操作找函数名"。
