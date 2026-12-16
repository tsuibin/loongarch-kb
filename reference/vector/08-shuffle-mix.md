---
id: reference/vector/08-shuffle-mix
type: reference
title: 向量重排与混合指令（1.2.7）
platform: loongarch64
chip: all
os: all
kernel: "n/a"
world: both
verified_at: 2026-12-17
status: verified
source: 官方文档 LoongArch Reference Manual Vol.II-a v1.11
section: 向量扩展
tags: [LSX, LASX, 1.2.7]
---

**本节范围**：向量重排与混合指令，共 15 个指令族，原文 p133-147。

**怎么用这张表**：先用族名判断是不是你要的指令，再按节号翻到原文页看完整语法、伪代码与异常说明。族名记号——`[X]` 表示同时存在 LSX 版与 LASX 版（`[X]VADD` 即 `VADD` 与 `XVADD`）；`{B/H/W/D/Q}` 表示该族在字节/半字/字/双字/四字上各有指令；`[U]` 表示有对应的无符号版本；`{EV/OD}` 表示偶/奇元素两种版本；`[I]` 表示有立即数版本。

少数族名以逗号结尾，说明原文标题在 PDF 里折了行，这里只保留首行文字，完整族名见对应原文页。

| 节号 | 指令族 | 原文页 |
|---|---|---|
| 1.2.7.1 | `VINSGR2VR.{B/H/W/D}, XVINSGR2VR.{W/D},` | p133 |
| 1.2.7.2 | `[X]VREPLGR2VR.{B/H/W/D}` | p134 |
| 1.2.7.3 | `[X]VREPLVE.{B/H/W/D}, VREPLVEI.{B/H/W/D}, XVREPL128VEI.{B/H/W/D}` | p135 |
| 1.2.7.4 | `XVREPLVE0.{B/H/W/D/Q}` | p137 |
| 1.2.7.5 | `XVINSVE0.{W/D}` | p137 |
| 1.2.7.6 | `XVPICKVE.{W/D}` | p137 |
| 1.2.7.7 | `[X]VBSLL.V, [X]VBSRL.V` | p138 |
| 1.2.7.8 | `[X]VPACK{EV/OD}.{B/H/W/D}` | p138 |
| 1.2.7.9 | `[X]VPICK{EV/OD}.{B/H/W/D}` | p140 |
| 1.2.7.10 | `[X]VILV{L/H}.{B/H/W/D}` | p142 |
| 1.2.7.11 | `[X]VSHUF.B` | p144 |
| 1.2.7.12 | `[X]VSHUF.{H/W/D}` | p144 |
| 1.2.7.13 | `XVPERM.W` | p145 |
| 1.2.7.14 | `[X]VSHUF4I.{B/H/W/D}` | p146 |
| 1.2.7.15 | `VPREMI.W, XVPREMI.W, XVPERMI.D, XVPERMI.Q` | p147 |

**原文**：官方文档 LoongArch Reference Manual Vol.II-a v1.11，1.2.7，p133-147。本表只摘录族名与页码，不复制语法；完整定义见原 PDF https://file.loongfans.cn/loonginfo/LoongArchReferenceManual-VolumeII%28VectorInstructionExtensions%29V1.11.pdf。
