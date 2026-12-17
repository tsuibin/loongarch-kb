---
id: case/build/uloong-live-iso-from-apt
type: case
title: 从 apt 源构建 ULoong loong64 Live ISO
platform: loongarch64
chip: all
os: "ULoong Resolute 26.04"
kernel: "6.6"
world: new
verified_at: 2026-12-17
status: verified
source: 社区实测
section: 编译构建
tags: [ULoong, live-iso, squashfs, dracut, UEFI, 非root]
---

**现象**：想从 ULoong（Ubuntu 26.04 的 loong64 移植）做一个可 UEFI 启动的 Live ISO，但官方仓库 `uloong.loongfans.cn/uloong/` 只有 `dists/`（apt 索引）和 `pool/`（deb 包），没有现成 ISO、没有安装器引导组件。非 root 环境也没有 debootstrap/chroot 权限。

**排查顺序**：

1. 查 `dists/resolute/`：`main/restricted/universe/multiverse` + Release，**无 `installer-*`、无 netboot/vmlinuz/initrd** —— 确认官方不提供安装介质。
2. 查 `Packages` 索引：`systemd`/`init`/`apt`/`bash`/`dracut`/`grub-efi-loong64`/`xorriso`/`squashfs-tools` 都有；`debootstrap` 有；但 `debian-installer`/`calamares`/`shim-signed` 没有。
3. 查内核：`linux-image`/vmlinuz 包在四个 component 里都没有，只有 `linux-headers-7.0.0-14/31`。这是最大缺口。
4. 查本机 `/boot`：有 Loongnix `vmlinuz-6.6.52-...-efi`（PE32+ LoongArch EFI 应用），且本机 loader 是 `ld-linux-loongarch-lp64d.so.1`（new world），与 ULoong 的 glibc 2.43 用户态 ABI 兼容，可借用做引导内核。
5. 关键陷阱：为编译软件包解包的 chroot（如只解了 build tools + 图形库）**不能当 live ISO 的根**——里面没有 init/systemd/apt/内核模块。必须重新按依赖闭包解包一套完整 base system。

**根因**：ULoong 是纯 apt 源发行版；做 live ISO 等于从零组装安装介质，且非 root 下不能用 debootstrap，得手工"下载 deb + 解包"构建 base system。

**解法**（全部非 root，用 `dnf download` + `rpm2cpio` 或 urllib + `ar/cpio` 解包）：

1. 构建完整 base：解析 `Packages`，按 `Depends`/`Pre-Depends` 依赖闭包下载约 245 个基础包（`base-files`/`systemd`/`systemd-sysv`/`bash`/`coreutils`/`apt`/`dpkg`/`libc6`/`dbus`/`netplan.io`/`dracut`/`lvm2`/`dmsetup` 等）解包到新 rootfs。`chroot` 内应显示 Ubuntu 26.04 LTS、dpkg/apt 可用。
2. 内核：复制本机 `vmlinuz-<kver>-efi` 与 `/lib/modules/<kver>`（约 2247 个 .ko）进 rootfs。
3. initramfs：chroot 内 `dracut --force --kver <kver> --add dmsquash-live /boot/initrd.live.img <kver>`。若报 `dmsquash-live depends on dm`，补装 `lvm2`/`dmsetup`/`libdevmapper1.02.1`；若报某模块 cannot be found，去掉显式 `--modules`/`--add` 里写错的模块名（如 `squashfs` 应为 `74squash-squashfs`，交给 dracut 自动解析）。
4. 根文件系统：`mksquashfs <rootfs> LiveOS/squashfs.img -noappend -comp xz -b 1M -e boot/initrd.live.img`。
5. 引导：用 GRUB 2.14 的 `grub-mkimage -O loongarch64-efi -p /grub --directory <moddir> ...` 生成 `BOOTLOONGARCH64.EFI`（模块含 `linux iso9660 fat part_gpt part_msdos normal configfile`）。
6. grub.cfg 关键参数：`rd.live.image rd.live.dir=/LiveOS rd.live.squashimg=squashfs.img boot=live`（dracut dmsquash-live 默认从 `LiveOS/squashfs.img` 挂根，用 overlayfs 提供可写层）。
7. ISO：`xorriso -as mkisofs -o out.iso -V ULOONG_LIVE -J -r -eltorito-alt-boot -e EFI/BOOT/BOOTLOONGARCH64.EFI -no-emul-boot <tree>`。注意 `-efi_boot_part` 在 mkisofs 兼容模式不可用，用 `-e` 即可。

**验证**：在 Loongnix Server 23.3（内核 6.6.52、非 root）上构建出 225MB ISO；`xorriso -report_el_torito` 显示启动项指向 LoongArch64 EFI；内核与 EFI 均 `file` 为 PE32+ LoongArch 64-bit；initrd 含 `dracut-dmsquash-generator`/`dmsquash-live-root`/`squashfs.ko`/`overlay.ko`；squashfs 为合法 SQUASHFS 4:0（xz，21422 inodes）；base rootfs 在 chroot 内 dpkg/apt/os-release 正常。产物：`github.com/tsuibin/ULoong-live-iso`。

**未验证**：真实 UEFI 启动（本机无 QEMU loongarch64 与 OVMF 固件）；图形会话与"安装到硬盘"逻辑（base 未装桌面与图形安装器，calamares 源里没有）。

**本案例不适用的情形**：若目标是旧世界（Loongnix 20/25 等厂商内核 + ABI1），内核与用户态 ABI 不同，不能直接借用新世界内核引导；先确认 `ld-linux-loongarch-lp64d.so.1` 是否存在再决定。
