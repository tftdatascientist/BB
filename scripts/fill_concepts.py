import json, urllib.request, time

import os
KEY = os.environ['NOTION_KEY']
DB = '2817d0ad-6f5c-4f13-8a30-87ac4150c96d'

# (name, type, status_cc, body_en, bp_file, impl_file, docs_url, frontmatter_fields)
concepts = [
    # CORE
    ('Subagents', 'core', 'stable',
     'Autonomous actor in fresh isolated context — custom tools, permissions, model, memory, persistent identity. Defined in .claude/agents/<name>.md',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/best-practice/claude-subagents.md',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/implementation/claude-subagents-implementation.md',
     'https://code.claude.com/docs/en/sub-agents', 16),
    ('Commands', 'core', 'stable',
     'Knowledge injected into existing context — user-invoked prompt templates for workflow orchestration. Defined in .claude/commands/<name>.md',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/best-practice/claude-commands.md',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/implementation/claude-commands-implementation.md',
     'https://code.claude.com/docs/en/slash-commands', 14),
    ('Skills', 'core', 'stable',
     'Knowledge injected into existing context — configurable, preloadable, auto-discoverable, with context forking and progressive disclosure. Defined in .claude/skills/<name>/SKILL.md',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/best-practice/claude-skills.md',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/implementation/claude-skills-implementation.md',
     'https://code.claude.com/docs/en/skills', 14),
    ('Hooks', 'core', 'stable',
     'User-defined handlers (scripts, HTTP, prompts, agents) outside the agentic loop on specific events: PreToolUse, PostToolUse, Stop, etc.',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/best-practice/claude-settings.md',
     'https://github.com/shanraisshan/claude-code-hooks',
     'https://code.claude.com/docs/en/hooks', None),
    ('MCP Servers', 'core', 'stable',
     'Model Context Protocol connections to external tools, databases, and APIs. Configured in .mcp.json or settings.json. Top picks: Context7, Playwright, Chrome, DeepWiki, Excalidraw.',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/best-practice/claude-mcp.md',
     None, 'https://code.claude.com/docs/en/mcp', None),
    ('Settings', 'core', 'stable',
     'Hierarchical configuration system with 60+ settings and 175+ env vars. Scopes: managed > CLI args > settings.local.json > settings.json (project) > settings.json (user).',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/best-practice/claude-settings.md',
     None, 'https://code.claude.com/docs/en/settings', None),
    ('Memory / CLAUDE.md', 'core', 'stable',
     'Persistent context via CLAUDE.md files and @path imports. Ancestor loading (startup) + descendant loading (lazy). Also: .claude/rules/, ~/.claude/rules/, auto-memory.',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/best-practice/claude-memory.md',
     None, 'https://code.claude.com/docs/en/memory', None),
    ('CLI Startup Flags', 'core', 'stable',
     'Command-line flags, subcommands, and environment variables for launching Claude Code. 16 categories: session, model, permissions, output, system-prompt, agent, MCP, workspace, budget, debug, etc.',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/best-practice/claude-cli-startup-flags.md',
     None, 'https://code.claude.com/docs/en/cli-reference', None),
    ('Power-ups', 'core', 'stable',
     'Interactive lessons teaching Claude Code features with animated demos. 10 power-ups via /powerup command. Introduced in v2.1.90.',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/best-practice/claude-power-ups.md',
     None, None, None),
    ('Checkpointing', 'core', 'stable',
     'Automatic git-based tracking of file edits with rewind (Esc Esc or /rewind) and targeted summarization. Lets you roll back failed attempts cleanly.',
     None, None, 'https://code.claude.com/docs/en/checkpointing', None),
    ('Plugins', 'core', 'stable',
     'Distributable packages bundling skills, subagents, hooks, MCP servers, and LSP servers. Available via plugin marketplaces.',
     None, None, 'https://code.claude.com/docs/en/plugins', None),
    ('Status Line', 'core', 'stable',
     'Customizable status bar showing context usage, model, cost, and session info. Configured in settings.json.',
     None, None, 'https://code.claude.com/docs/en/statusline', None),
    ('Orchestration Workflow', 'core', 'stable',
     'Command -> Agent -> Skill pattern for structured multi-step workflows. The canonical CC architecture for non-trivial automations.',
     None,
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/orchestration-workflow/orchestration-workflow.md',
     None, None),
    # HOT
    ('Routines', 'hot', 'beta',
     'Cloud automation on Anthropic infrastructure — scheduled, API-triggered, or GitHub event-driven tasks that run even when your machine is off.',
     None, None, 'https://code.claude.com/docs/en/routines', None),
    ('Ultrareview', 'hot', 'beta',
     'Cloud-based multi-agent code review — every finding independently reproduced in a remote sandbox. ~5-10 min, ~$5-20/run. 3 free runs for Pro/Max.',
     None, None, 'https://code.claude.com/docs/en/ultrareview', None),
    ('Devcontainers', 'hot', 'stable',
     'Preconfigured development containers with security isolation and firewall rules. Defined in .devcontainer/',
     None, None, 'https://code.claude.com/docs/en/devcontainer', None),
    ('Channels', 'hot', 'beta',
     'Push events from Telegram, Discord, or webhooks into a running session — Claude reacts while you are away.',
     None, None, 'https://code.claude.com/docs/en/channels', None),
    ('Ultraplan', 'hot', 'beta',
     'Draft plans in the cloud with browser-based review, inline comments, and flexible execution — remotely or teleported back to terminal.',
     None, None, 'https://code.claude.com/docs/en/ultraplan', None),
    ('No Flicker Mode', 'hot', 'beta',
     'Flicker-free alt-screen rendering with mouse support and stable memory. Toggle: /tui fullscreen (v2.1.110+) or CLAUDE_CODE_NO_FLICKER=1.',
     None, None, 'https://code.claude.com/docs/en/fullscreen', None),
    ('Auto Mode', 'hot', 'beta',
     'Background safety classifier replaces manual permission prompts. Shift+Tab cycles Ask -> Plan -> Auto. Model decides what is safe, blocks risky escalations.',
     None, None, 'https://code.claude.com/docs/en/permission-modes', None),
    ('Computer Use', 'hot', 'beta',
     'Let Claude control your screen — open apps, click, type, and screenshot on macOS via computer-use MCP server.',
     None, None, 'https://code.claude.com/docs/en/computer-use', None),
    ('Agent SDK', 'hot', 'stable',
     'Build production AI agents with Claude Code as a library — Python and TypeScript SDKs with built-in tools, hooks, subagents, and MCP.',
     None, None, 'https://code.claude.com/docs/en/agent-sdk/overview', None),
    ('Ralph Wiggum Loop', 'hot', 'stable',
     'Autonomous development loop plugin for long-running tasks — iterates until completion.',
     None, 'https://github.com/shanraisshan/novel-llm-26', None, None),
    ('Chrome', 'hot', 'beta',
     'Browser automation via Claude in Chrome — test web apps, debug with console, automate forms, extract data from pages.',
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/reports/claude-in-chrome-v-chrome-devtools-mcp.md',
     None, 'https://code.claude.com/docs/en/chrome', None),
    ('Claude Code Web', 'hot', 'beta',
     'Run tasks on cloud infrastructure — long-running tasks, PR auto-fix, parallel sessions with no local setup.',
     None, None, 'https://code.claude.com/docs/en/claude-code-on-the-web', None),
    ('Slack', 'hot', 'stable',
     'Mention @Claude in Slack with a coding task — routes to Claude Code web sessions for bug fixes, code reviews, and parallel task execution.',
     None, None, 'https://code.claude.com/docs/en/slack', None),
    ('Code Review', 'hot', 'beta',
     'Multi-agent PR analysis via GitHub App — catches bugs, security vulnerabilities, and regressions.',
     None, None, 'https://code.claude.com/docs/en/code-review', None),
    ('GitHub Actions', 'hot', 'stable',
     'Automate PR reviews, issue triage, and code generation in CI/CD pipelines.',
     None, None, 'https://code.claude.com/docs/en/github-actions', None),
    ('Remote Control', 'hot', 'stable',
     'Continue local sessions from any device — phone, tablet, or browser. Commands: /remote-control, /rc.',
     None, None, 'https://code.claude.com/docs/en/remote-control', None),
    ('Agent Teams', 'hot', 'beta',
     'Multiple agents working in parallel on the same codebase with shared task coordination. Best with tmux + git worktrees.',
     None,
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/implementation/claude-agent-teams-implementation.md',
     'https://code.claude.com/docs/en/agent-teams', None),
    ('Scheduled Tasks', 'hot', 'stable',
     '/loop runs prompts locally on recurring schedule (up to 7 days, self-pacing). /schedule runs prompts in the cloud on Anthropic infrastructure.',
     None,
     'https://github.com/shanraisshan/claude-code-best-practice/blob/main/implementation/claude-scheduled-tasks-implementation.md',
     'https://code.claude.com/docs/en/scheduled-tasks', None),
    ('Tasks', 'hot', 'stable',
     'Persistent multi-session task tracking via /tasks and ~/.claude/tasks/. View running and completed background work. Replaces deprecated TodoWrite tool.',
     None, None, None, None),
    ('Voice Dictation', 'hot', 'beta',
     'Push-to-talk speech input for prompts with 20-language support and rebindable activation key. Command: /voice.',
     None, None, 'https://code.claude.com/docs/en/voice-dictation', None),
    ('Simplify & Batch', 'hot', 'stable',
     'Built-in skills for code quality and bulk operations. /simplify refactors for reuse and efficiency. /batch runs commands across files.',
     None, None, 'https://code.claude.com/docs/en/skills#bundled-skills', None),
    ('Git Worktrees', 'hot', 'stable',
     'Isolated git branches for parallel development — each agent gets its own working copy. isolation: worktree frontmatter runs subagent in temp worktree (v2.1.106+).',
     None, None, 'https://code.claude.com/docs/en/common-workflows', None),
]

headers = {
    'Authorization': f'Bearer {KEY}',
    'Notion-Version': '2022-06-28',
    'Content-Type': 'application/json'
}

ok = 0
for name, typ, status, body, bp, impl, docs, fm in concepts:
    props = {
        'Name': {'title': [{'text': {'content': name}}]},
        'Type': {'select': {'name': typ}},
        'Status_CC': {'select': {'name': status}},
        'Body_EN': {'rich_text': [{'text': {'content': body}}]},
    }
    if bp:   props['BP_File'] = {'url': bp}
    if impl: props['Impl_File'] = {'url': impl}
    if docs: props['Docs_URL'] = {'url': docs}
    if fm:   props['Frontmatter_Fields'] = {'number': fm}

    payload = json.dumps({'parent': {'database_id': DB}, 'properties': props}).encode()
    req = urllib.request.Request(
        'https://api.notion.com/v1/pages',
        data=payload, headers=headers, method='POST'
    )
    try:
        with urllib.request.urlopen(req) as r:
            d = json.load(r)
            if 'id' in d:
                ok += 1
                print(f'  OK  {name}')
            else:
                print(f'  ERR {name}: {d.get("message")}')
    except Exception as e:
        print(f'  EXC {name}: {e}')
    time.sleep(0.35)

print(f'\nBBP_Concepts: {ok}/{len(concepts)} wierszy dodanych')
