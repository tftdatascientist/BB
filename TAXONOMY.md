<!-- TAXONOMY v1.0 — taksonomia encji bazy BBP -->
<!-- data: 2026-04-19 -->

## Zatwierdzone decyzje architektoniczne

- Tip + Concept = **osobne bazy** z relacją M:N
- TipSet = **property w Tip** (Source: autor + data + link)
- Workflows zewnętrzne = **osobna baza** z metadanymi
- Treść: **pełna** (Body_EN + Body_PL)
- Języki: property `Body_PL` w każdej bazie treściowej — wypełniane stopniowo, nie blokuje MVP

---

## Encje (bazy Notion)

### 1. `BBP_Tips` — 82 wiersze

Pojedynczy tip/porada. Podstawowa encja wiedzy.

| Property | Typ Notion | Wymagana | Opis |
|----------|-----------|---------|------|
| `Name` | Title | tak | Skrócona treść tipu (max ~100 znaków) |
| `Body_EN` | Rich Text | tak | Pełna treść tipu w języku angielskim (oryginał) |
| `Body_PL` | Rich Text | nie (docelowe) | Tłumaczenie na polski |
| `Category` | Select | tak | Jedna z 15 kategorii (patrz niżej) |
| `Concepts` | Relation → `BBP_Concepts` | tak | Do jakich konceptów należy tip |
| `Author` | Select | tak | Boris / Thariq / Cat / Lydia / Dex / Shayan / davila7 / Noah / Community / — |
| `Source_URL` | URL | tak | Link do tweeta / artykułu / sekcji README |
| `Source_Date` | Date | nie | Data publikacji źródła (wypełniana gdy znana) |
| `NoBabysit` | Checkbox | nie | True gdy tip ma znacznik 🚫👶 |
| `Status` | Select | tak | `draft` / `reviewed` / `translated` |

**Wartości `Category` (15):**
Prompting, Planning, Context, Session, CLAUDE.md, Agents, Commands, Skills, Hooks, Workflows, Workflows Advanced, Git/PR, Debugging, Utilities, Daily

---

### 2. `BBP_Concepts` — ~35 wierszy

Encja konceptualna CC (Subagents, Commands, Skills, itd.). Źródło prawdy o tym *czym* jest dany feature.

| Property | Typ Notion | Wymagana | Opis |
|----------|-----------|---------|------|
| `Name` | Title | tak | Nazwa konceptu (Subagents, Commands, Skills, ...) |
| `Body_EN` | Rich Text | tak | Opis konceptu — co to jest, do czego służy (z best-practice/) |
| `Body_PL` | Rich Text | nie (docelowe) | Tłumaczenie |
| `Type` | Select | tak | `core` / `hot` (Hot Features z README) |
| `Status_CC` | Select | nie | `stable` / `beta` / `deprecated` |
| `BP_File` | URL | nie | Link do pliku best-practice/ w repo |
| `Impl_File` | URL | nie | Link do pliku implementation/ w repo |
| `Docs_URL` | URL | nie | Link do oficjalnej dokumentacji code.claude.com |
| `Tips` | Relation → `BBP_Tips` | auto | Odwrotna relacja (wypełniana przez BBP_Tips) |
| `Frontmatter_Fields` | Number | nie | Liczba pól frontmatter (dla Subagents/Commands/Skills) |

**Przykładowe wiersze:** Subagents (core), Commands (core), Skills (core), Hooks (core), MCP Servers (core), Settings (core), Memory/CLAUDE.md (core), CLI Flags (core), Power-ups (core), Checkpointing (core), Routines (hot), Ultrareview (hot), Agent Teams (hot), Scheduled Tasks (hot), Auto Mode (hot), Git Worktrees (hot), Agent SDK (hot), Voice Dictation (hot), Computer Use (hot), Chrome (hot), Code Review (hot), Remote Control (hot), Tasks (hot), Ultraplan (hot), Channels (hot), No Flicker Mode (hot), Devcontainers (hot), Simplify & Batch (hot), Ralph Wiggum Loop (hot), Claude Code Web (hot), Slack (hot), GitHub Actions (hot)

---

### 3. `BBP_BestPractices` — 8 wierszy

Dokumenty z katalogu `best-practice/` — rozbudowane przewodniki po konkretnych featurach.

| Property | Typ Notion | Wymagana | Opis |
|----------|-----------|---------|------|
| `Name` | Title | tak | Nazwa dokumentu (np. "Subagents Best Practice") |
| `Feature` | Relation → `BBP_Concepts` | tak | Powiązany koncept |
| `Source_URL` | URL | tak | Link do pliku w repo |
| `Body_EN` | Rich Text | tak | Streszczenie / kluczowe sekcje (pełny MD zbyt duży — wyciągamy esencję) |
| `Body_PL` | Rich Text | nie (docelowe) | Tłumaczenie streszczenia |
| `Frontmatter_Count` | Number | nie | Liczba pól frontmatter (jeśli dotyczy) |
| `Official_Count` | Number | nie | Liczba oficjalnych instancji (komend/agentów/skillów) |

---

### 4. `BBP_Reports` — 10 wierszy

Dokumenty analityczne i raporty z katalogu `reports/`.

| Property | Typ Notion | Wymagana | Opis |
|----------|-----------|---------|------|
| `Name` | Title | tak | Tytuł raportu |
| `Body_EN` | Rich Text | tak | Streszczenie / główne wnioski |
| `Body_PL` | Rich Text | nie (docelowe) | Tłumaczenie |
| `Source_URL` | URL | tak | Link do pliku w repo |
| `Concepts` | Relation → `BBP_Concepts` | nie | Powiązane koncepty |

---

### 5. `BBP_Workflows` — ~15 wierszy

Zewnętrzne i własne development workflows opisane w README + development-workflows/.

| Property | Typ Notion | Wymagana | Opis |
|----------|-----------|---------|------|
| `Name` | Title | tak | Nazwa workflow (np. "Everything Claude Code") |
| `Body_EN` | Rich Text | tak | Opis — co wyróżnia, dla kogo, kiedy używać |
| `Body_PL` | Rich Text | nie (docelowe) | Tłumaczenie |
| `Repo_URL` | URL | nie | Link do GitHub repo |
| `Stars` | Number | nie | Liczba gwiazdek (przybliżona, z README) |
| `Type` | Select | tak | `external-repo` / `own` / `cross-model` / `loop` |
| `Has_Plan` | Select | nie | `agent` / `command` / `skill` / `none` |
| `Agents_Count` | Number | nie | Liczba agentów w repo |
| `Commands_Count` | Number | nie | Liczba komend w repo |
| `Skills_Count` | Number | nie | Liczba skillów w repo |
| `Source_URL` | URL | tak | Link do wpisu w README lub do pliku workflow |

**Przykładowe wiersze (własne):** Orchestration Workflow (Command→Agent→Skill), Cross-Model Workflow, RPI Workflow, Ralph Wiggum Loop
**Przykładowe wiersze (zewnętrzne):** Everything Claude Code, Superpowers, Spec Kit, gstack, GSD, BMAD-METHOD, OpenSpec, oh-my-claudecode, Compound Engineering, HumanLayer, Karpathy Workflow, Steinberger Workflow

---

### 6. `BBP_Questions` — 13 wierszy

"Billion-Dollar Questions" — otwarte pytania z repo, ważne dla community.

| Property | Typ Notion | Wymagana | Opis |
|----------|-----------|---------|------|
| `Name` | Title | tak | Treść pytania |
| `Category` | Select | tak | `Memory` / `Agents-Skills-Workflows` / `Specs-Docs` |
| `Source_URL` | URL | tak | Link do sekcji README (#billion-dollar-questions) |
| `Body_PL` | Rich Text | nie (docelowe) | Tłumaczenie pytania + ewentualny komentarz |

---

## Relacje między bazami

```
BBP_Tips ──────M:N────── BBP_Concepts
BBP_BestPractices ──1:1── BBP_Concepts
BBP_Reports ────M:N────── BBP_Concepts
BBP_Workflows ────────── (samodzielna, bez relacji do Tips/Concepts)
BBP_Questions ─────────── (samodzielna)
```

---

## Priorytet wypełniania (MVP)

| Kolejność | Baza | Uzasadnienie |
|-----------|------|--------------|
| 1 | `BBP_Concepts` | Fundament — Tips odwołują się do Concepts |
| 2 | `BBP_Tips` | Główna masa wiedzy (82 wiersze) |
| 3 | `BBP_BestPractices` | Pogłębione opisy feature'ów |
| 4 | `BBP_Reports` | Analizy / kontekst dodatkowy |
| 5 | `BBP_Workflows` | Zewnętrzne workflow |
| 6 | `BBP_Questions` | Pytania otwarte (najmniej krytyczne dla MVP) |

**Body_PL** we wszystkich bazach = ostatni etap (po zatwierdzeniu schematu i wypełnieniu treścią EN).

---

## Uwagi projektowe

- `Name` w `BBP_Tips` = skrót do ~100 znaków, żeby widok tabeli był czytelny bez otwierania wiersza
- `Body_EN` w `BBP_Tips` = oryginalna treść tipu z README (dosłownie lub lekko oczyszczona z markdown)
- `BBP_Concepts` wiersze dla Hot Features — wypełniane na podstawie README (sekcja 🔥 Hot), nie z osobnych plików BP (większość nie ma pliku BP)
- Property `NoBabysit` w Tips pozwoli filtrować tipy "dla zaawansowanych" — przyda się COA i CZY
- Schemat jest "OBS-ready": każdy wiersz dowolnej bazy da się wyeksportować jako plik MD z frontmatterem (Name → filename, properties → YAML frontmatter, Body → treść)
