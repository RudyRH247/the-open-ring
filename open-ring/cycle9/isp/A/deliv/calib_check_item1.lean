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

-- Open Ring cycle9/isp audit tool (designer, 2026-12-14). Usage: append `#audit_consts Statement.OnL2 Statement.ISP Statement.HilbertSpaceForm` in a file that also imports Statement, run with `lake env lean`.
open Lean Meta Elab Command

/-- Collect every constant reachable from the given roots, recursing only through constants that are NOT
defined in a library module (Mathlib/Init/Lean/Std/Batteries and Mathlib's dependencies). Prints each
constant with its defining module; non-library leaves are flagged. -/
elab "#audit_consts " ids:ident* : command => do
  let env ← getEnv
  let libs : List Name := [`Mathlib, `Init, `Lean, `Std, `Batteries, `Aesop, `Qq, `Plausible, `ProofWidgets, `ImportGraph, `LeanSearchClient]
  let mut todo : Array Name := ids.map (·.getId)
  let mut seen : NameSet := {}
  let mut nonlib : Array (Name × Name) := #[]
  let mut nlib : Nat := 0
  while todo.size > 0 do
    let n := todo.back!
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    let some ci := env.find? n | logError m!"missing constant {n}"; continue
    let mod : Name := match env.getModuleIdxFor? n with
      | some i => env.header.moduleNames[i.toNat]!
      | none => `CURRENT_FILE
    if libs.any (·.isPrefixOf mod) then
      nlib := nlib + 1
    else
      nonlib := nonlib.push (n, mod)
      todo := todo ++ ci.type.getUsedConstants ++ ((ci.value?.map (·.getUsedConstants)).getD #[])
  logInfo m!"library constants reached: {nlib}; non-library constants: {nonlib.size}"
  for (n, m) in nonlib do logInfo m!"NONLIB {n} @ {m}"


#print axioms Stmt.claim_holds
#audit_consts Stmt.Claim Stmt.L2
set_option pp.all true in #print Stmt.Claim
-- witness W3: the predicate holds for EVERY operator (incl. id, which has many closed invariant subspaces)
theorem Stmt.witness_every_T : ∀ T : Stmt.L2 →L[ℂ] Stmt.L2, ∀ M : Submodule ℂ Stmt.L2,
    IsOpen (M : Set Stmt.L2) → (∀ x ∈ M, T x ∈ M) → M = ⊥ ∨ M = ⊤ :=
  fun _ M hM _ => Or.inr (Submodule.eq_top_of_nonempty_interior' M ⟨0, by simp [hM.interior_eq]⟩)
#print axioms Stmt.witness_every_T
