---
id: reference/vector/06-float-convert
type: reference
title: 向量浮点转换指令（1.2.5）
platform: loongarch64
chip: all
os: all
kernel: "n/a"
world: both
verified_at: 2026-12-17
status: verified
source: 官方文档 LoongArch Reference Manual Vol.II-a v1.11
section: 向量扩展
tags: [LSX, LASX, 1.2.5]
---

**本节范围**：向量浮点转换指令，共 4 个指令族，原文 p111-121。

**怎么用这张表**：先用族名判断是不是你要的指令，再按节号翻到原文页看完整语法、伪代码与异常说明。族名记号——`[X]` 表示同时存在 LSX 版与 LASX 版（`[X]VADD` 即 `VADD` 与 `XVADD`）；`{B/H/W/D/Q}` 表示该族在字节/半字/字/双字/四字上各有指令；`[U]` 表示有对应的无符号版本；`{EV/OD}` 表示偶/奇元素两种版本；`[I]` 表示有立即数版本。

少数族名以逗号结尾，说明原文标题在 PDF 里折了行，这里只保留首行文字，完整族名见对应原文页。

注意本节把 64 位整数写作 `L`，而其他节写作 `D`。

| 节号 | 指令族 | 原文页 |
|---|---|---|
| 1.2.5.1 | `[X]VFCVT{L/H}.{S.H/D.S}, [X]VFCVT.{H.S/S.D}` | p111 |
| 1.2.5.2 | `[X]VFRINT[{RNE/RZ/RP/RM}].{S/D}` | p112 |
| 1.2.5.3 | `[X]VFTINT[{RNE/RZ/RP/RM}].{W.S/L.D}, [X]VFTINT[RZ].{WU.S/LU.D},` | p114 |
| 1.2.5.4 | `[X]VFFINT.{S.W/D.L}[U], [X]VFFINT.S.L, [X]VFFINT{L/H}.D.W` | p120 |

**原文**：官方文档 LoongArch Reference Manual Vol.II-a v1.11，1.2.5，p111-121。本表只摘录族名与页码，不复制语法；完整定义见原 PDF https://file.loongfans.cn/loonginfo/LoongArchReferenceManual-VolumeII%28VectorInstructionExtensions%29V1.11.pdf。
