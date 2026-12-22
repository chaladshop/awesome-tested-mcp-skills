#!/usr/bin/env python3
"""Tests for find-tested-mcp CLI, catalog integrity, and stdio MCP server."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT))
import find_tested_mcp as fm


def test_catalog_and_search():
    cat = fm.load_catalog()
    assert cat["counts"]["total"] >= 30
    r = fm.search_catalog(category="Agent Skill", min_score=85, include_maintainer=False)
    assert r["ok"] and r["matched"] >= 5
    r2 = fm.search_catalog(query="exa")
    assert r2["matched"] >= 1 and any("exa" in x["repo"].lower() for x in r2["results"])


def test_stdio_mcp():
    msgs = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
        {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "find_tested_mcp", "arguments": {"min_score": 80, "limit": 5}}},
    ]
    p = subprocess.run(
        [sys.executable, str(ROOT / "find_tested_mcp.py"), "mcp"],
        input="\n".join(json.dumps(m) for m in msgs) + "\n",
        capture_output=True, text=True, timeout=15,
    )
    assert p.returncode == 0, p.stderr
    lines = [json.loads(l) for l in p.stdout.strip().splitlines()]
    assert len(lines) == 3
    payload = json.loads(lines[2]["result"]["content"][0]["text"])
    assert payload["ok"] and len(payload["results"]) == 5


if __name__ == "__main__":
    test_catalog_and_search()
    test_stdio_mcp()
    print("FIND_TESTED_MCP_TESTS_PASSED")
