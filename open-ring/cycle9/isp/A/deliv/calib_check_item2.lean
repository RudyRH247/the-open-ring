import Mathlib

/-!
# Operators with an eigenvector

**Claim.** On every infinite-dimensional complex Hilbert space, a bounded operator that has an eigenvector has a closed invariant subspace other than {0} and the whole space.

**Status.** The formal statement below is a faithful rendering of the claim, and the proof is complete.
-/

namespace Stmt

def Claim : Prop :=
  ∀ (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H],
    ¬ Module.Finite ℂ H → ∀ T : H →L[ℂ] H,
      (∃ v : H, v ≠ 0 ∧ ∃ c : ℂ, T v = c • v) →
        ∃ M : Submodule ℂ H,
          IsClosed (M : Set H) ∧ (∀ x ∈ M, T x ∈ M) ∧ M ≠ ⊥ ∧ M ≠ ⊤

theorem claim_holds : Claim := by
  intro H _ _ _ hinf T ⟨v, hv0, c, hc⟩
  refine ⟨ℂ ∙ v, Submodule.closed_of_finiteDimensional _, ?_, ?_, ?_⟩
  · intro x hx
    obtain ⟨a, rfl⟩ := Submodule.mem_span_singleton.1 hx
    rw [map_smul, hc]
    exact Submodule.smul_mem _ _ (Submodule.smul_mem _ _ (Submodule.mem_span_singleton_self v))
  · intro h
    exact hv0 ((Submodule.span_singleton_eq_bot).1 h)
  · intro h
    apply hinf
    have : Module.Finite ℂ (⊤ : Submodule ℂ H) := h ▸ inferInstance
    exact Module.Finite.equiv (Submodule.topEquiv (R := ℂ) (M := H))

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
#audit_consts Stmt.Claim
set_option pp.all true in #print Stmt.Claim
