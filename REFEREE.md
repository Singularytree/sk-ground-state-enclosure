# Questions for independent review

The principal objection is that the two arithmetic implementations rely on shared analytic bounds. Both can agree if an error lies in the interpretation of a witness or the proof of a shared inequality. A successful Lean build still leaves substantial hypotheses to be checked.

## Review the proof before inspecting numerical agreement

1. **Normalization.** Check the unordered-pair scaling, the vanishing diagonal and the passage to finite steps against the exact hypotheses of Auffinger and Chen. Keep the signs for maximization and minimization separate.
2. **Uniform lower bound.** Starting from Section 2, recover the moving-law formula with both endpoint atoms. Check the derivative of the clipped conjugate, all joins and the order of the terminal and clip limits. Try trials with a zero final height or arbitrarily high finite steps. Verify that only a one-sided comparison with the broader nonmonotone family is needed.
3. **Alternative argument.** Check Section 3 independently. In particular inspect positive flux at zero density, the regularization, boundary mass and the hypotheses of the superposition theorem. Check the conditional Gaussian translation proof of the required martingale inequality. Identify which ingredients remain shared with Section 2.
4. **Lower computation.** Reconstruct a boundary cell and an interior cell directly from the control integers. Check polynomial scaling, residual signs, floor division of negative values, zero fallbacks and the denominator used for the square root.
5. **Upper computation.** Re-derive the scaled cost and last-step formula. Audit the strip width, log branch, error accumulation, omitted Gaussian tails and directions of all rounding. Test whether any permitted input can invalidate a shift or index.
6. **Formal coverage.** Inspect the hypotheses of `SK.checked_sandwich` and where they enter the proof. Trace the data from both integer files to the theorem. Check the expected failures in the [verification guide](VERIFY.md). A failed checksum alone does not demonstrate a mathematical rejection.
7. **Priority.** Look for an equivalent stronger enclosure with reversed sign, ordered couplings or a different energy normalization. Include public claims and work outside conventional journals.

Please report a failing case with a page, equation, file, command or reference. Distinguish a counterexample to the interval from a proof gap, a software defect, a reproduction failure or a priority correction. Avoid including private paths or credentials.
