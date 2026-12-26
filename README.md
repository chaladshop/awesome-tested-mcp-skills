<div align="center">


## 30-Second Live Demo

[![awesome-tested-mcp-skills 30s Demo](https://www.chaladshop.store/demos/media/demo-tested-proof.gif)](https://www.chaladshop.store/demos/media/demo-tested-proof.mp4)

- **Watch HD MP4 (1280x720):** https://www.chaladshop.store/demos/media/demo-tested-proof.mp4
- **Live Endpoint / Catalog:** https://www.chaladshop.store/tested/
- **Optional Pro Pack ($39 Bundle, use `LAUNCH20` for 20% off):** https://buy.stripe.com/4gM7sK0QJ4XKbiG2q4cjS02
- **US Sales & Technical Concierge (SMS/Call):** `+1 (915) 335-7114` (Text `DEMO` or `LAUNCH20`)

# Awesome Tested MCP Servers & Agent Skills

![mcp-doctor live benchmark probe demo](https://www.chaladshop.store/demos/media/demo-mcp-doctor.gif)

**Stop installing MCP servers and Agent Skills blind from social threads.**

Every repository below was shallow-cloned and audited with open-source [`mcp-doctor`](https://github.com/chaladshop/mcp-doctor) and [`skill-lint`](https://github.com/chaladshop/skill-lint) against a public, reproducible rubric — showing exact scores, `SKILL.md` lint results, CI/Docker/manifest checks, and missing files.

[![Tested Repos](https://img.shields.io/badge/tested%20repos-34-141413.svg)](https://www.chaladshop.store/tested/)
[![Verified](https://img.shields.io/badge/verified-20-0e6f50.svg)](https://www.chaladshop.store/tested/)
[![Usable with Gaps](https://img.shields.io/badge/usable%20with%20gaps-12-b45309.svg)](https://www.chaladshop.store/tested/)
[![Needs Fixes](https://img.shields.io/badge/needs%20fixes-2-b91c1c.svg)](https://www.chaladshop.store/tested/)
[![License: MIT](https://img.shields.io/badge/license-MIT-1849a9.svg)](LICENSE)

**[Interactive Filterable Gallery ↗](https://www.chaladshop.store/tested/)** · **[Raw JSON Dataset](data/catalog.json)** · **[Reproduce Locally](#reproduce-this-benchmark)**

</div>

*Last benchmark run: `2026-12-22T10:30:52Z` · Rubric `v1.0.0` · Maintainer's own repositories are separated into a clearly disclosed section below so third-party rankings stay clean and unbiased.*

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

## 1. Tested Ecosystem Agent Skills (10 repos)

Graded on `skill-lint` (`SKILL.md` YAML frontmatter, trigger clarity, runnable examples, prompt-injection safety) without penalizing pure-skill repositories for lacking MCP `Dockerfile`/`glama.json` files.

| Repository | Stars | Type | Score | `skill-lint` (count) | Structural | Verdict | Missing Checks |
|---|---:|---|---:|---:|---:|---|---|
| [`obra/superpowers`](https://github.com/obra/superpowers) | 342.1k | Agent Skill | **98/100** | 98/100 (15) | 40/100 | ✅ Verified | `dockerfile, glama_json, mcp_json, ci_workflow` |
| [`komako-workshop/awesome-tested-design-skills`](https://github.com/komako-workshop/awesome-tested-design-skills) | 38 | Agent Skill | **95/100** | 95/100 (1) | 60/100 | ✅ Verified | `dockerfile, glama_json, mcp_json, cursor_plugin` |
| [`vercel-labs/agent-skills`](https://github.com/vercel-labs/agent-skills) | 36.2k | Agent Skill | **94/100** | 94/100 (9) | 45/100 | ✅ Verified | `license, dockerfile, glama_json, mcp_json` |
| [`anthropics/skills`](https://github.com/anthropics/skills) | 210.7k | Agent Skill | **92/100** | 92/100 (19) | 25/100 | ✅ Verified | `license, dockerfile, glama_json, mcp_json` |
| [`jakubkrehel/skills`](https://github.com/jakubkrehel/skills) | 14.4k | Agent Skill | **90/100** | 90/100 (17) | 60/100 | ✅ Verified | `dockerfile, glama_json, mcp_json, cursor_plugin` |
| [`Leonxlnx/taste-skill`](https://github.com/Leonxlnx/taste-skill) | 132.2k | Agent Skill | **87/100** | 87/100 (2) | 60/100 | ✅ Verified | `dockerfile, glama_json, mcp_json, cursor_plugin` |
| [`emilkowalski/skills`](https://github.com/emilkowalski/skills) | 67.3k | Agent Skill | **86/100** | 86/100 (23) | 40/100 | 🔧 Needs Fixes | `dockerfile, glama_json, mcp_json, cursor_plugin` |
| [`pbakaus/impeccable`](https://github.com/pbakaus/impeccable) | 129.5k | Agent Skill | **60/100** | — | 60/100 | ⚠️ Gaps | `skill_md, dockerfile, glama_json, mcp_json` |
| [`ibelick/ui-skills`](https://github.com/ibelick/ui-skills) | 12.6k | Agent Skill | **50/100** | — | 50/100 | ⚠️ Gaps | `skill_md, dockerfile, glama_json, mcp_json` |
| [`Dammyjay93/interface-design`](https://github.com/Dammyjay93/interface-design) | 6.2k | Agent Skill | **40/100** | — | 40/100 | ⚠️ Gaps | `skill_md, dockerfile, glama_json, mcp_json` |

---

## 2. Tested Ecosystem MCP Servers (14 repos)

Graded on structural readiness (`README`, `LICENSE`, `CI`, `Dockerfile`, `mcp.json`, `glama.json`, plugin/skill manifests) plus `skill-lint` where `SKILL.md` files are shipped.

| Repository | Stars | Type | Score | `skill-lint` (count) | Structural | Verdict | Missing Checks |
|---|---:|---|---:|---:|---:|---|---|
| [`exa-labs/exa-mcp-server`](https://github.com/exa-labs/exa-mcp-server) | 5.4k | MCP Server | **91/100** | 92/100 (2) | 90/100 | ✅ Verified | `glama_json, cursor_plugin` |
| [`ChromeDevTools/chrome-devtools-mcp`](https://github.com/ChromeDevTools/chrome-devtools-mcp) | 64.1k | MCP Server | **84/100** | 92/100 (8) | 75/100 | ✅ Verified | `dockerfile, glama_json` |
| [`upstash/context7`](https://github.com/upstash/context7) | 66.8k | MCP Server | **76/100** | 91/100 (3) | 60/100 | ✅ Verified | `dockerfile, glama_json, mcp_json, claude_plugin` |
| [`firecrawl/firecrawl-mcp-server`](https://github.com/firecrawl/firecrawl-mcp-server) | 8.1k | MCP Server | **75/100** | — | 75/100 | ✅ Verified | `skill_md, mcp_json, claude_plugin, cursor_plugin` |
| [`stripe/agent-toolkit`](https://github.com/stripe/agent-toolkit) | 2.2k | MCP Server | **74/100** | 87/100 (11) | 60/100 | ⚠️ Gaps | `dockerfile, glama_json, mcp_json, claude_plugin` |
| [`microsoft/playwright-mcp`](https://github.com/microsoft/playwright-mcp) | 41.3k | MCP Server | **65/100** | — | 65/100 | ⚠️ Gaps | `skill_md, glama_json, mcp_json, claude_plugin` |
| [`github/github-mcp-server`](https://github.com/github/github-mcp-server) | 35.5k | MCP Server | **65/100** | — | 65/100 | ⚠️ Gaps | `skill_md, glama_json, mcp_json, claude_plugin` |
| [`oraios/serena`](https://github.com/oraios/serena) | 32.4k | MCP Server | **65/100** | — | 65/100 | ⚠️ Gaps | `skill_md, glama_json, mcp_json, claude_plugin` |
| [`redis/mcp-redis`](https://github.com/redis/mcp-redis) | 652 | MCP Server | **65/100** | — | 65/100 | ⚠️ Gaps | `skill_md, glama_json, mcp_json, claude_plugin` |
| [`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers) | 93.1k | MCP Server | **50/100** | — | 50/100 | ⚠️ Gaps | `skill_md, dockerfile, glama_json, mcp_json` |
| [`GLips/Figma-Context-MCP`](https://github.com/GLips/Figma-Context-MCP) | 16.5k | MCP Server | **50/100** | — | 50/100 | ⚠️ Gaps | `skill_md, dockerfile, glama_json, mcp_json` |
| [`cloudflare/mcp-server-cloudflare`](https://github.com/cloudflare/mcp-server-cloudflare) | 4.6k | MCP Server | **50/100** | — | 50/100 | ⚠️ Gaps | `skill_md, dockerfile, glama_json, mcp_json` |
| [`supabase-community/supabase-mcp`](https://github.com/supabase-community/supabase-mcp) | 3.1k | MCP Server | **50/100** | — | 50/100 | ⚠️ Gaps | `skill_md, dockerfile, glama_json, mcp_json` |
| [`tavily-ai/tavily-mcp`](https://github.com/tavily-ai/tavily-mcp) | 2.5k | MCP Server | **30/100** | — | 30/100 | 🔧 Needs Fixes | `license, skill_md, glama_json, mcp_json` |

---

## 3. Maintainer's Reference Suite — Disclosed (10 MIT repos)

*Transparency disclosure: The 10 repositories below are maintained by [`chaladshop`](https://github.com/chaladshop) (the author of `mcp-doctor` and `skill-lint`) and are listed separately so third-party benchmarks remain independent. All 10 are MIT open-source; optional Pro Packs & the Self-Hosted Vault Kit are available at [www.chaladshop.store](https://www.chaladshop.store).*

| Repository | Stars | Type | Score | `skill-lint` (count) | Structural | Verdict | Missing Checks |
|---|---:|---|---:|---:|---:|---|---|
| [`chaladshop/context-diet`](https://github.com/chaladshop/context-diet) | 0 | MCP + Skill | **100/100** | 100/100 (1) | 100/100 | ✅ Verified | `none` |
| [`chaladshop/llms-txt-gen`](https://github.com/chaladshop/llms-txt-gen) | 0 | MCP + Skill | **100/100** | 100/100 (1) | 100/100 | ✅ Verified | `none` |
| [`chaladshop/mcp-doctor`](https://github.com/chaladshop/mcp-doctor) | 0 | MCP + Skill | **100/100** | 100/100 (1) | 100/100 | ✅ Verified | `none` |
| [`chaladshop/prompt-diff`](https://github.com/chaladshop/prompt-diff) | 0 | MCP + Skill | **100/100** | 100/100 (1) | 100/100 | ✅ Verified | `none` |
| [`chaladshop/skill-lint`](https://github.com/chaladshop/skill-lint) | 0 | MCP + Skill | **100/100** | 100/100 (1) | 100/100 | ✅ Verified | `none` |
| [`chaladshop/webhook-replay`](https://github.com/chaladshop/webhook-replay) | 0 | MCP + Skill | **100/100** | 100/100 (1) | 100/100 | ✅ Verified | `none` |
| [`chaladshop/hookbench`](https://github.com/chaladshop/hookbench) | 0 | MCP + Skill | **98/100** | 95/100 (1) | 100/100 | ✅ Verified | `none` |
| [`chaladshop/llm-budget-guard`](https://github.com/chaladshop/llm-budget-guard) | 0 | MCP + Skill | **98/100** | 95/100 (1) | 100/100 | ✅ Verified | `none` |
| [`chaladshop/reelpack`](https://github.com/chaladshop/reelpack) | 0 | MCP + Skill | **98/100** | 95/100 (1) | 100/100 | ✅ Verified | `none` |
| [`chaladshop/agent-vault-kit`](https://github.com/chaladshop/agent-vault-kit) | 0 | MCP + Skill | **95/100** | 90/100 (1) | 100/100 | ✅ Verified | `claude_plugin, cursor_plugin` |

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
