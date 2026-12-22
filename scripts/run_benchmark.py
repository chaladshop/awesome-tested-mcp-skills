#!/usr/bin/env python3
"""Reproducible benchmark runner for awesome-tested-mcp-skills using real mcp-doctor & skill-lint."""
import concurrent.futures
import datetime
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

OUT_DIR = Path("/opt/data/projects/awesome-tested-mcp-skills")
SKILL_LINT = "/opt/data/projects/skill-lint/skill_lint.py"
MCP_DOCTOR = "/opt/data/projects/mcp-doctor/mcp_doctor.py"
PY = "/opt/hermes/.venv/bin/python3"
GH = "/opt/data/.npm-global/bin/gh"
GH_ENV = {"HOME": "/opt/data/home", "PATH": "/opt/data/.npm-global/bin:/usr/bin:/bin"}

# (owner/repo, category, role_note)
TARGETS = [
    # Major Official & Ecosystem MCP Servers
    ("modelcontextprotocol/servers", "MCP Server", "Official MCP reference servers"),
    ("github/github-mcp-server", "MCP Server", "Official GitHub MCP server"),
    ("microsoft/playwright-mcp", "MCP Server", "Official Playwright browser MCP"),
    ("upstash/context7", "MCP Server", "Up-to-date docs MCP server"),
    ("cloudflare/mcp-server-cloudflare", "MCP Server", "Official Cloudflare Workers/D1 MCP"),
    ("supabase-community/supabase-mcp", "MCP Server", "Supabase database & auth MCP"),
    ("stripe/agent-toolkit", "MCP Server", "Official Stripe agent & MCP toolkit"),
    ("GLips/Figma-Context-MCP", "MCP Server", "Figma layout context MCP server"),
    ("ChromeDevTools/chrome-devtools-mcp", "MCP Server", "Chrome DevTools browser MCP"),
    ("firecrawl/firecrawl-mcp-server", "MCP Server", "Firecrawl web scraping MCP"),
    ("tavily-ai/tavily-mcp", "MCP Server", "Tavily web search MCP server"),
    ("exa-labs/exa-mcp-server", "MCP Server", "Exa neural search MCP server"),
    ("redis/mcp-redis", "MCP Server", "Official Redis MCP server"),
    ("oraios/serena", "MCP Server", "Semantic coding agent MCP toolkit"),
    # Popular Open-Source Agent Skills
    ("anthropics/skills", "Agent Skill", "Official Anthropic Agent Skills"),
    ("vercel-labs/agent-skills", "Agent Skill", "Vercel React & web design skills"),
    ("obra/superpowers", "Agent Skill", "TDD, planning & debugging skills"),
    ("pbakaus/impeccable", "Agent Skill", "Frontend design craft skills"),
    ("Leonxlnx/taste-skill", "Agent Skill", "Art-directed frontend design skill"),
    ("emilkowalski/skills", "Agent Skill", "Design engineering & motion skills"),
    ("jakubkrehel/skills", "Agent Skill", "UI, typography, color & layout skills"),
    ("komako-workshop/awesome-tested-design-skills", "Agent Skill", "Tested design skills advisor"),
    ("Dammyjay93/interface-design", "Agent Skill", "Dashboard & admin UI design skill"),
    ("ibelick/ui-skills", "Agent Skill", "Modern React/HTML UI skills"),
    # Chaladshop MIT Open-Core Suite (transparently flagged as maintainer_suite=True)
    ("chaladshop/agent-vault-kit", "MCP + Skill", "Offline 2FA TOTP, PBKDF2 & cookie MCP (maintainer suite)"),
    ("chaladshop/reelpack", "MCP + Skill", "Deterministic FFmpeg video packager MCP (maintainer suite)"),
    ("chaladshop/llm-budget-guard", "MCP + Skill", "Fail-closed LLM spend cap CLI/MCP (maintainer suite)"),
    ("chaladshop/hookbench", "MCP + Skill", "0-3s viral video hook benchmarker (maintainer suite)"),
    ("chaladshop/mcp-doctor", "MCP + Skill", "stdio MCP latency & repo auditor (maintainer suite)"),
    ("chaladshop/prompt-diff", "MCP + Skill", "Prompt regression & token cost diff (maintainer suite)"),
    ("chaladshop/llms-txt-gen", "MCP + Skill", "llms.txt generator & AEO auditor (maintainer suite)"),
    ("chaladshop/skill-lint", "MCP + Skill", "SKILL.md & plugin manifest linter (maintainer suite)"),
    ("chaladshop/context-diet", "MCP + Skill", "Repo token-bloat & ignore generator (maintainer suite)"),
    ("chaladshop/webhook-replay", "MCP + Skill", "Local Stripe/GitHub HMAC webhook replay (maintainer suite)"),
]


def audit_one(entry):
    full_name, category, summary = entry
    tmp = Path(tempfile.mkdtemp(prefix="mcpb_"))
    repo_dir = tmp / full_name.replace("/", "__")
    try:
        # 1. Fetch live GitHub metadata
        meta = {}
        try:
            out = subprocess.check_output([GH, "api", f"repos/{full_name}"], env=GH_ENV, text=True, timeout=15)
            meta = json.loads(out)
        except Exception:
            pass

        # 2. Shallow clone
        cl = subprocess.run(
            ["git", "clone", "--depth", "1", "--quiet", f"https://github.com/{full_name}.git", str(repo_dir)],
            capture_output=True, text=True, timeout=45,
        )
        if cl.returncode != 0:
            return {"repo": full_name, "error": f"clone_failed: {cl.stderr.strip()[:120]}"}

        commit_sha = subprocess.check_output(["git", "-C", str(repo_dir), "rev-parse", "--short", "HEAD"], text=True).strip()

        # 3. Run real mcp-doctor audit-repo
        md_raw = subprocess.run([PY, MCP_DOCTOR, "audit-repo", str(repo_dir)], capture_output=True, text=True, timeout=30)
        md = json.loads(md_raw.stdout) if md_raw.stdout.strip().startswith("{") else {}

        # 4. Run real skill-lint repo
        sl_raw = subprocess.run([PY, SKILL_LINT, "repo", str(repo_dir)], capture_output=True, text=True, timeout=30)
        sl = json.loads(sl_raw.stdout) if sl_raw.stdout.strip().startswith("{") else {}

        mcp_score = int(md.get("readiness_score", 0))
        skill_count = int(sl.get("skill_count", 0))
        skill_score = int(sl.get("avg_score", 0)) if skill_count > 0 else None
        secret_leaks = md.get("secret_leaks") or []
        sec_flags = []
        warn_count = 0
        for s in (sl.get("skills") or []):
            sec_flags.extend(s.get("security_flags") or [])
            warn_count += len(s.get("warnings") or [])

        # Objective combined score: average both when skills exist, else mcp_score
        if skill_score is not None:
            combined = round((mcp_score + skill_score) / 2)
        else:
            combined = mcp_score

        if secret_leaks or sec_flags or combined < 45:
            verdict = "NEEDS_FIXES"
        elif combined >= 75:
            verdict = "VERIFIED"
        else:
            verdict = "USABLE_WITH_GAPS"

        return {
            "repo": full_name,
            "url": f"https://github.com/{full_name}",
            "category": category,
            "summary": summary,
            "maintainer_suite": full_name.startswith("chaladshop/"),
            "stars": int(meta.get("stargazers_count", 0)),
            "license": ((meta.get("license") or {}).get("spdx_id") or "Unknown"),
            "commit": commit_sha,
            "mcp_readiness_score": mcp_score,
            "glama_ready": bool(md.get("glama_ready", False)),
            "skill_count": skill_count,
            "skill_lint_score": skill_score,
            "combined_score": combined,
            "verdict": verdict,
            "missing_checks": md.get("missing") or [],
            "secret_leaks_count": len(secret_leaks),
            "security_flags_count": len(sec_flags),
            "skill_warnings_count": warn_count,
            "checks": md.get("checks") or {},
        }
    except Exception as e:
        return {"repo": full_name, "error": str(e)[:160]}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "data").mkdir(parents=True, exist_ok=True)
    rows = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for res in ex.map(audit_one, TARGETS):
            if res.get("error"):
                print("SKIP_ERR:", res["repo"], res["error"])
            else:
                print(f"TESTED: {res['repo']:45s} | ★{res['stars']:6d} | MCP={res['mcp_readiness_score']:3d} | SKILL={str(res['skill_lint_score']):>4s} ({res['skill_count']:2d}) | COMB={res['combined_score']:3d} | {res['verdict']}")
                rows.append(res)

    rows.sort(key=lambda r: (-r["combined_score"], -r["stars"], r["repo"]))
    counts = {
        "total": len(rows),
        "verified": sum(1 for r in rows if r["verdict"] == "VERIFIED"),
        "usable_with_gaps": sum(1 for r in rows if r["verdict"] == "USABLE_WITH_GAPS"),
        "needs_fixes": sum(1 for r in rows if r["verdict"] == "NEEDS_FIXES"),
    }
    catalog = {
        "generated_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "tools_used": {
            "mcp_doctor": "https://github.com/chaladshop/mcp-doctor",
            "skill_lint": "https://github.com/chaladshop/skill-lint",
        },
        "counts": counts,
        "items": rows,
    }
    (OUT_DIR / "data/catalog.json").write_text(json.dumps(catalog, indent=2) + "\n", encoding="utf-8")
    print("CATALOG_SAVED:", counts)


if __name__ == "__main__":
    main()
