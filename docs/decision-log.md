# Decision Log

| Date | Decision | Reason |
|---|---|---|
| 2026-12-20 | No Streamlit; frontend React (web) | Dashboard/approval UX is desktop-first; RN ecosystem thinner for tables/charts |
| 2026-12-20 | FastAPI backend at last stage; core modules + written API contract first | Wrapping clean modules is days of work; tangled code would force a rewrite |
| 2026-12-20 | LangGraph with deterministic routing; LLM outputs validated route enum | Code owns transitions/limits; prevents supervisor loops and token burn |
| 2026-12-20 | CatBoost/LightGBM first; deep CTR only as benchmarked experiment | GBDT cost-effective on categorical ad data; deep gains small at this scale |
| 2026-12-20 | pgvector (PostgreSQL) over ChromaDB in production | One database for app data, checkpoints, embeddings; ACL filtering in SQL |
| 2026-12-20 | Avazu sampled as primary dataset | Standard CTR benchmark; licence confirmation pending with supervisor |
| 2026-12-20 | Human approval gate; system never spends money | Security boundary and product trust feature |
