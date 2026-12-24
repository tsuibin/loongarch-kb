---
id: faq/boot/rustsbi-loongarch-availability
type: faq
title: RustSBI 能否用于 LoongArch，龙架构的对应固件层是什么
platform: loongarch64
chip: all
os: "all"
kernel: "n/a"
world: both
verified_at: 2026-12-24
status: verified
source: 官方文档（RustSBI README、rustc 平台文档、Loongson Firmware、rCore-LoongArch 启动文档）
section: 启动与固件
tags: [RustSBI, SBI, UEFI, EDK2, 固件, Rust, 裸机]
related: [faq/boot/ventoy-loongarch64-support-status]
---

**问题**：RustSBI 是否支持 LoongArch64？能否把 RustSBI 移植到龙架构作为 SBI 固件？

**结论**：不能直接使用，也不存在"把 RustSBI 移植到 LoongArch"这一命题。RustSBI 是 **RISC-V 专有**的 SBI（Supervisor Binary Interface）实现：运行在 RISC-V 的 M 模式或 HS 模式，向上层 S 模式内核提供 SBI v2.0 规定的 ecall 服务（定时器、IPI、远程 fence、关机等），目标三元组为 `riscv??-*-none-elf`，CI 覆盖 `RV64IMAC`/`RV32IMAC`；官方 `awesome-rustsbi` 列出的平台实现（QEMU、K210、D1、K510、FU740 等）全部是 RISC-V。SBI 是 RISC-V 规范，LoongArch 架构没有 SBI 规范，也没有 M 模式加 ecall 的固件运行时接口，因此没有可供 RustSBI 实现的对应接口。

**龙架构的对应层**：LoongArch 定义了 PLV0–PLV3 四级特权与 CSR/DMW 直接映射窗口，复位第一条指令取指地址为 `0x1C000000`。新龙芯（3A5000 起）的固件是 **UEFI（龙芯移植的 EDK2）+ GRUB / EFI stub**，内核为 EFI PE 镜像；UEFI 在系统启动时通过 SMBIOS、ACPI 表向内核传递硬件信息，内核通常不常驻调用固件运行时服务。这与 RISC-V 常驻 M 模式、内核通过 ecall 主动请求服务的 SBI 模型不同。早期 PMON 属于 MIPS 时期老龙芯，代码树无 loongarch，LoongArch 已改用 UEFI。社区 `rCore-LoongArch` 的启动文档明确对比了这一点：rv 用 RustSBI/OpenSBI，la 用 UEFI/EDK2。

**Rust 在 LoongArch 裸机/固件侧能做什么**：Rust 官方已有裸机目标 `loongarch64-unknown-none`（LP64D）与 `loongarch64-unknown-none-softfloat`（LP64S），Tier 2，自 Rust 1.74 起由 rustup 提供预编译组件；`loongarch32-unknown-none*` 为 Tier 3，需自行编译 rustc。这些目标生成 ELF，无 `std`、无默认分配器，可用于写内核或裸机固件，但产物需自行提供链接脚本或转换为 UEFI PE 镜像。官方 `*-unknown-uefi` 目标目前仅列出 `aarch64`/`i686`/`x86_64`，社区 ArceOS 的 axloader 通过自定义 LoongArch ELF/PIC target 加 `llvm-objcopy` 生成 machine `0x6264`、零 ImageBase、无 PE base relocation 的 EFI 应用，在 QEMU 下验证 LoongArch64 原生 UEFI 启动。

**验证**：以上结论逐条核对自 RustSBI 官方仓库 README 与 `awesome-rustsbi` 清单、rustc 平台支持文档（`loongarch-none` 与 `unknown-uefi` 页）、龙芯 `loongson/Firmware` 仓库说明及 `rCore-LoongArch` 启动过程文档（核对日期 2026-12-24）；未在本机做 LoongArch 真机启动验证。若目标是"用 Rust 写 LoongArch 固件/引导器"，正确方向是 `loongarch64-unknown-none` 或 EDK2/UEFI + Rust UEFI 应用，而非 RustSBI。
