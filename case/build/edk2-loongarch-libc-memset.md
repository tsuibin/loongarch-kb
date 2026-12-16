---
id: case/build/edk2-loongarch-libc-memset
type: case
title: EDK2 loongarch64 应用链接报 memset/memcpy 未定义
platform: loongarch64
chip: all
os: "Loongnix Server 23.3"
kernel: "6.6"
world: new
verified_at: 2026-12-17
status: verified
source: 社区实测
section: 编译构建
tags: [EDK2, UEFI, memset, GCC, libc]
---

**现象**：用 EDK2 构建 LOONGARCH64 的 UEFI 应用，编译通过但链接报：

```text
undefined reference to `memset'
undefined reference to `memcpy'
```

报错位置指向源码里的普通局部变量，例如 `CHAR16 TmpBuf[256] = {0}`。

**排查顺序**：

1. 在源码里搜索 `memset(` / `memcpy(`，发现根本没有直接调用——符号是编译器生成的。
2. 检查 EDK2 的 LOONGARCH64 编译选项，含 `-mno-memcpy`：GCC 不内联这些库函数，而是生成对外部符号的调用。
3. 大数组的零初始化被 GCC 优化成一次 `memset` 调用（loop-distribute-patterns）。
4. EDK2 环境没有 libc，BaseMemoryLib 只提供 `SetMem`/`CopyMem`，不提供 `memset`/`memcpy` 这些 C 库名字，于是链接失败。

**根因**：GCC 为 loongarch64 生成的外部 `memset`/`memcpy` 调用，与 EDK2"无 libc、只有 EDK2 风格内存函数"的环境不匹配。其他架构（如 x86_64/AArch64）的 EDK2 工具链通常不会这样生成，所以该问题在 loongarch64 上才暴露。

**解法**：加一个极小的 shim 源文件，把 C 库符号映射到 EDK2 函数，并加入模块的 `[Sources]`：

```c
#include <Base.h>
#include <Library/BaseMemoryLib.h>

void *memset(void *s, int c, unsigned long n) { return SetMem(s, (UINTN)n, (UINT8)c); }
void *memcpy(void *d, const void *s, unsigned long n) { return CopyMem(d, (void *)s, (UINTN)n); }
void *memmove(void *d, const void *s, unsigned long n) { return CopyMem(d, (void *)s, (UINTN)n); }
int memcmp(const void *a, const void *b, unsigned long n) { return CompareMem((void *)a, (void *)b, (UINTN)n); }
```

在对应 `.inf` 的 `[Sources]` 段加入该文件名，重新 `build -a LOONGARCH64 -t GCC ...`。

**验证**：在 Loongnix Server 23.3（内核 6.6.52、gcc 12.3、EDK2 stable202608）上，未加 shim 时稳定报 `undefined reference to memset`；加入 shim 后 `Ventoy.efi` 与 `VtoyUtil.efi` 均构建成功，`file` 确认为 PE32+ executable (EFI application) LoongArch 64-bit。

**试过但无效的做法**：给 GCC 加 `-fno-tree-loop-distribute-patterns` 期望避免零初始化被改成 memset，在该环境未生效；因此以 shim 为准。

**本案例不适用的情形**：若链接错误指向你自己写的、确实用了 libc 其他函数的代码，那需要补的是对应库而不是这四个内存函数；先用 `nm` 列出全部未定义符号再判断。
