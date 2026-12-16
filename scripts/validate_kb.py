#!/usr/bin/env python3
"""校验知识库条目的 front matter、命名与自足性基本规则。

用法：
    python scripts/validate_kb.py              # 校验全部
    python scripts/validate_kb.py faq/a.md     # 校验单个文件
退出码：0 通过，1 有错误
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "schema" / "entry.schema.json"
CONTENT_DIRS = ("faq", "guide", "case", "reference")

SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

# 正文里不允许出现的、依赖上下文的表述
CONTEXT_DEPS = ("如上所述", "参考上文", "见上文", "上一节", "前面提到")


def load_schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def split_front_matter(text: str):
    """返回 (front_matter_dict | None, body)。"""
    if not text.startswith("---"):
        return None, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None, text
    try:
        data = yaml.safe_load(parts[1]) or {}
    except yaml.YAMLError as exc:
        raise ValueError(f"YAML 解析失败: {exc}") from exc
    return data, parts[2]


def validate_file(path: Path, schema: dict) -> list[str]:
    errs: list[str] = []
    rel = path.relative_to(ROOT).as_posix()
    expected_id = rel[:-3] if rel.endswith(".md") else rel

    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return [f"{rel}: 不是 UTF-8 编码"]

    try:
        fm, body = split_front_matter(text)
    except ValueError as exc:
        return [f"{rel}: {exc}"]

    if fm is None:
        return [f"{rel}: 缺少 YAML front matter（文件必须以 --- 开头）"]

    props = schema["properties"]
    for field in schema["required"]:
        if field not in fm or fm[field] in (None, ""):
            errs.append(f"{rel}: 缺少必填字段 {field}")

    for field, spec in props.items():
        if field not in fm or fm[field] is None:
            continue
        allowed = spec.get("enum")
        if allowed and fm[field] not in allowed:
            errs.append(f"{rel}: {field}={fm[field]!r} 不在允许值 {allowed} 中")

    # YAML 会把 6.6 解析成 float，不强制字符串的话索引里就不是 6.6 而是 6.6:number
    for text_field in ("kernel", "chip", "os", "source", "section"):
        value = fm.get(text_field)
        if value is not None and not isinstance(value, str):
            errs.append(
                f"{rel}: {text_field}={value!r} 被 YAML 解析成了 {type(value).__name__}，请加引号写成字符串"
            )

    title = fm.get("title")
    if title:
        n = len(str(title))
        if n < 4 or n > 80:
            errs.append(f"{rel}: title 长度 {n}，要求 4-80")

    verified = fm.get("verified_at")
    if verified and not DATE.match(str(verified)):
        errs.append(f"{rel}: verified_at 必须是 YYYY-MM-DD，当前 {verified!r}")

    if fm.get("id") and fm["id"] != expected_id:
        errs.append(f"{rel}: id={fm['id']!r} 与路径不一致，应为 {expected_id!r}")

    if not SLUG.match(path.stem):
        errs.append(f"{rel}: 文件名 {path.stem!r} 不是合法英文 slug（小写字母数字与连字符）")

    for word in CONTEXT_DEPS:
        if word in body:
            errs.append(f"{rel}: 正文出现依赖上下文的表述“{word}”，请改写为自足表述")

    if not body.strip():
        errs.append(f"{rel}: 正文为空")

    return errs


def main(argv: list[str]) -> int:
    schema = load_schema()
    if len(argv) > 1:
        targets = [Path(a) if Path(a).is_absolute() else ROOT / a for a in argv[1:]]
    else:
        targets = []
        for d in CONTENT_DIRS:
            targets.extend(sorted((ROOT / d).rglob("*.md")))

    targets = [t for t in targets if t.suffix == ".md" and not t.name.startswith("_")]

    if not targets:
        print("没有找到待校验的条目。")
        return 0

    errors: list[str] = []
    for path in targets:
        if not path.exists():
            errors.append(f"{path}: 文件不存在")
            continue
        errors.extend(validate_file(path, schema))

    if errors:
        print(f"校验失败，共 {len(errors)} 个问题：")
        for e in errors:
            print("  x", e)
        return 1

    print(f"OK: {len(targets)} 个条目全部通过")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
