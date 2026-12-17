import Result
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.MeasureTheory.Integral.IntervalIntegral.IntegrationByParts
import Mathlib.Analysis.Calculus.ParametricIntervalIntegral
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
open MeasureTheory

/- This file does not identify a spin-glass limit. It specifies the analytic
   interface, derives the integrated inequality from piecewise calculus data, the
   residual quadrature inequality, and checks the final exact comparisons. -/
namespace SK
open Filter
open scoped BigOperators
noncomputable section

open scoped Interval Topology
open Metric

/-- The two endpoint atoms plus the integral with density -G'. -/
def law (L : ℝ) (G Gz h : ℝ → ℝ) : ℝ :=
  (1-G 0)*h 0 + G L*h L - ∫ z in (0:ℝ)..L, h z * Gz z

theorem atoms (L : ℝ) (G Gz h hz : ℝ → ℝ)
    (hh : ∀ z ∈ [[(0:ℝ),L]], HasDerivAt h (hz z) z)
    (hg : ∀ z ∈ [[(0:ℝ),L]], HasDerivAt G (Gz z) z)
    (ih : IntervalIntegrable hz volume 0 L) (ig : IntervalIntegrable Gz volume 0 L) :
    law L G Gz h = h 0 + ∫ z in (0:ℝ)..L, hz z * G z := by
  unfold law
  rw [intervalIntegral.integral_mul_deriv_eq_deriv_mul hh hg ih ig]
  ring

/-- Flux identity in the z coordinate. V = ψ'(X), Vz = ψ''(X)D, B = D ∂sG. -/
theorem flux (L : ℝ) (V Vz F B : ℝ → ℝ)
    (hv : ∀ z ∈ [[(0:ℝ),L]], HasDerivAt V (Vz z) z)
    (hf : ∀ z ∈ [[(0:ℝ),L]], HasDerivAt F ((-2)*B z) z)
    (iv : IntervalIntegrable Vz volume 0 L) (ib : IntervalIntegrable B volume 0 L)
    (h0 : V 0 = 0) (hL : F L = 0) :
    (∫ z in (0:ℝ)..L, V z * B z) = (∫ z in (0:ℝ)..L, Vz z * F z) / 2 := by
  have he := intervalIntegral.integral_mul_deriv_eq_deriv_mul hv hf iv (ib.const_mul (-2))
  have re : (fun z => V z * (-2 * B z)) = fun z => -2 * (V z * B z) := by
    funext z
    ring
  rw [re, intervalIntegral.integral_const_mul, h0, hL] at he
  linarith

/-- Local moving-test calculation. R(s,z)=∂z h(s,z) G(s,z).
The hypotheses include the local product rule for R and domination.
The derivative of the law follows, including the boundary mass at zero. -/
theorem moving_test (L s ε : ℝ)
    (G Gz H Hz R Rt : ℝ → ℝ → ℝ)
    (T Tz V Vz F B bound : ℝ → ℝ)
    (hh : ∀ x : ℝ, ∀ z ∈ [[(0:ℝ),L]], HasDerivAt (H x) (Hz x z) z)
    (hg : ∀ x : ℝ, ∀ z ∈ [[(0:ℝ),L]], HasDerivAt (G x) (Gz x z) z)
    (ih : ∀ x, IntervalIntegrable (Hz x) volume 0 L)
    (ig : ∀ x, IntervalIntegrable (Gz x) volume 0 L)
    (hr : ∀ x z, R x z = Hz x z * G x z)
    (ht : ∀ z ∈ [[(0:ℝ),L]], HasDerivAt T (Tz z) z)
    (it : IntervalIntegrable Tz volume 0 L)
    (hstart : HasDerivAt (fun x => H x 0) (T 0) s)
    (hv : ∀ z ∈ [[(0:ℝ),L]], HasDerivAt V (Vz z) z)
    (hf : ∀ z ∈ [[(0:ℝ),L]], HasDerivAt F ((-2)*B z) z)
    (iv : IntervalIntegrable Vz volume 0 L) (ib : IntervalIntegrable B volume 0 L)
    (h0 : V 0 = 0) (hL : F L = 0)
    (hprod : ∀ z, Rt s z = Tz z * G s z + V z * B z)
    (ia : IntervalIntegrable (fun z => Tz z * G s z) volume 0 L)
    (ic : IntervalIntegrable (fun z => V z * B z) volume 0 L)
    (he : 0 < ε)
    (hm : ∀ᶠ x in 𝓝 s, AEStronglyMeasurable (R x) (volume.restrict (Ι 0 L)))
    (hi : IntervalIntegrable (R s) volume 0 L)
    (hm' : AEStronglyMeasurable (Rt s) (volume.restrict (Ι 0 L)))
    (hd : ∀ᵐ z ∂volume, z ∈ Ι 0 L → ∀ x ∈ ball s ε, ‖Rt x z‖ ≤ bound z)
    (hb : IntervalIntegrable bound volume 0 L)
    (hdiff : ∀ᵐ z ∂volume, z ∈ Ι 0 L → ∀ x ∈ ball s ε,
      HasDerivAt (fun u => R u z) (Rt x z) x) :
    HasDerivAt (fun u => law L (G u) (Gz u) (H u))
      (law L (G s) (Gz s) T + (∫ z in (0:ℝ)..L, Vz z * F z) / 2) s := by
  have hI := (intervalIntegral.hasDerivAt_integral_of_dominated_loc_of_deriv_le
    he hm hi hm' hd hb hdiff).2
  have ha : (fun u => law L (G u) (Gz u) (H u)) =
      (fun u => H u 0) + (fun u => ∫ z in (0:ℝ)..L, R u z) := by
    funext u
    simp only [Pi.add_apply, hr, atoms L _ _ _ _ (hh u) (hg u) (ih u) (ig u)]
  have heq : Rt s = (fun z => Tz z * G s z + V z * B z) := funext hprod
  have hfinal := hstart.add hI
  rw [heq, intervalIntegral.integral_add ia ic, flux L V Vz F B hv hf iv ib h0 hL,
    ← add_assoc, ← atoms L _ _ _ _ ht (hg s) it (ig s)] at hfinal
  rw [ha]
  exact hfinal

/-- Local moving-law data on the interior of a trial step. -/
inductive PieceAt (J A : ℝ → ℝ) (s : ℝ) : Prop where
  | mk (L ε : ℝ)
    (G Gz H Hz R Rt : ℝ → ℝ → ℝ)
    (T Tz V Vz F B bound : ℝ → ℝ)
    (hh : ∀ x : ℝ, ∀ z ∈ [[(0:ℝ),L]], HasDerivAt (H x) (Hz x z) z)
    (hg : ∀ x : ℝ, ∀ z ∈ [[(0:ℝ),L]], HasDerivAt (G x) (Gz x z) z)
    (ih : ∀ x, IntervalIntegrable (Hz x) volume 0 L)
    (ig : ∀ x, IntervalIntegrable (Gz x) volume 0 L)
    (hr : ∀ x z, R x z = Hz x z * G x z)
    (ht : ∀ z ∈ [[(0:ℝ),L]], HasDerivAt T (Tz z) z)
    (it : IntervalIntegrable Tz volume 0 L)
    (hstart : HasDerivAt (fun x => H x 0) (T 0) s)
    (hv : ∀ z ∈ [[(0:ℝ),L]], HasDerivAt V (Vz z) z)
    (hf : ∀ z ∈ [[(0:ℝ),L]], HasDerivAt F ((-2)*B z) z)
    (iv : IntervalIntegrable Vz volume 0 L) (ib : IntervalIntegrable B volume 0 L)
    (h0 : V 0 = 0) (hL : F L = 0)
    (hprod : ∀ z, Rt s z = Tz z * G s z + V z * B z)
    (ia : IntervalIntegrable (fun z => Tz z * G s z) volume 0 L)
    (ic : IntervalIntegrable (fun z => V z * B z) volume 0 L)
    (he : 0 < ε)
    (hm : ∀ᶠ x in 𝓝 s, AEStronglyMeasurable (R x) (volume.restrict (Ι 0 L)))
    (hi : IntervalIntegrable (R s) volume 0 L)
    (hm' : AEStronglyMeasurable (Rt s) (volume.restrict (Ι 0 L)))
    (hd : ∀ᵐ z ∂volume, z ∈ Ι 0 L → ∀ x ∈ ball s ε, ‖Rt x z‖ ≤ bound z)
    (hb : IntervalIntegrable bound volume 0 L)
    (hdiff : ∀ᵐ z ∂volume, z ∈ Ι 0 L → ∀ x ∈ ball s ε,
      HasDerivAt (fun u => R u z) (Rt x z) x)
    (a : ℝ) (ha : HasDerivAt A a s)
    (hj : J =ᶠ[𝓝 s] (fun u => law L (G u) (Gz u) (H u)))
    (hsign : law L (G s) (Gz s) T + (∫ z in (0:ℝ)..L, Vz z * F z) / 2 + a ≤ 0) :
    PieceAt J A s

theorem piece_deriv {J A : ℝ → ℝ} {s : ℝ} (h : PieceAt J A s) :
    ∃ d : ℝ, HasDerivAt (fun u => J u + A u) d s ∧ d ≤ 0 := by
  cases h with
  | mk L ε G Gz H Hz R Rt T Tz V Vz F B bound hh hg ih ig hr ht it hstart hv hf iv ib h0 hL hprod ia ic he hm hi hm' hd hb hdiff a ha hj hsign =>
    have hmoving := moving_test L s ε G Gz H Hz R Rt T Tz V Vz F B bound hh hg ih ig hr ht it hstart hv hf iv ib h0 hL hprod ia ic he hm hi hm' hd hb hdiff
    exact ⟨_, (hmoving.congr_of_eventuallyEq hj).add ha, hsign⟩

/-- Continuity glues the inequalities at finitely many exceptional times. -/
theorem piecewise_drop (g : ℝ → ℝ) (breaks : Finset ℝ) {l r : ℝ} (lr : l ≤ r)
    (hc : ContinuousOn g (Set.Icc l r))
    (hd : ∀ s ∈ Set.Ioo l r, s ∉ breaks → ∃ d : ℝ, HasDerivAt g d s ∧ d ≤ 0) :
    g r ≤ g l := by
  classical
  induction breaks using Finset.induction_on generalizing l r with
  | empty =>
    have h : ∀ s ∈ interior (Set.Icc l r), ∃ d : ℝ, HasDerivAt g d s ∧ d ≤ 0 := by
      rw [interior_Icc]
      exact fun s hs => hd s hs (Finset.notMem_empty _)
    have hdiff : DifferentiableOn ℝ g (interior (Set.Icc l r)) := by
      intro s hs
      obtain ⟨d, hg, _⟩ := h s hs
      exact hg.differentiableAt.differentiableWithinAt
    have hle : ∀ s ∈ interior (Set.Icc l r), deriv g s ≤ 0 := by
      intro s hs
      obtain ⟨d, hg, hneg⟩ := h s hs
      exact hg.deriv.trans_le hneg
    exact antitoneOn_of_deriv_nonpos (convex_Icc l r) hc hdiff hle
      (Set.left_mem_Icc.mpr lr) (Set.right_mem_Icc.mpr lr) lr
  | @insert x b _ ih =>
    by_cases hx : x ∈ Set.Ioo l r
    · have h₁ := ih hx.1.le (hc.mono (Set.Icc_subset_Icc le_rfl hx.2.le))
        (fun s hs hn => hd s ⟨hs.1, hs.2.trans hx.2⟩
          (by simp only [Finset.mem_insert, not_or]; exact ⟨hs.2.ne, hn⟩))
      have h₂ := ih hx.2.le (hc.mono (Set.Icc_subset_Icc hx.1.le le_rfl))
        (fun s hs hn => hd s ⟨hx.1.trans hs.1, hs.2⟩
          (by simp only [Finset.mem_insert, not_or]; exact ⟨hs.1.ne', hn⟩))
      exact h₂.trans h₁
    · apply ih lr hc
      intro s hs hn
      apply hd s hs
      rw [Finset.mem_insert, not_or]
      exact ⟨fun eq => hx (eq ▸ hs), hn⟩

/-- A is accumulated curvature plus the clipped penalty. The chain rule
and signed substitution for the actual PDE still have to be supplied. -/
theorem balance_from_pieces (J A : ℝ → ℝ) (breaks : Finset ℝ)
    (S P t b I : ℝ) (hS : 0 ≤ S)
    (hc : ContinuousOn (fun s => J s + A s) (Set.Icc 0 S))
    (h0 : J 0 = P + b) (hS' : J S = 0)
    (a0 : A 0 = 0) (aS : A S = t * I + t^2 * b)
    (hloc : ∀ s ∈ Set.Ioo 0 S, s ∉ breaks → PieceAt J A s) :
    t * I ≤ P + (1 - t^2) * b := by
  have he := piecewise_drop _ breaks hS hc (fun s hs h => piece_deriv (hloc s hs h))
  rw [h0, a0, hS', aS] at he
  linarith

theorem dual_point (p f k : ℝ) (hp : 0 ≤ p) (hf : 0 ≤ f) (hk : 0 < k) :
    Real.sqrt (p * f) ≤ (p * k + f / k) / 2 := by
  apply Real.sqrt_le_iff.mpr
  refine ⟨by positivity, ?_⟩
  have he : p * k * (f / k) = p * f := by
    rw [mul_assoc, mul_div_cancel₀ _ hk.ne']
  nlinarith [sq_nonneg (p * k - f / k)]

variable {Ω : Type} [MeasurableSpace Ω] {μ : Measure Ω}
theorem integrated_dual
    (p f k : Ω → ℝ)
    (hp : ∀ᵐ w ∂μ, 0 ≤ p w) (hf : ∀ᵐ w ∂μ, 0 ≤ f w)
    (hk : ∀ᵐ w ∂μ, 0 < k w)
    (hi : Integrable (fun w => Real.sqrt (p w * f w)) μ)
    (hj : Integrable (fun w => (p w * k w + f w / k w) / 2) μ) :
    (∫ w, Real.sqrt (p w * f w) ∂μ) ≤
      ∫ w, (p w * k w + f w / k w) / 2 ∂μ := by
  apply integral_mono_ae hi hj
  filter_upwards [hp, hf, hk] with w h₁ h₂ h₃
  exact dual_point _ _ _ h₁ h₂ h₃

theorem residual (a z lo hi u v : ℝ) (hz : 0 ≤ z)
    (hl : 0 < lo) (hlo : lo ≤ Real.sqrt z + a)
    (hhi : Real.sqrt z + a ≤ hi)
    (hu : 0 ≤ u) (hv : v ≤ 0) (he : z - a^2 = u + v) :
    a + u / hi + v / lo ≤ Real.sqrt z := by
  have hd : 0 < Real.sqrt z + a := lt_of_lt_of_le hl hlo
  have h₁ := div_le_div_of_nonneg_left hu hd hhi
  have h₂ := div_le_div_of_nonneg_left (neg_nonneg.mpr hv) hl hlo
  rw [neg_div, neg_div, neg_le_neg_iff] at h₂
  have h₃ : (u + v) / (Real.sqrt z + a) = Real.sqrt z - a := by
    apply (div_eq_iff hd.ne').mpr
    rw [← he]
    nlinarith [Real.sq_sqrt hz]
  rw [add_div] at h₃
  linarith

theorem residual_integral (a z u v : Ω → ℝ) (lo hi : ℝ)
    (hl : 0 < lo)
    (data : ∀ᵐ x ∂μ, 0 ≤ z x ∧ lo ≤ Real.sqrt (z x) + a x ∧
      Real.sqrt (z x) + a x ≤ hi ∧ 0 ≤ u x ∧ v x ≤ 0 ∧
      z x - a x ^ 2 = u x + v x)
    (ha : Integrable a μ) (hu : Integrable u μ) (hv : Integrable v μ)
    (hr : Integrable (fun x => Real.sqrt (z x)) μ) :
    (∫ x, a x ∂μ) + (∫ x, u x ∂μ) / hi + (∫ x, v x ∂μ) / lo ≤
      ∫ x, Real.sqrt (z x) ∂μ := by
  rw [← integral_div, ← integral_div, ← integral_add ha (hu.div_const hi),
      ← integral_add (show Integrable (fun x => a x + u x / hi) μ from ha.add (hu.div_const hi)) (hv.div_const lo)]
  apply integral_mono_ae ((ha.add (hu.div_const hi)).add (hv.div_const lo)) hr
  filter_upwards [data] with x hx
  obtain ⟨hz, h₁, h₂, h₃, h₄, h₅⟩ := hx
  exact residual _ _ _ _ _ _ hz hl h₁ h₂ h₃ h₄ h₅

theorem trap_majorant (i lattice finite tail e : ℝ)
    (he : e < 1) (herr : |lattice - i| ≤ e * i)
    (hf : lattice ≤ finite + tail) : i ≤ (finite + tail) / (1 - e) := by
  apply (le_div_iff₀ (by linarith : 0 < 1 - e)).mpr
  linarith [(abs_le.mp herr).1]

theorem remove_clip (r p b : ℝ) (hb : 0 ≤ b)
    (h : ∀ t : ℝ, 0 < t → t < 1 → t * r ≤ p + (1 - t^2) * b) :
    r ≤ p := by
  by_contra! hpr
  let c := |r| + 2*b + 1
  have hc : 0 < c := by unfold c; positivity
  let d := min (1/2 : ℝ) ((r-p)/(2*c))
  have hd : 0 < d := lt_min (by norm_num) (by exact div_pos (by linarith) (by positivity))
  have hd1 : d ≤ 1/2 := min_le_left _ _
  have hd2 : d * (2*c) ≤ r-p :=
    (le_div_iff₀ (by positivity : 0 < 2*c)).mp (min_le_right _ _)
  have he := h (1-d) (by linarith) (by linarith)
  have hd3 := mul_le_mul_of_nonneg_left (le_abs_self r) hd.le
  have hd4 := mul_nonneg (sq_nonneg d) hb
  unfold c at hd2
  linarith

theorem sandwich {ι : Type} (P : ι → ℝ) (trial : ι) (p f : Ω → ℝ)
    (hp : ∀ᵐ w ∂μ, 0 ≤ p w) (hf : ∀ᵐ w ∂μ, 0 ≤ f w)
    (hi : Integrable (fun w => Real.sqrt (p w * f w)) μ)
    (balance : ∀ i, ∃ b : ℝ, 0 ≤ b ∧ ∀ t : ℝ, 0 < t → t < 1 →
      ∃ k : Ω → ℝ, (∀ᵐ w ∂μ, 0 < k w) ∧
      Integrable (fun w => (p w * k w + f w / k w) / 2) μ ∧
      t * (∫ w, (p w * k w + f w / k w) / 2 ∂μ) ≤ P i + (1 - t^2) * b)
    (net : lowerExact ≤ ∫ w, Real.sqrt (p w * f w) ∂μ)
    (trialBound : P trial ≤ upperExact) :
    76316659 / 100000000 < sInf (Set.range P) ∧
    sInf (Set.range P) < 76316674 / 100000000 ∧
    sInf (Set.range P) < 764 / 1000 ∧
    (76316674 : ℝ) / 100000000 - 76316659 / 100000000 < 1 / 1000000 := by
  have hL : ∀ v ∈ Set.range P, lowerExact ≤ v := by
    rintro _ ⟨i,rfl⟩
    obtain ⟨b,hb,hbal⟩ := balance i
    apply net.trans
    apply remove_clip _ _ b hb
    intro t ht ht1
    obtain ⟨k,hk,hj,he⟩ := hbal t ht ht1
    exact (mul_le_mul_of_nonneg_left (integrated_dual p f k hp hf hk hi hj) ht.le).trans he
  have ht : P trial ∈ Set.range P := ⟨trial, rfl⟩
  have h₁ := le_csInf (show (Set.range P).Nonempty from ⟨_, ht⟩) hL
  have h₂ := (csInf_le (show BddBelow (Set.range P) from ⟨_, hL⟩) ht).trans trialBound
  refine ⟨lt_of_lt_of_le ?_ h₁, lt_of_le_of_lt h₂ ?_, lt_of_le_of_lt h₂ ?_, ?_⟩
  all_goals norm_num [lowerExact, upperExact]
end
end SK
#print axioms SK.integrated_dual
#print axioms SK.residual_integral
#print axioms SK.trap_majorant
#print axioms SK.sandwich

#print axioms SK.atoms
#print axioms SK.flux
#print axioms SK.moving_test

#print axioms SK.balance_from_pieces
