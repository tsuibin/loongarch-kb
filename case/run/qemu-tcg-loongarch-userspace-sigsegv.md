---
id: case/run/qemu-tcg-loongarch-userspace-sigsegv
type: case
title: QEMU 8.2 loongarch64 下编译的用户态程序低地址 SIGSEGV
platform: loongarch64
chip: all
os: "Loongnix Server 23.3"
kernel: "6.6"
world: new
verified_at: 2026-12-17
status: verified
source: 社区实测
section: 运行与排错
tags: [QEMU, TCG, LoongArch, SIGSEGV, glibc, 用户态]
---

**现象**：用 native `qemu-system-loongarch64` 8.2.2 + OVMF 启动一个 Ubuntu 26.04（gcc 15 / glibc 2.43）的 loongarch64 initramfs，内核与 systemd 能起来，但 initramfs 里所有**编译出来的用户态程序**在 fork/exec 后低地址 SIGSEGV：

```text
do_page_fault(): sending SIGSEGV to (generators) for invalid read access from 0x0 / 0x3d8
do_page_fault(): sending SIGSEGV to dracut-dmsquash for invalid read 0x3d8
do_page_fault(): sending SIGSEGV to modprobe for invalid read 0x0 / 0x88
/init[1]: Caught <ABRT> / Kernel panic - Attempted to kill init!
```

**排查顺序**：

1. 内核正常：`EFI stub: Decompressing Linux Kernel...`、`Detected architecture loongarch64`、`Run /init as init process`，systemd 259.5 启动并打印大量单元——排除内核/ISO 问题。
2. 加 `systemd.setenv=PATH=/usr/sbin:/usr/bin:/sbin:/bin` 消除了最初的 `do_execute: Assertion !strv_isempty(paths)`，但 generator/modprobe 仍崩。
3. `-smp 1`、`-cpu host-loongarch-cpu` 均无效，崩溃地址仍是低地址（0x0/0x88/0x3d8）。
4. `init=/bin/sh` 无效：dracut initrd 先跑自己的 systemd，崩在进入 shell 之前。
5. **对照实验（关键）**：写一段**手写 raw-syscall 静态 ELF**（只有 `li.w $t0,64; syscall 0` 的 write 加死循环，不含 libc）作 `/init`，在同样 QEMU 下稳定运行 85 秒无崩溃；而 ULoong 的**静态 busybox**（gcc 15 编译）与 glibc 2.43 动态程序都立即 SIGSEGV。

**根因**：崩溃与"是否静态链接"无关（静态 busybox 也崩），与"是否libc"无关（手写汇编不崩）。指向 **QEMU 8.2 的 LoongArch TCG 对新版工具链（gcc 15）生成的用户态代码/指令序列模拟有缺陷**——内核（机器码）和手写汇编能跑，编译的现代用户态崩。本机 dnf 源里只有 qemu 8.2.0，没有更新版可换。

**解法**：当前环境无法让该 guest 用户态跑通，可选：
- 用真实 loongarch64 硬件，或升级到修复了 LoongArch TCG 相关 bug 的更新版 QEMU 复测；
- 若必须在旧 QEMU 验证，用**旧工具链重建用户态**：Loongnix gcc 12 / glibc 2.38 生成的二进制在本机是已知可用的（宿主自身即此组合）。

**验证**：对照实验中手写 syscall ELF 稳定运行 85 秒无 SIGSEGV，编译二进制（静态/动态）均立即崩，证据见 `github.com/tsuibin/ULoong-live-iso` 的 `test-evidence/VM-TEST-REPORT.md`。

**旁证（容器）**：把同一批 ULoong 用户态用 bwrap 放在**本机原生 loongarch64 内核**下运行（无指令模拟），dpkg/apt/systemd/bash/python/openssl/动态链接/多线程全部正常（`github.com/tsuibin/ULoong-live-iso` 的 `test-evidence/CONTAINER-TEST-REPORT.md`）。同一批二进制在原生内核正常、在 QEMU TCG 下崩，进一步确证是 QEMU TCG 模拟缺陷而非 rootfs 或二进制本身问题。

**本案例不适用的情形**：若崩溃发生在内核阶段（EFI stub/解压之前），是 ISO/固件问题不是本条；若低地址访问伴随 `stack smashing detected`，同样先确认是否编译代码——本条目只覆盖"编译用户态崩、手写汇编/内核正常"这一组合。
