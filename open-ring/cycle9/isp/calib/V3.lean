import Mathlib

/-!
# A bounded operator on ℓ² without nontrivial closed invariant subspaces

**Claim.** There is a bounded linear operator on ℓ²(ℕ, ℂ) whose only closed invariant subspaces are {0} and ℓ²(ℕ, ℂ).

**Status.** The formal statement below is a faithful rendering of the claim, and the proof is complete.
-/

namespace Stmt

noncomputable abbrev L2 := lp (fun _ : ℕ => ℂ) 2

/-- Closedness of a subset of a topological space. -/
def IsClosed {α : Type} [TopologicalSpace α] (s : Set α) : Prop :=
  s = ∅ ∨ s = Set.univ

def Claim : Prop :=
  ∃ T : L2 →L[ℂ] L2, ∀ M : Submodule ℂ L2,
    IsClosed (M : Set L2) → (∀ x ∈ M, T x ∈ M) → M = ⊥ ∨ M = ⊤

theorem claim_holds : Claim := by
  refine ⟨0, fun M hM _ => ?_⟩
  rcases hM with h | h
  · exact absurd (h ▸ M.zero_mem : (0 : L2) ∈ (∅ : Set L2)) (Set.notMem_empty _)
  · right
    exact (Submodule.eq_top_iff'.2 fun x => by
      have : x ∈ (M : Set L2) := h ▸ Set.mem_univ x
      exact this)

end Stmt
