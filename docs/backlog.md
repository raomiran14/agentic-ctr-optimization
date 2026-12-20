# Product Backlog (mirror this on GitHub Projects / Trello for the board screenshot)

## Sprint 1 — Foundation (deadline was 19 Dec 2026)
- [x] S1-1 Design, architecture, stack finalised
- [x] S1-2 Industry-standards research (agents, ML, RAG, security, evaluation)
- [ ] S1-3 Dataset verified (Avazu) — licence confirmation pending with supervisor
- [ ] S1-4 Repository, structure, CI — push + evidence pending
- [ ] S1-5 Data pipeline + EDA — carried to Sprint 2
- [x] S1-6 Sprint plan Sprints 2–4 + backlog

## Sprint 2 — Data + first model (~24 Dec 2026)
- [ ] Data pipeline, cleaning, quality checks on real Avazu sample
- [ ] EDA report; time-based split
- [ ] Baseline LogReg vs CatBoost/LightGBM (ROC-AUC, log-loss)
- [ ] API contract finalised; React skeleton against mocks

## Sprint 3 — Agents + RAG + approval + frontend (~7 Jan 2027)
- [ ] ML core: encoding, bake-off, calibration, SHAP
- [ ] Supervisor + Data Analyst + ML Engineer agents
- [ ] Evaluation agent + bounded retry; Campaign Analyst
- [ ] RAG assistant with citations; approval gate + audit trail
- [ ] React screens complete against mocks; injection test corpus

## Sprint 4 — FastAPI + security + evaluation + Final (~21 Jan 2027)
- [ ] FastAPI backend, auth/RBAC, upload hardening
- [ ] Evaluation harness (agent vs pipeline, RAGAS, rubric)
- [ ] Deployment (Docker, HTTPS, backups); final report + hardcopy
