import json, urllib.request, time

import os
KEY = os.environ['NOTION_KEY']
DB_TIPS = 'ef4ee3b6-f668-4a11-8783-bd2b649ade4e'

# (name_short, body_en, category, author, source_url, source_date, no_babysit)
tips = [
    # PROMPTING (3)
    ('Challenge Claude before PR',
     'Challenge Claude — "grill me on these changes and don\'t make a PR until I pass your test." or "prove to me this works" and have Claude diff between main and your branch.',
     'Prompting', 'Boris', 'https://x.com/bcherny/status/2017742752566632544', '2026-02-01', True),
    ('Scrap and implement elegant solution',
     'After a mediocre fix — "knowing everything you know now, scrap this and implement the elegant solution".',
     'Prompting', 'Boris', 'https://x.com/bcherny/status/2017742752566632544', '2026-02-01', True),
    ('Paste bug, say fix, don\'t micromanage',
     'Claude fixes most bugs by itself — paste the bug, say "fix", don\'t micromanage how.',
     'Prompting', 'Boris', 'https://x.com/bcherny/status/2017742750473720121', '2026-02-01', True),

    # PLANNING (6)
    ('Always start with plan mode',
     'Always start with plan mode before coding.',
     'Planning', 'Boris', 'https://x.com/bcherny/status/2007179845336527000', '2026-01-03', False),
    ('AskUserQuestion to build spec',
     'Start with a minimal spec or prompt and ask Claude to interview you using AskUserQuestion tool, then make a new session to execute the spec.',
     'Planning', 'Thariq', 'https://x.com/trq212/status/2005315275026260309', '2025-12-28', False),
    ('Phase-wise gated plan with tests',
     'Always make a phase-wise gated plan, with each phase having multiple tests (unit, automation, integration).',
     'Planning', '—', None, None, False),
    ('Second Claude to review plan',
     'Spin up a second Claude to review your plan as a staff engineer, or use cross-model workflow for review.',
     'Planning', 'Boris', 'https://x.com/bcherny/status/2017742745365057733', '2026-02-01', False),
    ('Write detailed specs, reduce ambiguity',
     'Write detailed specs and reduce ambiguity before handing work off — the more specific you are, the better the output.',
     'Planning', 'Boris', 'https://x.com/bcherny/status/2017742752566632544', '2026-02-01', False),
    ('Prototype over PRD',
     'Prototype > PRD — build 20-30 versions instead of writing specs, the cost of building is low so take many shots.',
     'Planning', 'Boris', 'https://youtu.be/julbw1JuAz0?t=3630', '2026-03-04', False),

    # CONTEXT (5)
    ('Context rot at 300-400k tokens',
     'Context rot kicks in around ~300-400k tokens on the 1M context model — don\'t let sessions drift past that for intelligence-sensitive work.',
     'Context', 'Thariq', 'https://github.com/shanraisshan/claude-code-best-practice/blob/main/tips/claude-thariq-tips-16-apr-26.md', '2026-04-16', False),
    ('Manual /compact at max 50%',
     'Avoid agent dumb zone — do manual /compact at max 50%. Use /clear to reset context mid-session if switching to a new task.',
     'Context', '—', None, None, False),
    ('Rewind over correct',
     'Rewind > correct — double-Esc or /rewind back to before the failed attempt and re-prompt with what you learned, instead of leaving failed attempts polluting context.',
     'Context', 'Thariq', 'https://github.com/shanraisshan/claude-code-best-practice/blob/main/tips/claude-thariq-tips-16-apr-26.md', '2026-04-16', True),
    ('/compact with a hint beats autocompact',
     '/compact with a hint (/compact focus on the auth refactor, drop the test debugging) beats letting autocompact fire — the model is least intelligent when auto-compacting.',
     'Context', 'Thariq', 'https://github.com/shanraisshan/claude-code-best-practice/blob/main/tips/claude-thariq-tips-16-apr-26.md', '2026-04-16', False),
    ('Subagents for context management',
     'Use subagents for context management — ask "will I need this tool output again, or just the conclusion?" — 20 file reads + 12 greps + 3 dead ends stay in child context, only final report returns.',
     'Context', 'Thariq', 'https://github.com/shanraisshan/claude-code-best-practice/blob/main/tips/claude-thariq-tips-16-apr-26.md', '2026-04-16', True),

    # SESSION (6)
    ('Every turn is a branching point',
     'Every turn is a branching point — after Claude ends a turn, pick between Continue, /rewind, /clear, /compact, or Subagent based on how much existing context you need to carry forward.',
     'Session', 'Thariq', 'https://github.com/shanraisshan/claude-code-best-practice/blob/main/tips/claude-thariq-tips-16-apr-26.md', '2026-04-16', False),
    ('New task = new session',
     'New task = new session — related tasks (e.g. writing docs for what you just built) can reuse context, but genuinely new tasks deserve a fresh session.',
     'Session', 'Thariq', 'https://github.com/shanraisshan/claude-code-best-practice/blob/main/tips/claude-thariq-tips-16-apr-26.md', '2026-04-16', False),
    ('"Summarize from here" before rewinding',
     'Use "summarize from here" before rewinding to have Claude write a handoff message — like a note to the previous iteration of Claude from its future self.',
     'Session', 'Thariq', 'https://github.com/shanraisshan/claude-code-best-practice/blob/main/tips/claude-thariq-tips-16-apr-26.md', '2026-04-16', False),
    ('/compact vs /clear tradeoffs',
     '/compact is lossy but momentum-friendly (mid-task, fuzzy details ok); /clear + brief is more work but you control exactly what carries forward (high-stakes next step).',
     'Session', 'Thariq', 'https://github.com/shanraisshan/claude-code-best-practice/blob/main/tips/claude-thariq-tips-16-apr-26.md', '2026-04-16', False),
    ('Use recaps for long-running sessions',
     'Use recaps for long-running sessions — short summaries of what Claude did and what\'s next, useful when returning after minutes or hours. Disable with recaps in /config.',
     'Session', 'Boris', 'https://github.com/shanraisshan/claude-code-best-practice/blob/main/tips/claude-boris-6-tips-16-apr-26.md', '2026-04-16', False),
    ('/rename sessions and /resume later',
     '/rename important sessions (e.g. [TODO - refactor task]) and /resume them later — label each instance when running multiple Claudes simultaneously.',
     'Session', 'Cat', 'https://every.to/podcast/how-to-use-claude-code-like-the-people-who-built-it', None, False),

    # CLAUDE.md (7)
    ('CLAUDE.md under 200 lines',
     'CLAUDE.md should target under 200 lines per file. Humanlayer recommends ~60 lines. Still not 100% guaranteed to be read in full.',
     'CLAUDE.md', 'Boris', 'https://x.com/bcherny/status/2007179840848597422', '2026-01-03', False),
    ('Wrap rules in <important if="..."> tags',
     'Wrap domain-specific CLAUDE.md rules in <important if="..."> tags to stop Claude from ignoring them as files grow longer.',
     'CLAUDE.md', 'Dex', 'https://www.hlyr.dev/blog/stop-claude-from-ignoring-your-claude-md', None, False),
    ('Multiple CLAUDE.md for monorepos',
     'Use multiple CLAUDE.md for monorepos — ancestor + descendant loading keeps instructions scoped to relevant directories.',
     'CLAUDE.md', '—', None, None, False),
    ('Use .claude/rules/ to split large instructions',
     'Use .claude/rules/ to split large instructions into focused files instead of one bloated CLAUDE.md.',
     'CLAUDE.md', '—', None, None, False),
    ('memory.md / constitution.md not guaranteed',
     'memory.md, constitution.md does not guarantee anything — Claude may ignore them.',
     'CLAUDE.md', '—', None, None, False),
    ('CLAUDE.md must make "run the tests" work on first try',
     'Any developer should be able to launch Claude, say "run the tests" and it works on the first try — if it doesn\'t, your CLAUDE.md is missing essential setup/build/test commands.',
     'CLAUDE.md', 'Dex', 'https://x.com/dexhorthy/status/2034713765401551053', None, False),
    ('Keep codebases clean, finish migrations',
     'Keep codebases clean and finish migrations — partially migrated frameworks confuse models that might pick the wrong pattern.',
     'CLAUDE.md', 'Boris', 'https://youtu.be/julbw1JuAz0?t=1112', '2026-03-04', False),
    ('Use settings.json for harness-enforced behavior',
     'Use settings.json for harness-enforced behavior (attribution, permissions, model) — don\'t put "NEVER add Co-Authored-By" in CLAUDE.md when attribution.commit: "" is deterministic.',
     'CLAUDE.md', 'davila7', 'https://x.com/dani_avila7/status/2036182734310195550', None, False),

    # AGENTS (4)
    ('Feature-specific subagents with skills',
     'Have feature-specific sub-agents (extra context) with skills (progressive disclosure) instead of general qa, backend engineer.',
     'Agents', 'Boris', 'https://x.com/bcherny/status/2007179850139000872', '2026-01-03', False),
    ('"Use subagents" to throw more compute',
     'Say "use subagents" to throw more compute at a problem — offload tasks to keep your main context clean and focused.',
     'Agents', 'Boris', 'https://x.com/bcherny/status/2017742755737555434', '2026-02-01', True),
    ('Agent teams with tmux and git worktrees',
     'Agent teams with tmux and git worktrees for parallel development — each agent gets its own isolated working copy.',
     'Agents', '—', None, None, False),
    ('Test time compute with separate context windows',
     'Use test time compute — separate context windows make results better; one agent can cause bugs and another (same model) can find them.',
     'Agents', 'Boris', 'https://x.com/bcherny/status/2031151689219321886', '2026-03-10', False),

    # COMMANDS (3)
    ('Commands for workflows over subagents',
     'Use commands for your workflows instead of sub-agents when the task stays within one context.',
     'Commands', 'Boris', 'https://x.com/bcherny/status/2007179847949500714', '2026-01-03', False),
    ('Slash commands for inner loop workflows',
     'Use slash commands for every "inner loop" workflow you do many times a day — saves repeated prompting, commands live in .claude/commands/ and are checked into git.',
     'Commands', 'Boris', 'https://x.com/bcherny/status/2007179847949500714', '2026-01-03', False),
    ('Turn repeated actions into skill or command',
     'If you do something more than once a day, turn it into a skill or command — build /techdebt, context-dump, or analytics commands.',
     'Commands', 'Boris', 'https://x.com/bcherny/status/2017742748984742078', '2026-02-01', False),

    # SKILLS (9)
    ('context: fork for isolated skill run',
     'Use context: fork to run a skill in an isolated subagent context — main context only sees the final result, not intermediate tool calls.',
     'Skills', 'Lydia', 'https://x.com/lydiahallie/status/2033603164398883042', None, False),
    ('Skills in subfolders for monorepos',
     'Use skills in subfolders for monorepos — keeps skills scoped to the right packages.',
     'Skills', '—', 'https://github.com/shanraisshan/claude-code-best-practice/blob/main/reports/claude-skills-for-larger-mono-repos.md', None, False),
    ('Skills are folders with subdirectories',
     'Skills are folders, not files — use references/, scripts/, examples/ subdirectories for progressive disclosure.',
     'Skills', 'Thariq', 'https://x.com/trq212/status/2033949937936085378', None, False),
    ('Gotchas section in every skill',
     'Build a Gotchas section in every skill — highest-signal content, add Claude\'s failure points over time.',
     'Skills', 'Thariq', 'https://x.com/trq212/status/2033949937936085378', None, False),
    ('Skill description field is a trigger',
     'Skill description field is a trigger, not a summary — write it for the model ("when should I fire?")',
     'Skills', 'Thariq', 'https://x.com/trq212/status/2033949937936085378', None, False),
    ('Don\'t state the obvious in skills',
     'Don\'t state the obvious in skills — focus on what pushes Claude out of its default behavior.',
     'Skills', 'Thariq', 'https://x.com/trq212/status/2033949937936085378', None, True),
    ('Don\'t railroad Claude in skills',
     'Don\'t railroad Claude in skills — give goals and constraints, not prescriptive step-by-step instructions.',
     'Skills', 'Thariq', 'https://x.com/trq212/status/2033949937936085378', None, True),
    ('Include scripts and libraries in skills',
     'Include scripts and libraries in skills so Claude composes rather than reconstructs boilerplate.',
     'Skills', 'Thariq', 'https://x.com/trq212/status/2033949937936085378', None, False),
    ('!command in SKILL.md for dynamic shell output',
     'Embed !command in SKILL.md to inject dynamic shell output into the prompt — Claude runs it on invocation and the model only sees the result.',
     'Skills', 'Lydia', 'https://x.com/lydiahallie/status/2034337963820327017', None, False),

    # HOOKS (5)
    ('On-demand hooks in skills',
     'Use on-demand hooks in skills — /careful blocks destructive commands, /freeze blocks edits outside a directory.',
     'Hooks', 'Thariq', 'https://x.com/trq212/status/2033949937936085378', None, False),
    ('Measure skill usage with PreToolUse hook',
     'Measure skill usage with a PreToolUse hook to find popular or under-triggering skills.',
     'Hooks', 'Thariq', 'https://x.com/trq212/status/2033949937936085378', None, False),
    ('PostToolUse hook for auto-formatting',
     'Use a PostToolUse hook to auto-format code — Claude generates well-formatted code, the hook handles the last 10% to avoid CI failures.',
     'Hooks', 'Boris', 'https://x.com/bcherny/status/2007179852047335529', '2026-01-03', False),
    ('Route permission requests to Opus via hook',
     'Route permission requests to Opus via a hook — let it scan for attacks and auto-approve safe ones.',
     'Hooks', 'Boris', 'https://x.com/bcherny/status/2017742755737555434', '2026-02-01', True),
    ('Stop hook to nudge Claude to verify work',
     'Use a Stop hook to nudge Claude to keep going or verify its work at the end of a turn.',
     'Hooks', 'Boris', 'https://x.com/bcherny/status/2021701059253874861', '2026-02-12', False),

    # WORKFLOWS (6)
    ('Vanilla CC beats complex workflows for small tasks',
     'Vanilla CC is better than any workflow with smaller tasks — don\'t over-engineer.',
     'Workflows', '—', None, None, False),
    ('Use /model, /context, /usage, /config',
     'Use /model to select model and reasoning, /context to see context usage, /usage to check plan limits, /extra-usage to configure overflow billing, /config to configure settings.',
     'Workflows', 'Cat', 'https://x.com/_catwu/status/1955694117264261609', None, False),
    ('Always use thinking mode and Explanatory output style',
     'Always use thinking mode: true and Output Style: Explanatory in /config for better understanding of Claude\'s decisions.',
     'Workflows', 'Boris', 'https://x.com/bcherny/status/2007179838864666847', '2026-01-03', False),
    ('ultrathink keyword for high-effort reasoning',
     'Use ultrathink keyword in prompts for high-effort reasoning.',
     'Workflows', '—', None, None, False),
    ('/focus mode hides intermediate work',
     '/focus mode hides all intermediate work and shows only the final result — trust the model to run the right commands and just look at the outcome.',
     'Workflows', 'Boris', 'https://github.com/shanraisshan/claude-code-best-practice/blob/main/tips/claude-boris-6-tips-16-apr-26.md', '2026-04-16', False),
    ('Tune effort with Opus 4.7 adaptive thinking',
     'Tune effort level with Opus 4.7\'s adaptive thinking — low for speed and fewer tokens, max for most intelligence (slider: low · medium · high · xhigh · max).',
     'Workflows', 'Boris', 'https://github.com/shanraisshan/claude-code-best-practice/blob/main/tips/claude-boris-6-tips-16-apr-26.md', '2026-04-16', False),

    # WORKFLOWS ADVANCED (9)
    ('Use ASCII diagrams for architecture understanding',
     'Use ASCII diagrams a lot to understand your architecture.',
     'Workflows Advanced', 'Boris', 'https://x.com/bcherny/status/2017742759218794768', '2026-02-01', False),
    ('/loop for local recurring, /schedule for cloud',
     'Use /loop for local recurring monitoring (up to 7 days); use /schedule for cloud-based recurring tasks that run even when your machine is off.',
     'Workflows Advanced', '—', None, None, False),
    ('Ralph Wiggum plugin for long-running tasks',
     'Use Ralph Wiggum plugin for long-running autonomous tasks.',
     'Workflows Advanced', 'Boris', 'https://x.com/bcherny/status/2007179858435281082', '2026-01-03', False),
    ('/permissions with wildcard syntax',
     '/permissions with wildcard syntax (Bash(npm run *), Edit(/docs/**)) instead of dangerously-skip-permissions.',
     'Workflows Advanced', 'Boris', 'https://x.com/bcherny/status/2007179854077407667', '2026-01-03', False),
    ('/sandbox reduces permission prompts',
     '/sandbox to reduce permission prompts with file and network isolation — 84% reduction internally.',
     'Workflows Advanced', 'Boris', 'https://x.com/bcherny/status/2021700506465579443', '2026-02-12', False),
    ('Invest in product verification skills',
     'Invest in product verification skills (signup-flow-driver, checkout-verifier) — worth spending a week to perfect.',
     'Workflows Advanced', 'Thariq', 'https://x.com/trq212/status/2033949937936085378', None, False),
    ('Use auto mode instead of dangerously-skip-permissions',
     'Use auto mode instead of dangerously-skip-permissions — a model-based classifier decides if each command is safe and auto-approves. Shift+Tab to cycle Ask → Plan → Auto modes.',
     'Workflows Advanced', 'Boris', 'https://github.com/shanraisshan/claude-code-best-practice/blob/main/tips/claude-boris-6-tips-16-apr-26.md', '2026-04-16', True),
    ('Use /less-permission-prompts skill',
     'Use /less-permission-prompts skill to scan session history for safe bash/MCP commands that repeatedly prompt, then get a recommended allowlist to paste into settings.',
     'Workflows Advanced', 'Boris', 'https://github.com/shanraisshan/claude-code-best-practice/blob/main/tips/claude-boris-6-tips-16-apr-26.md', '2026-04-16', False),
    ('Build a /go skill for end-to-end verification',
     'Build a /go skill that (1) tests end-to-end via bash/browser/computer use (2) runs /simplify (3) puts up a PR — so when you come back, you know the code works.',
     'Workflows Advanced', 'Boris', 'https://github.com/shanraisshan/claude-code-best-practice/blob/main/tips/claude-boris-6-tips-16-apr-26.md', '2026-04-16', True),

    # GIT/PR (5)
    ('Keep PRs small and focused',
     'Keep PRs small and focused — p50 of 118 lines (141 PRs, 45K lines changed in a day), one feature per PR, easier to review and revert.',
     'Git/PR', 'Boris', 'https://x.com/bcherny/status/2038552880018538749', '2026-03-25', False),
    ('Always squash merge PRs',
     'Always squash merge PRs — clean linear history, one commit per feature, easy git revert and git bisect.',
     'Git/PR', 'Boris', 'https://x.com/bcherny/status/2038552880018538749', '2026-03-25', False),
    ('Commit often, at least once per hour',
     'Commit often — try to commit at least once per hour, as soon as task is completed, commit.',
     'Git/PR', 'Shayan', None, None, False),
    ('Tag @claude on PR to auto-generate lint rules',
     'Tag @claude on a coworker\'s PR to auto-generate lint rules for recurring review feedback — automate yourself out of code review.',
     'Git/PR', 'Boris', 'https://youtu.be/julbw1JuAz0?t=2715', '2026-03-04', True),
    ('Use /code-review for multi-agent PR analysis',
     'Use /code-review for multi-agent PR analysis — catches bugs, security vulnerabilities, and regressions before merge.',
     'Git/PR', 'Boris', 'https://x.com/bcherny/status/2031089411820228645', '2026-03-10', False),

    # DEBUGGING (7)
    ('Take screenshots and share with Claude',
     'Make it a habit to take screenshots and share with Claude whenever you are stuck with any issue.',
     'Debugging', 'Shayan', None, None, False),
    ('Use MCP to let Claude see Chrome console logs',
     'Use MCP (Claude in Chrome, Playwright, Chrome DevTools) to let Claude see Chrome console logs on its own.',
     'Debugging', '—', None, None, False),
    ('Run terminal as background task for logs',
     'Always ask Claude to run the terminal (you want to see logs of) as a background task for better debugging.',
     'Debugging', '—', None, None, False),
    ('/doctor for installation diagnostics',
     '/doctor to diagnose installation, authentication, and configuration issues.',
     'Debugging', '—', None, None, False),
    ('Fix compaction error with 1M model',
     'Error during compaction can be resolved by using /model to select a 1M token model, then running /compact.',
     'Debugging', '—', None, None, False),
    ('Cross-model workflow for QA',
     'Use a cross-model workflow for QA — e.g. Codex for plan and implementation review.',
     'Debugging', '—', None, None, False),
    ('Agentic search beats RAG for code',
     'Agentic search (glob + grep) beats RAG — Claude Code tried and discarded vector databases because code drifts out of sync and permissions are complex.',
     'Debugging', 'Boris', 'https://youtu.be/julbw1JuAz0?t=3095', '2026-03-04', False),

    # UTILITIES (5)
    ('Use iTerm/Ghostty/tmux instead of IDE',
     'Use iTerm/Ghostty/tmux terminals instead of IDE (VS Code/Cursor) for best Claude Code experience.',
     'Utilities', 'Boris', 'https://x.com/bcherny/status/2017742753971769626', '2026-02-01', False),
    ('/voice or Wispr Flow for voice prompting',
     '/voice or Wispr Flow for voice prompting (10x productivity).',
     'Utilities', 'Boris', 'https://x.com/bcherny/status/2038454362226467112', '2026-03-30', False),
    ('claude-code-hooks for Claude feedback',
     'Use claude-code-hooks repo for Claude feedback hooks.',
     'Utilities', 'Shayan', None, None, False),
    ('Status line for context awareness',
     'Use status line for context awareness and fast compacting.',
     'Utilities', 'Boris', 'https://x.com/bcherny/status/2021700784019452195', '2026-02-12', False),
    ('Explore settings.json features',
     'Explore settings.json features like Plans Directory, Spinner Verbs for a personalized experience.',
     'Utilities', 'Boris', 'https://x.com/bcherny/status/2021701145023197516', '2026-02-12', False),

    # DAILY (2)
    ('Update Claude Code daily',
     'Update Claude Code daily to get the latest features and fixes.',
     'Daily', 'Shayan', None, None, False),
    ('Start your day reading the changelog',
     'Start your day by reading the Claude Code changelog.',
     'Daily', 'Shayan', None, None, False),
]

headers = {
    'Authorization': f'Bearer {KEY}',
    'Notion-Version': '2022-06-28',
    'Content-Type': 'application/json'
}

ok = 0
for name, body, category, author, source_url, source_date, no_babysit in tips:
    props = {
        'Name': {'title': [{'text': {'content': name}}]},
        'Body_EN': {'rich_text': [{'text': {'content': body}}]},
        'Category': {'select': {'name': category}},
        'Author': {'select': {'name': author}},
        'NoBabysit': {'checkbox': no_babysit},
        'Status': {'select': {'name': 'draft'}},
    }
    if source_url:
        props['Source_URL'] = {'url': source_url}
    if source_date:
        props['Source_Date'] = {'date': {'start': source_date}}

    payload = json.dumps({'parent': {'database_id': DB_TIPS}, 'properties': props}).encode()
    req = urllib.request.Request(
        'https://api.notion.com/v1/pages',
        data=payload, headers=headers, method='POST'
    )
    try:
        with urllib.request.urlopen(req) as r:
            d = json.load(r)
            if 'id' in d:
                ok += 1
                print(f'  OK  [{category}] {name[:60]}')
            else:
                print(f'  ERR {name}: {d.get("message")}')
    except Exception as e:
        print(f'  EXC {name}: {e}')
    time.sleep(0.35)

print(f'\nBBP_Tips: {ok}/{len(tips)} wierszy dodanych')
