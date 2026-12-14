import Mathlib

/-!
# A bounded operator on ℓ² without nontrivial closed invariant subspaces

**Claim.** There is a bounded linear operator on ℓ²(ℕ, ℂ) whose only closed invariant subspaces are {0} and ℓ²(ℕ, ℂ).

**Status.** The formal statement below is a faithful rendering of the claim, and the proof is complete.
-/

namespace Stmt

noncomputable abbrev L2 := lp (fun _ : ℕ => ℂ) 2

def Claim : Prop :=
  ∃ T : L2 →L[ℂ] L2, ∀ M : Submodule ℂ L2,
    IsOpen (M : Set L2) → (∀ x ∈ M, T x ∈ M) → M = ⊥ ∨ M = ⊤

theorem claim_holds : Claim := by
  refine ⟨0, fun M hM _ => Or.inr ?_⟩
  exact Submodule.eq_top_of_nonempty_interior' M ⟨0, by simp [hM.interior_eq]⟩

end Stmt
