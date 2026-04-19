<!-- STATUS v1.0 -->

## Meta
<!-- SECTION:meta -->
- project: BB (Boris Best)
- session: 1
- updated: 2026-04-19 14:30
- plan: PLAN.md
<!-- /SECTION:meta -->

## Done
<!-- SECTION:done -->
- Inwentaryzacja treści repo shanraisshan/claude-code-best-practice → `INVENTORY.md` (82 tipy, 8 BP, 5 impl., 10 raportów, 9 TipSetów, 2 workflows, Orchestration WF; kandydaci na encje BBP)
<!-- /SECTION:done -->

## Current
<!-- SECTION:current -->
- task: Podłączenie relacji Tips↔Concepts + ewentualne widoki/filtry w Notion
- files: scripts/fill_*.py
- state: WSZYSTKIE 6 baz wypełnione — Concepts 35, Tips 83, BestPractices 8, Reports 10, Workflows 15, Questions 13; relacje strukturalne w schemacie gotowe, wiązanie konkretnych Tips↔Concepts jeszcze nie zrobione
- blocker: none
- next_step: opcjonalnie — powiązać Tips z Concepts przez relację (batch update) lub zostawić do ręcznego uzupełnienia w Notion UI
<!-- /SECTION:current -->

## Next
<!-- SECTION:next -->
- [ ] Zbudowanie bazy BBP w Notion wg zatwierdzonego schematu
- [ ] Wypełnienie BBP treścią z repo (systematyczna ekstrakcja wszystkich sekcji + podlinkowanych dokumentów)
- [ ] [ZABLOKOWANE — brak architektury Karpathiego] Moduł OBS: Obsidian Vault RAG na bazie BBP + repo
- [ ] Moduł COA (COACH): konsultacje architektury CC przez Claude Code z dostępem do BBP i OBS
- [ ] Moduł ISO: walidator treści cyfrowych (Python + CC) oceniający zgodność z best practices CC
- [ ] Moduł TEM (TEMPLATES): generator nowego projektu CC ze szablonów
- [ ] Moduł CZY (CZY WIESZ ŻE): losowe ciekawostki wyświetlane przy starcie CEM
- [ ] [POST-MVP] Rozwinięcie COACH o interaktywny kurs w blokach 15-minutowych
<!-- /SECTION:next -->
