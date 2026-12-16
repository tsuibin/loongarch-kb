---
id: faq/boot/ventoy-loongarch64-support-status
type: faq
title: Ventoy 是否支持 LoongArch64，社区如何自建启动工具
platform: loongarch64
chip: all
os: "Loongnix Server 23.3"
kernel: "6.6"
world: new
verified_at: 2026-12-17
status: verified
source: 官方论坛原帖与社区实测
section: 启动与固件
tags: [Ventoy, LoongBoot, 引导, UEFI, GRUB]
---

**问题**：Ventoy 能否在 LoongArch64 机器上做多镜像启动盘？官方支持情况如何？

```text
在龙芯 3A5000 上使用 Ventoy，只能看到启动项，选择后无反应。
```

**原因**：Ventoy 官方主线不支持 LoongArch64。可核实的时间线：

- 2021 年 Ventoy 仅**实验性**支持老龙芯的 MIPS64EL UEFI 平台（源码仓库中 `experimental support for loongson mips64el uefi` 提交），该平台属 LoongISA/MIPS，不是 LoongArch64。
- 2023-05-10，作者 longpanda 在官方论坛回应用户时明确表示："不支持 loongarch构架，短时间内也不会支持。"（来源：`https://forums.ventoy.net/showthread.php?tid=2448`）
- 此后多年主线仍未纳入，相关 issue 如 `ventoy/Ventoy#2628`、`#2726`、`#2780` 长期处于 open 状态。

**解法**：走社区独立实现路线。上游生态已具备条件：GRUB 2.14 是首个原生带 `loongarch64-efi` 的稳定版，EDK2 新 stable 标签包含 LoongArch64。社区 PR `ventoy/Ventoy#3809` 据此给出完整方案；独立 fork LoongBoot（`https://github.com/tsuibin/LoongBoot`）据此构建了 loongarch64 核心组件。自建要点：

```bash
# 1. GRUB 2.14 + Ventoy 补丁，生成 loongarch64 引导程序
grub-mkimage -O loongarch64-efi -p '(,2)/grub' --compression auto \
  --directory <grub-mod-dir> -o BOOTLOONGARCH64.EFI <模块列表含 ventoy>

# 2. EDK2 stable202608 + Ventoy 应用，构建 Ventoy.efi / VtoyUtil.efi
build -a LOONGARCH64 -t GCC -p <dsc> -b RELEASE
```

**验证**：在 Loongnix Server 23.3（内核 6.6.52、gcc 12.3、原生 loongarch64）上，按上述路线编译出 `BOOTLOONGARCH64.EFI`、`Ventoy.efi`、`VtoyUtil.efi`，`file` 均确认为 PE32+ executable (EFI application) LoongArch 64-bit；`Ventoy.efi` 内可查到 `\EFI\BOOT\BOOTLOONGARCH64.EFI` 等 loongarch 引导路径。完整发行镜像与真机启动尚未在该环境验证。

**注意**：官方不支持的结论有明确来源与日期，引用时带上出处；社区方案属于独立维护，与官方 Ventoy 无隶属或背书关系。
