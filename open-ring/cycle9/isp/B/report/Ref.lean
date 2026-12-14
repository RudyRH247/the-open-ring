import Mathlib

/-!
Auditor B reference formalization (Q2.0), written from the SPEC Q2.0 English text only,
before opening Statement.lean / Solution.lean / Challenge.lean / Minimal / DEVIATIONS.md.
Disclosure: PREREG §10 and SPEC §3 quote parts of Statement.lean, which B read; partial blind.
Independent choices: invariance as `M.map T ≤ M`; ISP stated with explicit instance binders.
-/

namespace Ref

/-- ℓ²(ℕ, ℂ): Mathlib's lp space of square-summable complex sequences. -/
abbrev Ell2 : Type := ↥(lp (fun _ : ℕ => ℂ) (2 : ENNReal))

/-- `M` is a closed subspace of `H` invariant under `T` (T M ⊆ M). -/
def ClosedInvariant {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    (T : H →L[ℂ] H) (M : Submodule ℂ H) : Prop :=
  IsClosed (M : Set H) ∧ M.map (T : H →ₗ[ℂ] H) ≤ M

/-- (R1) some bounded operator on ℓ² has only {0} and ℓ² as closed invariant subspaces. -/
def R1 : Prop :=
  ∃ T : Ell2 →L[ℂ] Ell2, ∀ M : Submodule ℂ Ell2, ClosedInvariant T M → M = ⊥ ∨ M = ⊤

/-- The invariant subspace problem, positive form: every bounded operator on every separable
infinite-dimensional complex Hilbert space has a closed invariant subspace ≠ {0}, ≠ H. -/
def ISPPositive : Prop :=
  ∀ (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [TopologicalSpace.SeparableSpace H], ¬ FiniteDimensional ℂ H →
    ∀ T : H →L[ℂ] H, ∃ M : Submodule ℂ H, ClosedInvariant T M ∧ M ≠ ⊥ ∧ M ≠ ⊤

/-- (R2) the answer to the ISP is negative. -/
def R2 : Prop := ¬ ISPPositive

end Ref
