# Multi-Agent Content Creation Pipeline

A multi-agent system built with **LangGraph** that orchestrates research, writing, editing, and SEO optimization to produce high-quality content.

## Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           LANGGRAPH PIPELINE                            │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│   ┌─────────────────────────────────────────────────────────────────┐   │
│   │                     📋 SUPERVISOR AGENT                         │   │
│   │              (Central Orchestration & Routing)                   │   │
│   │                                                                  │   │
│   │  • Analyzes current state                                        │   │
│   │  • Routes to appropriate agent                                   │   │
│   │  • Manages workflow progression                                  │   │
│   │  • Detects completion condition                                  │   │
│   └──────────────────────────┬──────────────────────────────────────┘   │
│                              │                                          │
│              ┌───────────────┼───────────────┬──────────────┐          │
│              ▼               ▼               ▼              ▼          │
│   ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────┐   │
│   │ 🔍 RESEARCH  │  │ ✍️  WRITER   │  │ ✅ EDITOR    │  │ 📊 SEO   │   │
│   │    AGENT     │  │    AGENT     │  │    AGENT     │  │   AGENT  │   │
│   ├──────────────┤  ├──────────────┤  ├──────────────┤  ├──────────┤   │
│   │• Web Search  │  │• Drafting    │  │• Grammar     │  │• Keywords│   │
│   │• Analysis    │  │• Structuring │  │• Style       │  │• Meta    │   │
│   │• Synthesis   │  │• Formatting  │  │• Flow        │  │• Headers │   │
│   └──────┬───────┘  └──────┬───────┘  └──────┬───────┘  └────┬─────┘   │
│          │                 │                 │               │          │
│          └─────────────────┴─────────────────┴───────────────┘          │
│                              │                                          │
│                              ▼                                          │
│   ┌─────────────────────────────────────────────────────────────────┐   │
│   │                      📄 FINAL OUTPUT                            │   │
│   │         SEO-Optimized, Polished, Research-Backed Content        │   │
│   └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

## Quick Start

### 1. Install

```bash
cd Multi_Agentic_Research_Optim
pip install -r requirements.txt
```

### 2. Configure

Copy `.env.example` to `.env` and set:

- `OPENAI_API_KEY` (required)
- `TAVILY_API_KEY` (required)

### 3. Run

```bash
python main.py
```

Or from code:

```python
from src.graph import run_pipeline

result = run_pipeline("Your topic here", stream_console=True)
```

## LangGraph Studio

1. Install CLI: `pip install langgraph-cli`
2. Start: `langgraph dev`
3. Open `http://localhost:8123` and use the `content_pipeline` graph.

The graph is exposed via `main.py:create_content_pipeline`.

## Project Structure

```
Multi_Agentic_Research_Optim/
├── main.py                 # Entry point; re-exports create_content_pipeline for Studio
├── src/
│   ├── __init__.py
│   ├── config/             # Settings and env
│   │   ├── __init__.py
│   │   └── settings.py
│   ├── state/              # Graph state schema
│   │   ├── __init__.py
│   │   └── schema.py
│   ├── tools/              # Search, SEO, grammar tools
│   │   ├── __init__.py
│   │   ├── search.py
│   │   └── content_tools.py
│   ├── agents/             # One file per agent
│   │   ├── __init__.py
│   │   ├── supervisor.py
│   │   ├── researcher.py
│   │   ├── writer.py
│   │   ├── editor.py
│   │   └── seo.py
│   └── graph/              # LangGraph workflow
│       ├── __init__.py
│       └── pipeline.py
├── langgraph.json          # LangGraph Studio config
├── requirements.txt
└── readme.md
```

## Configuration

| Agent      | Default Model | Temperature |
|-----------|----------------|-------------|
| Supervisor| gpt-4o-mini    | 0.0         |
| Researcher| gpt-4o-mini    | 0.3         |
| Writer    | gpt-4o-mini    | 0.7         |
| Editor    | gpt-4o-mini    | 0.3         |
| SEO       | gpt-4o-mini    | 0.3         |

Override via env (e.g. `DEFAULT_MODEL`, `WRITER_TEMPERATURE`) or use `pydantic-settings` by adding `pydantic-settings>=2.0.0` and using the optional config in `src/config/settings.py`.

## Features

- **Supervisor pattern**: Single orchestrator routes to researcher → writer → editor → SEO.
- **Modular layout**: Config, state, tools, agents, and graph in separate packages.
- **Single run**: Pipeline streams once and uses the last state (no double execution).
- **LangGraph Studio**: Load graph from `main.py:create_content_pipeline`.
- **Extensible**: Add agents or tools by extending `src/agents` and `src/tools`.
