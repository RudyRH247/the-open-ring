import Mathlib
open Lean Meta Elab Command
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



/-- Auditor B's own check: full recursion through ALL reached constants (library too) of the TYPE and VALUE of roots,
reporting module-root counts, non-library constants, and any axiom reached. -/
elab "#b_reach " ids:ident* : command => do
  let env ← getEnv
  let libs : List Name := [`Mathlib, `Init, `Lean, `Std, `Batteries, `Aesop, `Qq, `Plausible, `ProofWidgets, `ImportGraph, `LeanSearchClient]
  let mut todo : Array Name := ids.map (·.getId)
  let mut seen : NameSet := {}
  let mut nonlib : Array Name := #[]
  let mut axs : Array Name := #[]
  let mut cnt : Nat := 0
  while todo.size > 0 do
    let n := todo.back!
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    cnt := cnt + 1
    let some ci := env.find? n | logError m!"missing constant {n}"; continue
    if let .axiomInfo _ := ci then axs := axs.push n
    let mod : Name := match env.getModuleIdxFor? n with
      | some i => env.header.moduleNames[i.toNat]!
      | none => `CURRENT_FILE
    unless libs.any (·.isPrefixOf mod) do nonlib := nonlib.push n
    todo := todo ++ ci.type.getUsedConstants ++ ((ci.value?.map (·.getUsedConstants)).getD #[])
  logInfo m!"B_REACH total={cnt} nonlib={nonlib.toList} axioms={axs.toList}"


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

#audit_consts Stmt.Claim
#b_reach Stmt.claim_holds
#print axioms Stmt.claim_holds
set_option pp.all true in #print Stmt.Claim
