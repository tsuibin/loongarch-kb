---
id: faq/build/configure-unknown-host-loongarch64
type: faq
title: configure 不识别 loongarch64 主机
platform: loongarch64
chip: all
os: Debian 12 loong64
kernel: "6.6"
world: new
verified_at: 2026-12-17
status: unverified
source: 官方文档
section: 编译构建
tags: [autoconf, config.guess, 交叉编译]
---

**问题**：跑 `./configure` 时报：

```text
checking host system type... Invalid configuration `loongarch64-unknown-linux-gnu':
  machine `loongarch64' not recognized
```

**原因**：项目自带的 `config.guess` / `config.sub` 版本过旧，不认识 `loongarch64` 这个主机三元组。上游 GNU config 是在 2021 年才加入 LoongArch 支持的，所以很多 2021 年前冻结构建脚本的项目都会中招。

**解法**（三选一，从上到下优先）：

```bash
# 1. 重新生成构建脚本（推荐，需要较新的 autoconf/automake）
autoreconf -fi

# 2. 直接拿系统里的新版覆盖
cp /usr/share/misc/config.guess .
cp /usr/share/misc/config.sub .

# 3. 显式告诉 configure 主机类型
./configure --build=loongarch64-unknown-linux-gnu
```

**验证**：本条目为格式示例，技术结论来自 GNU config 对 LoongArch 的支持时间线，**尚未在真实项目上逐个路径复现**。复现后请改为 `verified`。

**不要做**：把 `loongarch64` 手动改成 `aarch64` 或 `x86_64` 蒙过去。这样能过 configure，但生成的 Makefile 会带上错误的架构判断，后面会在内联汇编、原子操作、字节序假设上出问题，排查成本远高于现在。
