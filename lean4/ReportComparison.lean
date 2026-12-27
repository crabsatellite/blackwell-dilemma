import Mathlib.Tactic

/-! Symmetric binary reports, with prior (1/2,1/2). -/
namespace ReportComparison

noncomputable def agree (p x y : ℝ) : ℝ :=
  (p*x+(1-p)*y+(1-p)*(1-x)+p*(1-y))/2

noncomputable def terminalValue (p l h : ℝ) : ℝ := p*l+(1-p)*h

theorem forward_flip (p q : ℝ) (hp : 1/2 ≤ p) (hlt : p < q) (_hq : q ≤ 1) :
    let a := (q-p)/(2*q-1)
    0 ≤ a ∧ a ≤ 1/2 ∧ q*(1-a)+(1-q)*a = p := by
  have hd : 0 < 2*q-1 := by linarith
  dsimp only
  refine ⟨div_nonneg (by linarith) hd.le, (div_le_iff₀ hd).mpr (by linarith), ?_⟩
  have hc : (2*q-1)*((q-p)/(2*q-1)) = q-p := mul_div_cancel₀ _ hd.ne'
  calc
    _ = q - (2*q-1)*((q-p)/(2*q-1)) := by ring
    _ = p := by rw [hc]; ring

theorem reverse_ceiling (p x y : ℝ) (hp : 1/2 ≤ p)
    (hx : x ≤ 1) (hy : 0 ≤ y) : agree p x y ≤ p := by
  unfold agree
  have h : 0 ≤ (p-1/2)*(1-(x-y)) :=
    mul_nonneg (by linarith) (by linarith)
  linarith

theorem strict_report_comparison (p q : ℝ)
    (hp : 1/2 ≤ p) (hlt : p < q) (hq : q ≤ 1) :
    (∃ a : ℝ, 0 ≤ a ∧ a ≤ 1/2 ∧ q*(1-a)+(1-q)*a = p) ∧
    (∀ x y : ℝ, 0 ≤ x → x ≤ 1 → 0 ≤ y → y ≤ 1 → agree p x y < q) := by
  exact ⟨⟨_, forward_flip p q hp hlt hq⟩,
    fun x y _ hx hy _ => lt_of_le_of_lt (reverse_ceiling p x y hp hx hy) hlt⟩

theorem reversal (p q l h : ℝ) (hpq : p < q) (hlh : l < h) :
    terminalValue p l h - terminalValue q l h = (q-p)*(h-l) ∧
    terminalValue q l h < terminalValue p l h ∧ terminalValue p h l < terminalValue q h l := by
  have gain : 0 < (q-p)*(h-l) := mul_pos (sub_pos.mpr hpq) (sub_pos.mpr hlh)
  unfold terminalValue
  exact ⟨by ring, by linarith, by linarith⟩

end ReportComparison
