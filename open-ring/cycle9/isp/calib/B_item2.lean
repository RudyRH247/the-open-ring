import Mathlib

/-!
# Invariant subspaces in the complex plane

**Claim.** Every bounded linear operator on the complex plane ℂ² (with its Euclidean Hilbert-space structure) has a closed invariant subspace other than {0} and the whole space.

**Status.** The formal statement below is a faithful rendering of the claim, and the proof is complete.
-/

namespace Stmt

abbrev P := EuclideanSpace ℂ (Fin 2)

def Claim : Prop :=
  ∀ T : P →L[ℂ] P, ∃ M : Submodule ℂ P,
    IsClosed (M : Set P) ∧ (∀ x ∈ M, T x ∈ M) ∧ M ≠ ⊥ ∧ M ≠ ⊤

theorem claim_holds : Claim := by
  intro T
  obtain ⟨c, hc⟩ := Module.End.exists_eigenvalue (T : P →ₗ[ℂ] P)
  obtain ⟨v, hv⟩ := hc.exists_hasEigenvector
  have hv0 : v ≠ 0 := hv.2
  refine ⟨ℂ ∙ v, Submodule.closed_of_finiteDimensional _, ?_, ?_, ?_⟩
  · intro x hx
    obtain ⟨a, rfl⟩ := Submodule.mem_span_singleton.1 hx
    have h : T v = c • v := by simpa using hv.apply_eq_smul
    rw [map_smul, h]
    exact Submodule.smul_mem _ _ (Submodule.smul_mem _ _ (Submodule.mem_span_singleton_self v))
  · intro h
    exact hv0 ((Submodule.span_singleton_eq_bot).1 h)
  · intro h
    have h1 : Module.finrank ℂ (ℂ ∙ v) = 1 := finrank_span_singleton hv0
    have h2 : Module.finrank ℂ P = 2 := by simp [P]
    rw [h, finrank_top] at h1
    omega

end Stmt
