# The ground-state energy of the SK spin glass

[**Singularitree**](https://github.com/Singularytree) · Research preprint · v1.0.0 · 17 December 2026

[**Read the paper**](SK-Ground-State-Enclosure.pdf) · [Result and proof](RESULT.md) · [Verify](VERIFY.md) · [Formal scope](research/FORMAL.md) · [Cite](CITATION.cff)

**How precisely can we bound the best energy per spin in a very large random spin glass?**

In the zero-field Gaussian Sherrington–Kirkpatrick model, the limiting maximum per spin lies in the open interval

$$
\boxed{0.76316659 < P_* < 0.76316674}.
$$

The interval is **0.00000015 wide**. This meets the [problem’s requested width](https://lefttosolve.com/physics/p/sherrington-kirkpatrick-ground-state-energy) of one millionth and implies $P_*<0.764$.

![The interval uses 15 percent of the requested maximum width. Schmidt and Oppermann’s extrapolation lies inside it, near the upper end.](enclosure.svg)

[Schmidt and Oppermann](https://arxiv.org/abs/0801.1756) had already predicted a value near 0.7631667266. The aim here is to bound the error rigorously. The predicted value plays no role in either checker.

## How the two bounds work

The Parisi formula expresses the energy as an infimum. One explicit trial supplies an upper bound. A lower bound must apply to every admissible trial.

| Side | Certificate | How it is checked |
|---|---|---|
| Upper | [64 step heights](research/a64.txt) | Gaussian integration with directed rounding, an analytic discretization bound and explicit tails |
| Lower | [Distribution controls](research/net.txt) | A bound for the full variational family, evaluated on 129,600 polynomial cells |

The paper gives two derivations of the lower inequality. The arithmetic replays use different algorithms and share the witnesses and analytic error estimates.

## Reproduce the calculation

Extract the complete project. On Windows double-click **Verify.cmd**. On macOS or Linux with Python 3.12, run

```sh
python3 -B verify.py
```

The standard run uses the Python standard library offline. Look for `PASS primary replay` and the interval in reduced fractions.

```json
{"interval": ["76316659/100000000", "38158337/50000000"]}
```

[VERIFY.md](VERIFY.md) gives the second computation, optional Lean checks and expected failures for altered data. [The recorded run](research/logs/primary.txt) includes exact output.

## Scope and review

The limit uses independent standard Gaussian couplings, zero field, spins in {−1, +1} and each unordered pair once. The result concerns the infinite-system limit. Individual finite samples can lie outside this interval.

**Lean coverage is partial.** The checked theorem uses local analytic hypotheses, inequalities for the 360 rows and a bound on the final Gaussian node. The [formal proof map](research/FORMAL.md) lists the assumptions and dependencies. [Review questions](REFEREE.md) identify where further scrutiny is most useful.

Singularitree prepared the research with AI assistance. [NOTICE.md](NOTICE.md) records contributions and prior work. This preprint has no independent human peer review or confirmed priority. Please open an issue for a counterexample, a reproduction discrepancy or an earlier enclosure, with a precise reference or reproducible example.
