# Authorship, sources and reuse

**Singularitree** is the public author name. The GitHub account is [Singularytree](https://github.com/Singularytree). The date in the paper identifies the manuscript version.

## Contributions

Singularitree selected the research objective, set the verification requirements and directed the revisions. OpenAI ChatGPT carried out the mathematical derivations, literature searches, programming, computations, drafting and internal checks. Two AI referee reports on earlier drafts prompted revisions to the argument, positive controls and checks of the active Lean declarations. Neither report constitutes independent human peer review. No journal acceptance, platform validation or priority determination is claimed.

The current paper, numerical witnesses and supporting programs are distributed together so a reader can test the result. The public edition uses the same witness bytes and proof calculations as the third research draft. Presentation, documentation and file layout have been adapted for this release. Temporary directory names were removed from diagnostic logs.

## Prior work and dependencies

The [SK ground-state problem](https://lefttosolve.com/physics/p/sherrington-kirkpatrick-ground-state-energy) gives the comparison target. The paper cites the variational formula of Auffinger and Chen, work on duality by Mourrat and by Chen and collaborators, Trevisan’s superposition theorem and the numerical prediction of Schmidt and Oppermann. See the [literature notes](research/NOVELTY.md) and the bibliography for attribution and limits of the novelty search.

Python, python-flint, FLINT, Arb, Lean, Mathlib, TeX, PyMuPDF, NumPy and SciPy are external tools or libraries. The [verification guide](VERIFY.md) identifies which steps require them. Their implementations are obtained separately and remain subject to their own licences. The paper cites external publications without bundling their full texts.

No new licence or public-domain dedication is granted here. For citation metadata see [CITATION.cff](CITATION.cff).
