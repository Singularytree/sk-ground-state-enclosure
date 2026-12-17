# Literature and priority review · 17 December 2026

## Scope of the claim

No earlier public claim of a certified P* < 0.764 or of a certified two-sided interval of width at most 10^-6 was identified in the checked material. The proposed contribution is the explicit interval with its certificates and error bounds. Priority remains open.

The [problem statement and verification contract](https://lefttosolve.com/physics/p/sherrington-kirkpatrick-ground-state-energy) include a two-sided width target. The index cannot establish priority. A constant positive height, which uses a different parameter choice from a delayed step, gives about 0.76884 in the control test.

## Closest results and their scope

1. [Guerra, cond-mat/0205123](https://arxiv.org/abs/cond-mat/0205123), especially Theorem 6, gives the rigorous variational upper method for the ground state. An admissible explicit trial can be evaluated to prove a numerical upper bound. That fact alone leaves the lower bound problem.
2. [Auffinger and Chen, 1606.05335](https://arxiv.org/abs/1606.05335) give the exact variational identity for the mixed Ising model. The ordered tensor convention and the passing of the diagonal term are handled in Section 1. This is the strongest structural input to the proof.
3. [Schmidt and Oppermann, 0801.1756](https://arxiv.org/abs/0801.1756), p. 4, report a high-order extrapolation corresponding to 0.763166726566547 and discuss fit uncertainty. This is a more precise numerical prediction than the present rigorous interval. [Boettcher, 0906.1292](https://arxiv.org/abs/0906.1292) quotes 0.7631667265(6) in the opposite sign convention. Neither passage supplies certified lower and upper errors for the full variational infimum. [Dembo, Montanari and Sen, 1503.03923](https://arxiv.org/abs/1503.03923) connect the constant to extremal cuts. Quoted digits in a theorem about another quantity must be separated from a proof of those digits.
4. [Chen and Sen, 1512.08492](https://arxiv.org/abs/1512.08492) address the spherical constraint. The hypercube in this question changes the variational problem. [Panchenko, 1211.1094](https://arxiv.org/abs/1211.1094) is a survey. [Auffinger, Chen and Zeng, 1703.06872](https://arxiv.org/abs/1703.06872) prove infinitely many steps at zero temperature. That theorem alone does not imply full support. None of these structural statements gives the claimed certified digits.
5. [Mourrat, 2308.10715](https://arxiv.org/abs/2308.10715) gives a martingale duality for mean-field spin-glass free energy. This is important prior art for the lower-bound idea. Section 2 uses a deterministic family of probability laws and direct differentiation of a clipped conjugate. It needs no diffusion realization. Section 3 instead constructs a martingale for regularized laws. The history of this specific deterministic representation warrants further checking.
6. [OpenAI's Lean scope for family 281](https://github.com/openai/math/blob/main/lean/docs/281.md) describes ground-state identities, approximation and full support. [The preprint catalogue](https://github.com/openai/math/blob/main/overview.tex) includes QAOA optimality and fluctuation results. The search identified no matching numerical enclosure there. [Aronow and Lopatto, 2609.09103](https://arxiv.org/abs/2609.09103) address finite-size convergence and fluctuations. [A fully polynomial approximation algorithm, 2611.05446](https://arxiv.org/abs/2611.05446) was checked via the indexed [mirror](https://arxiv.cnoctave.top/pdf/2611.05446) after the primary PDF was unavailable. An approximation theorem for arbitrarily large systems does not by itself provide a certified rational interval. The indexed PDF search for 0.763 had no match.

## Further related work

An explicit dual variational principle was already available before this work.

- [Mourrat, arXiv:2510.01054](https://arxiv.org/abs/2510.01054) anticipates the ground-state martingale formulation in the SK case. This makes priority for the general idea particularly implausible.
- [Chen, Guionnet, Ko, Lacroix-A-Chez-Toine and Mourrat, arXiv:2603.06368v1](https://arxiv.org/abs/2603.06368v1), 6 March 2026, [Theorem 1.1, equation (1.4)](https://arxiv.org/pdf/2603.06368#page=2) maximizes a terminal pairing over bounded martingales under integrated second-moment constraints. At zero field with ξ(t)=t²/2 the pairing is E[M₁ W₁]. Equality of E[M_t²] and t for every t suffices for feasibility. The search identified no explicit two-sided certified decimal enclosure there. The theorem supplies a variational principle. It does not by itself evaluate the deterministic witness.
- [Trevisan, arXiv:1507.01357](https://arxiv.org/abs/1507.01357), Definitions 2.1–2.4 and Theorem 2.5 supply the superposition principle for a Borel diffusion and a narrowly continuous probability solution with integrable coefficients. [Huesmann and Trevisan, arXiv:1707.01493](https://arxiv.org/abs/1707.01493) give prior work on martingale transport via forward equations. The optional proof constructs an explicit family of laws with three possible atoms and regularizes flat-density regions before invoking superposition. Priority for general methods of this kind is not claimed.
- [Koukiou, arXiv:0806.1380](https://arxiv.org/abs/0806.1380) reports ε₀ ≥ −0.7833 in the minimum convention. With sign reversal this corresponds to an upper estimate, weaker than the requested threshold. This comparison does not rely on the correctness or optimality of that proof.
- The investigation rechecked the model and measure hypotheses around [Theorem 1 of Auffinger and Chen](https://arxiv.org/pdf/1606.05335). The ordered tensor, the coefficient summability, the zero field and the L¹ reduction appear in Section 1 of the draft. The review did not independently verify every theorem cited within the source papers.

The defensible candidate contribution is the explicit finite enclosure with its integer witnesses and error bounds. The known extrapolation already lies within it. A general dual principle, the approximate central value, and the qualitative physics are prior art. A global priority claim would require further review.

## Relation to the martingale proof

The [v1 preprint of Chen et al.](https://arxiv.org/abs/2603.06368v1) dates from 6 March 2026. See [Definition 4.1 on p. 19 and Lemma 4.3 on p. 20](https://arxiv.org/pdf/2603.06368#page=19). The completeness and Brownian filtration requirements are spelled out there. Section 3 of the paper uses only the pairing inequality under the pointwise equality of second moments. It proves that restricted direction by conditional Gaussian translation and finite refinements of a fixed step trial. The construction of a continuous martingale for the mixed laws still uses Trevisan's Theorem 2.5. We claim no priority for the control inequality or its derivation. The additional route reduces dependence on an unreviewed preprint.

## Search coverage and gaps

The AI-assisted investigation searched indexed arXiv material including full-text search, scientific and repository pages, Zenodo, GitHub, aiXiv, Hexagon, other AI claim trackers and general web results. The six references on the linked problem page were followed. The investigation repeated searches using the actual kind of result, restricted to published terminology and already public numerical values. Representative query families were as follows.

- Sherrington Kirkpatrick, SK ground-state energy, Parisi constant, ground-state density, rigor, guaranteed, certified, numerical enclosure, interval arithmetic, upper and lower bounds.
- 0.764, 0.763, 0.76316, 0.763166 and 0.763166726 with signs, Max-Cut or MaxCut, 1RSB, 2RSB, 3RSB, k-step, zero temperature, extrapolation and Guerra interpolation.
- Parisi functional martingale dual, optimal transport, variational upper and lower bounds, Legendre transform, algorithmic approximation, QAOA.
- Site restrictions including github.com, zenodo.org, arxiv.org, aiXiv.online, hexagonmath.org, osf.io, lefttosolve.com, openai.com and public AI claim registries.

This was a search of accessible indexed material. It could miss an unindexed proof, issue, pull request, conference announcement, a stronger interval stated without decimals, a result expressed under a different scaling or a very recent preprint. Some pages have incomplete text indexing. No exhaustive repository dump, private correspondence or private priority information was available. The available evidence cannot identify a globally sharp prior certified decimal record with confidence. A matching earlier claim would change the novelty assessment even if it had not passed peer review. No unpublished witness, derived endpoint, code or paper was included in any external query.


## Final public-source check

On 17 December 2026 the investigation rechecked the [linked problem](https://lefttosolve.com/physics/p/sherrington-kirkpatrick-ground-state-energy) and repeated indexed searches for the SK ground-state energy, Parisi constant, rigorous or certified numerical enclosures and the public threshold, including arXiv, Zenodo and GitHub. The page reported zero checked contributions. No matching earlier enclosure appeared in that limited repeat search. A zero count is specific to the page and cannot prove priority.
