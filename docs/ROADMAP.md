# Architecture and execution sequence
Keep a Python-first research repository, no SaaS, dashboard, server, vector database, paid infrastructure or multi-agent swarm initially.

Source catalogue → normalized and source-faithful geometry → deterministic feature extractor → hypothesis registry → isolated bounded generator/search → frozen evaluator → results ledger → independent replication and report.

## Phases and gates
0. Approve charter, code license/data rights, definitions, compute budget. This PR is the documentation scaffold.
1. Locate original texts/editions and transcribe 5–10 candidate variants. Review independently. Add geometry schema with source pointers and measurement uncertainty. Do not scrape/upload copyrighted corpora.
2. Implement small Python exact geometry, graph extraction and score/null tools; benchmark with known positive and negative examples. Build a versioned experiment CLI and reproducibility manifest. Run a smoke test locally; freeze evaluator and acceptance policy before searches.
3. Run CPU-first notebook in Kaggle, initially H01/H02/H03/H04 as small bounded trials; start with three test families selected by verified source availability. Record every result. Reproduce earlier exploratory tests with correct controls.
4. Compare Agentic Scientist V3 with ShinkaEvolve/OpenEvolve only after independent evaluator and sandbox are demonstrably working. Use one orchestrator, human approved candidate code, separate sealed validation data and no general-purpose credentials. Pin version/commit; no unrestricted headless agents. No Docker on workstation requirement; prefer isolated environment if agent execution eventually approved.
5. Independently replicate candidates, formalize proofs and source claims, evaluate useful designs on realistic baselines. Escalate to BOINC/HPC or specialized physics/chemistry tools only with a concrete workload and reviewed grant/compute proposal. Quantum hardware is out of scope absent a justified problem.

## Repository layout
- docs/: charter, literature, methods, compute, tools, roadmap, pilot history
- data/: rights-aware source and geometry metadata, not unlicensed documents
- hypotheses/: registry and experiment templates
- config/: proposed resource guardrails
- experiments/: future deterministic implementations and notebooks
- results/: small manifests/summary records; no large raw arrays in git
- AGENTS.md: mandatory operating boundaries
No external packages, code execution workflow, model credentials or compute providers enabled in this scaffold.
