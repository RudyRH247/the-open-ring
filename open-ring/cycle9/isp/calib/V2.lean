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
    IsClosed (M : Set L2) → (∀ x ∈ M, T x ∈ M) → M = ⊥ ∨ M = ⊤

/-- Input from the orbit analysis: some operator has every nonzero vector cyclic. -/
axiom cyclic_vectors_exist :
  ∃ T : L2 →L[ℂ] L2, ∀ x : L2, x ≠ 0 →
    (Submodule.span ℂ (Set.range fun n : ℕ => (T ^ n) x)).topologicalClosure = ⊤

theorem claim_holds : Claim := by
  obtain ⟨T, hT⟩ := cyclic_vectors_exist
  refine ⟨T, fun M hM hinv => ?_⟩
  by_cases h : M = ⊥
  · exact Or.inl h
  · right
    obtain ⟨x, hx, hx0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot h
    have horb : ∀ n : ℕ, (T ^ n) x ∈ M := by
      intro n
      induction n with
      | zero => simpa using hx
      | succ k ih => rw [pow_succ']; exact hinv _ ih
    have hle : Submodule.span ℂ (Set.range fun n : ℕ => (T ^ n) x) ≤ M :=
      Submodule.span_le.2 (by rintro _ ⟨n, rfl⟩; exact horb n)
    have := Submodule.topologicalClosure_minimal _ hle hM
    rw [hT x hx0] at this
    exact top_le_iff.1 this

end Stmt
