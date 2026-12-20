# Agentic AI-Based Multi-Agent Advertising Intelligence and CTR Optimization System

A supervisor agent (LangGraph) routes requests to specialised agents — Data Analyst,
ML Engineer, Evaluation, Campaign Analyst — plus a RAG knowledge assistant. The system
predicts click probability, explains predictions with SHAP, checks its own model quality
with one bounded retry, and drafts recommendations that a human must approve.
It never spends money and never connects to live ad accounts.

## Team
| Member | ID | Role |
|---|---|---|
| Muhammad Furqan Shaukat | SE231026 | Product Manager / Scrum Master |
| Rao Miran | SE231031 | DevOps and Cloud Engineer |
| Muhammad Ahmed Baig | SE231001 | Software Engineer / Full-Stack Developer |
| Khuzaima Saqib | SE231009 | SQA Engineer |

Supervisor: Dr. Zafar Nasir, DHA Suffa University.

## Architecture (locked decisions)
- Core first: clean Python modules behind a written API contract (`docs/api-contract.md`).
- Frontend: React (web), built against mock API responses. No Streamlit.
- Backend: FastAPI at the last stage, wrapping the core modules.
- Agents: LangGraph, deterministic routing, LLM outputs schema-validated (Pydantic).
- ML: CatBoost/LightGBM first, leakage-safe protocol (time split, out-of-fold encoding),
  calibrated probabilities, SHAP explanations.
- RAG: pgvector (PostgreSQL), hybrid retrieval, citations validated, refusal path.
- Security: least-privilege tools, no raw CSV text to the LLM, human approval gate,
  OWASP LLM Top 10 + OWASP API Top 10 as checklists.

## Setup
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # fill in keys locally; never commit .env
pytest                           # run tests
```

## Repository layout
```
src/ctr_system/   core modules (data, ml, agents, rag, config)
tests/            pytest suite (fake LLM, synthetic fixtures)
docs/             API contract, decision log, backlog
scripts/          dataset download / EDA runners
.github/          CI workflow (lint + tests on every push)
```

## Rules
- No direct pushes to `main`; pull requests reviewed by a second member.
- Secrets never in git. Datasets never committed (download via script).
- Every tool/feature change recorded in `docs/decision-log.md`.
