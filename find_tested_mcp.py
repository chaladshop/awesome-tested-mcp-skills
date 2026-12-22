#!/usr/bin/env python3
"""find-tested-mcp: Zero-dependency CLI & stdio MCP server to query the awesome-tested-mcp-skills benchmark catalog."""
import argparse
import json
import sys
from pathlib import Path
from typing import Any

CATALOG_PATH = Path(__file__).parent / "data" / "catalog.json"


def load_catalog() -> dict[str, Any]:
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def search_catalog(query: str = "", category: str = "", verdict: str = "", min_score: int = 0, include_maintainer: bool = True, limit: int = 10) -> dict[str, Any]:
    cat = load_catalog()
    q = (query or "").strip().lower()
    c_f = (category or "").strip().lower()
    v_f = (verdict or "").strip().upper()
    hits = []
    for it in cat.get("items", []):
        if not include_maintainer and it.get("maintainer_suite"):
            continue
        if int(it.get("fair_score", 0)) < int(min_score):
            continue
        if c_f and c_f not in (it.get("category", "") + " " + it.get("track", "")).lower():
            continue
        if v_f and it.get("verdict", "").upper() != v_f:
            continue
        if q:
            hay = f"{it.get('repo','')} {it.get('summary','')} {it.get('category','')}".lower()
            if q not in hay:
                continue
        hits.append({
            "repo": it["repo"],
            "url": it["url"],
            "stars": it["stars"],
            "category": it["category"],
            "score": it["fair_score"],
            "verdict": it["verdict"],
            "skill_lint_score": it["skill_lint_score"],
            "structural_score": it["structural_score"],
            "missing_checks": it["missing_checks"],
            "maintainer_suite": it["maintainer_suite"],
            "summary": it["summary"],
        })
    return {
        "ok": True,
        "generated_at": cat.get("generated_at"),
        "gallery_url": "https://www.chaladshop.store/tested/",
        "matched": len(hits),
        "results": hits[: max(1, min(50, int(limit)))],
    }


TOOLS = [
    {
        "name": "find_tested_mcp",
        "description": "Search the reproducible awesome-tested-mcp-skills benchmark catalog of audited MCP servers and Agent Skills.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Keyword to match repo name or summary (e.g. playwright, design, stripe, vault)"},
                "category": {"type": "string", "description": "Filter by 'Agent Skill', 'MCP Server', or 'MCP + Skill'"},
                "verdict": {"type": "string", "description": "Filter by VERIFIED, USABLE_WITH_GAPS, or NEEDS_FIXES"},
                "min_score": {"type": "integer", "description": "Minimum benchmark score (0-100)"},
                "limit": {"type": "integer", "description": "Max results (default 10)"},
            },
        },
    }
]


def serve_mcp() -> int:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except Exception:
            continue
        rid = req.get("id")
        method = req.get("method", "")
        params = req.get("params") or {}
        if method == "initialize":
            resp = {
                "jsonrpc": "2.0", "id": rid,
                "result": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {"tools": {}},
                    "serverInfo": {"name": "find-tested-mcp", "version": "1.0.0"},
                },
            }
        elif method == "tools/list":
            resp = {"jsonrpc": "2.0", "id": rid, "result": {"tools": TOOLS}}
        elif method == "tools/call":
            args = params.get("arguments") or {}
            out = search_catalog(
                query=args.get("query", ""),
                category=args.get("category", ""),
                verdict=args.get("verdict", ""),
                min_score=int(args.get("min_score", 0) or 0),
                limit=int(args.get("limit", 10) or 10),
            )
            resp = {"jsonrpc": "2.0", "id": rid, "result": {"content": [{"type": "text", "text": json.dumps(out, ensure_ascii=False)}]}}
        elif rid is None:
            continue
        else:
            resp = {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": f"Method not found: {method}"}}
        sys.stdout.write(json.dumps(resp) + "\n")
        sys.stdout.flush()
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="find-tested-mcp")
    sub = ap.add_subparsers(dest="cmd", required=True)
    ps = sub.add_parser("search", help="Query tested MCP servers & Agent Skills")
    ps.add_argument("--query", default="")
    ps.add_argument("--category", default="")
    ps.add_argument("--verdict", default="")
    ps.add_argument("--min-score", type=int, default=0)
    ps.add_argument("--third-party-only", action="store_true")
    ps.add_argument("--limit", type=int, default=10)
    sub.add_parser("mcp", help="Run stdio MCP server")
    args = ap.parse_args(argv)
    if args.cmd == "search":
        res = search_catalog(
            query=args.query, category=args.category, verdict=args.verdict,
            min_score=args.min_score, include_maintainer=not args.third_party_only, limit=args.limit,
        )
        print(json.dumps(res, indent=2))
    elif args.cmd == "mcp":
        return serve_mcp()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
