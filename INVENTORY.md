<!-- INVENTORY v1.0 — shanraisshan/claude-code-best-practice -->
<!-- wygenerowano: 2026-04-19 na podstawie stanu repo v2.1.114 -->

## Podsumowanie

Repo zawiera **82 tipy**, **8 plików best-practice**, **5 plików implementacji**, **10 raportów/artykułów**, **9 plików tipów** (autorów), **2 dev-workflows**, **1 orchestration-workflow** i warstwę przykładową (agent-teams, .claude/). Łącznie ~60 dokumentów MD + przykładowy kod.

---

## 1. CONCEPTS (README — tabela główna)

Encje konceptualne udokumentowane w README (`## CONCEPTS`):

| Concept | Dokumentacja BP | Implementacja | Opis |
|---------|----------------|---------------|------|
| **Subagents** | `best-practice/claude-subagents.md` | `implementation/claude-subagents-implementation.md` | Frontmatter (16 pól), 5 oficjalnych typów |
| **Commands** | `best-practice/claude-commands.md` | `implementation/claude-commands-implementation.md` | Frontmatter (14 pól), 75 oficjalnych komend |
| **Skills** | `best-practice/claude-skills.md` | `implementation/claude-skills-implementation.md` | Frontmatter (14 pól), 5 oficjalnych skillów |
| **Workflows** | `orchestration-workflow/orchestration-workflow.md` | (gif + svg) | Pattern Command→Agent→Skill |
| **Hooks** | `best-practice/claude-settings.md` (sekcja) | `github.com/shanraisshan/claude-code-hooks` | PreToolUse, PostToolUse, Stop |
| **MCP Servers** | `best-practice/claude-mcp.md` | `.mcp.json` | 5 polecanych serwerów, konfiguracja |
| **Plugins** | (linki zewnętrzne) | — | Paczki skillów/agentów/hooków/MCP |
| **Settings** | `best-practice/claude-settings.md` | `.claude/settings.json` | 60+ ustawień, 175+ env vars |
| **Status Line** | `github.com/shanraisshan/claude-code-status-line` | `.claude/settings.json` | Pasek kontekstu/modelu/kosztu |
| **Memory** | `best-practice/claude-memory.md` | `CLAUDE.md` | CLAUDE.md, .claude/rules/, @imports |
| **Checkpointing** | — | — | git-based, /rewind, Esc-Esc |
| **CLI Startup Flags** | `best-practice/claude-cli-startup-flags.md` | — | 16 sekcji flag, subcommands, env vars |
| **AI Terms** | zewnętrzny link | — | Agentic Engineering, Context Eng., Vibe Coding |
| **Power-ups** | `best-practice/claude-power-ups.md` | — | 10 lekcji interaktywnych (/powerup, v2.1.90) |

### 🔥 Hot Features (README — tabela Hot)

| Feature | Opis |
|---------|------|
| **Routines** (beta) | Cloud automation — `/schedule`, GitHub-triggered |
| **Ultrareview** (beta) | Cloud multi-agent code review, ~$5-20/run |
| **Devcontainers** | `.devcontainer/` — izolowane środowisko CC |
| **Channels** (beta) | Telegram/Discord/webhooks → sesja CC |
| **Ultraplan** (beta) | Cloud planning + inline comments |
| **No Flicker Mode** (beta) | `/tui fullscreen`, alt-screen rendering |
| **Auto Mode** (beta) | Shift+Tab, model-based safety classifier |
| **Computer Use** (beta) | Sterowanie ekranem macOS przez MCP |
| **Agent SDK** | Python/TypeScript SDK do budowy agentów |
| **Ralph Wiggum Loop** | Plugin autonomicznej pętli dev |
| **Chrome** (beta) | Browser automation, console logs |
| **Claude Code Web** (beta) | Cloud tasks, PR auto-fix |
| **Slack** | @Claude w Slack → sesje CC |
| **Code Review** (beta) | GitHub App, multi-agent PR analysis |
| **GitHub Actions** | CI/CD — PR reviews, issue triage |
| **Remote Control** | `/remote-control`, `/rc` — dostęp z urządzeń |
| **Agent Teams** (beta) | `implementation/claude-agent-teams-implementation.md` |
| **Scheduled Tasks** | `/loop` (lokalnie) + `/schedule` (cloud) — `implementation/claude-scheduled-tasks-implementation.md` |
| **Tasks** | `/tasks`, `~/.claude/tasks/` — multi-session tracking |
| **Voice Dictation** (beta) | `/voice`, 20 języków |
| **Simplify & Batch** | `/simplify`, `/batch` — wbudowane skille |
| **Git Worktrees** | `isolation: "worktree"`, parallel dev |

---

## 2. TIPS AND TRICKS (82 tipów, 15 kategorii)

Wszystkie tipy w README pod `## TIPS AND TRICKS`:

| Kategoria | Liczba | Anchor |
|-----------|--------|--------|
| Prompting | 3 | `#tips-prompting` |
| Planning/Specs | 6 | `#tips-planning` |
| Context | 5 | `#tips-context` |
| Session Management | 6 | `#tips-session` |
| CLAUDE.md | 7 | `#tips-claudemd` |
| Agents | 4 | `#tips-agents` |
| Commands | 3 | `#tips-commands` |
| Skills | 9 | `#tips-skills` |
| Hooks | 5 | `#tips-hooks` |
| Workflows | 6 | `#tips-workflows` |
| Workflows Advanced | 9 | `#tips-workflows-advanced` |
| Git / PR | 5 | `#tips-git-pr` |
| Debugging | 7 | `#tips-debugging` |
| Utilities | 5 | `#tips-utilities` |
| Daily | 2 | `#tips-daily` |

**Autorzy tipów:** Boris Cherny, Thariq (Anthropic), Cat Wu (Anthropic), Lydia Hallie (Anthropic), Dex Horthy (HumanLayer), Noah (Anthropic), Shayan (community), davila7 (community)

---

## 3. BEST-PRACTICE/ (8 plików)

| Plik | Zawartość kluczowa |
|------|--------------------|
| `claude-subagents.md` | 16 pól frontmatter, 5 oficjalnych typów agentów |
| `claude-commands.md` | 14 pól frontmatter, 75 oficjalnych komend |
| `claude-skills.md` | 14 pól frontmatter, 5 oficjalnych bundled skillów |
| `claude-memory.md` | Pisanie CLAUDE.md (link do Humanlayer), ładowanie w monorepo (ancestor + descendant) |
| `claude-mcp.md` | 5 polecanych serwerów (Context7, Playwright, Chrome, DeepWiki, Excalidraw), konfiguracja |
| `claude-settings.md` | 60+ ustawień (12 sekcji), 175+ env vars, hierarchia settings.json |
| `claude-power-ups.md` | 10 lekcji power-up (/powerup, od v2.1.90) |
| `claude-cli-startup-flags.md` | 16 kategorii flag CLI, subcommands, env vars |

---

## 4. IMPLEMENTATION/ (5 plików)

| Plik | Zawartość |
|------|-----------|
| `claude-subagents-implementation.md` | Przykładowy .claude/agents/ z kodem |
| `claude-commands-implementation.md` | Przykładowy .claude/commands/ |
| `claude-skills-implementation.md` | Przykładowy .claude/skills/ |
| `claude-agent-teams-implementation.md` | Konfiguracja agent teams (env var), tmux |
| `claude-scheduled-tasks-implementation.md` | /loop + /schedule — implementacja |

---

## 5. TIPS/ (9 plików — tipy autorów)

| Plik | Autor | Data | Liczba tipów |
|------|-------|------|--------------|
| `claude-boris-13-tips-03-jan-26.md` | Boris Cherny | 03/01/26 | 13 |
| `claude-boris-10-tips-01-feb-26.md` | Boris Cherny | 01/02/26 | 10 |
| `claude-boris-12-tips-12-feb-26.md` | Boris Cherny | 12/02/26 | 12 |
| `claude-boris-2-tips-25-mar-26.md` | Boris Cherny | 25/03/26 | 2 (squash merge, PR size) |
| `claude-boris-2-tips-10-mar-26.md` | Boris Cherny | 10/03/26 | 2 (code review, test time compute) |
| `claude-boris-15-tips-30-mar-26.md` | Boris Cherny | 30/03/26 | 15 |
| `claude-boris-6-tips-16-apr-26.md` | Boris Cherny | 16/04/26 | 6 (Opus 4.7, focus, /go skill) |
| `claude-thariq-tips-17-mar-26.md` | Thariq | 17/03/26 | Skills deep-dive |
| `claude-thariq-tips-16-apr-26.md` | Thariq | 16/04/26 | Session management, 1M context |

---

## 6. REPORTS/ (10 plików)

| Plik | Temat |
|------|-------|
| `claude-advanced-tool-use.md` | Zaawansowane wzorce użycia narzędzi |
| `claude-agent-command-skill.md` | Różnice Agent vs Command vs Skill |
| `claude-agent-memory.md` | Pamięć agentów |
| `claude-agent-sdk-vs-cli-system-prompts.md` | Agent SDK vs CLI — system prompts |
| `claude-global-vs-project-settings.md` | Globalne vs projektowe settings.json |
| `claude-in-chrome-v-chrome-devtools-mcp.md` | Porównanie: Chrome MCP vs DevTools MCP |
| `claude-skills-for-larger-mono-repos.md` | Skille w monorepo — podfoldery |
| `claude-usage-and-rate-limits.md` | Limity użycia i rate limits |
| `learning-journey-weather-reporter-redesign.md` | Case study: redesign projektu pogodowego |
| `llm-day-to-day-degradation.md` | Degradacja LLM w codziennym użyciu |

---

## 7. DEVELOPMENT-WORKFLOWS/ (2 + subkatalogi)

| Plik | Zawartość |
|------|-----------|
| `cross-model-workflow/cross-model-workflow.md` | Workflow Claude Code + Codex (cross-model QA) |
| `rpi/rpi-workflow.md` | RPI workflow (Research-Plan-Implement) |

**Zewnętrzne workflow (linki w README):**
- Everything Claude Code, Superpowers, Spec Kit, gstack, GSD, BMAD-METHOD, OpenSpec, oh-my-claudecode, Compound Engineering, HumanLayer
- Andrej Karpathy workflow (X link), Peter Steinberger (YouTube)
- Ralph Wiggum Loop (plugin GitHub)

---

## 8. ORCHESTRATION-WORKFLOW/

| Plik | Zawartość |
|------|-----------|
| `orchestration-workflow.md` | Szczegóły implementacji Command→Agent→Skill |
| `orchestration-workflow.svg/.gif` | Diagram i demo |
| `output.md` | Przykładowy output |

---

## 9. AGENT-TEAMS/

Przykładowe użycie agent teams:
- `agent-teams-prompt.md` — prompt orchestratora
- `output/` — przykładowe outputy

---

## 10. POZOSTAŁE PLIKI REPO

| Plik/Katalog | Zawartość |
|-------------|-----------|
| `CLAUDE.md` | Instrukcje dla CC samego siebie (meta-przykład) |
| `.claude/` | commands/, agents/, skills/ — przykłady live |
| `.mcp.json` | Konfiguracja MCP serwerów (przykład implementacji) |
| `tutorial/day0/, day1/` | Tutorial wprowadzający |
| `presentation/` | Materiały prezentacyjne |
| `videos/` | Linki do YouTube |
| `changelog/` | Historia zmian best-practice i dev-workflows |

---

## 11. BILLION-DOLLAR QUESTIONS (README)

13 otwartych pytań w sekcji `## BILLION-DOLLAR QUESTIONS`:
- 4 pytania o Memory & Instructions
- 6 pytań o Agents, Skills & Workflows  
- 3 pytania o Specs & Documentation

---

## Wnioski do schematu BBP

### Główne encje (kandydaci na "wiersze" bazy)

1. **Tip** — pojedynczy tip z sekcji TIPS (82 sztuki); atrybuty: treść, kategoria, autor, źródło-link, data, tag🚫👶
2. **Concept** — encja konceptualna (Subagents, Commands, Skills, itd.); atrybuty: nazwa, opis, lokalizacja-w-repo, link BP, link impl., status (hot/stable/beta)
3. **BestPractice** — dokument z best-practice/ (8 sztuk); atrybuty: feature, frontmatter-fields, oficjalne-instancje
4. **TipSet** — zestaw tipów jednego autora z jednej daty (9 plików tips/); atrybuty: autor, data, link-tweet/artykuł, liczba tipów
5. **Workflow** — zewnętrzny lub własny development workflow; atrybuty: nazwa, repo-link, gwiazdki, typ planu, liczba agentów/komend/skillów
6. **Report** — dokument analityczny z reports/; atrybuty: tytuł, temat, link
7. **BillionDollarQuestion** — otwarte pytanie z repo; atrybuty: treść, kategoria

### Kluczowe decyzje do uzgodnienia z userem
- Czy **Tip** i **Concept** to osobne bazy (relacja Many-to-Many), czy Tip ma property `concept` jako Select?
- Czy **TipSet** jest osobną bazą (z relacją do Tip), czy tylko property w Tip?
- Czy **Workflow** (zewnętrzne repo) wchodzi do BBP w pełni, czy tylko linki?
- Pełna treść tipu w Notion vs tylko metadane + link do źródła?
