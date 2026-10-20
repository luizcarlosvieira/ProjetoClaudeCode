# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Install dependencies
pip3 install -r requirements.txt

# Run the app
python3 -m streamlit run app.py --server.headless true

# App runs at http://localhost:8501
```

## GitHub

Repository: https://github.com/luizcarlosvieira/ProjetoClaudeCode

**Auto-sync:** A Claude Code `Stop` hook (`.claude/settings.json`) automatically runs `git add -A && git commit && git push` after each Claude Code response whenever there are pending changes. No manual commits needed during Claude Code sessions.

To push manual changes outside of Claude Code:
```bash
git add -A && git commit -m "mensagem" && git push
```

## Architecture

Single-file Streamlit app (`app.py`). All logic lives in one file — no modules, no routes, no templates.

**Data flow:**
1. `END_DATE` / `START_DATE` define the fixed 1-year window (hardcoded dates, update when needed)
2. `carregar_dados()` fetches OHLCV data from Yahoo Finance via `yfinance` using the `.SA` suffix for B3 tickers — results are cached with `@st.cache_data`
3. The sidebar checkboxes filter `acoes_selecionadas`, which drives all charts

**Key constants:**
- `TICKERS` — maps short name (e.g. `"BBAS3"`) to Yahoo Finance symbol (`"BBAS3.SA"`)
- `COLORS` — per-ticker hex colors used consistently across all charts

**Charts** are built with `plotly.graph_objects` (not `plotly.express`) and rendered via `st.plotly_chart`. Each chart lives in its own Streamlit tab. Tabs that show a single ticker use a `st.selectbox` to pick the active stock.

**Volatility** is calculated as the 21-day rolling standard deviation of daily returns, annualized by multiplying by √252.
