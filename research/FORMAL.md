# Lean proof map · v1.0.0

**Status** · Partial formalization. Lean checks a conditional result about an infimum. The unproved hypotheses still carry substantial mathematical content. The SK limit and the full numerical programs are outside the kernel.

## From the files to the checked terms

1. The primary Python evaluator accumulates 360 row numerators and the final integer upper node while computing the two exact fractions. It supplies this data directly to check_binding.py. Its generator verifies the reconstruction in Python and emits the complete source of Result.lean and Entry.lean. Default verification requires byte equality to both archived files. No regular expression reads Lean definitions.
2. With --lean the generator writes new source to an empty temporary project. It copies Core.lean, Main.lean and a64.txt. It compiles Result, Entry, Core and Main in that order. Entry checks definitional equalities of the two active constants with the freshly produced rationals using rfl. The same procedure can be applied to logs/trace.json via recheck_trace.py, bypassing numerical computation for a quick formal check. A stored trace alone cannot verify how its values were obtained.
3. Main.lean uses include_str on the upper witness. SK.file_check proves equality of that source string with the decimal rendering of the list of natural numbers. The elaborator reads the file. The kernel checks the resulting string equality. The original witness uses LF line endings with a final newline. The file hash covers the actual bytes.
4. SK.admissible_check evaluates a Boolean test recursively on exactly 64 values. At each k from 64 down to 1, the scaled input v is between 10⁶ and 110 × 10⁶. The next input w meets v(k−1)² ≤ wk². For k=1 the terminal check is 0 ≤ 0. The predicate also tests divisibility of costScale by k². The interpretation of the checks as a scaled admissible Parisi trial is explained on paper.
5. SK.cost_check evaluates the integer recurrence for the charge in Section 11. SK.upper_arithmetic adds the scaled last node and obtains the exact upper fraction. SK.row_check sums all 360 lower integers. SK.denominator_check checks the square-root denominator. SK.lower_from_rows uses a pointwise List.Forall₂ inequality on the computed row integers and unknown real row integrals to obtain the exact lower bound.
6. SK.checked_sandwich calls the intermediate theorem SK.sandwich. To discharge its balance premise, the new proof invokes SK.balance_from_pieces. This uses SK.piecewise_drop and SK.piece_deriv, then SK.moving_test, SK.atoms and SK.flux. SK.piecewise_drop applies the derivative criterion for antitonicity on one interval and uses induction on a finite set of exceptional points. The endpoint assumptions and the sum's continuity allow the pieces to be joined. This chain is visible in the proof terms. The final row and trial premises are discharged using the checks above.

## Moving-law calculation

Section 2 uses an expectation over two atoms plus an interior density. For a spatial variable z and a fixed time, the Lean expression `law L G Gz h` is

    (1 - G(0)) h(0) + G(L) h(L) - integral h(z) Gz(z) dz.

It represents expectation when the paper's sign, range and endpoint hypotheses hold. The following three identities also make sense without positivity.

- `SK.atoms` integrates the last term by parts. It evaluates exactly to h(0) plus the integral of h'(z) G(z), including cancellation of both boundary terms from the interior integral.
- `SK.flux` integrates V B using F' = −2 B, V(0) = 0 and F(L) = 0. The output is one half the integral of V' F.
- `SK.moving_test` proves differentiability of the law functional at an interior time s. It uses both identities and Mathlib's dominated parameter differentiation theorem. The derivative is the law applied to T plus one half the integral of Vz F. The product derivative and local domination are explicit hypotheses.

## Correspondence with the paper

Here u denotes a variable time near s, and ψ(u,m) is the paper's moving test H(q(u),λm). Lean's argument named H denotes the composite test, which differs from the paper's conjugate H.

| Lean symbol | Intended value |
|---|---|
| G, Gz | G(u,z), ∂z G(u,z) |
| H, Hz | ψ(u,X(z)), ψ_m(u,X(z)) D(z) |
| R, Rt | Hz G and its u derivative |
| T, Tz | ψ_s(s,X(z)), ψ_sm(s,X(z)) D(z) |
| V, Vz | ψ_m(s,X(z)), ψ_mm(s,X(z)) D(z) |
| F, B | F(s,z), D(z) G_s(s,z) |
| Rt at s | Tz G(s,z) + V B |

The theorem uses real functions and derivatives at both endpoints. Extend a C¹ spatial function beyond [0,L] using its endpoint tangent lines. The time neighborhood can be chosen strictly within one open step. Outside a slightly larger closed subinterval of that step, the functions can be frozen at its endpoint values in time. The derivative hypotheses in time are local. For the all-z product identity one may define Rt at s by the displayed product everywhere. The local domination condition on the interval follows on paper from compactness and smoothness at fixed λ. The formal file does not construct these extensions or prove smoothness of the Parisi solution.

## Exact remaining assumptions

- The family P is still arbitrary. Its identification with the SK variational formula, normalization, approximation by finite steps and connection to a probability-one limit are mathematical arguments in the paper.
- The arguments hp, hf and hi provide positivity and integrability of the certificate integrand. In the intended instance use p = Q times the paper's p, f = F D, k = K/λ on the rectangle with area measure. The parameter t in StepData denotes the fixed clip λ.
- StepData requires the existence of k, J, A, endpoints, continuity, integrability and local PieceAt data for every trial and clip. The accumulated term A is given in Section 12. The local sign hsign is an actual assumption, derived by substitution in the handwritten proof. The Lean file does not solve the PDE or build the minimizers or prove all product, domination and limiting hypotheses for the SK functions.
- The arguments part and cells identify the sum of an abstract list of integrals and bound each of them by the corresponding integer from the trace, in the lower-bound direction. The kernel has no proof of the reconstruction of net.txt or of the valid lower inequality for each cell. The independent residual_integral lemma is available but is not the missing program verification.
- The arguments trial and node identify the value of the trial with the true initial node plus the charge and bound the node by the integer in the trace. Lean does not prove the holomorphic strip, finite tails or Gaussian recursion for this node. The separate trap_majorant lemma handles only the last algebraic step.
- The alternative martingale proof and all its analytic dependencies remain outside Lean. No formal claim of originality is made.

## Trust and adversarial checks

Positive runs use Lean 4.24.0 and compiled Mathlib v4.24.0 dependencies. See logs/lean.txt. Axiom reports use subsets of propext, Classical.choice and Quot.sound. There are no unfinished proofs, project axioms or native_decide calls. The numerical arguments still rely on Python, file handling, integer arithmetic, hardware, and in the second implementation FLINT and Arb. Reproduction assumes the trusted Lean release, imported modules, elaboration including file loading, and ordinary build tools.

The deliberately invalid runs in logs/mutations.txt and logs/recheck-mutations.txt include diagnostics from Lean's failed elaboration. A diagnostic may mention sorryAx because the compiler recovers after a failed rfl to process later commands. These compilations exit nonzero and are required to fail. They supply no proof to the successful project. Both lower and upper comment attacks are checked separately without depending on the manifest. The test only addresses the stated arithmetic edit. No integrity claim is possible against simultaneous replacement of the generator, the trusted files and their checksums.
