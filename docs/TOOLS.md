# Scientific software landscape
Checked 2026-11-29; candidates, not installed dependencies. Check release, license, citation and sandbox requirements before adoption. Pick the smallest adequate tool per stage.

| Domain | Candidate | Why / when |
|---|---|---|
| Agentic research | [Sakana AI Agentic Scientist V3](https://github.com/SakanaAI/AI-Scientist-v3) | Task spec, ideas, investigations, ablations, sealed evaluation and reports; pilot once evaluator works |
| Evolutionary search | [ShinkaEvolve](https://github.com/SakanaAI/ShinkaEvolve), [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve) | Optimize generators against verifier; avoid installing both initially |
| Symbolic equations | [PySR](https://github.com/astroautomata/PySR), [AI Feynman](https://github.com/SJ001/AI-Feynman) | Discover low-complexity expressions; unit consistency, withheld predictions and complexity penalty |
| Dynamical discovery | [PySINDy](https://github.com/dynamicslab/pysindy) | Infer differential equations from sampled dynamics, not static diagrams alone |
| Exact mathematics | [SymPy](https://docs.sympy.org/), [SageMath](https://www.sagemath.org/) | Algebra, exact geometry, group theory, number theory; SymPy first, Sage optional |
| Geometry / graphs | [Shapely](https://shapely.readthedocs.io/), [NetworkX](https://networkx.org/), [trimesh](https://trimesh.org/) | Intersections, incidence, 3D face adjacency; exact checks separate from floating point |
| Topology | [GUDHI](https://gudhi.inria.fr/) | Persistent homology; compare shape signatures with matched controls |
| Optimization / verification | [SciPy](https://scipy.org/), [Z3](https://github.com/Z3Prover/z3), [Lean](https://lean-lang.org/) | Numerical optimization, constraint solving and formal proof when necessary |
| Astronomy / astrophysics | [NASA JPL Horizons](https://ssd.jpl.nasa.gov/horizons/), [Skyfield](https://rhodesmill.org/skyfield/), [Astropy](https://www.astropy.org/), [REBOUND](https://rebound.readthedocs.io/) | Ephemerides and reference frames; gravity simulation, resonances and perturbations; verify kernel coverage/accuracy |
| Classical physics | [SciPy](https://scipy.org/), [FEniCSx](https://fenicsproject.org/) | ODEs, PDEs, vibrations and fields; use simple analytically solvable models first |
| Chemical graph / shape | [RDKit](https://www.rdkit.org/docs/Overview.html) | Molecular graphs, conformers, descriptors; valid atom identities and bond rules required |
| Materials/crystals | [ASE](https://wiki.fysik.dtu.dk/ase/), [spglib](https://spglib.readthedocs.io/), [pymatgen](https://pymatgen.org/) | Atomic structures, lattice symmetry and candidate materials; test known crystals and feasible energetics |
| Molecular physics | [OpenMM](https://openmm.org/) | Classical molecular dynamics for well-defined force fields |
| Quantum chemistry | [PySCF](https://pyscf.org/) | Electronic structure of molecules and solids on classical computers; small motivated examples only |
| Quantum physics | [QuTiP](https://qutip.org/), [Qiskit](https://www.ibm.com/quantum/qiskit) | Model specific quantum systems/circuits on classical simulators before considering hardware |

Key research reference: [AI Feynman paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7159912/); [ShinkaEvolve ICLR 2026 paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7886b9bafe76c52fd568db10ff9772df-Abstract-Conference.html). Agentic Scientist V3 has a CPU circle-packing example, supports several headless coding agents, recommends Docker isolation and requires model credentials; native mode exists but grants agents broad execution permissions. Do not run unrestricted on a personal workstation, pass shared API keys, or assume chat subscription usage is free/unlimited. Start with manually reviewed deterministic notebooks; defer the autonomous framework until isolation, limits, evaluator and independent validation are ready. Pin exact versions when selected.

## Chemistry and quantum decision
Chemical reactions and material structure are governed by physical interactions, including quantum mechanics; they are not a replacement for gravity, geometry or other laws. Shared symmetries can be tested mathematically without claiming a direct link. A yantra graph is not a molecule unless a mapping specifies elements, bonds, geometry, feasible energy and experimental observables. Classical computers already simulate many quantum models and chemistry calculations. No quantum hardware is needed for construction, graph comparisons, ephemerides, or initial chemistry. Revisit only if a specific quantum problem, classical baseline and demonstrable need arise.
