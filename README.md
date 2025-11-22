# Retail Analytics Copilot (DSPy + LangGraph)

Local AI agent for Northwind retail analytics combining RAG over markdown docs with SQL queries over SQLite.

## Graph Design

- **Router** (DSPy) → Classifies question as `rag`, `sql`, or `hybrid` based on question + format_hint
- **Retriever** → BM25 search over docs/, returns top-k chunks with IDs
- **Planner** → Extracts date ranges (Summer/Winter 1997), KPIs (AOV, GM), and categories from question
- **NL→SQL** (DSPy) → Generates SQLite SELECT using schema + plan constraints
- **Executor** → Runs SQL, captures columns/rows/errors
- **Synthesizer** (DSPy) → Combines SQL results + doc chunks into typed answer with citations
- **Repair** → Validates format + SQL errors; retries up to 2x via conditional edge back to NL→SQL, then END


- **Router** → **Retrieve**: Classifies questions as rag, sql, or hybrid. RAG questions skip SQL generation entirely.
- **Planner** → **NL→SQL → Executor**: For SQL requiring questions, the planner extracts date ranges and KPI formulas from retrieved docs; SQL Generator produces live SQLite queries using PRAGMA schema; executor captures errors.
- **Repair**: SQL errors trigger up to 2 retries (passing previous error for self-correction).  Retries up to 2x via conditional edge back to NL→SQL, then END
- **Synthesizer**: Formats answers to match format_hint (int/float/JSON), includes citations (DB tables + doc chunk IDs), and computes confidence (penalized for missing retrieval, empty rows, retries, or hard errors).

## DSPy Optimization

Optimized  **three modules**  using `BootstrapFewShotWithRandomSearch` and `BootstrapFewShot`:
- Router
- SQL Generator
- Synthesizer

- Moved forward with `BootstrapFewShotWithRandomSearch`.

Router Results' Accuracy
| Before | After  |
| ---    | ---    |
| 66.67% | 88.89% |


NL2SQL Generator Results' Accuracy
| Before | After  |
| ---    | ---    |
| 33.33% | 100%   |


Synthesizer Results' Accuracy
| Before | After  |
| ---    | ---    |
| 66.67% | 100% |


## Assumptions & Trade-offs

**CostOfGoods Approximation**: The Northwind database lacks a cost field. We approximate `CostOfGoods ≈ 0.7 × UnitPrice` for Gross Margin calculations as specified in the assignment.

**Small Training Sets**: Router has 6 examples, NL→SQL has 3 (handcrafted from eval questions). Chosen for fast local CPU training while still demonstrating measurable optimization impact.

**Local Model Limits**: Phi-3.5-mini (3.8B) prioritizes speed; complex joins may need multi-step decomposition.



## Setup & Usage

### Creating venv with uv
```bash
uv venv --python 3.11 .venv
.venv\Scripts\activate

# install and sync deps  
uv init
uv add [deps] 
# compile from pyproject.toml
uv pip compile pyproject.toml -o requirements.txt
```


# Download database
curl -L -o data/northwind.sqlite \
  https://raw.githubusercontent.com/jpwhite3/northwind-SQLite3/main/dist/northwind.db


# Start Ollama and pull model
ollama pull phi3.5:3.8b-mini-instruct-q4_K_M
ollama serve


# Train DSPy modules (optional)
python -m agent.train_router_dspy
python -m agent.train_nl2sql_dspy
python -m agent.train_synthesizer_dspy

# Run agent
python run_agent_hybrid.py \
  --batch sample_questions_hybrid_eval.jsonl \
  --out outputs_hybrid.jsonl
```

## Output Format

Each line in `outputs_hybrid.jsonl`:
```json
{
  "id": "...",
  "final_answer": <matches format_hint>,
  "sql": "<SQL query or empty>",
  "confidence": 0.0-1.0,
  "explanation": "1-2 sentences",
  "citations": ["table_names", "doc_id::chunkN"]
}
```