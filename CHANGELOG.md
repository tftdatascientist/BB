# Changelog

## [0.2.0] — 2026-04-19

### Dodano
- Strona **BBP — Boris Best Practice** w Notion (workspace DB) z 6 inline databases
- **BBP_Concepts** — 35 wierszy: 13 konceptów core + 22 hot features CC v2.1.114
- **BBP_Tips** — 83 wiersze: wszystkie tipy z README (15 kategorii, autorzy: Boris/Thariq/Cat/Lydia/Dex/Shayan/community)
- **BBP_BestPractices** — 8 wierszy: przewodniki z katalogu best-practice/
- **BBP_Reports** — 10 wierszy: raporty analityczne z katalogu reports/
- **BBP_Workflows** — 15 wierszy: własne (Orchestration/RPI/Cross-Model/Ralph Wiggum) + 11 zewnętrznych repo
- **BBP_Questions** — 13 wierszy: "Billion-Dollar Questions" z README
- Schemat relacji: Tips↔Concepts (M:N dual), BestPractices→Concepts, Reports→Concepts
- Property `Body_PL` we wszystkich bazach treściowych (wypełniane docelowo)
- Property `NoBabysit` w BBP_Tips (filtr tipów dla zaawansowanych)
- Skrypty ekstrakcji: `scripts/fill_concepts.py`, `scripts/fill_tips.py`, `scripts/fill_rest.py`
- Dokumenty robocze: `INVENTORY.md` (mapa treści repo Shana), `TAXONOMY.md` (schemat 6 baz)

### Zmieniono
- `ARCHITECTURE.md` — zaktualizowano sekcje `data_flow` i `decisions` o BBP Notion + kanał MCP
- `PLAN.md` — wszystkie kroki zadania #1 oznaczone jako ukończone; status: completed

### Bezpieczeństwo
- Klucz NOTION_KEY usunięty ze skryptów — wyłącznie przez zmienną środowiskową `NOTION_KEY`

---

## [0.1.0] — 2026-04-19

### Dodano
- Inicjalizacja modułu BB w repozytorium CEM
- `CLAUDE.md` — brief projektu, stack, zasady, kolejność priorytetów
- `ARCHITECTURE.md` — opis 6 podmodułów (BBP, OBS, COA, ISO, TEM, CZY), role i relacje
- `STATUS.md` — szablon śledzenia stanu prac
- `PLAN.md` — plan zadania #1: projekt schematu BBP w Notion
- `INVENTORY.md` — pełna inwentaryzacja treści repo shanraisshan/claude-code-best-practice (82+ tipy, 8 BP, 5 impl., 10 raportów, 9 TipSetów, 2 workflows)
- `TAXONOMY.md` — taksonomia encji: 6 baz, properties, relacje, priorytet MVP; decyzje architektoniczne zatwierdzone przez usera
