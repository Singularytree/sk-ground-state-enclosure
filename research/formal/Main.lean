import Core

/- Finite checks and a conditional theorem. The assumptions about the actual
   solution of the PDE and the per-row and last-node bounds remain explicit. -/
namespace SK
open MeasureTheory
open scoped Interval Topology
set_option maxRecDepth 8192
set_option maxHeartbeats 3000000

def trialFile : String := include_str "../a64.txt"
def encoded (v : List ℕ) : String := String.join (v.map (fun x => toString x ++ "\n"))

theorem file_check : trialFile = encoded heights := by decide +kernel

/-- At index k the height before scaling is v, with r = k^2 / 4096.
The tests compare v/k² with the adjacent height and check exact divisibility. -/
def valid : ℕ → List ℕ → Bool
  | 0, [] => true
  | k+1, v::vs =>
      decide (1000000 ≤ v) && decide (v ≤ 110000000) &&
      decide (v * k^2 ≤ vs.headD 0 * (k+1)^2) &&
      decide (costScale % (k+1)^2 = 0) && valid k vs
  | _, _ => false

def charge : ℕ → List ℕ → ℕ
  | k+1, v::vs =>
      v * ((k+1)^8 - k^8) * (costScale / (k+1)^2) + charge k vs
  | _, _ => 0

theorem admissible_check : valid 64 heights = true := by decide +kernel
theorem cost_check : charge 64 heights = costUnits := by decide +kernel
theorem row_check : rowTotals.length = 360 ∧ rowTotals.sum = total := by decide +kernel

noncomputable section

def sizeRad : ℝ := 17280 * (10^13)^7
def penalty : ℝ := (charge 64 heights : ℝ) / (4 * 10^8 * 4096^3 * (costScale : ℝ))

theorem denominator_check :
    (rootDen : ℝ) - 1 ≤ Real.sqrt sizeRad ∧ Real.sqrt sizeRad < (rootDen : ℝ) := by
  constructor
  · apply Real.le_sqrt_of_sq_le
    norm_num [sizeRad,rootDen]
  · rw [Real.sqrt_lt (by unfold sizeRad; positivity) (by unfold rootDen; positivity)]
    norm_num [sizeRad,rootDen]

theorem lower_arithmetic : (rowTotals.sum : ℝ) / rootDen = lowerExact := by
  rw [row_check.2]
  norm_num [total,rootDen,lowerExact]

theorem upper_arithmetic : (lastNode : ℝ) / 10^30 + penalty = upperExact := by
  unfold penalty
  rw [cost_check]
  norm_num [lastNode,costUnits,costScale,upperExact]

theorem row_majorization {ns : List ℕ} {zs : List ℝ}
    (h : List.Forall₂ (fun (n : ℕ) (z : ℝ) => (n : ℝ) ≤ z * Real.sqrt sizeRad) ns zs) :
    (ns.sum : ℝ) ≤ zs.sum * Real.sqrt sizeRad := by
  induction h with
  | nil => simp
  | cons h _ ih =>
    rw [List.sum_cons, Nat.cast_add, List.sum_cons, add_mul]
    exact add_le_add h ih

theorem lower_from_rows {zs : List ℝ}
    (h : List.Forall₂ (fun (n : ℕ) (z : ℝ) => (n : ℝ) ≤ z * Real.sqrt sizeRad) rowTotals zs) :
    lowerExact ≤ zs.sum := by
  have he := row_majorization h
  have hp : 0 < Real.sqrt sizeRad := by unfold sizeRad; positivity
  have hpos : 0 ≤ zs.sum := by
    exact nonneg_of_mul_nonneg_left ((Nat.cast_nonneg _).trans he) hp
  rw [← lower_arithmetic]
  apply (div_le_iff₀ (hp.trans denominator_check.2)).mpr
  exact he.trans (mul_le_mul_of_nonneg_left denominator_check.2.le hpos)

variable {Ω : Type} [MeasurableSpace Ω] {μ : Measure Ω}

/-- A local calculus interface for Section 2. At each clip parameter the
    law J and accumulated term A are continuous in sum up to the endpoints.
    PieceAt supplies local product and domination data plus the PDE sign. -/
def StepData (P : ℝ) (p f : Ω → ℝ) (μ : Measure Ω) : Prop :=
  ∃ b : ℝ, 0 ≤ b ∧ ∀ t : ℝ, 0 < t → t < 1 →
    ∃ (k : Ω → ℝ) (J A : ℝ → ℝ) (S : ℝ) (cuts : Finset ℝ),
      (∀ᵐ w ∂μ, 0 < k w) ∧
      Integrable (fun w => (p w * k w + f w / k w) / 2) μ ∧
      0 ≤ S ∧ ContinuousOn (fun s => J s + A s) (Set.Icc 0 S) ∧
      J 0 = P + b ∧ J S = 0 ∧ A 0 = 0 ∧
      A S = t * (∫ w, (p w * k w + f w / k w) / 2 ∂μ) + t^2 * b ∧
      ∀ s ∈ Set.Ioo 0 S, s ∉ cuts → PieceAt J A s

theorem checked_sandwich {ι : Type} (P : ι → ℝ) (makeTrial : List ℕ → ι)
    (p f : Ω → ℝ) (zs : List ℝ) (u : ℝ)
    (hp : ∀ᵐ w ∂μ, 0 ≤ p w) (hf : ∀ᵐ w ∂μ, 0 ≤ f w)
    (hi : Integrable (fun w => Real.sqrt (p w * f w)) μ)
    (steps : ∀ i, StepData (P i) p f μ)
    (part : zs.sum = ∫ w, Real.sqrt (p w * f w) ∂μ)
    (cells : List.Forall₂ (fun (n : ℕ) (z : ℝ) => (n : ℝ) ≤ z * Real.sqrt sizeRad) rowTotals zs)
    (trial : trialFile = encoded heights → valid 64 heights = true →
      P (makeTrial heights) = u + penalty)
    (node : u ≤ (lastNode : ℝ) / 10^30) :
    76316659 / 100000000 < sInf (Set.range P) ∧
    sInf (Set.range P) < 76316674 / 100000000 ∧
    sInf (Set.range P) < 764 / 1000 ∧
    (76316674 : ℝ) / 100000000 - 76316659 / 100000000 < 1 / 1000000 := by
  apply sandwich P (makeTrial heights) p f hp hf hi
  · intro i
    obtain ⟨b,hb,hdata⟩ := steps i
    refine ⟨b,hb,?_⟩
    intro t ht ht'
    obtain ⟨k,J,A,S,cuts,hk,hint,hS,hc,h0,hend,a0,aend,hloc⟩ := hdata t ht ht'
    exact ⟨k,hk,hint,balance_from_pieces J A cuts S (P i) t b _ hS hc h0 hend a0 aend hloc⟩
  · exact (lower_from_rows cells).trans_eq part
  · rw [trial file_check admissible_check, ← upper_arithmetic]
    exact add_le_add node (le_refl _)
end
end SK
#print axioms SK.file_check
#print axioms SK.admissible_check
#print axioms SK.row_check
#print axioms SK.lower_arithmetic
#print axioms SK.upper_arithmetic
#print axioms SK.checked_sandwich
