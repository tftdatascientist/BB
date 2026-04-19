# BB — Boris Best

Interaktywna baza wiedzy dobrych praktyk Claude Code — moduł systemu [CEM](https://github.com/tftdatascientist/claude-env-manager). Zbudowana na repozytorium [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice) agregującym tipy Borisa Cherny (Head of Claude Code, Anthropic) i zespołu.

## Co to jest

BB składa się z 6 podmodułów:

| Moduł | Status | Rola |
|-------|--------|------|
| **BBP** | ✅ MVP gotowe | Notion — kuratorska baza wiedzy (źródło prawdy) |
| **OBS** | 🔒 Zablokowane | Obsidian vault RAG dla Claude Code |
| **COA** | ⏳ Planowane | Konsultant architektury CC (Claude Code + BBP) |
| **ISO** | ⏳ Planowane | Walidator zgodności z best practices (Python + CC) |
| **TEM** | ⏳ Planowane | Generator nowych projektów CC ze szablonów |
| **CZY** | ⏳ Planowane | Losowe ciekawostki przy starcie CEM |

> **OBS zablokowane** do czasu dołączenia do projektu architektury RAG w Obsidianie wg Andreja Karpathiego.

## BBP — baza w Notion

**164 wpisy** w 6 powiązanych bazach na stronie BBP w Notion:

| Baza | Wpisy | Zawartość |
|------|-------|-----------|
| `BBP_Tips` | 83 | Tipy z 15 kategorii (Prompting, Planning, Context, Session, CLAUDE.md, Agents, Commands, Skills, Hooks, Workflows, Git/PR, Debugging, Utilities, Daily…) |
| `BBP_Concepts` | 35 | Koncepty CC: 13 core (Subagents, Commands, Skills, Hooks, MCP, Settings, Memory…) + 22 hot features (Routines, Ultrareview, Auto Mode, Agent SDK…) |
| `BBP_BestPractices` | 8 | Szczegółowe przewodniki z katalogu best-practice/ |
| `BBP_Reports` | 10 | Raporty analityczne i studia przypadków |
| `BBP_Workflows` | 15 | Dev workflows: własne (Orchestration, RPI, Cross-Model) + zewnętrzne (ECC, Superpowers, BMAD…) |
| `BBP_Questions` | 13 | "Billion-Dollar Questions" — otwarte pytania community |

Każdy wpis ma:
- `Body_EN` — pełna treść (angielski, oryginał)
- `Body_PL` — tłumaczenie na polski (wypełniane docelowo)
- `Source_URL` — link do źródła w repo Shana lub tweeta/artykułu
- Relacje między bazami (Tips ↔ Concepts M:N)

## Struktura repozytorium

```
BB/
  README.md          # ten plik
  CHANGELOG.md       # historia zmian
  ARCHITECTURE.md    # architektura 6 podmodułów BB
  CLAUDE.md          # instrukcje dla Claude Code
  STATUS.md          # aktualny stan prac
  PLAN.md            # plan bieżącego zadania
  INVENTORY.md       # inwentaryzacja treści repo Shana
  TAXONOMY.md        # taksonomia encji BBP (schemat baz)
  scripts/
    fill_concepts.py # ekstrakcja BBP_Concepts → Notion
    fill_tips.py     # ekstrakcja BBP_Tips → Notion
    fill_rest.py     # ekstrakcja pozostałych 4 baz → Notion
```

## Uruchomienie skryptów

Skrypty wymagają zmiennej środowiskowej `NOTION_KEY` (klucz integracji Notion):

```bash
export NOTION_KEY=ntn_...
python scripts/fill_concepts.py
python scripts/fill_tips.py
python scripts/fill_rest.py
```

> Klucz nigdy nie jest przechowywany w kodzie — wyłącznie przez zmienną środowiskową.

## Źródło wiedzy

Całość treści pochodzi z repozytorium Shana Raisshana:
**[shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice)**

Autorzy tipów: Boris Cherny, Thariq (Anthropic), Cat Wu, Lydia Hallie, Dex Horthy, Noah, Shayan i społeczność.

## Powiązania

- **CEM** — [claude-env-manager](https://github.com/tftdatascientist/claude-env-manager) — aplikacja desktopowa spinająca wszystkie moduły
- **Notion BBP** — strona BBP w workspace (dostęp przez Notion MCP)
- **Źródło** — [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice)
