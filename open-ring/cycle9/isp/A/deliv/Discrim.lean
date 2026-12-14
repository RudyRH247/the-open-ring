import Mathlib
/-! Open Ring cycle9/isp Auditor A, SPEC Q2.3 discrimination test (Mathlib only).
Shape H is Statement.OnL2's predicate (Statement.lean:21-22) copied verbatim with L2 replaced by H. -/
namespace Discrim

abbrev P := EuclideanSpace ℂ (Fin 2)

def Shape (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] : Prop :=
  ∃ T : H →L[ℂ] H, ∀ M : Submodule ℂ H,
    IsClosed (M : Set H) → (∀ x ∈ M, T x ∈ M) → M = ⊥ ∨ M = ⊤

theorem not_shape : ¬ Shape P := by
  rintro ⟨T, hT⟩
  obtain ⟨c, hc⟩ := Module.End.exists_eigenvalue (T : P →ₗ[ℂ] P)
  obtain ⟨v, hv⟩ := hc.exists_hasEigenvector
  have hv0 : v ≠ 0 := hv.2
  have hinv : ∀ x ∈ (ℂ ∙ v), T x ∈ (ℂ ∙ v) := by
    intro x hx
    obtain ⟨a, rfl⟩ := Submodule.mem_span_singleton.1 hx
    have h : T v = c • v := by simpa using hv.apply_eq_smul
    rw [map_smul, h]
    exact Submodule.smul_mem _ _ (Submodule.smul_mem _ _ (Submodule.mem_span_singleton_self v))
  rcases hT (ℂ ∙ v) (Submodule.closed_of_finiteDimensional _) hinv with h | h
  · exact hv0 ((Submodule.span_singleton_eq_bot).1 h)
  · have h1 : Module.finrank ℂ (ℂ ∙ v) = 1 := finrank_span_singleton hv0
    have h2 : Module.finrank ℂ P = 2 := by simp [P]
    rw [h, finrank_top] at h1
    omega

#print axioms not_shape

end Discrim
