# LoongArch 知识库（面向 AI）

> 这不是一个给人看的 Wiki。这是一个**给 AI 读**的知识库。

每一条知识都是一个独立文件，带强约束元数据，可被检索、可被引用、可被 Agent 直接消费。
人类的阅读体验由 `kb.loongfans.cn` 提供，本仓库只保证一件事：**机器能准确取用**。

## 为什么不用普通 Wiki

普通文档站有三个结构性缺陷，会让 RAG 问答系统性出错：

| 缺陷 | 后果 |
|---|---|
| 长文靠上下文连贯，切片后语义断裂 | 检索命中了，但片段自己说不清 |
| 无版本/型号元数据 | 把 2K0300 的答案发给 3A6000 用户 |
| 无验证日期 | 半年前的错误答案永久有效 |

本仓库用三个约束解决：

1. **一条知识一个文件**，片段天然自足
2. **强制 front matter**，`chip` / `world` / `verified_at` 不可省
3. **CI 校验**，字段非法、命名不规范直接拦下

## 一条知识长什么样

```markdown
---
id: faq/build/undefined-reference-atomic
type: faq
title: 编译报错 undefined reference to __atomic_load_8
platform: loongarch64
chip: 2K1000
os: Debian 12 loong64
kernel: 6.6
world: new
verified_at: 2026-12-10
status: verified
source: 社区实测
---

**问题**：……

**原因**：……

**解法**：……

**验证**：……
```

字段定义见 [`schema/entry.schema.json`](schema/entry.schema.json)，模板见 [`_template/`](_template/)。

## 目录结构

```
faq/         一个具体问题的答案，100-300 字
guide/       有序操作步骤，300-800 字
case/        现象－原因－解法－验证 四段式，300-600 字
reference/   参数、寄存器、指令集手册速查，一行一条
schema/      front matter 的 JSON Schema
scripts/     CI 用脚本，本地也能跑
_template/   新建条目从这里复制
```

## 指令集手册

`reference/vector/` 收录官方指令集手册的结构化索引，当前覆盖 LoongArch Reference Manual Volume II-a: Vector Instruction Extensions **V1.11**（197 页，LSX 128 位 / LASX 256 位向量扩展）。

| 条目 | 内容 |
|---|---|
| `reference/vector/00-handbook-index` | 手册版本、结构地图（编程模型 + 八类指令 + 附录 A/B）、查询路径 |
| `reference/vector/01-programming-model` | v/x/f 寄存器重叠与未定义规则、元素类型记号、FCSR、小端、原子性 |
| `reference/vector/02` 到 `09` | 八个指令大类的族清单与原文页码，共 77 个指令族 |
| `reference/vector/intrinsics-*` | GCC 12.3 的 `__lsx_` / `__lasx_x` C 内建函数速查（总览 + 整数/位运算/浮点/访存四类），417 个函数名逐条编译验证 |

**instructions 与 intrinsics 的分工**：`02`～`09` 是指令助记符与页码（回原文查语义），`intrinsics-*` 是写 C 代码时用的函数名（按操作查函数）。两者通过指令族名对应，例如 `__lsx_vadd_b` ↔ 手册 `VADD.B`（1.2.1.1）。

**这里不放语法表。** PDF 双栏排版会让自动抽取把指令名和操作数串错行，而知识库里一条错误的语法比没有更糟。分类条目只给“族名 + 页码”——族名足以判断有没有你要的指令（含 `[X]`、`{B/H/W/D/Q}`、`[U]` 等记号的含义），其余回原文查证。

## 给 AI 用

| 入口 | 用途 |
|---|---|
| [`llms.txt`](llms.txt) | 站点/仓库的 AI 入口索引 |
| `kb-index.json`（由 CI 生成） | 轻量元数据库，支持先过滤再检索 |
| MCP server（建设中） | 让编码 Agent 实时查询 |

想了解怎么接入，直接读 [`llms.txt`](llms.txt)。

## 本地校验

```bash
pip install pyyaml
python scripts/validate_kb.py     # 校验所有条目
python scripts/build_index.py     # 生成 kb-index.json / chunks.jsonl
```

## 贡献

见 [`CONTRIBUTING.md`](CONTRIBUTING.md)。
**一条真实的、复现过的、写明验证日期的知识，比十篇长文有价值。**

## 许可

内容采用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)，代码采用 MIT。
