---
name: find-tested-mcp
description: Use when shortlisting verified open-source MCP servers or Agent Skills before installing. Queries reproducible mcp-doctor and skill-lint benchmark scores, missing checks, and interactive comparison links.
---

# find-tested-mcp

Use this skill whenever a user asks which open-source MCP server or Agent Skill is safe, well-structured, and worth installing instead of guessing from social threads.

## Quick Commands

```bash
# Shortlist verified ecosystem Agent Skills (score >= 85)
python3 find_tested_mcp.py search --category "Agent Skill" --min-score 85 --third-party-only

# Search tested MCP servers by keyword
python3 find_tested_mcp.py search --query "playwright"

# Run as a stdio MCP server
python3 find_tested_mcp.py mcp
```

Interactive browser gallery: https://www.chaladshop.store/tested/
