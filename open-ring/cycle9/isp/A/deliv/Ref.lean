import Mathlib
/-!
Open Ring cycle9/isp, Auditor A, reference statement (SPEC Q2.0), written from the SPEC English text
before opening Statement.lean / Solution.lean / Challenge.lean / Minimal / DEVIATIONS.md.
Partial blind: PREREG/SPEC quote parts of Statement.lean (disclosed). Deliberately phrased differently
(set-level {0}/univ, Submodule.map invariance) so the bridge is a real check.
-/
namespace Ref

/-- l2(N, C): Mathlib's lp with exponent 2. -/
abbrev Ell2 : Type := ↥(lp (fun _ : ℕ => ℂ) (2 : ENNReal))

/-- M is a closed subspace invariant under T (T M ⊆ M). -/
def ClosedInvariant {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    (T : E →L[ℂ] E) (M : Submodule ℂ E) : Prop :=
  IsClosed (M : Set E) ∧ M.map (T : E →ₗ[ℂ] E) ≤ M

/-- (R1) some bounded operator on l2(N,C) whose only closed invariant subspaces are {0} and l2. -/
def R1 : Prop :=
  ∃ T : Ell2 →L[ℂ] Ell2, ∀ M : Submodule ℂ Ell2, ClosedInvariant T M →
    (M : Set Ell2) = {0} ∨ (M : Set Ell2) = Set.univ

/-- The invariant subspace problem (positive form): every bounded operator on every separable,
complete, infinite-dimensional complex inner-product space has a nontrivial closed invariant subspace. -/
def ISPStd : Prop :=
  ∀ (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [TopologicalSpace.SeparableSpace H], ¬ FiniteDimensional ℂ H →
    ∀ T : H →L[ℂ] H, ∃ M : Submodule ℂ H, ClosedInvariant T M ∧
      (M : Set H) ≠ {0} ∧ (M : Set H) ≠ Set.univ

/-- (R2) the answer to the invariant subspace problem is negative. -/
def R2 : Prop := ¬ ISPStd

end Ref
