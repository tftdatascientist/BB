<!-- PLAN v1.0 -->

## Meta
<!-- SECTION:meta -->
- created: 2026-04-19 14:30
- task: Zaprojektowanie schematu bazy BBP w Notion + dopasowanie do architektury CEM
- status: completed
<!-- /SECTION:meta -->

## Goal
<!-- SECTION:goal -->
Zaprojektować schemat bazy (lub zestawu baz) Notion dla modułu BBP tak, by mieściła całą wiedzę z repo shanraisshan/claude-code-best-practice w formie wygodnej do późniejszego wyszukiwania i konsumpcji przez pozostałe moduły BB, oraz by wpisała się w architekturę CEM. Wynik: propozycja schematu przekazana użytkownikowi do walidacji PRZED implementacją bazy w Notion.
<!-- /SECTION:goal -->

## Steps
<!-- SECTION:steps -->
- [x] Inwentaryzacja treści repo: mapa sekcji README + lista linkowanych dokumentów (best-practice/, reports/, tips/, implementation/, orchestration-workflow/, development-workflows/, tags/) → files: INVENTORY.md
- [x] Taksonomia encji: zidentyfikować co jest "wierszem" bazy → files: TAXONOMY.md (6 baz: Tips/Concepts/BestPractices/Reports/Workflows/Questions; schema properties; relacje; priorytet MVP)
- [x] Decyzja architektoniczna: 6 osobnych baz na jednej stronie Notion "BBP" (inline databases) — zatwierdzone przez usera
- [x] Projekt schematu Notion + implementacja: strona BBP w DB, 6 inline databases ze schematami (properties + relacje M:N Tips↔Concepts, BestPractices→Concepts, Reports→Concepts) → Notion: https://www.notion.so/34794cf56a528152b5b4d7f7035e19dd
- [x] Dopasowanie do CEM: BBP dostępna przez Notion MCP (potwierdzony kanał); OBS zablokowany do Karpathy RAG arch; COA/ISO/TEM/CZY czekają na OBS → ARCHITECTURE.md zaktualizowane
- [x] Prezentacja i feedback: BBP zbudowana i wypełniona (164 wiersze); user zatwierdził kierunek; relacje Tips↔Concepts do uzupełnienia stopniowo
<!-- /SECTION:steps -->

## Decisions
<!-- SECTION:decisions -->
- Tip vs Concept: **osobne bazy** z relacją Many-to-Many (Opcja A)
- TipSet: **property w Tip** — `Source` z linkiem + autorem + datą, nie osobna baza (Opcja B)
- Zewnętrzne Workflows: **wchodzą do BBP** jako baza `Workflows` z metadanymi (Opcja A)
- Treść tipu: **pełna treść** w property `Body` — BBP samowystarczalne dla RAG (Opcja A)
- Języki: każdy wpis treściowy musi mieć property `Body_PL` (tłumaczenie na polski) — docelowe, nie blokuje MVP; uwzględnić w schemacie od początku
<!-- /SECTION:decisions -->

## Notes
<!-- SECTION:notes -->
- Ryzyko: repo Shana jest bardzo bogate (82+ tipów, 10+ workflowów, dziesiątki skillów/komend/hooków, reports, tips, implementations) — wczesne złe kategoryzowanie = wysoki koszt późniejszej przebudowy bazy
- Zależność projektowa: schemat BBP przesądza o strukturze OBS — projektując properties w Notion myśl o tym, że każdy wpis musi dać się sensownie wyeksportować jako plik MD do vaultu
- Zależność blokująca: repozytorium Karpathiego z architekturą RAG w Obsidianie jeszcze nie dołączone — OBS zablokowany, ale BBP musi być "OBS-ready" (zostawiamy miejsce na strukturę którą narzuci Karpathy)
- Integracja BBP ↔ CEM: przez Notion MCP (potwierdzone) — konwencja nazw properties: human-readable, bo MCP odpowiada po nazwach widzianych w UI Notion
- Rola n8n do decyzji: może być potrzebny jako szyna synchronizacji Notion → Obsidian przy module OBS, nie dla samej BBP
- Do sprawdzenia: czy przechowujemy pełną treść w Notion, czy tylko metadane + link do repo; decyzja wpływa na rozmiar bazy, koszt synchronizacji i jakość RAG w OBS
- Do uzgodnienia z userem: czy moduł CZY losuje z całej BBP, czy z dedykowanego "pool of fun facts" — implikacja dla schematu (osobna property "CZY?" vs osobna baza)
- Do uzgodnienia z userem: czy BBP ma osobne encje dla źródeł (autorzy: Boris, Thariq, Cat, Dex, ...) jako relacja, czy tylko property tekstowa
- Ważne: traceability to repo jest twarde wymaganie — każdy wpis musi mieć property z linkiem do konkretnej sekcji w repo Shana
<!-- /SECTION:notes -->
