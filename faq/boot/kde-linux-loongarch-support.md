---
id: faq/boot/kde-linux-loongarch-support
type: faq
title: KDE Linux 是否支持 LoongArch，龙架构上有哪些 KDE 可选
platform: loongarch64
chip: all
os: "all"
kernel: "n/a"
world: both
verified_at: 2026-12-24
status: verified
source: 官方文档（KDE Linux 安装/架构/Ventoy 文档、DistroWatch、Loong Arch Linux 包仓库、Loongnix 版本特性）
section: 启动与固件
tags: [KDE Linux, KDE, Plasma, Arch, mkosi, systemd-boot, UKI, Ventoy, 发行版]
related: [faq/boot/ventoy-loongarch64-support-status]
---

**问题**：KDE 官方的 KDE Linux 能否在 LoongArch64 机器上安装？龙架构上想用 KDE 桌面有哪些替代？

**结论**：KDE Linux 官方**只支持 x86_64**，不支持 LoongArch64。官方安装页的硬件要求是 UEFI 固件 + **AMD 或 Intel CPU** + 2 GB 内存 + 50 GB 存储 + 整块磁盘（不支持复杂分区与双系统）；已知硬件限制明确写明 ARM 架构 CPU（Apple M、Snapdragon）暂不支持，DistroWatch 记录的处理器架构也仅 `x86_64`（截至 2026-10-01 版本 `20261001`）。官方未发布 loong64 镜像，也没有公开的 LoongArch 移植路线。

**为何移植成本高于普通 Arch 派生版**：KDE Linux 不是传统包管理器发行版，而是基于 Arch Linux 软件包、用 `mkosi` 构建的**镜像式（image-based）OS**：`systemd-boot` 作引导器，可启动镜像为 ISO 兼容的 `.raw` 磁盘镜像，配套统一内核镜像（UKI）；`/` 为读写 Btrfs 卷，`/usr` 以 EROFS 镜像挂载并只通过整镜像替换做原子更新，缓存 3–4 个旧镜像与 UKI 供回滚；应用主要来自 Flathub 的 Flatpak，仅支持 Wayland 会话，安装后不含 `pacman`。移植到 LoongArch64 除重打包 Arch 基础包外，还要求 `mkosi`/UKI 生成链、systemd-boot 在 LoongArch UEFI 下的引导与回滚，以及 Flatpak/Plasma 的 loong64 构建，比常规源码移植多出整条镜像构建与引导链。

**与 Ventoy 的关系（对自建启动盘有参考意义）**：KDE Linux 文档明确写明**不支持用 Ventoy 安装**，给出三条理由：镜像式引导流程与 Ventoy 不兼容；Ventoy 附带非自身构建系统产出的预编译二进制块（上游 issue #132/#2795 未解决）；Ventoy 复用 MOK 绕过 Secure Boot（issue #2184），与 KDE Linux 的代码完整性目标冲突。这属于发行版策略与 UKI 引导机制的差异，与 LoongArch 无关，但说明镜像式发行版对多重引导工具有额外要求。

**龙架构上可用的 KDE 替代**：
- Loong Arch Linux（新世界 loong64）的 `extra` 仓库已长期提供 KDE Plasma 与 Frameworks，例如 `plasma-workspace 6.5.3-1`（2025-11-19 构建）、`kparts 6.21.0-1`、`kdevelop 25.12.2-1`，可直接 `pacman` 安装完整 KDE 桌面。
- Loongnix 20.6.loongarch64 起（旧世界 ABI1.0，内核 4.19 / glibc 2.28）新增 KDE 桌面环境支持，20.6.sp1 集成龙芯 GPU 1.0.1 驱动并持续优化；20.7.rc1 提供 `livecd.kde.loongarch64.iso` 与 `netinst.kde.loongarch64.iso`。

**验证**：以上逐条核对自 KDE Linux 官方安装页与架构/背景/Ventoy 文档（`linux.kde.org`，核对日期 2026-12-24）、DistroWatch 的 KDE Linux 条目、Loong Arch Linux 包查询页及 Loongnix 官方版本特性说明；未在本机安装 KDE Linux（无 x86_64 实体机/镜像实测）。
