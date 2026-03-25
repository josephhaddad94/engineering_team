# Engineering Team

A multi-agent code generation system built with [CrewAI](https://crewai.com). Four AI agents collaborate in sequence to turn natural-language requirements into a working Python module, unit tests, and a Gradio demo UI.

## How It Works

The crew runs a sequential pipeline of four agents:

| Agent | Role | Output |
|---|---|---|
| **Engineering Lead** | Produces a detailed design document from requirements | `output/{module}_design.md` |
| **Backend Engineer** | Implements the design as a self-contained Python module | `output/{module}.py` |
| **Frontend Engineer** | Builds a simple Gradio UI that demonstrates the module | `output/app.py` |
| **Test Engineer** | Writes pytest unit tests for the module | `output/test_{module}.py` |

## Prerequisites

- Python >= 3.10, < 3.14
- [uv](https://docs.astral.sh/uv/) for dependency management
- An Anthropic API key

## Setup

```bash
cd engineering_team
cp .env.example .env   # Add your ANTHROPIC_API_KEY
uv sync
```

## Running

**Web UI (Gradio):**

```bash
uv run engineering_team
```

Opens a browser interface where you provide:
- An idea and/or requirements (natural language)
- A module filename (e.g., `account`)
- A class name (e.g., `Account`)

**Programmatic:**

```python
from engineering_team.main import run_crew

paths = run_crew(
    idea="Trading account simulator",
    requirements_text="Manage deposits, withdrawals, buy/sell shares...",
    module_name="account",
    class_name="Account",
)
```

## Project Structure

```
engineering_team/
├── src/engineering_team/
│   ├── crew.py          # Agent and task wiring
│   ├── main.py          # Crew execution and orchestration
│   ├── gradio_ui.py     # Web interface
│   └── config/
│       ├── agents.yaml  # Agent roles, goals, LLM config
│       └── tasks.yaml   # Task descriptions and output files
├── pyproject.toml
└── .env                 # API keys (not committed)
```

## Configuration

All agents use `anthropic/claude-sonnet-4-6` by default. To change the model, edit `src/engineering_team/config/agents.yaml`.

## Built With

- [CrewAI](https://docs.crewai.com) — multi-agent orchestration
- [Gradio](https://gradio.app) — web UI
- [Anthropic Claude](https://docs.anthropic.com) — LLM backend
