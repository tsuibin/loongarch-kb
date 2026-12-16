---
id: reference/vector/03-bitwise
type: reference
title: 向量位操作指令（1.2.2）
platform: loongarch64
chip: all
os: all
kernel: "n/a"
world: both
verified_at: 2026-12-17
status: verified
source: 官方文档 LoongArch Reference Manual Vol.II-a v1.11
section: 向量扩展
tags: [LSX, LASX, 1.2.2]
---

**本节范围**：向量位操作指令，共 16 个指令族，原文 p59-100。

**怎么用这张表**：先用族名判断是不是你要的指令，再按节号翻到原文页看完整语法、伪代码与异常说明。族名记号——`[X]` 表示同时存在 LSX 版与 LASX 版（`[X]VADD` 即 `VADD` 与 `XVADD`）；`{B/H/W/D/Q}` 表示该族在字节/半字/字/双字/四字上各有指令；`[U]` 表示有对应的无符号版本；`{EV/OD}` 表示偶/奇元素两种版本；`[I]` 表示有立即数版本。

少数族名以逗号结尾，说明原文标题在 PDF 里折了行，这里只保留首行文字，完整族名见对应原文页。

| 节号 | 指令族 | 原文页 |
|---|---|---|
| 1.2.2.1 | `[X]VAND.V, [X]VOR.V, [X]VXOR.V, [X]VNOR.V, [X]VANDN.V, [X]VORN.V` | p59 |
| 1.2.2.2 | `[X]VANDI.B, [X]VORI.B, [X]VXORI.B, [X]VNORI.B` | p60 |
| 1.2.2.3 | `[X]VSLL[I].{B/H/W/D}, [X]VSRL[I].{B/H/W/D}, [X]VSRA[I].{B/H/W/D}, [X]VROTR.[I]{B/H/W/D}` | p61 |
| 1.2.2.4 | `[X]VSLLWIL.{H.B/W.H/D.W}, [X]VEXTL.Q.D,` | p66 |
| 1.2.2.5 | `[X]VSRLR[I].{B/H/W/D}, [X]VSRAR[I].{B/H/W/D}` | p68 |
| 1.2.2.6 | `[X]VSRLN.{B.H/H.W/W.D}, [X]VSRAN.{B.H/H.W/W.D}` | p70 |
| 1.2.2.7 | `[X]VSRLNI.{B.H/H.W/W.D/D.Q}, [X]VSRANI.{B.H/H.W/W.D/D.Q}` | p72 |
| 1.2.2.8 | `[X]VSRLRN.{B.H/H.W/W.D}, [X]VSRARN.{B.H/H.W/W.D}` | p74 |
| 1.2.2.9 | `[X]VSRLRNI.{B.H/H.W/W.D/D.Q}, [X]VSRARNI.{B.H/H.W/W.D/D.Q}` | p76 |
| 1.2.2.10 | `[X]VSSRLN.{B.H/H.W/W.D}, [X]VSSRAN.{B.H/H.W/W.D},` | p78 |
| 1.2.2.11 | `[X]VSSRLNI.{B.H/H.W/W.D/D.Q}, [X]VSSRANI.{B.H/H.W/W.D/D.Q},` | p82 |
| 1.2.2.12 | `[X]VSSRLRN.{B.H/H.W/W.D}, [X]VSSRARN.{B.H/H.W/W.D},` | p87 |
| 1.2.2.13 | `[X]VSSRLRNI.{B.H/H.W/W.D/D.Q}, [X]VSSRARNI.{B.H/H.W/W.D/D.Q},` | p90 |
| 1.2.2.14 | `[X]VCLO.{B/H/W/D}, [X]VCLZ.{B/H/W/D}` | p95 |
| 1.2.2.15 | `[X]VPCNT.{B/H/W/D}` | p96 |
| 1.2.2.16 | `[X]VBITCLR[I].{B/H/W/D}, [X]VBITSET[I].{B/H/W/D}, [X]VBITREV[I].{B/H/W/D}` | p97 |

**原文**：官方文档 LoongArch Reference Manual Vol.II-a v1.11，1.2.2，p59-100。本表只摘录族名与页码，不复制语法；完整定义见原 PDF https://file.loongfans.cn/loonginfo/LoongArchReferenceManual-VolumeII%28VectorInstructionExtensions%29V1.11.pdf。
