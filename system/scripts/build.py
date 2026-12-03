#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""机械派生脚本：从 knowledge-units.json 派生统计、索引与图谱数据。
边界：只做机械汇总/校验/去重，不判类型、不判关系方向、不改语义内容。
"""
import json, os, sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "knowledge-units.json")


def load():
    with open(DATA, encoding="utf-8") as f:
        return json.load(f)


def derive(d):
    nodes = d["nodes"]
    links = d["links"]
    ids = {n["id"] for n in nodes}
    src_ids = {s["id"] for s in d["sources"]}

    # 关系端点校验（机械）
    bad = []
    for l in links:
        if l["source"] not in ids or l["target"] not in ids:
            bad.append(l)
    # 来源绑定校验
    bad_src = [n["id"] for n in nodes if n.get("src") and n["src"] not in src_ids]

    by_type = dict(Counter(n["type"] for n in nodes))
    by_evidence = dict(Counter(n["evidence"] for n in nodes))
    by_confidence = dict(Counter(n["confidence"] for n in nodes))
    years = [n["year"] for n in nodes if isinstance(n.get("year"), int)]
    deg = Counter()
    for l in links:
        deg[l["source"]] += 1
        deg[l["target"]] += 1

    st = d["structure"]
    topic_kus = set()
    for t in st["topics"]:
        topic_kus.update(t["kus"])
    theme_topics = set()
    for h in st["themes"]:
        theme_topics.update(h["topics"])
    domain_themes = set()
    for dm in st["domains"]:
        domain_themes.update(dm["themes"])

    stats = {
        "total_nodes": len(nodes),
        "total_links": len(links),
        "sources": len(d["sources"]),
        "by_type": by_type,
        "by_evidence": by_evidence,
        "by_confidence": by_confidence,
        "year_min": min(years) if years else None,
        "year_max": max(years) if years else None,
        "top_degree": deg.most_common(12),
        "structure": {
            "domains": len(st["domains"]),
            "dimensions": len(st["dimensions"]),
            "themes": len(st["themes"]),
            "topics": len(st["topics"]),
            "kus_in_topics": len(topic_kus),
            "topics_in_themes": len(theme_topics),
            "themes_in_domains": len(domain_themes),
        },
        "validation": {
            "bad_links": len(bad),
            "bad_source_bindings": len(bad_src),
        },
    }
    return stats, bad, bad_src


def main():
    d = load()
    stats, bad, bad_src = derive(d)
    # 生成图谱用的紧凑数据（供前端直接读取）
    graph = {
        "meta": d["meta"],
        "typeMeta": d["typeMeta"],
        "sources": d["sources"],
        "nodes": d["nodes"],
        "links": d["links"],
        "structure": d["structure"],
        "stats": stats,
    }
    out = os.path.join(ROOT, "data", "graph.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(graph, f, ensure_ascii=False, indent=1)

    print(json.dumps(stats, ensure_ascii=False, indent=2))
    if bad:
        print("⚠ 无效关系端点:", bad, file=sys.stderr)
    if bad_src:
        print("⚠ 无效来源绑定:", bad_src, file=sys.stderr)
    print(f"\n派生完成 -> {out}")
    return 0 if not bad and not bad_src else 1


if __name__ == "__main__":
    sys.exit(main())
