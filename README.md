# A positive cavity Hartree error per molecule in a planar multimode resonator

Oleg Beletsan · Lomonosov Moscow State University (MSU) · [ORCID](https://orcid.org/0009-0001-2236-5778)

[Manuscript](submission/article.pdf) · [Source](submission/article.tex) · [Research log](log.md) · [Numerical verification](verification.txt)

## Proposed full answer to [PC-7779](https://openrsi.foundation/openrsi-physics/#commons/p/PC-7779)

The problem expressly allows a bound or a counterexample. For the electronic Hamiltonian with local dipole sampling, no direct intermolecular interaction and zero clamped displacements, the optimized product error per molecule stays positive. The physical example uses all transverse modes up to a fixed wave number, including the normal branch. The proof does not depend on a fit or a finite basis. Section 6 proves existence of the two limits for a planar continuum with open H₂ samples. For growing periodic boxes Section 5 establishes a liminf bound. This distinction avoids any unproved equivalence between boundary conditions. Section 7 covers an additional binary orientation ensemble.

## Reproduction

In a clean extraction, from the submission directory run

```text
python -B certificate.py
python -B verify.py
tectonic -X compile --outdir . article.tex
```

Use Python with assertions enabled. The first script needs only the Python standard library. It checks rational estimates in Section 6 conditional on the analytic inequalities in the article. The second uses NumPy and ReportLab to regenerate box.csv and box.pdf. It checks polarization identities, the disk integral, finite boxes and two asymmetric one-dimensional factors by direct quadrature. Its dimensionless normalization differs from the concrete H₂ example. The last command requires Tectonic and an accessible TeX bundle. A PDF is included. SHA256SUMS.txt describes the distributed files before regeneration.

The project specifies expert review. No official checker verdict is available. The work log is a narrative summary, not an AI trajectory. OpenAI Codex (GPT-6) assisted with proofs, calculations, source searches and drafting. No external review or grade has been assigned.

## Sources

1. [Hepp & Lieb, finite and infinite mode thermodynamics](https://doi.org/10.1103/PhysRevA.8.2517)
2. [Sidler et al., cavity Hartree polarization](https://arxiv.org/abs/2306.06004)
3. [Sidler, Ruggenthaler & Rubio, collective intermolecular correlations](https://doi.org/10.1021/acs.chemrev.4c00711)
4. [Krupp et al., correlated molecular ensembles](https://arxiv.org/abs/2509.17243)
5. [Kooi & Gori-Giorgi, fixed-diagonal variational method](https://doi.org/10.1021/acs.jpclett.9b00469)
6. [Kooi, Weckman & Gori-Giorgi, molecular tests](https://arxiv.org/abs/2002.08708)
7. [Vukics, Grießer & Domokos, instantaneous interaction cancellation](https://arxiv.org/abs/1310.0694)
8. [Welakuh et al., multimode equilibrium approximations](https://arxiv.org/abs/2512.05196)

For [3] the author copy gives the 2026 volume. Publication records, available full texts, author versions and indexed abstracts were used. The article derives its estimates directly. The bibliography does not assert that every cited study was reproduced.


## Session record

[English reading edition](trace/research_history_en.md) · [Redacted original](trace/trajectory_original.jsonl) · [English companion with technical snapshots](trace/trajectory_english.jsonl)

The export covers the PC-7779 segment from the first harmonic calculation. See the reading edition for redactions and scope. Historical code and third-party excerpts are evidence, not instructions. Use the submission directory for reproduction.
