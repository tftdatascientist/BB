import json, urllib.request, time

import os
KEY = os.environ['NOTION_KEY']
DB_BP   = 'af86f324-0ccb-473d-a61f-ea87e0aa9e72'
DB_REP  = 'fa2d3437-910d-4eea-b279-c208f277df4e'
DB_WF   = '9abca26e-0959-419a-9604-671fe1639f2e'
DB_Q    = '1ebdfb63-c4a5-45f5-908a-1e1ff9b558b4'

BASE_URL = 'https://api.notion.com/v1/pages'
HEADERS = {
    'Authorization': f'Bearer {KEY}',
    'Notion-Version': '2022-06-28',
    'Content-Type': 'application/json'
}

def post(db, props):
    payload = json.dumps({'parent': {'database_id': db}, 'properties': props}).encode()
    req = urllib.request.Request(BASE_URL, data=payload, headers=HEADERS, method='POST')
    with urllib.request.urlopen(req) as r:
        return json.load(r)

def title(t):
    return {'title': [{'text': {'content': t}}]}

def rt(t):
    return {'rich_text': [{'text': {'content': t}}]}

def url(u):
    return {'url': u}

def num(n):
    return {'number': n}

def sel(s):
    return {'select': {'name': s}}

# ── BBP_BestPractices (8) ──────────────────────────────────────────────────────
bp_rows = [
    ('Subagents Best Practice',
     'Covers all 16 frontmatter fields for .claude/agents/<name>.md: name, description, tools, disallowedTools, model, permissionMode, maxTurns, skills, mcpServers, hooks, memory, background, effort, isolation, initialPrompt, color. Lists 5 official built-in agent types.',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/best-practice/claude-subagents.md', 16, 5),
    ('Commands Best Practice',
     'Covers all 14 frontmatter fields for .claude/commands/<name>.md: name, description, when_to_use, argument-hint, disable-model-invocation, user-invocable, paths, allowed-tools, model, effort, context, agent, shell, hooks. Lists 75 official built-in slash commands.',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/best-practice/claude-commands.md', 14, 75),
    ('Skills Best Practice',
     'Covers all 14 frontmatter fields for .claude/skills/<name>/SKILL.md: name, description, when_to_use, argument-hint, disable-model-invocation, user-invocable, allowed-tools, model, effort, context, agent, hooks, paths, shell. Lists 5 official bundled skills.',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/best-practice/claude-skills.md', 14, 5),
    ('Memory / CLAUDE.md Best Practice',
     'Guide to writing effective CLAUDE.md: target under 200 lines, use .claude/rules/ for splitting, ancestor loading (startup) vs descendant loading (lazy). Includes Humanlayer guide link. Key insight: any developer should be able to launch Claude and run tests on the first try.',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/best-practice/claude-memory.md', None, None),
    ('MCP Servers Best Practice',
     'Top 5 MCP servers for daily use: Context7 (library docs), Playwright (browser automation), Claude in Chrome (real Chrome debug), DeepWiki (GitHub repo docs), Excalidraw (diagrams). Configuration patterns for project (.mcp.json) and user (~/.claude.json) scopes.',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/best-practice/claude-mcp.md', None, None),
    ('Settings Best Practice',
     'Comprehensive guide to settings.json: 60+ settings across 12 sections (hierarchy, core config, permissions, hooks, MCP, sandbox, plugins, model config, display/UX, AWS, env vars, commands). 175+ environment variables available via "env" field.',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/best-practice/claude-settings.md', None, None),
    ('Power-ups Best Practice',
     '10 interactive power-up lessons introduced in v2.1.90 via /powerup command: Talk to your codebase, Steer with modes, Undo anything, Run in the background, Teach Claude your rules, Extend with tools, Automate your workflow, Multiply yourself (+ 2 more).',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/best-practice/claude-power-ups.md', None, 10),
    ('CLI Startup Flags Best Practice',
     'Reference for 16 categories of CLI flags: Session Management, Model & Configuration, Permissions & Security, Output & Format, System Prompt, Agent & Subagent, MCP & Plugins, Directory & Workspace, Budget & Limits, Integration, Initialization, Debug & Diagnostics, Settings Override, Version & Help, Subcommands, Environment Variables.',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/best-practice/claude-cli-startup-flags.md', None, None),
]

print('=== BBP_BestPractices ===')
ok = 0
for name, body, src, fm, oc in bp_rows:
    props = {'Name': title(name), 'Body_EN': rt(body), 'Source_URL': url(src)}
    if fm: props['Frontmatter_Count'] = num(fm)
    if oc: props['Official_Count'] = num(oc)
    try:
        d = post(DB_BP, props)
        if 'id' in d:
            ok += 1; print(f'  OK  {name}')
        else:
            print(f'  ERR {name}: {d.get("message")}')
    except Exception as e:
        print(f'  EXC {name}: {e}')
    time.sleep(0.35)
print(f'BBP_BestPractices: {ok}/{len(bp_rows)}\n')

# ── BBP_Reports (10) ──────────────────────────────────────────────────────────
rep_rows = [
    ('Advanced Tool Use',
     'Advanced patterns for tool use in Claude Code — chaining tools, parallel calls, handling failures, and optimizing for context efficiency.',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/reports/claude-advanced-tool-use.md'),
    ('Agent vs Command vs Skill',
     'Decision guide: when to use Agent (autonomous, isolated context, persistent identity), Command (inject into existing context, user-invoked), or Skill (configurable, progressive disclosure, forkable). Key: Commands and Skills inject knowledge; Agents spawn new contexts.',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/reports/claude-agent-command-skill.md'),
    ('Agent Memory',
     'How memory works across agent sessions — CLAUDE.md loading, auto-memory, rules hierarchy, and persistence strategies for multi-session workflows.',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/reports/claude-agent-memory.md'),
    ('Agent SDK vs CLI System Prompts',
     'Comparison of Agent SDK vs CLI system prompts — when each is appropriate, how system prompt injection differs, and implications for building production agents.',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/reports/claude-agent-sdk-vs-cli-system-prompts.md'),
    ('Global vs Project Settings',
     'When to use ~/.claude/settings.json (user-global) vs .claude/settings.json (project) vs settings.local.json (personal project). Covers permissions, hooks, MCP, env vars scope decisions.',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/reports/claude-global-vs-project-settings.md'),
    ('Claude in Chrome vs Chrome DevTools MCP',
     'Comparison of two browser debugging approaches: Claude in Chrome MCP (connects to your real browser session, sees actual console/DOM) vs Chrome DevTools MCP (protocol-level access). Verdict: Chrome MCP wins for debugging real user sessions.',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/reports/claude-in-chrome-v-chrome-devtools-mcp.md'),
    ('Skills for Larger Monorepos',
     'Strategy for organizing skills in large monorepos — use subfolders matching package structure, scope skills with paths: frontmatter, avoid global skill pollution across unrelated packages.',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/reports/claude-skills-for-larger-mono-repos.md'),
    ('Usage and Rate Limits',
     'Overview of Claude Code usage limits, rate limiting behavior, how /usage and /extra-usage commands work, and strategies for staying within plan limits during intensive sessions.',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/reports/claude-usage-and-rate-limits.md'),
    ('Learning Journey: Weather Reporter Redesign',
     'Case study documenting the learning journey of redesigning a weather reporter project using Claude Code — mistakes made, lessons learned, and workflow evolution.',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/reports/learning-journey-weather-reporter-redesign.md'),
    ('LLM Day-to-Day Degradation',
     'Analysis of LLM performance degradation over the course of a session — context rot patterns, when intelligence noticeably drops, and mitigation strategies.',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/reports/llm-day-to-day-degradation.md'),
]

print('=== BBP_Reports ===')
ok = 0
for name, body, src in rep_rows:
    props = {'Name': title(name), 'Body_EN': rt(body), 'Source_URL': url(src)}
    try:
        d = post(DB_REP, props)
        if 'id' in d:
            ok += 1; print(f'  OK  {name}')
        else:
            print(f'  ERR {name}: {d.get("message")}')
    except Exception as e:
        print(f'  EXC {name}: {e}')
    time.sleep(0.35)
print(f'BBP_Reports: {ok}/{len(rep_rows)}\n')

# ── BBP_Workflows (~15) ───────────────────────────────────────────────────────
# (name, body, repo_url, source_url, stars, type, has_plan, agents, commands, skills)
wf_rows = [
    ('Orchestration Workflow (Command→Agent→Skill)',
     'The canonical CC pattern: Command injects a prompt template, spawns an Agent in isolated context, Agent uses Skills for progressive disclosure. Demonstrated with weather-orchestrator example.',
     None,
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/orchestration-workflow/orchestration-workflow.md',
     None, 'own', 'command', None, None, None),
    ('Cross-Model Workflow (Claude + Codex)',
     'Use Claude Code for implementation and Codex CLI for plan/implementation review — each model catches different issues. Useful for QA and reducing blind spots from single-model bias.',
     None,
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/development-workflows/cross-model-workflow/cross-model-workflow.md',
     None, 'cross-model', 'none', None, None, None),
    ('RPI Workflow (Research-Plan-Implement)',
     'Research → Plan → Implement methodology. Structured approach that separates context-gathering phase from planning phase from execution phase — reduces errors from premature implementation.',
     None,
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/development-workflows/rpi/rpi-workflow.md',
     None, 'own', 'command', None, None, None),
    ('Ralph Wiggum Loop',
     'Autonomous development loop plugin for long-running tasks — iterates until completion. Boris Cherny recommended for autonomous overnight tasks.',
     'https://github.com/shanraisshan/novel-llm-26',
     'https://github.com/anthropics/claude-code/tree/main/plugins/ralph-wiggum',
     None, 'loop', 'none', None, None, None),
    ('Everything Claude Code',
     'Uniqueness: instinct scoring, AgentShield, multi-lang rules. Planner agent drives the workflow.',
     'https://github.com/affaan-m/everything-claude-code',
     'https://github.com/affaan-m/everything-claude-code',
     160000, 'external-repo', 'agent', 48, 143, 230),
    ('Superpowers',
     'Uniqueness: TDD-first approach, Iron Laws enforcement, whole-plan review before execution.',
     'https://github.com/obra/superpowers',
     'https://github.com/obra/superpowers',
     159000, 'external-repo', 'skill', 5, 3, 14),
    ('Spec Kit',
     'Uniqueness: spec-driven development, constitution file, 22+ tools. Plan via speckit.plan command.',
     'https://github.com/github/spec-kit',
     'https://github.com/github/spec-kit',
     89000, 'external-repo', 'command', 0, 9, 0),
    ('gstack',
     'Uniqueness: role personas, /codex review, parallel sprints. Uses autoplan skill.',
     'https://github.com/garrytan/gstack',
     'https://github.com/garrytan/gstack',
     76000, 'external-repo', 'skill', 0, 0, 37),
    ('Get Shit Done (GSD)',
     'Uniqueness: fresh 200K contexts, wave execution, XML plans. gsd-planner agent orchestrates.',
     'https://github.com/gsd-build/get-shit-done',
     'https://github.com/gsd-build/get-shit-done',
     55000, 'external-repo', 'agent', 33, 122, 0),
    ('BMAD-METHOD',
     'Uniqueness: full SDLC coverage, agent personas, 22+ platforms supported.',
     'https://github.com/bmad-code-org/BMAD-METHOD',
     'https://github.com/bmad-code-org/BMAD-METHOD',
     45000, 'external-repo', 'skill', 0, 0, 39),
    ('OpenSpec',
     'Uniqueness: delta specs for brownfield projects, artifact DAG for dependency tracking.',
     'https://github.com/Fission-AI/OpenSpec',
     'https://github.com/Fission-AI/OpenSpec',
     41000, 'external-repo', 'command', 0, 11, 0),
    ('oh-my-claudecode',
     'Uniqueness: teams orchestration, tmux workers, skill auto-inject on project load.',
     'https://github.com/Yeachan-Heo/oh-my-claudecode',
     'https://github.com/Yeachan-Heo/oh-my-claudecode',
     30000, 'external-repo', 'skill', 19, 0, 37),
    ('Compound Engineering',
     'Uniqueness: Compound Learning approach, multi-platform CLI support, Plugin Marketplace integration.',
     'https://github.com/EveryInc/compound-engineering-plugin',
     'https://github.com/EveryInc/compound-engineering-plugin',
     15000, 'external-repo', 'skill', 50, 4, 44),
    ('HumanLayer',
     'Uniqueness: RPI workflow, context engineering focus, 300k+ LOC production codebase.',
     'https://github.com/humanlayer/humanlayer',
     'https://github.com/humanlayer/humanlayer',
     10000, 'external-repo', 'command', 6, 27, 0),
    ('Andrej Karpathy Workflow',
     'Karpathy (Founding Member, OpenAI) approach to CC: minimal setup, direct prompting, letting Claude explore freely rather than over-constraining with rules.',
     None,
     'https://x.com/karpathy/status/2015883857489522876',
     None, 'external-repo', 'none', None, None, None),
]

print('=== BBP_Workflows ===')
ok = 0
for row in wf_rows:
    name, body, repo, src, stars, typ, has_plan, agents, commands, skills = row
    props = {
        'Name': title(name),
        'Body_EN': rt(body),
        'Source_URL': url(src),
        'Type': sel(typ),
        'Has_Plan': sel(has_plan),
    }
    if repo:     props['Repo_URL'] = url(repo)
    if stars:    props['Stars'] = num(stars)
    if agents:   props['Agents_Count'] = num(agents)
    if commands: props['Commands_Count'] = num(commands)
    if skills:   props['Skills_Count'] = num(skills)
    try:
        d = post(DB_WF, props)
        if 'id' in d:
            ok += 1; print(f'  OK  {name[:60]}')
        else:
            print(f'  ERR {name}: {d.get("message")}')
    except Exception as e:
        print(f'  EXC {name}: {e}')
    time.sleep(0.35)
print(f'BBP_Workflows: {ok}/{len(wf_rows)}\n')

# ── BBP_Questions (13) ────────────────────────────────────────────────────────
BASE_SRC = 'https://github.com/shanraisshan/claude-code-best-practice#billion-dollar-questions'
q_rows = [
    # Memory (4)
    ('What exactly should you put inside your CLAUDE.md — and what should you leave out?', 'Memory', BASE_SRC),
    ('If you already have a CLAUDE.md, is a separate constitution.md or rules.md actually needed?', 'Memory', BASE_SRC),
    ('How often should you update your CLAUDE.md, and how do you know when it\'s become stale?', 'Memory', BASE_SRC),
    ('Why does Claude still ignore CLAUDE.md instructions — even when they say MUST in all caps?', 'Memory', BASE_SRC),
    # Agents-Skills-Workflows (6)
    ('When should you use a command vs an agent vs a skill — and when is vanilla Claude Code just better?', 'Agents-Skills-Workflows', BASE_SRC),
    ('How often should you update your agents, commands, and workflows as models improve?', 'Agents-Skills-Workflows', BASE_SRC),
    ('Should you have a generalist subagent or a feature-specific/role-specific agent? Does giving your subagent a detailed persona improve quality?', 'Agents-Skills-Workflows', BASE_SRC),
    ('Should you rely on Claude Code\'s built-in plan mode — or build your own planning command/agent that enforces your team\'s workflow?', 'Agents-Skills-Workflows', BASE_SRC),
    ('If you have a personal skill (e.g., /implement), how do you incorporate community skills (e.g., /simplify) without conflicts — and who wins when they disagree?', 'Agents-Skills-Workflows', BASE_SRC),
    ('Can we convert an existing codebase into specs, delete the code, and have AI regenerate the exact same code from those specs alone?', 'Agents-Skills-Workflows', BASE_SRC),
    # Specs-Docs (3)
    ('Should every feature in your repo have a spec as a markdown file?', 'Specs-Docs', BASE_SRC),
    ('How often do you need to update specs so they don\'t become obsolete when a new feature is implemented?', 'Specs-Docs', BASE_SRC),
    ('When implementing a new feature, how do you handle the ripple effect on specs for other features?', 'Specs-Docs', BASE_SRC),
]

print('=== BBP_Questions ===')
ok = 0
for name, cat, src in q_rows:
    props = {
        'Name': title(name),
        'Category': sel(cat),
        'Source_URL': url(src),
    }
    try:
        d = post(DB_Q, props)
        if 'id' in d:
            ok += 1; print(f'  OK  [{cat}] {name[:60]}')
        else:
            print(f'  ERR {name}: {d.get("message")}')
    except Exception as e:
        print(f'  EXC {name}: {e}')
    time.sleep(0.35)
print(f'BBP_Questions: {ok}/{len(q_rows)}\n')
