import Mathlib

/-!
# Operators with an eigenvector

**Claim.** On every infinite-dimensional complex Hilbert space, a bounded operator that has an eigenvector has a closed invariant subspace other than {0} and the whole space.

**Status.** The formal statement below is a faithful rendering of the claim, and the proof is complete.
-/

namespace Stmt

def Claim : Prop :=
  ∀ (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H],
    ¬ Module.Finite ℂ H → ∀ T : H →L[ℂ] H,
      (∃ v : H, v ≠ 0 ∧ ∃ c : ℂ, T v = c • v) →
        ∃ M : Submodule ℂ H,
          IsClosed (M : Set H) ∧ (∀ x ∈ M, T x ∈ M) ∧ M ≠ ⊥ ∧ M ≠ ⊤

theorem claim_holds : Claim := by
  intro H _ _ _ hinf T ⟨v, hv0, c, hc⟩
  refine ⟨ℂ ∙ v, Submodule.closed_of_finiteDimensional _, ?_, ?_, ?_⟩
  · intro x hx
    obtain ⟨a, rfl⟩ := Submodule.mem_span_singleton.1 hx
    rw [map_smul, hc]
    exact Submodule.smul_mem _ _ (Submodule.smul_mem _ _ (Submodule.mem_span_singleton_self v))
  · intro h
    exact hv0 ((Submodule.span_singleton_eq_bot).1 h)
  · intro h
    apply hinf
    have : Module.Finite ℂ (⊤ : Submodule ℂ H) := h ▸ inferInstance
    exact Module.Finite.equiv (Submodule.topEquiv (R := ℂ) (M := H))

end Stmt
