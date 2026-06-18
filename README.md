# LLM Zoomcamp 2026 - Homework 1: Agentic RAG

Solution for Module 1 homework of [LLM Zoomcamp 2026](https://github.com/DataTalksClub/llm-zoomcamp/) by DataTalksClub.

## What this covers

- Fetching course lesson pages from GitHub using `gitsource`
- Indexing documents with `minsearch`
- Building a RAG pipeline with a modified `RAGBase` class
- Chunking long documents for better retrieval
- Building an agentic loop with a `search` tool

## Setup

**1. Install uv**

Mac/Linux:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Windows:
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**2. Clone and install dependencies**

```bash
git clone https://github.com/CalistaJajalla/llm-zoomcamp-hw1.git
cd llm-zoomcamp-hw1
uv sync
```

**3. Add your OpenAI API key**

```bash
cp .env.example .env
# open .env and replace sk-your-key-here with your real key
```

**4. Run**

```bash
uv run python homework.py
```

## Files

| File | Purpose |
|------|---------|
| `homework.py` | Main solution script - runs all 6 questions |
| `rag_helper.py` | Modified RAGBase adapted for filename/content schema, exposes token usage |
| `pyproject.toml` | Project dependencies |
| `.env.example` | Template for your API key |

## Answers

| Q | Question | Answer |
|---|----------|--------|
| Q1 | How many lesson pages? | **72** |
| Q2 | Filename of first search result? | **01-agentic-rag/lessons/14-agentic-loop.md** |
| Q3 | Input tokens for RAG query? | **7000** |
| Q4 | How many chunks (size=2000, step=1000)? | **295** |
| Q5 | Fewer tokens with chunking vs full docs? | **3x fewer** |
| Q6 | How many times did the agent call search? | **4** |

> Q1, Q2, Q4 are deterministic. Q3 and Q5 depend on API response. Q6 varies slightly per run. According to the homework guide, each run may be different so pick the closest option.
