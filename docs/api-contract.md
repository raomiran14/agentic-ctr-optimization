# API Contract (draft — FastAPI implements this in the final stage)

Frontend is built against mocks matching these shapes. Versioned under `/v1`.
Auth: bearer access token; approval actions require `approver` role and
object-level tenant checks on every resource.

| Method | Endpoint | Purpose | Response |
|---|---|---|---|
| POST | `/v1/datasets` | Upload campaign/impression CSV (validated, size-capped) | `201 {dataset_id, quality_report}` |
| GET | `/v1/datasets/{id}/analysis` | EDA summary (aggregates only) | `200 {summary, charts}` |
| POST | `/v1/runs` | Start agent workflow (question + dataset_id) | `202 {run_id}` |
| GET | `/v1/runs/{id}` | Poll run status/progress | `200 {status, route, metrics, recommendations}` |
| GET | `/v1/runs/{id}/events` | SSE progress stream (optional) | `text/event-stream` |
| POST | `/v1/recommendations/{id}/decision` | Approve / edit / reject (approver role) | `200 {decision, audit_id}` |
| POST | `/v1/rag/query` | Knowledge question | `200 {answer, citations[], grounded}` |
| GET | `/v1/health` | Health check | `200 {status: "ok"}` |

Rules: consistent error envelope `{error: {code, message, request_id}}`;
rate limits on upload/run/RAG endpoints; no raw CSV text is ever sent to the LLM.
