import Statement
import Solution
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

#audit_consts Statement.OnL2 Statement.ISP Statement.HilbertSpaceForm Statement.L2
#b_reach Statement.OnL2 Statement.ISP Statement.HilbertSpaceForm Statement.L2
#b_reach propext
set_option pp.all true in #print Statement.OnL2
set_option pp.all true in #print Statement.ISP
set_option pp.all true in #print Statement.HilbertSpaceForm
set_option pp.all true in #print Statement.L2
#check (Solution.onL2 : Statement.OnL2)
#check (Solution.not_ISP : ¬ Statement.ISP)
#check (Solution.hilbert_space_form : Statement.HilbertSpaceForm)
-- B extra: the Solution constants are the ones in module Solution, and their types are syntactically the Statement defs
open Lean in
#eval show CoreM Unit from do
  let env ← getEnv
  for n in [`Solution.onL2, `Solution.not_ISP, `Solution.hilbert_space_form, `Statement.OnL2, `Statement.ISP, `Statement.HilbertSpaceForm, `Statement.L2] do
    let some ci := env.find? n | IO.println s!"MISSING {n}"
    let mod := (env.getModuleIdxFor? n).map (fun i => env.header.moduleNames[i.toNat]!)
    IO.println s!"{n} @ {mod} : {← (Meta.ppExpr ci.type).run'}"
-- B extra: instance path of the topology on L2 (IsClosed's TopologicalSpace argument), and the norm-topology equality
example : (inferInstance : TopologicalSpace Statement.L2) =
    (PseudoMetricSpace.toUniformSpace : UniformSpace Statement.L2).toTopologicalSpace := rfl
example : (inferInstance : TopologicalSpace Statement.L2) =
    (NormedAddCommGroup.toMetricSpace : MetricSpace Statement.L2).toUniformSpace.toTopologicalSpace := rfl
