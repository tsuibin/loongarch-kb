#!/usr/bin/env python3
"""从条目生成 kb-index.json 与 chunks.jsonl。

kb-index.json   全部条目的元数据（轻量数据库，供过滤）
chunks.jsonl    可直接入向量库的片段（带标题路径，提升召回）

检索时建议的过滤条件：status == "verified" 且 stale == false
"""
from __future__ import annotations

import json
from datetime import date, datetime
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONTENT_DIRS = ("faq", "guide", "case", "reference")
OUT_INDEX = ROOT / "kb-index.json"
OUT_CHUNKS = ROOT / "chunks.jsonl"

TYPE_LABEL = {
    "faq": "常见问题",
    "guide": "操作指南",
    "case": "案例",
    "reference": "参考",
}

STALE_DAYS = 180
RAW_BASE = "https://raw.githubusercontent.com/tsuibin/loongarch-kb/main/"


def split_front_matter(text: str):
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError("缺少 front matter")
    return (yaml.safe_load(parts[1]) or {}), parts[2].strip()


def is_stale(verified_at) -> bool:
    try:
        d = datetime.strptime(str(verified_at), "%Y-%m-%d").date()
    except (TypeError, ValueError):
        return True
    return (date.today() - d).days > STALE_DAYS


def main() -> None:
    entries: list[dict] = []
    chunks: list[dict] = []

    for d in CONTENT_DIRS:
        for path in sorted((ROOT / d).rglob("*.md")):
            if path.name.startswith("_"):
                continue
            rel = path.relative_to(ROOT).as_posix()
            fm, body = split_front_matter(path.read_text(encoding="utf-8"))

            entry_id = fm.get("id") or rel[:-3]
            section = fm.get("section") or TYPE_LABEL.get(str(fm.get("type", "")), "")

            meta = {
                "type": fm.get("type"),
                "platform": fm.get("platform"),
                "chip": fm.get("chip"),
                "os": fm.get("os"),
                # 强转字符串：YAML 会把 6.6 解析成浮点数
                "kernel": str(fm.get("kernel") or ""),
                "world": fm.get("world"),
                "status": fm.get("status"),
                "source": fm.get("source"),
                "verified_at": str(fm.get("verified_at") or ""),
                "stale": is_stale(fm.get("verified_at")),
            }

            entries.append(
                {
                    "id": entry_id,
                    "title": fm.get("title"),
                    "section": section,
                    "path": rel,
                    "raw_url": RAW_BASE + rel,
                    **meta,
                }
            )

            # 片段头部重复标题路径，是提升召回精度最廉价的手段
            header = f"{section} > {fm.get('title')}" if section else str(fm.get("title"))
            chunks.append(
                {
                    "id": entry_id,
                    "text": f"{header}\n\n{body}",
                    "meta": meta,
                }
            )

    OUT_INDEX.write_text(
        json.dumps(entries, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    with OUT_CHUNKS.open("w", encoding="utf-8") as fh:
        for c in chunks:
            fh.write(json.dumps(c, ensure_ascii=False) + "\n")

    verified = sum(1 for e in entries if e["status"] == "verified" and not e["stale"])
    print(f"条目 {len(entries)} 条，片段 {len(chunks)} 条，其中可直接检索（verified 且未过期）{verified} 条")
    print(f"  -> {OUT_INDEX.relative_to(ROOT)}")
    print(f"  -> {OUT_CHUNKS.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
