---
id: reference/loongarch32/openla132-silicon-bugs
type: reference
title: OpenLA132（LoongArch32 核）7 类上游硅级缺陷速查
platform: loongarch32
chip: OpenLA132
os: all
kernel: "n/a"
world: both
verified_at: 2026-12-19
status: unverified
source: 用户提供的第三方 WIP 技术手册（LongDah-E3 / Zaozi OpenLA132，2026-12-19），未经独立复现
section: 硬件与缺陷
tags: [LoongArch32, OpenLA132, 硅级缺陷, CACOP, LLBIT, AXI, CIRCT, Zaozi]
---

**说明**：本条目来自用户提供的第三方技术手册（标题《LongDah-E3（Zaozi OpenLA132）硅级缺陷修复中间版本技术手册》，标注"演进中间版本 WIP / 2026-12-19"）。手册声称基于 Zaozi（Scala 3 / CIRCT）重写的 LoongArch32 单发射顺序核，合入 Patch B+C+D+E+F+G 闭合 7 类上游 OpenLA132 硅级缺陷。**本知识库未独立复现这些硬件缺陷或形式化证明**（无 RTL 源码、无仿真环境），故 `status=unverified`，引用时须注明来源与未复现。

## 7 类缺陷速查

| 编号 | 缺陷名称 | 级别 | 上游 RTL 位置 | 故障后果 | 补丁 |
|---|---|---|---|---|---|
| #1 | 直接模式错误 ERTN 致 I-Cache 重复标签 | 严重 | dsu_stage / lsu_tagcmp | dual_hit_missing 误返 0x0，虚假 INE(13) 与永久双标签 | Patch B |
| #2 | 错误 ERTN 拉升 DATM 致 D-Cache 静默丢数据 | 致命 | lsu_tagcmp (lsuCacheD) | 8 拍 B 延迟下 st.w 突变为读突发，静默丢失脏写 | Patch B |
| #3 | 标准映射 DMW0=0x11 内核 ERTN 重复标签 | 严重 | csr_regs.v / lsu_tagcmp | DATF=0 仍触发虚假 INE | Patch B |
| #4 | DATF=0/DATM=0 命中型 CACOP 静默丢失 | 严重 | lsu_tagcmp.v:455 | tc_cached 漏并 tc_ccop_hit，命中被屏蔽致脏行不写回/行未失效 | Patch C |
| #5a | 非恒等 DMW0/DMW1 下 CACOP 绕过翻译 | 严重 | biu_axi_sysbus / mmu | mem_cps_req 绕过 mmu_core，用 VA 标签比对 PA 标签 | Patch D |
| #5b | 2 级页表 TLB 映射下 CACOP 绕过翻译 | 严重 | biu_axi_sysbus / mmu_tlb | 全局页与同 ASID 页送出未翻译 VA；复用 lookup1 会生组合环 | Patch E |
| #6 | SC.W 成功后不清零 LLBIT | 致命 | lsu_stage.v:1561 | 成功 SC.W 留 LLBIT=1，后续无 LL.W 的跨地址 SC.W 误成功篡改内存 | Patch F |
| #7a/b | AXI DECERR(2'b11) 误判为 EXOKAY(2'b01) | 致命 | biu_axi_if.v:976 / lsu_tagcmp.v:963 | 7a：SC.W 遇 DECERR 拒写却谎报成功；7b：LL.W 误置 CSR 0xaf[16] | Patch G |

## 修复要点（手册所述）

- **Patch B（TagCmp.scala，+3 FF / +0 拍）**：在 tcState 同步复位域新增 3 位寄存器 `retryCachedR/retryBacsR/retrySeeR`，进入重试态（tc=3 / TC_WAIT_MQ_AR）后锁存初始缓存属性，杜绝在途 ERTN 拉升属性导致的写突变与重复标签。
- **Patch C（TagCmp.scala，0 FF / +0 拍）**：`liveCached` 中把 `| tcCcOpIndx` 改为 `| tcCcOpValid`（即 `tcCcOpHit | tcCcOpIndx`），产生合法整行写回与失效。手册强调只修 ls_hit_tag 不修 tc_cached 会触发 AWLEN=0 配 8 拍 W 数据的 AXI 协议违例。
- **Patch D+E（TlbEntry/Tlb/MmuCore/BiuAxiSysbusMmu.scala，0 FF / +0 拍）**：在 8 项 TLB 增设独立无环组合查询口 `lookup2`，按 DMW0/DMW1 特权窗口与 lookup2 产出物理地址。手册强调**不能直接复用 lookup1**——会形成 `mem_cps_req → lookup1 → xlat_vld → rdata_valid → lsu_stage → mem_cps_req` 的组合环（UNOPTFLAT）。
- **Patch F（LsuStage.scala，0 FF / 省 1 门 / +0 拍）**：`llbitClr` 改为与 `llbitWen` 对称的精确退休门控 `memIsScValid & noexLsokGo`。手册称 Z3 证出朴素改法（去掉 sc_fail）在前序 div.w 背压下会提前清零 LLBIT。
- **Patch G（BiuAxiIf/BiuAxiIfMmu/TagCmp.scala，+0 拍 / 省 74 门）**：全 2-bit 精确比对 `=== BigInt(1).B(2)`，拒绝 DECERR/SLVERR，保留被综合裁掉的 `resp[1]`。

## 手册声称的验证与数据（未复现）

- 7 类缺陷三重实锤：Yosys+Z3 形式证明、从复位完整系统仿真（单比特负对照）、上游原件 174 列信号百万采样逐拍零偏差。
- 四随机初态种子（`--x-initial unique`）24 项系统场景零 X 泄露。
- 同条件 CoreMark（GCC 16.2.0 -O2 -fno-builtin，100 MHz RTL 仿真时基）：SRAM 无 MMU perf 2.440725 CM/MHz、valid 2.436630；AXI 有 MMU perf 1.649881、valid 1.650083。AXI 相对 SRAM 归一化降幅 32.40%（本库核对：`(2.440725-1.649881)/2.440725 = 32.40%`，一致）。
- 洁净负载 +0 拍等价；宣称整核 PPA 开销 +7 FF（+0.09% FF / +2.51% 组合门）。

## 审校疑点（本库核对）

1. **FF 数目不自洽**：总览称 +7 FF，但 Patch B 明细仅 +3 FF，Patch C/D/E/F/G 均自称 0 FF，剩余 4 FF 来源手册未说明。引用 +7 FF 时应提示此疑点。
2. **门数方向矛盾**：Patch F 称"省 1 门"、Patch G 称"省 74 门"，而总览称 +2.51% 组合门开销。两者口径（特定补丁 vs 整核净开销）手册未调和。
3. **来源性质**：手册自述为"演进中间版本 WIP"，作者署名 LongDah-E3 Engineering，非龙芯官方发布；本库未找到上游 OpenLA132 维护方对这些缺陷的确认。作为"上游缺陷"引用时应注明这是第三方主张。
4. 手册明确声明数据为 **100 MHz RTL 仿真时基**，不作实板布线频率或官方认证声明——引用时不要当作实测硅性能。

## 关联

- 构建（手册所述）：`make direct PROFILE=axi|sram`，`make direct PROFILE=axi DIRECT_TOP=cpu`；源码为 Scala 3 + Zaozi + firtool 生成 Verilog。
- 新旧世界 ABI 背景见 `faq/build/abi1-old-world-compile-support`（本核为 LoongArch32，与 64 位 lp64d 工具链无关）。
