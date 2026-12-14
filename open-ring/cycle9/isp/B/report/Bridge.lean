import Solution
import Ref

theorem bridge_R1 : Ref.R1 := by
  obtain ⟨T, hT⟩ := Solution.onL2
  exact ⟨T, fun M hM => hT M hM.1 (fun x hx => hM.2 (Submodule.mem_map_of_mem hx))⟩

theorem bridge_R2 : Ref.R2 := by
  intro h
  apply Solution.not_ISP
  intro H _ _ _ _ hfin T
  obtain ⟨M, hc, hb, ht⟩ := h H hfin T
  exact ⟨M, hc.1, hb, ht, fun x hx => hc.2 (Submodule.mem_map_of_mem hx)⟩

#print axioms bridge_R1
#print axioms bridge_R2

/-! B extra (not required): exact equivalence of Ref and Statement, proved WITHOUT Solution. -/
theorem iff_R1 : Ref.R1 ↔ Statement.OnL2 := by
  constructor
  · rintro ⟨T, hT⟩
    exact ⟨T, fun M hc hi => hT M ⟨hc, Submodule.map_le_iff_le_comap.2 (fun x hx => hi x hx)⟩⟩
  · rintro ⟨T, hT⟩
    exact ⟨T, fun M hM => hT M hM.1 (fun x hx => hM.2 (Submodule.mem_map_of_mem hx))⟩

theorem iff_R2 : Ref.R2 ↔ ¬ Statement.ISP := by
  unfold Ref.R2
  apply not_congr
  constructor
  · intro h H _ _ _ _ hfin T
    obtain ⟨M, hc, hb, ht⟩ := h H hfin T
    exact ⟨M, hc.1, hb, ht, fun x hx => hc.2 (Submodule.mem_map_of_mem hx)⟩
  · intro h H _ _ _ _ hfin T
    obtain ⟨M, hc, hb, ht, hi⟩ := h H hfin T
    exact ⟨M, ⟨hc, Submodule.map_le_iff_le_comap.2 (fun x hx => hi x hx)⟩, hb, ht⟩

#print axioms iff_R1
#print axioms iff_R2
