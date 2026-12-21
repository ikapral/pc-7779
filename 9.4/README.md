# PC-7779 · Revision 9.4

**Correlation energy beyond cavity Hartree theory in planar multimode resonators**

Oleg Beletsan · Lomonosov Moscow State University (MSU) · [ORCID](https://orcid.org/0009-0001-2236-5778)

[Manuscript](Manuscript.pdf) · [Supporting Information](Supporting-Information.pdf) · [Changes and prior work](ASSESSMENT.md)

This separate solution builds on [PC-7779, issue #2576](https://github.com/OpenRSI-Foundation/physics-commons/issues/2576). The [previously accepted version](https://github.com/ikapral/pc-7779/tree/3d4046335fe775ee64110f5c764cbb59e851c684) and its [original trajectory](https://github.com/ikapral/pc-7779/tree/3d4046335fe775ee64110f5c764cbb59e851c684/trace) remain available. The [pre-review of 9.3R](https://github.com/OpenRSI-Foundation/physics-commons/issues/2576#issuecomment-7867371081) and [invitation to submit separately](https://github.com/OpenRSI-Foundation/physics-commons/issues/2576#issuecomment-7888799100) explain the scope. See ASSESSMENT.md for the two corrections.

## Materials

* [Science archive](PC7779-9.4-science.zip) contains the manuscript, SI, LaTeX, proofs, numerical checks and spectral inputs. Extract it and run `python -X utf8 reproduce.py` with Python 3 and NumPy. [Verification output](RUN.txt) records 23 numerical scripts, including the original sign certificate and calculations without plotting dependencies.
* [Redacted trajectory archive](PC7779-9.4-trace.zip) contains timestamped research excerpts and independent internal AI checks. The [trace guide](Trace-guide.md) describes the scope and redactions.
* [Checksums](SHA256SUMS.txt) allow byte-for-byte verification of the files in this directory.

## Review map

S2–S8 and S25 give the placement and composition bounds. S15 and S37–S41 give the leading coefficient and its uniformity conditions. S30–S36 address the sharp cutoff for attaining the composition bound and the order of the optimized excess. The comparison is for the clamped electronic model specified in the problem. It does not predict a measured shift or establish the fixed-coupling periodic limit.

The author directed the project. OpenAI Codex assisted with proofs, calculations, literature searches, drafting and internal checks. This extension has not received external expert certification.
