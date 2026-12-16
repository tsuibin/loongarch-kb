---
id: reference/vector/07-compare
type: reference
title: 向量比较与掩码指令（1.2.6）
platform: loongarch64
chip: all
os: all
kernel: "n/a"
world: both
verified_at: 2026-12-17
status: verified
source: 官方文档 LoongArch Reference Manual Vol.II-a v1.11
section: 向量扩展
tags: [LSX, LASX, 1.2.6]
---

**本节范围**：向量比较与掩码指令，共 7 个指令族，原文 p122-132。

**怎么用这张表**：先用族名判断是不是你要的指令，再按节号翻到原文页看完整语法、伪代码与异常说明。族名记号——`[X]` 表示同时存在 LSX 版与 LASX 版（`[X]VADD` 即 `VADD` 与 `XVADD`）；`{B/H/W/D/Q}` 表示该族在字节/半字/字/双字/四字上各有指令；`[U]` 表示有对应的无符号版本；`{EV/OD}` 表示偶/奇元素两种版本；`[I]` 表示有立即数版本。

少数族名以逗号结尾，说明原文标题在 PDF 里折了行，这里只保留首行文字，完整族名见对应原文页。

| 节号 | 指令族 | 原文页 |
|---|---|---|
| 1.2.6.1 | `[X]VSEQ[I].{B/H/W/D}` | p122 |
| 1.2.6.2 | `[X]VSLE[I].{B/H/W/D}[U]` | p123 |
| 1.2.6.3 | `[X]VSLT[I].{B/H/W/D}[U]` | p126 |
| 1.2.6.4 | `[X]VFCMP.cond.{S/D}` | p129 |
| 1.2.6.5 | `[X]VBITSEL.V` | p130 |
| 1.2.6.6 | `[X]VBITSELI.B` | p130 |
| 1.2.6.7 | `[X]VSET{EQZ/NEZ}.V, [X]VSETANYEQZ.{B/H/W/D}, [X]VSETALLNEZ.{B/H/W/D}` | p130 |

**原文**：官方文档 LoongArch Reference Manual Vol.II-a v1.11，1.2.6，p122-132。本表只摘录族名与页码，不复制语法；完整定义见原 PDF https://file.loongfans.cn/loonginfo/LoongArchReferenceManual-VolumeII%28VectorInstructionExtensions%29V1.11.pdf。
