---
id: reference/loongarch32/openla132-silicon-bugs
type: reference
title: OpenLA132（LoongArch32 核）10 项上游硅级缺陷与 Stage 2 性能增强速查
platform: loongarch32
chip: OpenLA132
os: all
kernel: "n/a"
world: both
verified_at: 2026-12-24
status: unverified
source: 用户提供的第三方 WIP 技术手册（OpenLA132/Zaozi，提交 0094215，2026-12-22），未经独立复现
section: 硬件与缺陷
tags: [LoongArch32, OpenLA132, 硅级缺陷, CACOP, LLBIT, AXI4, CIRCT, Zaozi, CoreMark]
---

**说明**：本条目来自用户提供的第三方技术手册（标题《OpenLA132（Zaozi 演进中间版本）技术手册》，标注"演进中间版本 WIP / 提交 0094215 / 2026-12-21"，PDF 生成 2026-12-22）。它是 2026-12-19 版（LongDah-E3 / 7 类缺陷 / Patch B-G）的迭代版：缺陷扩至 **10 项**（新增 #8/#9/#10，提交 `cda3fba`）、全链路**纯原生 AXI4**（零协议 WID）、以及 **Stage 2 的 7 项 AXI+MMU 性能流水增强**（提交 `0094215`）。手册声称仍为阶段性中间快照，非最终冻结版。**本知识库未独立复现这些硬件缺陷、形式化证明或 CoreMark 数据**（无 RTL 源码、无仿真环境），故 `status=unverified`，引用时须注明来源与未复现。

## 10 项上游硅级缺陷速查（提交 cda3fba）

| 编号 | 缺陷名称 | 级别 | Zaozi 修复位置 | 上游故障后果与修复动作 |
|---|---|---|---|---|
| #1 | 直接模式错误 ERTN 致 I-Cache 重复标签 | 严重 | TagCmp.scala | 重试态实时采样 DATF 致双路重复有效标签、虚假 INE(13)；同复位域锁存 3 位重试属性 |
| #2 | 错误 ERTN 拉升 DATM 致 D-Cache 丢数据 | 致命 | TagCmp.scala | 8 拍 B 延迟下 st.w 突变为 8 拍读突发、零异常静默丢脏写；同上锁存机制 +0 拍闭合 |
| #3 | 标准映射 DMW0=0x11 内核 ERTN 重复标签 | 严重 | TagCmp.scala | DATF=0 仍触发虚假 INE；同上锁存机制闭合 |
| #4 | DATF/DATM=0 命中型 CACOP 静默丢失 | 严重 | TagCmp.scala | tc_cached 漏并 tc_ccop_hit 致维护请求被屏蔽；补并该条件 |
| #5a/5b | 非恒等 DMW 与 2 级 TLB 下 CACOP 绕过翻译 | 严重 | BiuAxiSysbusMmu / MmuCore / Tlb* | mem_cps_req 未经翻译直接送 VA 比对 PA 标签；补齐无组合环路的 DMW 与 TLB 翻译 |
| #6 | SC.W 执行成功后不清零 LLBIT | 致命 | LsuStage.scala | 成功 SC.W 留 LLBIT=1，后续无 LL.W 的跨地址 SC.W 误成功篡改内存；提交即清零 |
| #7a/b | AXI DECERR(2'b11) 误判为 EXOKAY(2'b01) | 致命 | BiuAxiIf* / BiuNocache / TagCmp | 7a：SC.W 遇 DECERR 拒写谎报成功；7b：LL.W 误置 LLBIT；全链路严格匹配 2'b01 |
| #8 | MERRERA（CSR 0x94）CSRXCHG 掩码写错 | 严重 | CsrRegs.scala | 上游误写 `(~wrmask & wrdata)` 覆写未选通位；改统一掩码更新函数 `mw(merreraR,31,0)` |
| #9 | 冷失效 LL.W 脏行逐出回写错带 AWLOCK=1 | 致命 | Mq.scala | 脏行写回沿用 mqExc=1 在严苛排他总线上遭拒写静默丢数；写回/读入口强制清零 mqExc |
| #10 | ARVALID && !ARREADY 期间 ARBURST 漂移与错序 | 严重 | Mq / BiuAxiSysbus* | 实时采样 ctrl_nowrap 违反 AXI 稳定性且致回填错序；读接受同拍锁存 ar_nowrap_r 与 mqNowrap |

注：#1–#7 对应 2026-12-19 版的 Patch B–G（7 类）；#8/#9/#10 为本版新增。

## 纯原生 AXI4 重构（零协议 WID）

- 上游内部混杂 AXI3（4 位 len、2 位 lock、wid）与外部桥接逻辑；本版清理为统一原生 AXI4 通道 `La132Axi4Bus`：32 位地址/数据、4 位 ID、8 位 LEN、1 位 LOCK、QOS=0、REGION=0，无 WID/USER 信号，6 份原生 RTL 中 wid 残留审计为 0。
- `La132AxiAdapter` 拆除 AXI3→AXI4 翻译，改为 AXI4 复位门控 + 可配置单拍寄存切片（`enableAxiSlice=true` 默认）；保留 99 端口兼容外壳 `openla132_ip_top`。
- 手册声称形式化结果：18 项 Safety + 9 项 Cover + 2 项 Assume + 3 项 Liveness；80 组真四态 AXI 背压场景通过，`victim_awlock1=0` 且 `arburst_unstable=0`；Bug #9/#10 用 Yosys+Z3 完成 2 项 UNSAT 证明与 3 项未修负对照 SAT 检出。

## Stage 2 默认 7 项 AXI+MMU 性能增强（提交 0094215）

`La132System` 由 `enablePerf=true` 统一控制，置 `false` 一键切回 Stage 1 逐拍等价模式；SRAM 配置（`configMmu=false`）恒与上游原版逐字节一致（+0 拍）。

| 开关 | 模块 | 微架构行为 |
|---|---|---|
| `enableFetchMmuPipeline` | MmuPort(IFU) | 快速翻译完成同拍立即接受下一条取指翻译请求，消除前端气泡 |
| `enableDmwDataBypass` | MmuPort(LSU) | ST_IDLE 直接完成直接映射与 DMW 翻译（严守 DMW0>DMW1），跳过 ST_LOOKUP |
| `enableEarlyDmwLoad` | CsrRegs/Dsu/Lsu/Biu* | 译码级提前发起合规可缓存 DMW 读（排除旁路/调试/LL.W/异常指令） |
| `enableRegisteredBpuUpdate` | Bpu | 译码到 BPU 更新寄存化 1 拍改善时序，附加全标签过期槽保护 |
| `enableXlatOpt` | MmuPort/Tlb/TagCmp/Lsu/Biu* | 剥离 LSU 冗余 DMW/PLV 译码、8 项 TLB 改 3 级平衡树、页内偏移直取索引、instStNoex 解耦异常锥，关键深度 140→109 |
| `enableLoadBranchForward` | LsuStage/DsuStage/Biu* | 访存阶段已完成对齐/移位/符号扩展的读数据直接旁路至 BEQZ/BNEZ/BEQ/BNE 相等比较 |
| `enableMulWbBypass` | QmduWb/Qmdu/MduSel/Rtu/Dsu | 退休阶段 MUL.W 低 32 位乘积直接旁路至 ALU 操作数与常规存储数据 |

手册称在评测中淘汰了两项低性价比方案：S2-IFQ（+90 FF、深度仍 140 无收益）、s2-combo-plus（CoreMark 仅 +0.31% 至 3.0797，但 ltp -noff 反弹 +21 级至 134）。

## 手册声称的 CoreMark 与 PPA 数据（未复现）

统一测试条件：`loongarch32s-unknown-linux-gnusf-gcc 16.2.0`（`-O2 -fno-builtin -static -G0 -fPIC -ffreestanding`，`LA_PROFILE=la32s`，`NUM_CORES=1`），RDTIMEL.W 同频计数器，`iterations*1,000,000/Total ticks`；通过 5 项 CRC（0xe9f5/0xe714/0x1fd7/0x8e3a/0xf8b3）与 GOOD TRAP，200,000 条指令退休哈希 6063ecb7f87c。

| 配置 | 30 迭代 Ticks | CoreMark/MHz | IPC | FF(变化) | ltp -noff |
|---|---|---|---|---|---|
| 上游原版(AXI+MMU) | 18,185,106 | 1.6497 | 0.4855 | 基线 | 原版 |
| Zaozi Stage 1(cda3fba, perf=OFF) | 18,185,106 | 1.6497 (+0.00%) | 0.4855 | 8,168(基线) | 140 |
| Stage 2 Step 1(p5h-fixed) | 10,312,926 | 2.9090 (+76.34%) | 0.8560 | 8,223(+0.67%) | 140 |
| Stage 2 默认(0094215, ip_top) | 9,771,582 | 3.0701 (+86.10%) | 0.9033 | 8,223(+55) | 109(-31) |
| Stage 2 生产顶层(La132System) | 9,771,582 | 3.0701 (+86.10%) | 0.9033 | 7,832(标称 +0.71%) | 111(OFF:107) |
| SRAM 无 MMU(原版与默认版) | 12,292,063 | 2.4406 (+0.00%) | 逐字节一致 | 无扰动 | 不变 |

本库数值核对：各 CoreMark = 30e6/ticks 一致；+86.10%、+76.34%、组合深度 -22.1%、FF 8,168→8,223(+55, +0.67%) 均自洽。

## 审校疑点（本库核对）

1. **生产顶层 FF 口径不明**：表中标称 7,832 且旁边写 "+0.71%"，但相对 Stage 1 基线 8,168 是 **-336（-4.11%）**，与 +0.71% 矛盾；可能与 ip_top 的 8,223 或上游原版某基线比较，手册未说明。引用 FF 数据时应提示此疑点。
2. **仍是第三方 WIP 手册**：作者署名 OpenLA132 Engineering，非龙芯官方发布；本库未找到上游维护方对这些"上游缺陷"的确认。且手册从 2026-12-19 版的"7 类/LongDah-E3/Patch B-G"演进到本版"10 项/OpenLA132"，命名与口径变动，须注明对应版本与提交号。
3. **性能为 RTL 仿真时基**：CoreMark 为 100 MHz 仿真折算，手册明确声明 `ltp -noff` 仅作结构参考、最终 Fmax 需结合工艺库 STA 评估——不要当作实测硅性能或官方认证。
4. 签核数据（428/428 真四态随机复位、9/9 RTL 静态检查、Sail 45/45、18 Safety+9 Cover）同样只能视为手册单方声明，本库未独立复现。

## 关联

- 旧版（7 类缺陷 / Patch B-G / 2.4407 CM/MHz）为同一主题的 2026-12-19 中间快照，本条目已整合其 #1–#7 并补充 #8–#10 与 Stage 2。
- 构建（手册所述）：`make direct PROFILE=axi|sram`、`make direct PROFILE=axi DIRECT_TOP=cpu|system`；源码为 Scala 3 + Zaozi + firtool，许可 Mulan PSL v2。
- 新旧世界 ABI 背景见 `faq/build/abi1-old-world-compile-support`（本核为 LoongArch32，与 64 位 lp64d 工具链无关）。
