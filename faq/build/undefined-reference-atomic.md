---
id: faq/build/undefined-reference-atomic
type: faq
title: 编译报错 undefined reference to __atomic_load_8
platform: loongarch64
chip: 2K1000
os: Debian 12 loong64
kernel: "6.6"
world: new
verified_at: 2026-12-17
status: unverified
source: 官方文档
section: 编译构建
tags: [libatomic, 链接, 原子操作]
---

**问题**：在 loongarch64 上链接阶段报错：

```text
undefined reference to `__atomic_load_8'
```

**原因**：链接时没有连上 `libatomic`。编译器把代码里的宽宽度原子访问生成为对 `libatomic` 中 `__atomic_load_8` 的库调用，而不是内联展开。构建脚本默认未链接 `libatomic` 时就会出现这个错误——**这是链接参数缺失，不是架构不支持原子操作**。

**解法**：

```bash
# Autotools 项目
LDFLAGS="-latomic" ./configure
make LDFLAGS="-latomic"

# CMake 项目
# target_link_libraries(your_target atomic)
```

**验证**：本条目为格式示例，技术结论来自 GCC 与 binutils 对 libatomic 的约定，**尚未在真实板卡上复现**。复现后请将 `status` 改为 `verified`、`verified_at` 改为真实日期、`source` 改为实源记录。

**如果加 `-latomic` 后仍报错**：说明问题不在链接参数。先确认工具链新旧世界是否与系统一致，再检查是否混用了不同 ABI 的目标文件。
