---
id: guide/tooling/vscode-extension-test-loongarch64
type: guide
title: 在 loongarch64 上测试 VSCode 插件（code-oss + Xvfb）
platform: loongarch64
chip: all
os: "Loongnix Server 23.3"
kernel: "6.6"
world: new
verified_at: 2026-12-17
status: verified
source: 社区实测
section: 开发环境
tags: [VSCode, code-oss, Xvfb, 插件测试, loongarch64]
---

**适用场景**：需要在龙架构机器上验证一个 VSCode 插件能否安装、加载、激活（纯 JS 插件通常架构无关，但要在真实 loongarch64 的 VSCode 宿主上确认）。

## 1. 获取 loongarch64 的 VSCode 宿主

龙芯开源社区提供 code-oss / vscodium 的 loongarch64 构建：
- 下载页：`https://www.loongnix.cn/zh/applications/code`
- code-oss 1.100.3（2025-10-21）tar.gz：
  `https://ftp.loongnix.cn/electron/code/code-oss-v1.100.3/VSCode-linux-loong64-1.100.3.tar.gz`（约 187MB）

下完用官方 `.sha256` 校验：

```bash
sha256sum VSCode-linux-loong64-1.100.3.tar.gz   # 与 .sha256 文件比对
tar xzf VSCode-linux-loong64-1.100.3.tar.gz
./VSCode-linux-loong64/bin/code-oss --version   # 应输出 1.100.3 / loong64
```

`code-oss` 是原生 LoongArch ELF；`ldd` 可能显示 GLIBC 版本告警，但 Electron 用自带 loader，CLI 实际可正常运行，不必被 ldd 误导。

## 2. 装 Xvfb 提供显示

code-oss 是 Electron GUI，没有 `--headless` 选项，必须有 DISPLAY。非 root 用 `dnf download` + `rpm2cpio` 解包 Xvfb：

```bash
dnf download --destdir . xorg-x11-server-Xvfb
rpm2cpio xorg-x11-server-Xvfb-*.rpm | cpio -idm
./usr/bin/Xvfb :99 -screen 0 1280x1024x24 &
export DISPLAY=:99
```

## 3. 安装并验证插件

```bash
code-oss --extensions-dir=./test-extensions --install-extension xxx.vsix
code-oss --extensions-dir=./test-extensions --list-extensions --show-versions
# 应列出 publisher.name@version
```

## 4. 验证激活（无需人工点击）

用带最小项目文件的测试工作区启动，然后查日志：

```bash
DISPLAY=:99 code-oss --extensions-dir=./test-extensions \
  --user-data-dir=./test-userdata --no-sandbox --disable-gpu ./test-workspace &
# 等待数秒后
grep -i '<插件名>' <userdata>/logs/*/window1/views.log
grep -iE 'error|failed' <userdata>/logs/*/window1/exthost/
```

- `views.log` 出现插件注册的 view id（如 `Added views:xxx.menu ...`）即证明扩展已激活。
- `exthost.log` 里 `_doActivateExtension` 与"无插件相关错误"进一步确认。

注意：后台启动 code-oss 时，命令行参数要用 `--key=value` 形式（`--extensions-dir=...`），否则值会被当成路径参数。

## 5. 纯 JS 插件的核心逻辑可脱离 VSCode 测

多数插件的 parser/util 编译产物（`out/*.js`）不 `require("vscode")`，可直接用 node 单元测试：

```js
const P = require('./test-extensions/<publisher>.<name>-<ver>/out/orgParser.js');
// 直接调 P.parseMenuOrg(...) 等
```

这是最快验证核心功能的方式，不依赖 GUI。

## 验证实例

2026-12-17 在 Loongnix Server 23.3（loongarch64，内核 6.6.52）上用本流程测试 `loongson.projmenu` v1.0.1：code-oss 1.100.3 校验一致、CLI 安装成功（`loongson.projmenu@1.0.1`）、解析器 20/20 测试通过、GUI 中 `views.log` 出现 `projmenu.menu/files/history` 三个视图注册且无错误。

**不适用**：含原生 `.node`/`.so` 二进制的插件仍需针对 loongarch64 重新编译，本流程只验证架构无关的 JS 插件。
