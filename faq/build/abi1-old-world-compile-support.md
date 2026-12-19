---
id: faq/build/abi1-old-world-compile-support
type: faq
title: 新世界 loongarch64 机器能否编译 ABI1.0（旧世界）软件
platform: loongarch64
chip: all
os: "Loongnix Server 23.3"
kernel: "6.6"
world: new
verified_at: 2026-12-19
status: verified
source: 社区实测
section: 编译构建
tags: [ABI1.0, 旧世界, 新世界, 交叉编译, app-compat]
---

**问题**：一台新世界 loongarch64 机器（Loongnix Server 23.3）能否编译出 ABI1.0（旧世界）的软件？

**原因**：新世界与旧世界是两套不兼容的 ABI，不能混用：
- 新世界（ABI2.0）：上游内核 + lp64d，loader 是 `ld-linux-loongarch-lp64d.so.1`，glibc 2.38；
- 旧世界（ABI1.0）：厂商内核 + 旧 ABI，loader 是 `ld.so.1`，典型 glibc 2.28。
新世界工具链编出的二进制链接新世界 libc，旧世界系统跑不了；反之要编"能在旧世界跑"的程序，必须用旧世界 gcc + glibc 2.28 工具链。

本机实测（Loongnix Server 23.3 / 内核 6.6.52 / gcc 12.3）：
- `gcc -Q --help=target` 与逐个试编表明 `-mabi` 只接受 `lp64d`；`lp64s`/`lp64f`/`ilp32d`/`ilp32s`/`ilp32f` 全部编译失败。
- 系统无 ABI1.0 编译工具链（无配套 cc1/ld/as），dnf 源里也搜不到旧世界工具链包。
- 但**有旧世界运行时兼容层**：`/lib64/ld.so.1 -> /usr/local/app-compat/usr/lib64/ld-2.28.so`，配套 `/usr/local/app-compat/usr/lib64/` 下整套 glibc 2.28 库。

结论：**能在运行时兼容层下运行旧世界二进制，但不能从源码编译出 ABI1.0 二进制**。

**解法**：要在本机得到 ABI1.0 软件，选其一：
1. 装一套旧世界工具链（Loongnix 20/21 时代的 `loongarch64-linux-gnu-gcc` + glibc 2.28 头文件/库），
   本机新世界源没有，需从龙芯旧版源获取或用现成镜像；
2. 用旧世界 Loongnix 20 容器/镜像，在里面编译，产出 ABI1.0 二进制；
3. 若说的"ABI1.0"其实指新世界内 lp64d 之外的 ABI 变体，本机 gcc 同样不支持，需别的工具链。

**验证**：本机 gcc 12.3 对 6 种 `-mabi` 值逐个试编，只有 lp64d 成功；`strings /usr/local/app-compat/usr/lib64/libc-2.28.so` 确认旧世界 glibc 2.28；`find /usr/local/app-compat -name cc1/ld/as` 无结果（无编译器）。

**注意**：不要试图用新世界 gcc 链接 app-compat 里的旧世界 libc 来"造"旧世界程序——ABI 不兼容，产物不可用。先明确目标运行环境（旧世界系统还是新世界系统）再选工具链。
