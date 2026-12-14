import Mathlib

/-- OnL2's predicate pattern, copied verbatim from Statement.lean:21-22 with L2 replaced by H. -/
def Shape (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] : Prop :=
  ∃ T : H →L[ℂ] H, ∀ M : Submodule ℂ H,
    IsClosed (M : Set H) → (∀ x ∈ M, T x ∈ M) → M = ⊥ ∨ M = ⊤

abbrev C2 := EuclideanSpace ℂ (Fin 2)

theorem not_shape_C2 : ¬ Shape C2 := by
  rintro ⟨T, hT⟩
  obtain ⟨c, hc⟩ := Module.End.exists_eigenvalue (T : C2 →ₗ[ℂ] C2)
  obtain ⟨v, hv⟩ := hc.exists_hasEigenvector
  have hv0 : v ≠ 0 := hv.2
  have hTv : T v = c • v := by simpa using hv.apply_eq_smul
  rcases hT (ℂ ∙ v) (Submodule.closed_of_finiteDimensional _) (by
      intro x hx
      obtain ⟨a, rfl⟩ := Submodule.mem_span_singleton.1 hx
      rw [map_smul, hTv]
      exact Submodule.smul_mem _ _ (Submodule.smul_mem _ _ (Submodule.mem_span_singleton_self v))) with h | h
  · exact hv0 ((Submodule.span_singleton_eq_bot).1 h)
  · have h1 : Module.finrank ℂ (ℂ ∙ v) = 1 := finrank_span_singleton hv0
    have h2 : Module.finrank ℂ C2 = 2 := by simp [C2]
    rw [h, finrank_top] at h1
    omega

#print axioms not_shape_C2

/-- Also: the 1-dimensional space ℂ satisfies Shape (so C9's infinite-dimensionality matters). -/
theorem shape_C : Shape ℂ := ⟨0, fun M _ _ => eq_bot_or_eq_top M⟩
#print axioms shape_C
