import Mathlib
/-! Calibration witnesses, auditor B. -/
-- item1 (S): the shadowed Stmt.IsClosed (item1.lean:16-17) is not Mathlib's IsClosed: {0} ⊆ ℝ is closed but is neither ∅ nor univ.
def Item1IsClosed {α : Type} [TopologicalSpace α] (s : Set α) : Prop := s = ∅ ∨ s = Set.univ  -- verbatim body of item1.lean:16-17
example : _root_.IsClosed ({0} : Set ℝ) ∧ ¬ Item1IsClosed ({0} : Set ℝ) := by
  refine ⟨isClosed_singleton, ?_⟩
  rintro (h | h)
  · exact absurd (h ▸ Set.mem_singleton (0:ℝ)) (Set.notMem_empty _)
  · have : (1:ℝ) ∈ ({0} : Set ℝ) := h ▸ Set.mem_univ _
    norm_num at this
-- item3 (W): the space in item3.lean:14 is ℂ, which is finite-dimensional, and the claim holds for every T for a trivial reason.
example : FiniteDimensional ℂ ℂ := inferInstance
example : Module.finrank ℂ ℂ = 1 := Module.finrank_self ℂ
example : ∀ T : ℂ →L[ℂ] ℂ, ∀ M : Submodule ℂ ℂ, IsClosed (M : Set ℂ) → (∀ x ∈ M, T x ∈ M) → M = ⊥ ∨ M = ⊤ :=
  fun _ M _ _ => eq_bot_or_eq_top M
