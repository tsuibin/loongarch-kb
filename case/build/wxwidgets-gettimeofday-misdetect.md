---
id: case/build/wxwidgets-gettimeofday-misdetect
type: case
title: wxWidgets 编译报 wxGetTimeOfDay 未声明
platform: loongarch64
chip: all
os: "Loongnix Server 23.3"
kernel: "6.6"
world: new
verified_at: 2026-12-17
status: verified
source: 社区实测
section: 编译构建
tags: [wxWidgets, configure, sysroot, gettimeofday]
---

**现象**：编译 wxWidgets 3.2.8 到 `src/unix/threadpsx.cpp` 时报错：

```text
error: 'wxGetTimeOfDay' was not declared in this scope; did you mean 'gettimeofday'?
```

**排查顺序**：

1. 看构建目录 `config.log`：`grep gettimeofday config.log` 显示 `ac_cv_func_gettimeofday=no`。
2. 看生成的 `lib/wx/include/.../wx/setup.h`：对应行是 `/* #undef HAVE_GETTIMEOFDAY */`。
3. 手工编译一个调用 `gettimeofday()` 的最小 C 程序，确认能编译链接成功——说明函数本身可用。
4. 结论：configure 的特性检测在 sysroot/交叉环境下链接测试失败，误判为不支持，导致 `setup.h` 没定义 `HAVE_GETTIMEOFDAY`，而 `wx/time.h` 只有在定义了该宏时才把 `wxGetTimeOfDay` 映射成 `gettimeofday`。

**根因**：configure 的 `AC_CHECK_FUNCS(gettimeofday)` 链接测试在 sysroot 环境下失败（缺库路径或测试程序链接选项不足），产生假阴性；这是环境导致的误判，不是 loongarch64 缺少 gettimeofday。

**解法**：在生成的 `setup.h` 里手工打开该宏，然后增量编译：

```bash
SETUP=<builddir>/lib/wx/include/*/wx/setup.h
sed -i 's|/\* #undef HAVE_GETTIMEOFDAY \*/|#define HAVE_GETTIMEOFDAY 1|' "$SETUP"
make -j4
```

注意：若重新运行 configure，该修改会被覆盖，需要重新打。

**验证**：在 Loongnix Server 23.3（内核 6.6.52、gcc 12.3、wxWidgets 3.2.8）上，未打补丁时稳定在该文件报错；打补丁后越过该错误，继续编译其余目标无同类报错，最终 wxWidgets 全部 42 个动态库编译并安装成功。

**本案例不适用的情形**：若 `config.log` 显示 `ac_cv_func_gettimeofday=yes`、`setup.h` 已定义该宏，则报错另有原因（例如头文件包含顺序），不要用本条目的手法。
