---
id: faq/build/pkg-config-sysroot-dir
type: faq
title: sysroot 构建中 pkg-config 返回宿主机路径导致找不到头文件
platform: loongarch64
chip: all
os: "Loongnix Server 23.3"
kernel: "6.6"
world: new
verified_at: 2026-12-17
status: verified
source: 社区实测
section: 编译构建
tags: [pkg-config, sysroot, 交叉编译, 头文件]
---

**问题**：在 sysroot 里编译 GTK 等依赖很多的程序，报头文件找不到：

```text
conftest.c: fatal error: gtk/gtk.h: No such file or directory
```

但手动 `pkg-config --cflags gtk+-3.0` 明明输出了 `-I/usr/include/gtk-3.0`。

**原因**：`.pc` 文件里的 `prefix=/usr`，pkg-config 输出的是相对宿主机根目录的路径（`/usr/include/...`）。而真正的头文件在 `$SYSROOT/usr/include/gtk-3.0`。编译器按 `/usr/include` 去找，自然找不到；链接阶段的 `-lgtk-3` 同理找不到库。

**解法**：除了设 `PKG_CONFIG_PATH`，必须同时设 `PKG_CONFIG_SYSROOT_DIR`，让 pkg-config 给 `-I`/`-L` 加上 sysroot 前缀：

```bash
export PKG_CONFIG_PATH="$SYSROOT/usr/lib64/pkgconfig:$SYSROOT/usr/lib/pkgconfig:$SYSROOT/usr/share/pkgconfig"
export PKG_CONFIG_SYSROOT_DIR="$SYSROOT"
```

设置后 `pkg-config --cflags gtk+-3.0` 应输出 `-I$SYSROOT/usr/include/gtk-3.0 ...`，编译即可通过。

**验证**：在 Loongnix Server 23.3（内核 6.6.52）上用 userspace sysroot 编译 wxWidgets 3.2.8 时，未设 `PKG_CONFIG_SYSROOT_DIR` 稳定报 `gtk/gtk.h: No such file or directory`；设置后 GTK 测试程序编译并链接成功，wxWidgets 配置通过。

**如果仍失败**：用 `pkg-config --cflags --libs <包名>` 检查输出是否已带 sysroot 前缀。若某些包没有 `.pc` 文件（例如 Loongnix 的 mesa devel 包不带 `egl.pc`/`gl.pc`），需由 `libglvnd-devel` 等包提供，或手工补写 `.pc`。
