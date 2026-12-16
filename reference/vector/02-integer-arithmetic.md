---
id: reference/vector/02-integer-arithmetic
type: reference
title: 向量整数算术指令（1.2.1）
platform: loongarch64
chip: all
os: all
kernel: "n/a"
world: both
verified_at: 2026-12-17
status: verified
source: 官方文档 LoongArch Reference Manual Vol.II-a v1.11
section: 向量扩展
tags: [LSX, LASX, 1.2.1]
---

**本节范围**：向量整数算术指令，共 24 个指令族，原文 p10-58。

**怎么用这张表**：先用族名判断是不是你要的指令，再按节号翻到原文页看完整语法、伪代码与异常说明。族名记号——`[X]` 表示同时存在 LSX 版与 LASX 版（`[X]VADD` 即 `VADD` 与 `XVADD`）；`{B/H/W/D/Q}` 表示该族在字节/半字/字/双字/四字上各有指令；`[U]` 表示有对应的无符号版本；`{EV/OD}` 表示偶/奇元素两种版本；`[I]` 表示有立即数版本。

少数族名以逗号结尾，说明原文标题在 PDF 里折了行，这里只保留首行文字，完整族名见对应原文页。

| 节号 | 指令族 | 原文页 |
|---|---|---|
| 1.2.1.1 | `[X]VADD.{B/H/W/D/Q}, [X]VSUB.{B/H/W/D/Q}` | p10 |
| 1.2.1.2 | `[X]VADDI.{B/H/W/D}U, [X]VSUBI.{B/H/W/D}U` | p12 |
| 1.2.1.3 | `[X]VNEG.{B/H/W/D}` | p13 |
| 1.2.1.4 | `[X]VSADD.{B/H/W/D}[U], [X]VSSUB.{B/H/W/D}[U]` | p13 |
| 1.2.1.5 | `[X]VHADDW.{H.B/W.H/D.W/Q.D/HU.BU/WU.HU/DU.WU/QU.DU},` | p16 |
| 1.2.1.6 | `[X]VADDW{EV/OD}.{H.B/W.H/D.W/Q.D}, [X]VSUBW{EV/OD}.{H.B/W.H/D.W/Q.D}` | p19 |
| 1.2.1.7 | `[X]VADDW{EV/OD}.{H.B/W.H/D.W/Q.D}U, [X]VSUBW{EV/OD}.{H.B/W.H/D.W/Q.D}U` | p21 |
| 1.2.1.8 | `[X]VADDW{EV/OD}.{H.BU.B/W.HU.H/D.WU.W/Q.DU.D}` | p24 |
| 1.2.1.9 | `[X]VAVG.{B/H/W/D}[U], [X]VAVGR.{B/H/W/D}[U]` | p25 |
| 1.2.1.10 | `[X]VABSD.{B/H/W/D}[U]` | p28 |
| 1.2.1.11 | `[X]VADDA.{B/H/W/D}` | p29 |
| 1.2.1.12 | `[X]VMAX[I].{B/H/W/D}[U], [X]VMIN[I].{B/H/W/D}[U]` | p30 |
| 1.2.1.13 | `[X]VMUL.{B/H/W/D}, [X]VMUH.{B/H/W/D}[U]` | p35 |
| 1.2.1.14 | `[X]VMULW{EV/OD}.{H.B/W.H/D.W/Q.D}[U], [X]VMULW{EV/OD}.{H.BU.B/W.HU.H/D.WU.W/Q.DU.D}` | p38 |
| 1.2.1.15 | `[X]VMADD.{B/H/W/D}, [X]VMSUB.{B/H/W/D}` | p43 |
| 1.2.1.16 | `[X]VMADDW{EV/OD}.{H.B/W.H/D.W/Q.D}[U], [X]VMADDW{EV/OD}.{H.BU.B/W.HU.H/D.WU.W/Q.DU.D}` | p44 |
| 1.2.1.17 | `[X]VDIV.{B/H/W/D}[U], [X]VMOD.{B/H/W/D}[U]` | p49 |
| 1.2.1.18 | `[X]VSAT.{B/H/W/D}[U]` | p52 |
| 1.2.1.19 | `[X]VEXTH.H.B, [X]VEXTH.W.H, [X]VEXTH.D.W, [X]VEXTH.Q.D,` | p53 |
| 1.2.1.20 | `VEXT2XV.{H/W/D}.B, VEXT2XV.{HU/WU/DU}.BU,` | p55 |
| 1.2.1.21 | `[X]VSIGNCOV.{B/H/W/D}` | p56 |
| 1.2.1.22 | `[X]VMSKLTZ.{B/H/W/D}` | p57 |
| 1.2.1.23 | `[X]VMSKGEZ.B, [X]VMSKNZ.B` | p58 |
| 1.2.1.24 | `[X]VLDI` | p58 |

**原文**：官方文档 LoongArch Reference Manual Vol.II-a v1.11，1.2.1，p10-58。本表只摘录族名与页码，不复制语法；完整定义见原 PDF https://file.loongfans.cn/loonginfo/LoongArchReferenceManual-VolumeII%28VectorInstructionExtensions%29V1.11.pdf。
