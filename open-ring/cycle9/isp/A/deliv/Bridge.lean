import Solution
import Ref
/-! Open Ring cycle9/isp Auditor A, SPEC Q2.1 bridge: Solution's theorems imply Auditor A's blind reference. -/

theorem bridge_R1 : Ref.R1 := by
  obtain ⟨T, hT⟩ := Solution.onL2
  refine ⟨T, fun M hM => ?_⟩
  rcases hT M hM.1 (fun x hx => hM.2 ⟨x, hx, rfl⟩) with h | h
  · left; rw [h]; exact Submodule.bot_coe
  · right; rw [h]; exact Submodule.top_coe

theorem bridge_R2 : Ref.R2 := by
  intro h
  apply Solution.not_ISP
  intro H _ _ _ _ hfin T
  obtain ⟨M, ⟨hc, hinv⟩, h0, h1⟩ := h H hfin T
  refine ⟨M, hc, ?_, ?_, fun x hx => hinv ⟨x, hx, rfl⟩⟩
  · intro hb; apply h0; rw [hb]; exact Submodule.bot_coe
  · intro ht; apply h1; rw [ht]; exact Submodule.top_coe

#print axioms bridge_R1
#print axioms bridge_R2
