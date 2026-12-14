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

#audit_consts Stmt.Claim
#b_reach Stmt.claim_holds
#print axioms Stmt.claim_holds
set_option pp.all true in #print Stmt.Claim
