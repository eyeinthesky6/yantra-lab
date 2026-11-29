# Compute, policies, budgets and funding
Verified against provider documentation 2026-11-29. Free access is conditional, not a promise of availability. Do not submit any job or apply for access automatically.

| Option | Current documented access | Use |
|---|---|---|
| Local CPU | Existing hardware; no cloud fees | Small exact geometry, smoke tests and profiling; keep cores/memory bounded |
| Kaggle notebooks | CPU sessions up to 12h, 4 CPU cores, 30GB RAM, 20GB autosaved working disk per docs; quotas and access vary | First choice for bounded reproducible batches; no paid upgrades |
| GitHub Actions | Standard hosted runners free in public repos; public Ubuntu 4 CPU/16GB RAM; larger runners charged | Only short repository-related verification/CI/reproducibility, never bulk or continuous research |
| Google Colab | Free tier with dynamic limits and no guaranteed hardware/session duration | Optional interactive alternative, not an always-on compute service |
| BOINC Central | Application; independent researchers allowed, volunteer high-throughput, open-source software, public scientific outputs/data, non-sensitive input; typical jobs minutes to day and <=16GB RAM | Later independent parallel work units after validated code, license and approval |
| IndiaAI Compute | Subsidized application-based AI compute; early-stage researcher category requires profile/experience; no guaranteed approval or zero cost | Later if genuine AI workload and eligibility |
| Academic collaboration / institutional HPC | Allocation and approval vary | For larger validated physics, chemistry or astronomy studies |

Official references:
- [GitHub billing and usage](https://docs.github.com/en/actions/concepts/billing-and-usage)
- [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions)
- [Runner specifications](https://docs.github.com/en/actions/reference/runners/github-hosted-runners)
- [Actions limits](https://docs.github.com/en/actions/reference/limits)
- [Additional Product Terms](https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features)
- [Kaggle notebooks specifications](https://www.kaggle.com/docs/notebooks)
- [Colab FAQ](https://research.google.com/colaboratory/faq.html)
- [BOINC Central researcher application](https://boinc.berkeley.edu/central/scientist.php)
- [IndiaAI portal](https://compute.indiaai.gov.in/login)
- [IKS programme](https://old.iksindia.org/research-proposal-form.php)

## GitHub account isolation
Repository is public at initialization. Standard public runner computation does not draw from included private compute. Not exempt from concurrent job limits, storage/bandwidth policy, or restrictions on disproportionate/unrelated loads; artifacts and packages can share storage allowances and paid larger runners are not free. Public status and license are distinct. Do not change visibility, use paid runners, create large caches/artifacts, enable schedules, dispatch workflow matrices, or set up persistent compute. If CI is added after approval: one standard Ubuntu job, <=5 minutes timeout, concurrency group cancel-in-progress, no uploaded artifacts by default, PR/manual only, least privilege; explicitly confirm billing and storage before enabling. No workflow is present in scaffold.

## Initial budget proposal
Zero paid spend, zero LLM API calls by default, no always-on service, one run at a time, 2 CPU cores and 4 GiB RAM, 15 min wall-time local smoke/pilot; after approval Kaggle batches max 2 hours each, 4 cores, 8 GiB RAM, <=100 MB retained output per run, no GPU. No more than 2 batches/day before review. Respect any stricter provider quota; no retry loops or automatic provider fallback. Treat agent subscription use separately from compute; max 10% of available monthly allowance in any day AND a separately approved per-run cap, otherwise 0. These limits are proposed configuration only until enforced by a runner. Track CPU hours, elapsed time, storage, number of trials, model tokens/cost and stop reason. Fail closed when quota cannot be established, and use a global kill switch. No account keys in public repo.

## Funding
IKS Ministry of Education competitive research programme 2026–27 offered up to INR 25 lakh per project over two years; deadline 30 Jan 2026 passed, next call not assumed. Build a small corpus and evidence-backed proposal; seek an eligible principal investigator/institution and source specialists, and recheck the next official call. Possible academic collaborators in mathematics, Sanskrit and history of science, computational physics and materials science. BOINC requires a credible nonprofit/public scientific workload; not immediate cloud entitlement. IndiaAI is subsidized, not automatically free. No funding application submitted.
