# PC-7779 | Why a new significance assessment is requested

[Problem](https://openrsi.foundation/openrsi-physics/#commons/p/PC-7779) · [Decision on #2576](https://github.com/OpenRSI-Foundation/physics-commons/issues/2576#issuecomment-7826383213) · [Reviewed commit](https://github.com/ikapral/pc-7779/tree/3d4046335fe775ee64110f5c764cbb59e851c684)

## Result under review

The accepted example disproved a universal vanishing claim in the clamped model for a particular midplane H₂ array. It supplied a strict sign bound, with two energy-density limits for the open continuum example and a positive lower limit of the error for periodic boxes. [Community review #2581](https://github.com/OpenRSI-Foundation/physics-commons/issues/2581) and [community review #2587](https://github.com/OpenRSI-Foundation/physics-commons/issues/2587) both concern that example. The present request asks for a fresh assessment of scope and significance. It does not infer a grade from the number of reviews.

## What changes in 9.3R

| Question to verify | New contribution | Where to test it |
|---|---|---|
| Can a special choice of sites explain the failure of product exactness? | Uniformly many disjoint pairs yield a gain after optimization for arbitrary placements at finite positive density. The layers need not lie on a lattice. Thickness may grow. S25 permits neutral mixtures with bounded electron counts. | S2–S8 and S25. Test the order in which the geometric constants are fixed and why the nuclear scalar cancels. |
| Does fixed density select one limiting error? | Two separated periodic motifs at equal density can have distinct limits. | S9. Repeating each motif establishes existence separately. Alternation shows why a general limit cannot be presumed. |
| What sets the size of the error? | The difference between optimized product and exact infima at weak coupling is determined at leading order by the spatial kernel and imaginary-frequency response tensors. Theorem 5 controls the normalized remainder uniformly over size under explicit assumptions. | S15, S18–S20 and S37–S41. Check the Hilbert–Schmidt contraction, the simultaneous sign estimate and the omitted block terms. |
| Can rearrangement at fixed composition remove the excess above a composition bound? | For the balanced ternary array the optimal excess vanishes exactly up to $a\Lambda=\sqrt2\,\pi/3$. Above this value every balanced assignment incurs positive limiting excess. The optimal onset has matching order $3/2$ on both sides of the estimate. | S30–S36. Check the transfer from an integer count to spectral weight and the uniform lower bound after minimization. |

The primary mathematical answer to PC-7779 is independent of the TDHF data and of Theorems 4 and 5. The latter results address the quantitative and structural questions that remain after establishing the sign.

## What the quantitative comparison means

For a periodic midplane array with equal amounts of H₂, HF and LiH, independent isotropic rotations, $a=H/5$ and $\Lambda H=3\pi/2$, the mean leading coefficient in the large-domain limit is about 38% larger than the minimum. The Cartesian triple-zeta and spherical quadruple-zeta contrasts are about 38.25% and 37.64% respectively. The ratio is conditional on the specified geometry and electronic response approximation. It does not estimate a measured frequency or a percentage change in total energy. At the example's cutoff the minimum is attained by more than one assignment.

The S41 joint limit applies along prescribed sequences under the specified conditional assumptions. In particular, random labels cannot in general be replaced by their unconditional mean. We do not infer convergence on periodic boxes at fixed positive coupling from this joint limit. The problem retains clamped nuclei and zero field displacements, no direct intersite electrostatics and no electronic overlap. A full treatment with moving nuclei, dynamical photons or a changed gauge constraint would require additional analysis.

## Closest precedents and the boundary of the claim

1. [Kooi & Gori-Giorgi](https://doi.org/10.1021/acs.jpclett.9b00469) used density-preserving correlation factors. [Dowling et al.](https://arxiv.org/abs/quant-ph/0408086) introduced the entanglement-gap comparison. Here the extensive estimate must hold along arbitrary near-optimal products and with the variable sign of transverse mode blocks.
2. [Sidler et al., supplementary discussion around S3](https://arxiv.org/pdf/2306.06004#page=23) motivate a product approximation at negligible overlap. We analyze the residual dipole-square coupling under spatial mode sampling. We make no claim about all dynamical single-mode models.
3. [Fischer, Eqs. (41)–(44) in the preprint](https://arxiv.org/pdf/2406.18355#page=5), [journal article](https://doi.org/10.1063/5.0231528), already gives a pure cavity-mediated quartic pair term. The submission addresses position-dependent blocks and the size-uniform comparison of two optimized energies. [Yarotsky](https://arxiv.org/abs/math-ph/0412040) treats perturbations of finite spatial range. The present proof uses squared tails and a positive full kernel, without a finite-range hypothesis.
4. [Yamada](https://doi.org/10.1143/PTP.25.579), [Sütő](https://arxiv.org/abs/math-ph/0508004), [Batten et al.](https://arxiv.org/pdf/1104.5622#page=9) and [DiStasio et al.](https://doi.org/10.1103/PhysRevE.97.023311) give antecedents for the integer constraint, spectral exclusion, disk overlap and discrete design. We claim no priority for the local overlap exponent. The key step is the necessary spectral mass for **every** balanced assignment, yielding the optimizing lower bound, together with the endpoint rigidity criterion.

No exact earlier counterpart to the combined assertions was located in the targeted search. A priority determination would benefit from specialist review.

## Responses to earlier verification issues

The numerical checks now run separately from plotting. The source clarifies the singular-vector projection in S4 and both the nuclear repulsion and the one-electron Hardy estimate in S10. It credits the strengthened estimate in #2581. The public verification summary reported four of five claims verified without naming the fifth. We request identification of the outstanding claim and make no assumption about its identity.

The final internal checks led to explicit sector and probability hypotheses in S37 and S41, a finite-box qualification at the cutoff in S34–S36, and new references. The accompanying AI trajectory records steps and failures. The new material has not received independent human expert certification.
