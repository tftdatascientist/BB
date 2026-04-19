<!-- ARCHITECTURE v1.0 -->

## Overview
<!-- SECTION:overview -->
BB (Boris Best) to moduł systemu CEM — interaktywna baza wiedzy dobrych praktyk Claude Code zbudowana na repozytorium Shana Raisshana (https://github.com/shanraisshan/claude-code-best-practice), które agreguje tipy Borisa Cherny (Head of Claude Code, Anthropic) i zespołu. BB składa się z 6 podmodułów współpracujących w ramach CEM: BBP jako źródło prawdy w Notion, OBS jako lokalny vault RAG w Obsidianie dla szybkiego kontekstu CC, oraz czterech konsumentów tej wiedzy — COA (konsultant), ISO (walidator), TEM (generator szablonów), CZY (ciekawostki). Główny przepływ: repo → BBP → OBS → konsumenci.
<!-- /SECTION:overview -->

## Components
<!-- SECTION:components -->
- BBP (Base Best Practice): Notion — kuratorska, strukturyzowana baza wiedzy zawierająca całość informacji z repo, posegregowana tak by łatwo było sięgać po informację; źródło prawdy dla pozostałych modułów; dostępna z poziomu CEM
- OBS (Obsidian RAG): dedykowany Vault zbudowany na podstawie BBP + repo, wg architektury prostej bazy RAG dla Claude Code opisanej przez Andreja Karpathiego; rola: szybki kontekst dla CC bez odpytywania Notion/API
- COA (COACH): sekcja CEM pozwalająca na konsultacje architektury CC przez Claude Code (sonnet/haiku) z dostępem do BBP i OBS; MVP = tryb konsultacji; post-MVP = interaktywny kurs w blokach 15-minutowych
- ISO: moduł hybrydowy (Python + CC) oceniający pliki MD, projekty, prompty, architekturę pod kątem zgodności z best practices; output = szczegółowa analiza + lista proponowanych poprawek
- TEM (TEMPLATES): generator nowego projektu CC ze szablonów; pomaga rozpocząć projekt zgodny z best practices od zera, w różny sposób dopasowany do typu projektu
- CZY (CZY WIESZ ŻE): moduł wyświetlający losowe ciekawostki z BBP przy starcie CEM; lekka warstwa edukacyjna w tle
<!-- /SECTION:components -->

## Data Flow
<!-- SECTION:data_flow -->
repo (shanraisshan/claude-code-best-practice) → skrypty ekstrakcji (scripts/fill_*.py, NOTION_KEY env) → BBP w Notion (6 baz: Tips/Concepts/BestPractices/Reports/Workflows/Questions, strona DB→BBP) → Notion MCP (claude.ai) → CEM i CC mają dostęp przez MCP bez dodatkowego wrappera → [ZABLOKOWANE] OBS (Obsidian vault RAG) czeka na architekturę Karpathiego → konsumenci: COA czyta BBP+OBS dla konsultacji, ISO czyta BBP dla reguł walidacji, TEM czyta BBP dla szablonów, CZY losuje z BBP (property NoBabysit=false, losowanie po wszystkich bazach) dla ciekawostek; CEM spina całość w jedno UI.
<!-- /SECTION:data_flow -->

## Decisions
<!-- SECTION:decisions -->
- Notion jako źródło prawdy (BBP): user zna narzędzie, wygodna ręczna weryfikacja i edycja bez kodu, natywny system relacji i widoków
- Obsidian jako osobna warstwa RAG (nie Notion bezpośrednio): lokalne pliki MD = szybki dostęp dla CC, zgodność z podejściem RAG Karpathiego, offline
- Modularność 6 podmodułów: każdy ma własny cykl życia; zależności kierunkowe (BBP → OBS → COA; BBP → ISO/TEM/CZY)
- Sztywna kolejność realizacji: BBP przed OBS, OBS przed COA — nie budujemy konsumentów przed dostawcami
- Blokada modułu OBS: do czasu dołączenia do projektu repozytorium Karpathiego opisującego architekturę RAG w Obsidianie, OBS nie jest projektowany ani budowany; unikamy ryzyka złego wyboru struktury vaultu
- PLAN.md (szablon Projektanta CC) vs Plan Mode CC: niezależne mechanizmy, oba dopuszczone równolegle; PLAN.md = plan dla zadania z STATUS.current, Plan Mode = wbudowany tryb CC dla analizy kodu
- MVP modułu COA = konsultacje, kurs 15-minutowy = post-MVP: trzymamy zakres MVP wąsko
- Kanał integracji BBP ↔ CEM: Notion MCP (potwierdzone) — user ma serwer skonektowany, zapis/odczyt przez MCP bez pisania własnego wrappera nad Notion API
- BBP w Notion: strona "BBP — Boris Best Practice" pod stroną DB workspace; 6 inline databases; schemat zbudowany i wypełniony (164 wiersze); klucz Notion przez zmienną NOTION_KEY (nigdy w kodzie)
- Relacje Tips↔Concepts: schemat M:N istnieje w Notion, konkretne powiązania do uzupełnienia stopniowo (ręcznie w UI lub skryptem batch)
- Języki: Body_PL property obecna we wszystkich bazach treściowych — wypełniane docelowo, nie blokuje MVP
- Szersza architektura CEM: na ten moment opisana tylko w README Projektanta CC (Projektant to jeden z modułów CEM, BB jest drugim); przy projekcie BBP pracujemy "zgrubsza" pod ten poziom opisu — formalizacja CEM nie jest przedmiotem tego projektu
<!-- /SECTION:decisions -->
