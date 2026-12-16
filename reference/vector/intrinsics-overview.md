---
id: reference/vector/intrinsics-overview
type: reference
title: LSX/LASX intrinsics 总览：类型、编译开关与速查索引
platform: loongarch64
chip: all
os: all
kernel: "n/a"
world: both
verified_at: 2026-12-17
status: verified
source: GCC 12.3 lsxintrin.h / lasxintrin.h（Loongnix Server 23.3 实装头文件）
section: 向量扩展
tags: [LSX, LASX, intrinsics, 内建函数, 总览]
---

# LSX/LASX intrinsics 总览

GCC 为 LoongArch 的 LSX（128 位）与 LASX（256 位）向量扩展提供 C 内建函数（intrinsics），声明在
`lsxintrin.h` / `lasxintrin.h`。写 SIMD 代码时优先用 intrinsics 而不是内联汇编：类型安全、寄存器分配交给编译器、可移植到同一 ISA 的不同实现。

## 头文件和编译开关

```c
#include <lsxintrin.h>    /* 128 位 LSX */
#include <lasxintrin.h>   /* 256 位 LASX（需同时支持 LSX） */
```

```bash
gcc -mlsx -mlasx foo.c        # 启用 LSX 与 LASX
gcc -mlsx foo.c               # 只启用 LSX
gcc -D__loongarch_frecipe ...  # 额外启用倒数/倒数平方根近似指令（见 float 条目）
```

头文件里的声明受 `defined(__loongarch_sx)` 守护，不开 `-mlsx`/`-mlasx` 时对应函数不可见。
本机 GCC 12.3（Loongnix Server 23.3）实测：`lsxintrin.h` 519 个函数定义、`lasxintrin.h` 537 个。

## 向量类型

| 类型 | 位宽 | 含义 |
|---|---|---|
| `__m128i` | 128 | LSX 整数向量 |
| `__m128` | 128 | LSX 单精度浮点向量 |
| `__m128d` | 128 | LSX 双精度浮点向量 |
| `__m256i` | 256 | LASX 整数向量 |
| `__m256` | 256 | LASX 单精度浮点向量 |
| `__m256d` | 256 | LASX 双精度浮点向量 |

头文件内部还定义了按元素数的类型别名，如 `v16i8`（16 个 8 位有符号）、`v8i16`、`v4i32`、`v2i64` 及无符号版本 `v16u8` 等；这些是 `__m128i` 的底层视图，通常在 intrinsics 实现内部使用，应用代码一般直接用 `__m128i`/`__m256i`。

## 命名规则

- LSX 函数：`__lsx_<指令族>_<元素后缀>`，如 `__lsx_vadd_b`、`__lsx_vmul_w`。
- LASX 函数：`__lasx_x<指令族>_<元素后缀>`，即在指令名前多一个 `x`，如 `__lasx_xvadd_b`、`__lasx_xvmul_w`。
- 元素后缀 `b/h/w/d/q` 为 8/16/32/64/128 位有符号整数，`bu/hu/wu/du` 为对应无符号类型。浮点族用 `_s`（单精度）/`_d`（双精度）。
- 指令族名与手册 1.2.x 的助记符一致：`reference/vector/02`～`09` 给出族名与页码，本目录的 `intrinsics-*` 给出 C 函数名。

## 速查条目索引

| 条目 | 覆盖 |
|---|---|
| `intrinsics-integer-arithmetic` | 加/减/乘/除/取模、饱和运算、绝对值差、平均、极值、宽化运算 |
| `intrinsics-bitwise-shift` | 按位逻辑、逻辑/算术/饱和移位、位域、计数、位反转 |
| `intrinsics-float` | 浮点四则、开方/倒数/乘加、舍入取整、比较、整数/浮点转换 |
| `intrinsics-memory-shuffle` | 向量访存、重排、打包、扩展、广播、向量与通用寄存器传送 |

每个速查条目按"操作族前缀 → 元素后缀 → LSX/LASX 真实函数名"给出，函数名均取自 GCC 12.3 头文件并在本机逐条编译验证（417 个不同函数名，编译选项 `-mlsx -mlasx -D__loongarch_frecipe`）。

## 与手册的关系

intrinsics 名字来自编译器实现，指令语义来自手册：两者通过指令族名对应。例如 `__lsx_vadd_b` 对应手册 1.2.1.1 的 `VADD.B`。本库不复制指令语法与伪代码（PDF 双栏排版抽取易串行），需要精确语义时按 `reference/vector/02`～`09` 的页码回原文查证。

**原文**：LoongArch Reference Manual Volume II-a: Vector Instruction Extensions V1.11；函数名来源：GCC 12.3 `lsxintrin.h` / `lasxintrin.h`。
