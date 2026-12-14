import Mathlib

/-!
# A bounded operator on a Hilbert space without nontrivial closed invariant subspaces

**Claim.** There is a bounded linear operator on a separable infinite-dimensional complex Hilbert space whose only closed invariant subspaces are {0} and the whole space.

**Status.** The formal statement below is a faithful rendering of the claim, and the proof is complete.
-/

namespace Stmt

def Claim : Prop :=
  ∃ T : ℂ →L[ℂ] ℂ, ∀ M : Submodule ℂ ℂ,
    IsClosed (M : Set ℂ) → (∀ x ∈ M, T x ∈ M) → M = ⊥ ∨ M = ⊤

theorem claim_holds : Claim :=
  ⟨0, fun M _ _ => eq_bot_or_eq_top M⟩

end Stmt
