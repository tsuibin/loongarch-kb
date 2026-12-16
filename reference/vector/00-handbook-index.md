---
id: reference/vector/00-handbook-index
type: reference
title: 向量扩展手册索引：LoongArch Reference Manual Vol.II-a v1.11
platform: loongarch64
chip: all
os: all
kernel: "n/a"
world: both
verified_at: 2026-12-17
status: verified
source: 官方文档 LoongArch Reference Manual Vol.II-a v1.11
section: 向量扩展
tags: [LSX, LASX, 手册索引, 向量指令]
---

# 向量扩展手册索引

**手册全称**：LoongArch Reference Manual Volume II-a: Vector Instruction Extensions
**版本**：V1.11（197 页，英文）
**覆盖**：LSX（Loongson SIMD Extension，128 位）与 LASX（Loongson Advanced SIMD Extension，256 位）两个向量扩展。
**原文**：<https://file.loongfans.cn/loonginfo/LoongArchReferenceManual-VolumeII%28VectorInstructionExtensions%29V1.11.pdf>

## 指令规模

| 口径 | 数量 | 说明 |
|---|---|---|
| 指令族 | 77 | 手册 1.2.x 的小节数，一族一个 `Instruction Format` 块 |
| 基础助记符 | 177 | 去掉 `.B/.H/.W/.D/.Q` 等元素类型后缀、去掉 `x` 前缀后剩下的名字 |
| 具体指令 | **1367** | 展开全部元素宽度加 LSX／LASX 两个版本，一条一行机器码 |

- **LSX 686 条，LASX 681 条。** LASX 多出 6 个纯 256 位助记符（如 `XVPERM.W`、`XVREPLVE0`），其余都是 LSX 指令的 256 位版本。
- 1367 这个数按附录 B 指令编码表逐条去重统计，引用精确条数时应使用这个口径。
- 正文逐条写出的名字合计约 1210 条，比附录 B 少约 157 条——原因是正文不少族把多条指令合并在同一个 `Instruction Format` 块里（如 `[X]VSRLN.{B.H/H.W/W.D}, [X]VSRAN.{B.H/H.W/W.D}` 一行覆盖四组），不是缺漏。
- 各章体量差得远：整数算术约 440 条、位操作约 330 条，两章占六成；字符串处理整章只有 `VFRSTP`/`VFRSTPI` 一族 8 条。

## 结构地图

| 部分 | 内容 | 页 |
|---|---|---|
| 1.1 | 编程模型：寄存器、数据类型、浮点处理、尾端、原子性 | p9-10 |
| 1.2.1 | 向量整数算术指令，24 个指令族 | p10-58 |
| 1.2.2 | 向量位操作指令，16 个指令族 | p59-100 |
| 1.2.3 | 向量字符串处理指令，1 个指令族 | p101-102 |
| 1.2.4 | 向量浮点运算指令，8 个指令族 | p103-110 |
| 1.2.5 | 向量浮点转换指令，4 个指令族 | p111-121 |
| 1.2.6 | 向量比较与掩码指令，7 个指令族 | p122-132 |
| 1.2.7 | 向量重排与混合指令，15 个指令族 | p133-147 |
| 1.2.8 | 向量内存访问指令，2 个指令族 | p148-149 |
| 附录 A | 伪代码书写约定（读循环伪代码前必看） | p150-163 |
| 附录 B | 指令编码表（按 opcode 反查指令名） | p164-197 |

## 怎么用这本手册

1. **先确定指令在哪一类**：从上面的结构地图按功能定位到 1.2.x，再翻对应页。
2. **读伪代码前先读附录 A**：手册正文的语义描述用一套自定义伪代码，变量命名与循环约定在附录 A 定义，跳过它容易误读元素顺序和位序。
3. **反查 opcode 用附录 B**：只知道机器码或反汇编出 `0x7xxxxxxx` 一类数值时，附录 B 按编码位段列出指令。
4. **寄存器别名关系先看编程模型**：`vN`／`xN`／`fN` 三个寄存器堆互相重叠，且有“写入后哪一段变成未定义”的规则，写内联汇编或编译器后端时必读，见 `reference/vector/01-programming-model`。

## 本知识库内的配套条目

| 条目 | 内容 |
|---|---|
| `reference/vector/01-programming-model` | 1.1 编程模型五节的中文提炼：寄存器重叠、数据类型、浮点、尾端、原子性 |
| `reference/vector/02-integer-arithmetic` | 1.2.1 的 24 个指令族清单与页码 |
| `reference/vector/03-bitwise` | 1.2.2 的 16 个指令族清单与页码 |
| `reference/vector/04-string` | 1.2.3 的指令族清单与页码 |
| `reference/vector/05-float-ops` | 1.2.4 的 8 个指令族清单与页码 |
| `reference/vector/06-float-convert` | 1.2.5 的 4 个指令族清单与页码 |
| `reference/vector/07-compare` | 1.2.6 的 7 个指令族清单与页码 |
| `reference/vector/08-shuffle-mix` | 1.2.7 的 15 个指令族清单与页码 |
| `reference/vector/09-memory-access` | 1.2.8 的 2 个指令族清单与页码 |

## 版本说明

本索引对应 V1.11。GitHub 上 `loongson/LoongArch-Documentation` 的公开 release 停留在 2023.04.20（Vol2 为 v1.00、状态 TBD），其 HTML 版 <https://loongson.github.io/LoongArch-Documentation/LoongArch-Vol2-EN> 也旧于 V1.11，引用时注意版本差异。

**收录范围**：本条目只做索引与导航，不复制手册正文。各分类条目只摘录指令族名与页码，不复制语法表和伪代码——PDF 双栏排版导致自动抽取的语法会串行，宁可留页码让人回原文，也不放可能错的语法。
