# Calibration v1 — 2026-11-29

This is an exploratory implementation check, not a preregistered discovery test. No result should be presented as new historical or physical evidence.

## Corpus
[data/catalog-v1.json](../data/catalog-v1.json) has seven provisional records: three direct digital Sanskrit construction passages, three secondary-source construction descriptions, and a Śrīcakra source lead. Two cores are reconstructed as line segments; four records retain only explicit constraints because exact geometry is underdetermined; one is a lead. No source specialist has signed off. No scans or copyrighted translations are redistributed. Gupta (2007) printed pp. 166–167, 175, 191–192 and relevant figures were consulted. For any onward historical claim, locate original editions, reconcile variants and verify with independent readers.

## Local calibration
Run from the repository root with Python 3:

    python experiments/calibrate.py

Only fixed small inputs are accepted by this script; no internet, dependencies, LLM calls, cloud jobs or generated code. It is not a general sandboxed runner. It can be used manually to reproduce this bounded calibration, despite the global experimental execution flag remaining disabled. An arbitrary-input runner still needs actual resource enforcement, approval, isolation and an independent evaluation boundary.

Planar evaluator splits segments at intersections with rational arithmetic, counts vertices, edges and components, checks E−V+C, and walks directed half-edges to count bounded face corner counts (after ignoring collinear vertices). Angular ordering uses floating-point atan2; face topology and areas use exact fractions. Only validated small connected drawings without holes are in scope. General disconnected/nested arrangements, curves, tolerance models, physical metrics and statistical nulls are future work.

- Bhauma: rational affine coordinates derived from five levels and specified joins. Physical equilateral coordinates scale x by 1/10 and y by sqrt(3)/10; affine figures preserve incidence. Using the source-reported BU=a/5 and symmetry fixes the two noncentral base points. 20 vertices, 40 edges, one component, 21 bounded faces, all triangles.
- Bhauma omitted-line negative calibration: 19 faces, 17 triangles and 2 quadrilaterals. This demonstrates sensitivity to a missing line; it is not a randomized null distribution.
- Sarvatobhadra: unnumbered 4×4 grid with both diagonals in each square; 41 vertices, 104 edges, 64 bounded triangular faces. Actual magic numbers not recovered.
- Generic triangle: one triangular bounded face.
- Gateway topology: construct square panels on a cube surface for n=1,2,3,4,5,8. Count vertices and edges and check every undirected edge has two incident faces. All six meshes have Euler characteristic 2 and total degree deficit 8. Eight degree-three vertices; all others degree four. This is known Euler topology, not a yantra-specific discovery. It demonstrates that four-door panels can be connected into a closed surface, not that the texts intended this or that portal labels match.

The results JSON records an actual local run of the script's core. No remote compute or funding used. Independent review and replication pending.

## Next discriminating tests
1. Obtain the original Merutantra/Purāścaryārṇava passages and Gaṇitakaumudī numeric arrangement; compare variants. Locate Śrīcakra primary recipes and reconstruct every reading without optimizing coordinates.
2. Implement source-agnostic geometry similarity with explicit transformations and same-search matched null controls, positive planted controls, and withheld geometries. Freeze evaluator before testing.
3. Examine four-gateway connectivity with directed portal labels, cube/torus controls, rhombic faces, holonomy and shape distortion. Establish which variants actually have prescribed labels and compatible ports; do not assume universal gateways.
4. Build separate astronomical data layer; compare Navagraha and modern-planet models, fixed epoch/frames, phase-shuffled and alternative-period controls. Only then run bounded Kaggle trials. Do not use the shared compute quota for unbounded runs.
