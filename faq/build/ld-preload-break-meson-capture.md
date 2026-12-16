---
id: faq/build/ld-preload-break-meson-capture
type: faq
title: LD_PRELOAD 兼容层导致 meson 生成的头文件变成 0 字节
platform: loongarch64
chip: all
os: "Loongnix Server 23.3"
kernel: "6.6"
world: new
verified_at: 2026-12-17
status: verified
source: 社区实测
section: 编译构建
tags: [meson, LD_PRELOAD, posix_spawn, 生成文件]
---

**问题**：meson/ninja 项目编译报大量语义错误，例如：

```text
error: use of enum 'pipe_format' without previous declaration
```

检查发现本应生成枚举定义的头文件（如 `u_format_gen.h`）是 **0 字节**，但 ninja 认为它已生成且是最新，不会重新生成。

**原因**：为了绕过 user namespace + chroot 里 `posix_spawn: No such file or directory`，有人用 `LD_PRELOAD` 把 `posix_spawn` 换成 `fork()+execve()` 的兼容 shim。这类 shim 通常不处理 `posix_spawn_file_actions_t`（ dup2/close 等文件动作）。meson 的 `meson --internal exe --capture <file> -- <cmd>` 正是靠这些文件动作把子进程 stdout 重定向到目标文件——重定向丢失后捕获到的就是空输出，于是生成了 0 字节文件。表面看是源码编译错误，根因是 LD_PRELOAD 干扰了 stdout 捕获。

**解法**：不要在 ninja/meson 编译阶段使用 LD_PRELOAD 兼容层。删掉已生成的空文件，在不带 LD_PRELOAD 的环境下重新触发生成：

```bash
# 删除 0 字节的生成文件后重建
find builddir -type f -size 0 \( -name '*.h' -o -name '*.c' \) -delete
unset LD_PRELOAD
ninja -C builddir
```

环境本身补齐后（`/bin/sh`、动态加载器、dev 依赖齐全），ninja 通常可以直接工作，不再需要 posix_spawn shim。若必须先修复环境，meson 的 configure 步骤也应在无 LD_PRELOAD 下运行。

**验证**：在 Loongnix Server 23.3（内核 6.6.52）上编译 mesa-loonggpu 时，带 LD_PRELOAD 会在 69/1293 处稳定报 `pipe_format` 未声明，且 `u_format_gen.h`/`u_format_pack.h` 等 5 个捕获文件均为 0 字节；删掉空文件并在无 LD_PRELOAD 下重建后，捕获文件恢复正常大小（如 `u_format_gen.h` 为 124071 字节），全量 1227/1227 编译通过。

**如果不用 LD_PRELOAD 仍报 posix_spawn 错误**：先修 chroot 环境（确认 `/bin/sh` 存在且可执行、动态加载器路径正确、C 库可用），而不是加 shim——加 shim 会引入本条目的捕获失效问题。
