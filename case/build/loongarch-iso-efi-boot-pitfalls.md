---
id: case/build/loongarch-iso-efi-boot-pitfalls
type: case
title: LoongArch UEFI ISO 引导：EFI 镜像格式与 GRUB root 两处坑
platform: loongarch64
chip: all
os: "Loongnix Server 23.3"
kernel: "6.6"
world: new
verified_at: 2026-12-17
status: verified
source: 社区实测
section: 编译构建
tags: [UEFI, GRUB, xorriso, OVMF, ISO, El-Torito]
---

**现象**：自制 LoongArch64 UEFI 启动 ISO，OVMF 固件能识别到光盘但 `Unable to boot`；修复后 GRUB 菜单能出现，但选菜单项报 `no server is specified` / `you need to load the kernel first`，内核始终加载不了。

**排查顺序**：

1. OVMF 日志出现 `[Bds] Expand \EFI\BOOT\BOOTLOONGARCH64.EFI -> <null string>` / `FSOpen ... Success` 但 `Unable to boot`——说明固件找到了路径却无法把该文件当引导镜像启动。
2. 原因：用 `xorriso -as mkisofs -e EFI/BOOT/BOOTLOONGARCH64.EFI` 把**裸 PE32+ EFI 文件**直接设为 El Torito 引导镜像。UEFI 规范里 El Torito 的 EFI 引导镜像必须是一个 **FAT 文件系统镜像**，固件会挂载它再找 `\EFI\BOOT\*.EFI`；把裸 EFI 当 FAT 挂自然找不到内部路径。
3. 修复 EFI 引导镜像：`dd` 建 8MB 空镜像 → `/usr/sbin/mkfs.vfat -F 16` 格式化 → mtools（配 mtoolsrc `drive z: file="..." fat_bits=16`）`mmd z:/EFI` + `mmd z:/EFI/BOOT` + `mcopy BOOTLOONGARCH64.EFI z:/EFI/BOOT/`。ISO 改用 `-e efiboot.img -no-emul-boot`。注意 `-efi_boot_part` 在 mkisofs 兼容模式不可用，`-e` 即可。
4. 修复后 GRUB 2.14 菜单出现，但报 `grub_net_open_real:1419:no server is specified` 与 `loader/efi/linux.c:you need to load the kernel first`——说明 `linux /LiveOS/vmlinuz` 没找到文件。
5. 原因：grub.cfg 里 `set root='(cd)'` 是无效设备别名，`linux` 命令被误路由。改用 `search --set=root --file /LiveOS/vmlinuz` 自动定位 ISO 设备（grub-mkimage 需含 `search` 模块）。

**根因**：两处都是 UEFI/GRUB 的路径与设备约定问题，与 LoongArch 架构本身无关，但在 loongarch64 ISO 上同样适用。

**解法**（关键命令）：

```bash
# 1. FAT EFI 引导镜像
dd if=/dev/zero of=efiboot.img bs=1M count=8
mkfs.vfat -F 16 -s 1 efiboot.img
cat >/tmp/mtoolsrc <<EOF
drive z: file="$PWD/efiboot.img" fat_bits=16
mtools_skip_check=1
EOF
export MTOOLSRC=/tmp/mtoolsrc
mmd z:/EFI && mmd z:/EFI/BOOT
mcopy BOOTLOONGARCH64.EFI z:/EFI/BOOT/

# 2. GRUB 引导程序（含 search）
grub-mkimage -O loongarch64-efi -p /grub --directory <moddir> \
  -o BOOTLOONGARCH64.EFI iso9660 fat part_gpt part_msdos normal configfile linux search

# 3. grub.cfg 用 search 定位
cat > grub/grub.cfg <<EOF
menuentry "ULoong Live" {
  search --set=root --file /LiveOS/vmlinuz
  linux /LiveOS/vmlinuz rd.live.image boot=live console=ttyS0,115200
  initrd /LiveOS/initrd.img
}
EOF

# 4. ISO（-e 指向 FAT 镜像）
xorriso -as mkisofs -o out.iso -V LIVE -J -r \
  -eltorito-alt-boot -e efiboot.img -no-emul-boot <tree>
```

**验证**：在 Loongnix 23.3 上用 native qemu-system-loongarch64 8.2 + OVMF 实测：修复前 OVMF `Unable to boot`、GRUB `no server is specified`；修复后 OVMF 成功 `FSOpen ... BOOTLOONGARCH64.EFI`，GRUB 2.14 菜单出现并进入 `Booting ...`，内核 `EFI stub: Decompressing Linux Kernel...` 成功加载。

**本案例不适用的情形**：Legacy BIOS（非 UEFI）ISO 不需要 EFI 引导镜像；使用 shim+grub 的安全启动链时引导文件布局不同。
