---
id: faq/build/bison-m4-subprocess
type: faq
title: bison 报 m4 subprocess failed 或找不到 m4sugar.m4
platform: loongarch64
chip: all
os: "Loongnix Server 23.3"
kernel: "6.6"
world: new
verified_at: 2026-12-17
status: verified
source: 社区实测
section: 编译构建
tags: [bison, m4, sysroot, 交叉编译]
---

**问题**：在非 root 的 sysroot 工具链里跑 bison，即使 `m4` 已在 PATH 中，仍报：

```text
bison: m4 subprocess failed: No such file or directory
```

或更早一步报：

```text
bison: /usr/share/bison/m4sugar/m4sugar.m4: cannot open: No such file or directory
```

**原因**：bison 在构建时把 m4 解释器的绝对路径（`/usr/bin/m4`）和数据目录（`/usr/share/bison`）写死在二进制里。sysroot 或交叉编译环境下宿主机这些路径不存在，PATH 里的 m4 不会被用到，所以看起来"m4 明明在"却仍失败。这不是 bison 坏了，也不是架构不支持。

**解法**：用环境变量覆盖这两个内建路径（`SYSROOT` 替换为你的 sysroot 根）：

```bash
export BISON_PKGDATADIR="$SYSROOT/usr/share/bison"
export M4="$SYSROOT/usr/bin/m4"
```

若 bison 包本身没把 m4 数据文件带进 sysroot，先用 `dnf download bison` + `rpm2cpio` 解包，确认 `$SYSROOT/usr/share/bison/m4sugar/m4sugar.m4` 存在。CMake 项目同样可在调用前 export 这两个变量。

**验证**：在 Loongnix Server 23.3（内核 6.6.52、gcc 12.3）上，用 `dnf download` + `rpm2cpio` 搭的 userspace sysroot 中，设置这两个变量后 MatiEC 1.6.2 与 GRUB 2.14 的 bison 步骤均通过；不设置则稳定复现上述两个报错。

**如果设置后仍失败**：先确认 `$M4` 指向的 m4 可执行且能正常运行（`"$M4" --version`），再确认 `BISON_PKGDATADIR` 下有 `m4sugar/m4sugar.m4`。两者缺一都会失败，报错文本不同，按报错区分即可。
