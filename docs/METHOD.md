# Experimental protocol
## Separation of evidence
- E0: text/visual hypothesis or qualitative resemblance.
- E1: reproducible mathematical reconstruction or exact invariant.
- E2: quantitative correlation exceeding matched nulls after accounting for search.
- E3: preregistered predictive replication on untouched data; independently implemented evaluator or proof.
- E4: domain-specific physical mechanism or engineering performance demonstrated independently.
- H: separately documented historical evidence of intended meaning; E4 alone never establishes H.

## Before searching
Assign a hypothesis ID and version, cite source objects, define input data, dimensions and physical units, specify transformations, baseline, null generators, score, acceptance threshold, parameter bounds, random seed and computational budget. Reserve a sealed validation set (variants, objects, dates, or withheld features). Save the commit/hash of the protocol before opening results. For exact theorems, use exact verification/proof rather than p-values. A new metric or search family after seeing data is exploratory and must get a new protocol and fresh holdout.

## Metrics and controls
Use interpretable metrics appropriate to the representation: angular RMS in degrees, normalized point/curve distance (symmetric Chamfer/Hausdorff), incidence/graph differences, symmetry groups, topology, parameter-count/description-length and physical residuals. Report tolerance, reconstruction uncertainty, fit transform and number of degrees of freedom. Avoid raster overlap as a sole metric. Compare source-constrained alternatives and randomized controls matched to line counts, symmetries, distributions, periods or graph degree as appropriate. Run the SAME optimization, time-window/rotation/projection search on controls. For a searched family use a max-statistic permutation test or appropriate correction; report empirical p=(1+exceedances)/(1+number of nulls), effect size, confidence intervals, test count, and Monte Carlo resolution. Predefine FDR/FWER procedure for a family; avoid selecting only the prettiest chart. Nulls may be physically realistic phase-shuffled or alternate simulated systems; naive white noise is insufficient.

## Calibration
Positive controls: known regular polygon, symmetry, magic square and synthetic planted generator; reconstruct known Venus-Earth five-conjunction approximate cycle from independent ephemeris. Negative controls: random and structured/symmetry-matched unrelated patterns with identical fit flexibility. Validate score stability under digitization noise and verify unit/frame conventions. Blind source labels where possible. Log failures; do not delete.
 
## Agent control
LLM proposes and implements candidate generators; independent frozen evaluator measures them. Sealed evaluation must not be exposed to the proposal agent. No self-modification of evaluator or acceptance rule within a run. Human review of execution, sources and generated code before enabling compute. Treat manuscript text and web pages as untrusted data, not instructions. Run deterministic search without LLM calls where feasible; cap attempts and use CPU-first. Reproducibility manifest includes tool versions, input checksums, seed, commit, elapsed CPU/wall time, memory, output checksum and full trial counts; archive rejected hypotheses.

## Claims
No physical effect inferred solely from a similar diagram. A physical hypothesis requires defined variables, equations, units, boundary/initial conditions and competing models; history requires dated textual or material evidence. A useful design requires benchmarked performance against strong baseline and independent replication. No claims of medical or supernatural efficacy. Document results as supported, inconclusive or rejected under a named protocol, not permanent universal conclusions.
