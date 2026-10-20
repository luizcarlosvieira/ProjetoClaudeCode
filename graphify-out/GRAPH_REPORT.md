# Graph Report - ProjetoClaudeCode  (2026-10-20)

## Corpus Check
- Corpus is ~1,019 words - fits in a single context window. You may not need a graph.

## Summary
- 28 nodes · 29 edges · 4 communities (3 shown, 1 thin omitted)
- Extraction: 79% EXTRACTED · 21% INFERRED · 0% AMBIGUOUS · INFERRED: 6 edges (avg confidence: 0.82)
- Token cost: 70,196 input · 0 output

## Community Hubs (Navigation)
- Data Loading & Caching
- Tickers, Filter & Charts
- Project Setup & Sync

## God Nodes (most connected - your core abstractions)
1. `carregar_dados()` - 10 edges
2. `Charts via plotly.graph_objects in Tabs` - 4 edges
3. `TICKERS` - 3 edges
4. `CLAUDE.md Project Guide` - 2 edges
5. `Single-file Streamlit Architecture` - 2 edges
6. `GitHub Auto-sync Stop Hook` - 2 edges
7. `Fixed 1-year Date Window (START_DATE/END_DATE)` - 2 edges
8. `END_DATE` - 2 edges
9. `START_DATE` - 2 edges
10. `acoes_selecionadas (sidebar filter)` - 2 edges

## Surprising Connections (you probably didn't know these)
- `carregar_dados()` --shares_data_with--> `END_DATE`  [INFERRED]
  app.py → CLAUDE.md
- `carregar_dados()` --shares_data_with--> `START_DATE`  [INFERRED]
  app.py → CLAUDE.md
- `carregar_dados()` --shares_data_with--> `TICKERS`  [INFERRED]
  app.py → CLAUDE.md
- `carregar_dados()` --references--> `Yahoo Finance OHLCV Data`  [EXTRACTED]
  app.py → CLAUDE.md
- `carregar_dados()` --references--> `yfinance`  [EXTRACTED]
  app.py → requirements.txt

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **B3 Stock Dashboard Data Flow** — app_start_date, app_end_date, app_carregar_dados, claude_acoes_selecionadas, claude_plotly_graph_objects_charts [EXTRACTED 1.00]
- **Python Dependency Stack** — requirements_streamlit, requirements_yfinance, requirements_pandas, requirements_plotly [EXTRACTED 1.00]

## Communities (4 total, 1 thin omitted)

### Community 0 - "Data Loading & Caching"
Cohesion: 0.29
Nodes (5): carregar_dados(), END_DATE, START_DATE, Yahoo Finance OHLCV Data, yfinance

### Community 1 - "Tickers, Filter & Charts"
Cohesion: 0.25
Nodes (7): COLORS, TICKERS, acoes_selecionadas (sidebar filter), Annualized 21-day Rolling Volatility, B3 Tickers with .SA Suffix, pandas, plotly

### Community 3 - "Project Setup & Sync"
Cohesion: 0.40
Nodes (3): CLAUDE.md Project Guide, GitHub repo luizcarlosvieira/ProjetoClaudeCode, streamlit

## Knowledge Gaps
- **8 isolated node(s):** `GitHub repo luizcarlosvieira/ProjetoClaudeCode`, `COLORS`, `B3 Tickers with .SA Suffix`, `Yahoo Finance OHLCV Data`, `streamlit` (+3 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 14 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `carregar_dados()` connect `Data Loading & Caching` to `Tickers, Filter & Charts`, `app.py Imports`?**
  _High betweenness centrality (0.513) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `carregar_dados()` (e.g. with `END_DATE` and `START_DATE`) actually correct?**
  _`carregar_dados()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `GitHub repo luizcarlosvieira/ProjetoClaudeCode`, `COLORS`, `B3 Tickers with .SA Suffix` to the rest of the system?**
  _8 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `TICKERS` connect `Tickers, Filter & Charts` to `Data Loading & Caching`?**
  _High betweenness centrality (0.316) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `TICKERS` (e.g. with `carregar_dados()` and `acoes_selecionadas (sidebar filter)`) actually correct?**
  _`TICKERS` has 2 INFERRED edges - model-reasoned connections that need verification._