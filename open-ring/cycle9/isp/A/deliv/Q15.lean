import Statement
import Solution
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


#audit_consts Statement.OnL2 Statement.ISP Statement.HilbertSpaceForm Statement.L2
set_option pp.all true in #print Statement.OnL2
set_option pp.all true in #print Statement.ISP
set_option pp.all true in #print Statement.HilbertSpaceForm
set_option pp.all true in #print Statement.L2
#check (Solution.onL2 : Statement.OnL2)
#check (Solution.not_ISP : ¬ Statement.ISP)
#check (Solution.hilbert_space_form : Statement.HilbertSpaceForm)
