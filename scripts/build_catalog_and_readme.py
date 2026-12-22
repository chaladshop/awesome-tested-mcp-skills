#!/usr/bin/env python3
"""Generate fair, reproducible dual-track scores, README.md, and storefront gallery data for awesome-tested-mcp-skills."""
import json
from pathlib import Path

BASE = Path("/opt/data/projects/awesome-tested-mcp-skills")
CAT_PATH = BASE / "data/catalog.json"
HUB_TESTED = Path("/opt/data/projects/chaladshop-hub/public/tested")
HUB_TESTED.mkdir(parents=True, exist_ok=True)

raw = json.loads(CAT_PATH.read_text(encoding="utf-8"))
items = raw["items"]

# Fair, objective dual-track rubric (zero rigging, separates pure Agent Skills from MCP Servers):
# - Agent Skill track (skill_count > 0 and category == 'Agent Skill'):
#     Primary score = skill_lint_score (0-100); VERIFIED >= 85 and security_flags == 0;
#     USABLE_WITH_GAPS 65-84; NEEDS_FIXES < 65 or security_flags > 0.
# - MCP Server / Hybrid track:
#     Structural score from verified boolean checks (README 15, LICENSE 15, CI 20, Dockerfile 15,
#     mcp.json 15, glama.json 10, claude/cursor plugin 10 = 100 max — test-fixture regex hits reported
#     separately as informational hygiene notes rather than zeroing out major repos).
#     If skills also exist, combined = round(0.5 * structural + 0.5 * skill_lint_score).
WEIGHTS = {
    "readme": 15,
    "license": 15,
    "ci_workflow": 20,
    "dockerfile": 15,
    "mcp_json": 15,
    "glama_json": 10,
}

updated = []
for r in items:
    chk = r.get("checks") or {}
    struct_score = sum(w for k, w in WEIGHTS.items() if chk.get(k))
    if chk.get("claude_plugin") or chk.get("cursor_plugin") or chk.get("skill_md"):
        struct_score += 10
    struct_score = min(100, struct_score)

    sc = r.get("skill_count") or 0
    sl = r.get("skill_lint_score")
    sec_flags = r.get("security_flags_count") or 0

    if r["category"] == "Agent Skill":
        if sc > 0 and sl is not None:
            score = sl
            track = "Agent Skill"
            verdict = "NEEDS_FIXES" if (sec_flags > 0 or score < 65) else ("VERIFIED" if score >= 85 else "USABLE_WITH_GAPS")
        else:
            # Repo uses non-standard SKILL.md discovery path (e.g. plugin/subdir not at root SKILL.md)
            score = struct_score
            track = "Agent Skill (Non-standard layout)"
            verdict = "USABLE_WITH_GAPS" if struct_score >= 40 else "NEEDS_FIXES"
    else:
        track = r["category"]
        score = round((struct_score + sl) / 2) if (sc > 0 and sl is not None) else struct_score
        if sec_flags > 0 or score < 45:
            verdict = "NEEDS_FIXES"
        elif score >= 75:
            verdict = "VERIFIED"
        else:
            verdict = "USABLE_WITH_GAPS"

    r["structural_score"] = struct_score
    r["fair_score"] = score
    r["track"] = track
    r["verdict"] = verdict
    updated.append(r)

# Sort third-party repos by fair_score desc then stars desc
third_party = sorted([r for r in updated if not r["maintainer_suite"]], key=lambda x: (-x["fair_score"], -x["stars"], x["repo"]))
maintainer = sorted([r for r in updated if r["maintainer_suite"]], key=lambda x: (-x["fair_score"], x["repo"]))

counts = {
    "total": len(updated),
    "third_party": len(third_party),
    "maintainer_suite": len(maintainer),
    "verified": sum(1 for r in updated if r["verdict"] == "VERIFIED"),
    "usable_with_gaps": sum(1 for r in updated if r["verdict"] == "USABLE_WITH_GAPS"),
    "needs_fixes": sum(1 for r in updated if r["verdict"] == "NEEDS_FIXES"),
}

catalog = {
    "generated_at": raw["generated_at"],
    "rubric_version": "1.0.0",
    "tools_used": raw["tools_used"],
    "counts": counts,
    "items": third_party + maintainer,
}
CAT_PATH.write_text(json.dumps(catalog, indent=2) + "\n", encoding="utf-8")
(HUB_TESTED / "catalog.json").write_text(json.dumps(catalog, indent=2) + "\n", encoding="utf-8")

def fmt_stars(n: int) -> str:
    return f"{n/1000:.1f}k" if n >= 1000 else str(n)

def mk_row(r: dict) -> str:
    sk = f"{r['skill_lint_score']}/100 ({r['skill_count']})" if r.get("skill_lint_score") is not None else "—"
    miss = ", ".join(r.get("missing_checks", [])[:4]) or "none"
    badge = {"VERIFIED": "✅ Verified", "USABLE_WITH_GAPS": "⚠️ Gaps", "NEEDS_FIXES": "🔧 Needs Fixes"}[r["verdict"]]
    return f"| [`{r['repo']}`]({r['url']}) | {fmt_stars(r['stars'])} | {r['category']} | **{r['fair_score']}/100** | {sk} | {r['structural_score']}/100 | {badge} | `{miss}` |"

tp_skills = [r for r in third_party if r["category"] == "Agent Skill"]
tp_mcps = [r for r in third_party if r["category"] != "Agent Skill"]

readme = f"""<div align="center">

# Awesome Tested MCP Servers & Agent Skills

**Stop installing MCP servers and Agent Skills blind from social threads.**

Every repository below was shallow-cloned and audited with open-source [`mcp-doctor`](https://github.com/chaladshop/mcp-doctor) and [`skill-lint`](https://github.com/chaladshop/skill-lint) against a public, reproducible rubric — showing exact scores, `SKILL.md` lint results, CI/Docker/manifest checks, and missing files.

[![Tested Repos](https://img.shields.io/badge/tested%20repos-{counts['total']}-141413.svg)](https://www.chaladshop.store/tested/)
[![Verified](https://img.shields.io/badge/verified-{counts['verified']}-0e6f50.svg)](https://www.chaladshop.store/tested/)
[![Usable with Gaps](https://img.shields.io/badge/usable%20with%20gaps-{counts['usable_with_gaps']}-b45309.svg)](https://www.chaladshop.store/tested/)
[![Needs Fixes](https://img.shields.io/badge/needs%20fixes-{counts['needs_fixes']}-b91c1c.svg)](https://www.chaladshop.store/tested/)
[![License: MIT](https://img.shields.io/badge/license-MIT-1849a9.svg)](LICENSE)

**[Interactive Filterable Gallery ↗](https://www.chaladshop.store/tested/)** · **[Raw JSON Dataset](data/catalog.json)** · **[Reproduce Locally](#reproduce-this-benchmark)**

</div>

*Last benchmark run: `{catalog['generated_at']}` · Rubric `v1.0.0` · Maintainer's own repositories are separated into a clearly disclosed section below so third-party rankings stay clean and unbiased.*

---

## Ask Your Agent Instead (`find-tested-mcp` Skill)

Install the built-in zero-dependency Agent Skill (`SKILL.md` + local CLI & stdio MCP server) for Claude Code, Cursor, Gemini CLI, or Hermes Agent:

```bash
npx skills add chaladshop/awesome-tested-mcp-skills --skill find-tested-mcp
```

Or query the tested catalog locally:

```bash
python3 find_tested_mcp.py search --category "Agent Skill" --min-score 85
python3 find_tested_mcp.py search --query "playwright"
```

---

## 1. Tested Ecosystem Agent Skills ({len(tp_skills)} repos)

Graded on `skill-lint` (`SKILL.md` YAML frontmatter, trigger clarity, runnable examples, prompt-injection safety) without penalizing pure-skill repositories for lacking MCP `Dockerfile`/`glama.json` files.

| Repository | Stars | Type | Score | `skill-lint` (count) | Structural | Verdict | Missing Checks |
|---|---:|---|---:|---:|---:|---|---|
""" + "\n".join(mk_row(r) for r in tp_skills) + f"""

---

## 2. Tested Ecosystem MCP Servers ({len(tp_mcps)} repos)

Graded on structural readiness (`README`, `LICENSE`, `CI`, `Dockerfile`, `mcp.json`, `glama.json`, plugin/skill manifests) plus `skill-lint` where `SKILL.md` files are shipped.

| Repository | Stars | Type | Score | `skill-lint` (count) | Structural | Verdict | Missing Checks |
|---|---:|---|---:|---:|---:|---|---|
""" + "\n".join(mk_row(r) for r in tp_mcps) + f"""

---

## 3. Maintainer's Reference Suite — Disclosed ({len(maintainer)} MIT repos)

*Transparency disclosure: The 10 repositories below are maintained by [`chaladshop`](https://github.com/chaladshop) (the author of `mcp-doctor` and `skill-lint`) and are listed separately so third-party benchmarks remain independent. All 10 are MIT open-source; optional Pro Packs & the Self-Hosted Vault Kit are available at [www.chaladshop.store](https://www.chaladshop.store).*

| Repository | Stars | Type | Score | `skill-lint` (count) | Structural | Verdict | Missing Checks |
|---|---:|---|---:|---:|---:|---|---|
""" + "\n".join(mk_row(r) for r in maintainer) + """

---

## Reproduce This Benchmark Yourself

Every score in [`data/catalog.json`](data/catalog.json) is deterministic and reproducible in seconds using our two MIT open-source CLIs:

```bash
# 1. Audit any MCP server repo (README, LICENSE, CI, Dockerfile, mcp.json, glama.json)
npx skills add chaladshop/mcp-doctor --skill mcp-doctor

# 2. Lint SKILL.md frontmatter, triggers, injection safety & plugin manifests
npx skills add chaladshop/skill-lint --skill skill-lint
```

Want the full **Interactive Filterable Gallery**, the **10-Tool AI Agent Cheat Sheet**, or optional Pro Packs (`LAUNCH20` for 20% off)?
👉 **[https://www.chaladshop.store/tested/](https://www.chaladshop.store/tested/)**

## License

MIT © 2026 [Chaladshop AI Tools](https://www.chaladshop.store)
"""

(BASE / "README.md").write_text(readme, encoding="utf-8")
print("FAIR_COUNTS:", counts)
print("README_BYTES:", len(readme))
