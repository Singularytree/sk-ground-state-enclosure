# The enclosure and its proof

The [paper](SK-Ground-State-Enclosure.pdf) gives the full argument, including estimates for the finite arithmetic. The [LaTeX source](SK-Ground-State-Enclosure.tex) is editable. Paths in the paper for the numerical files and logs are relative to `research/`.

## Statement

Let $g_{ij}$ for $1\le i<j$ be independent standard Gaussian random variables. Set the external field to zero. In the maximization convention define

$$
P_* = \lim_{N\to\infty} N^{-3/2}
\max_{\sigma\in\{-1,1\}^N}\sum_{1\le i<j\le N}g_{ij}\sigma_i\sigma_j .
$$

The almost-sure limit satisfies

$$
\frac{76316659}{10^8}<P_*<\frac{76316674}{10^8}.
$$

The width is $15/10^8$. In the minimum convention the interval becomes $(-0.76316674,-0.76316659)$ by Gaussian symmetry. Neither endpoint gives a uniform bound on the corresponding finite random variable.

## Numerical evidence used in the proof

The table rounds lower bounds down and upper bounds up to twelve decimal places. The linked logs contain the exact fractions.

| Evaluation | Lower | Upper |
|---|---:|---:|
| [Integer and rational](research/logs/primary.txt) | 0.763166594381 | 0.763166733674 |
| [Independent arithmetic](research/logs/independent.txt) | 0.763166601249 | 0.763166733665 |

Either pair suffices for the stated strict endpoints given the analytic estimates. The primary calculation uses integer Bernstein coefficients for the lower bound. The second uses a power basis and a different residual estimate, with Arb for the upper bound. Both use the same witnesses and some common mathematical estimates.

## Why the interval bounds the limit

The ordered tensor model with $c_2=1/\sqrt{2}$ gives the unordered-pair law plus a common diagonal shift that vanishes per spin. By the Auffinger–Chen formula and $L^1$ continuity, it suffices to take the infimum of

$$
\mathcal P(\gamma)=u(0,0)-\frac12\int_0^1 t\gamma(t)\,dt
$$

over finite nonnegative nondecreasing right-continuous step functions. Section 1 gives the Gaussian recursion for $u$, the normalization and the limiting argument.

For the lower bound, take the law $\mu_s$ on $[0,1]$ determined by the tail $G$ and the increasing coordinate $X$ of Section 2. Its two endpoint atoms have weights $1-G(s,0)$ and $G(s,L)$. The interior mass at $m=X(z)$ is $p(s,z)\,dz$ with $p=-G_z$. Define

$$
D=X',\qquad F(s,z)=2\int_z^L G_s(s,v)D(v)\,dv,\qquad Q(s)=\int_0^L FD\,dz .
$$

The second moment $q$ goes from zero to one and satisfies $q'=Q>0$. Fix a trial. Let $H(t,v)$ be the minimum of $u(t,x)-vx$ and let $K$ denote the positive curvature of $u$ at the minimizer. For $0<\lambda<1$ put $J(s)=\mathbb E_{\mu_s}H(q(s),\lambda m)$. Differentiation including both atoms gives, away from joins,

$$
-2J'=Q\mathbb E_{\mu_s}[K]+\lambda^2 Q\gamma(q)q+\lambda^2\int_0^L\frac{FD}{K}\,dz.
$$

Drop the nonnegative atomic curvature and use AM–GM on the two interior terms. Together they contribute at least $2\lambda\int_0^L\sqrt{QFpD}\,dz$. The penalty term uses the full second moment, including the atom at one. The function $J$ begins at $u(0,0)$ and tends to zero because $H$ is bounded between zero and the last convolution at the origin. First pass to the terminal time, then take $\lambda$ to one for each fixed finite trial. This proves

$$
\mathcal P(\gamma)\ge\int_0^S\int_0^L\sqrt{QFpD}\,dz\,ds.
$$

The right side is independent of the trial, so taking the infimum preserves the bound. Sections 2–5 justify differentiation, give an alternative martingale argument and derive the cell estimates. The lower checker constructs each polynomial from `research/net.txt` and bounds its square-root integral from below, using a signed residual inequality or concavity at a zero.

For the upper bound, `research/a64.txt` specifies a nondecreasing 64-step trial after undoing the scale. The terminal normal expectation has a closed form. Earlier Gaussian convolutions use common lattice nodes with no interpolation. The strip estimate bounds relative discretization error and the tails are bounded explicitly. The primary program rounds in the appropriate direction using integers and rational arithmetic. The alternative uses Arb and geometric Gaussian summation. The cost correction is exact. See Sections 6–9.

## What the evidence establishes

The result combines a mathematical proof with computer-assisted inequalities. The [Lean project](research/formal/Main.lean) checks a conditional theorem. The [proof map](research/FORMAL.md) explains why substituting the SK functional, proving the row inequalities and bounding the upper node still require the paper and numerical checks. The independent computation tests arithmetic agreement. It cannot detect every shared modelling or analytic error.

## Context

[Auffinger and Chen](https://arxiv.org/abs/1606.05335) supply the variational characterization. [Schmidt and Oppermann](https://arxiv.org/abs/0801.1756) had a more precise numerical prediction. [Mourrat](https://arxiv.org/abs/2308.10715) and [Chen et al.](https://arxiv.org/abs/2603.06368v1) give related dual principles. The alternative martingale argument uses [Trevisan](https://arxiv.org/abs/1507.01357), Theorem 2.5. It derives the needed pairing inequality directly for the chosen constraints. The deterministic proof works independently of this route.

The proposed contribution is a narrow explicit enclosure with replayable certificates. No claim is made to an exact closed form or a new physical theory. See the [literature review](research/NOVELTY.md) for prior results and gaps in the priority search.
