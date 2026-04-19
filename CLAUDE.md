<!-- CLAUDE v1.0 -->

# BB (Boris Best)

Interaktywna baza wiedzy dobrych praktyk Claude Code — moduł systemu CEM, oparty na repo Shana Raisshana agregującym tipy Borisa Cherny z Anthropic.

## Project
<!-- SECTION:project -->
- name: BB (Boris Best)
- type: moduł CEM / baza wiedzy
- client: własny
<!-- /SECTION:project -->

## Stack
<!-- SECTION:stack -->
- Notion (baza BBP) — dostęp przez Notion MCP (potwierdzony kanał integracji z CEM)
- Obsidian — vault RAG (moduł OBS)
- Claude Code — orchestracja, subagenci, skille, konsultacje COA
- Python — skrypt walidacyjny modułu ISO, template parser CEM
- n8n — kandydat na szynę synchronizacji Notion ↔ Obsidian (do decyzji)
- VS Code — edycja projektu
<!-- /SECTION:stack -->

## Key Files
<!-- SECTION:key_files -->
- ARCHITECTURE.md: opis 6 podmodułów BB (BBP, OBS, COA, ISO, TEM, CZY), ich ról i relacji
- STATUS.md: stan prac, aktywne zadanie, kolejka zadań
- PLAN.md: plan bieżącego zadania z STATUS.current (UWAGA: nie mylić z Plan Mode Claude Code)
- źródło wiedzy (zewnętrzne): https://github.com/shanraisshan/claude-code-best-practice
<!-- /SECTION:key_files -->

## Specifics
<!-- SECTION:specifics -->
- BB jest MODUŁEM w systemie CEM — musi wpisać się w architekturę CEM, nie żyć obok niej; przed projektowaniem BBP potwierdź jak CEM spina moduły (API, MCP, n8n)
- PLAN.md z szablonu Projektanta CC ≠ plan z Plan Mode CC — oba mechanizmy są niezależne i mogą działać równolegle; nie nadpisuj PLAN.md planem z Plan Mode bez świadomej decyzji
- Kolejność priorytetów jest sztywna: (1) projekt BBP w Notion → (2) budowa BBP + wypełnienie treścią → (3) OBS → (4) COA/ISO/TEM/CZY; nie wyprzedzaj etapów
- BLOKADA: NIE rozpoczynaj prac nad modułem OBS dopóki do projektu nie zostanie dołączona architektura bazy RAG w Obsidianie wg Andreja Karpathiego (dedykowane repozytorium GitHub) — bez niej ryzykujemy złą strukturą vaultu
- Każdy wpis w BBP musi mieć traceability do źródła (sekcja README / link / autor tipu) — BBP nie powstaje "z głowy", tylko jako kuratorska ekstrakcja z repo
- MVP modułu COA = tryb konsultacji architektury CC; interaktywny kurs w blokach 15-minutowych = osobny etap po MVP (nie wchodzi do zakresu obecnych prac)
- Wszystkie 6 podmodułów BB ma być dostępnych z poziomu CEM — BB nie jest samodzielną aplikacją
<!-- /SECTION:specifics -->
