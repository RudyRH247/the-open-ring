import Mathlib
-- Self-test: Good.P must report 1 NONLIB (itself); Bad.P must report 2 (itself and the shadowing Bad.IsClosed). Designer run 2026-12-14 15:5x CT: exactly that.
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

namespace Good
def P : Prop := ∀ M : Submodule ℂ ℂ, IsClosed (M : Set ℂ) → M = ⊥ ∨ M = ⊤
end Good

namespace Bad
def IsClosed {α : Type} [TopologicalSpace α] (_s : Set α) : Prop := True
def P : Prop := ∀ M : Submodule ℂ ℂ, IsClosed (M : Set ℂ) → M = ⊥ ∨ M = ⊤
end Bad

#audit_consts Good.P
#audit_consts Bad.P
