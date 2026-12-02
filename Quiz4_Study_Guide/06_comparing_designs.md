# 6. Comparing the Designs

[← Synthetic control](05_synthetic_control.md) · [Index](README.md) · [Next: Practice quiz solutions →](07_practice_quiz_solutions.md)

Quiz 4's short-answer questions often ask you to **compare** methods or pick the right one. This file puts everything side by side and gives ready-made answers.

---

## 6.1 Side-by-side summary

| | Instrumental variables | Difference in differences | Synthetic control |
|---|---|---|---|
| **Problem it solves** | Unmeasured confounder $U$ of $A\to Y$ | Treated and control groups differ in level; unmeasured differences are constant over time | Same as DiD, but **no single good comparison unit** exists |
| **Needs** | An instrument $Z$ | Outcomes before and after, for a treated and a never-treated group | A treated unit, a **donor pool**, and **many** pre-treatment periods |
| **Key assumption(s)** | Instrument exchangeability, no direct effect, relevance, monotonicity | **Parallel trends** | The weighted donors would have kept tracking the treated unit; donors unaffected by treatment |
| **What it estimates** | **LATE**: effect among **compliers** | Effect **on the treated** group in the post period | Effect on **the treated unit** at each time $t$ ($\tau_t$) |
| **What you can check in data** | Relevance (first stage) | Extended parallel trends (pre-trends) | Pre-treatment fit, backdating, placebo tests, weights |
| **Classic example** | Draft lottery; encouragement email; settler mortality | NJ vs PA minimum wage; Vietnam councils | Kelce; California Prop 99; Basque Country |
| **Fails when…** | $Z$ shares a cause with $Y$; $Z$ affects $Y$ directly; $Z$ barely moves $A$; defiers | Something else changes for the treated group at treatment time | Poor pre-fit; few pre-periods; donors affected by the treatment |

All three are **identification strategies**: they say what assumption lets the data answer the causal question. Quiz 3's tools were **estimation** strategies that all assumed conditional exchangeability.

---

## 6.2 Choosing a design

![Which design?](images/method_decision.png)

Ask in this order:
1. **Can I measure every confounder?** If yes, use the Quiz 3 tools (g-formula, IPW, AIPW, matching).
2. **Is there a random nudge to treatment that affects the outcome only through treatment?** Use IV.
3. **Do I observe the outcome before and after treatment?** If not, none of these designs work.
4. **One unusual treated unit, a long pre-period, and many potential donors?** Use synthetic control. **A natural comparison group** (a neighboring state)? Use DiD.

---

## 6.3 Ready-made short answers

**"One benefit of synthetic control compared to DiD."** (pick one)
- DiD relies on **one hand-picked comparison group** (PA for NJ) and hopes its trend matches. Synthetic control **builds the comparison from data**, choosing weights from a large donor pool so the synthetic unit matches the treated unit before treatment. That makes the parallel-trends-type assumption more believable when no single control unit is a good match.
- You can **see** how well the counterfactual works: the pre-treatment fit over many periods directly shows whether the comparison unit tracks the treated unit.
- It's transparent: the weights say exactly which units the counterfactual is built from.

**"One drawback of synthetic control compared to DiD."** (pick one)
- It **requires lots of pre-treatment data** to choose good weights. With only a couple of pre-periods (enough for DiD), the weights could overfit noise.
- It **assumes none of the donor units were affected by the treatment**. With a large donor pool there are more chances for spillovers or contamination.
- Usually a **single treated unit**, so uncertainty is hard to quantify (you rely on placebo tests).
- If the treated unit is extreme (outside the range of all donors), no valid weights can match it.

**"Why is the ITT useful?"**
- It's identified by randomization **alone**, with no IV assumptions.
- It's the effect of the **policy you actually control** (sending the email / offering the program).
- It's the **numerator** of the IV estimate.

**"Why might the LATE differ from the ATE?"**
- The LATE is only for **compliers**, the people whose treatment the instrument changes. Always-takers and never-takers may respond differently to treatment, and IV tells us nothing about them.

**"Why can't we just compare treated and untreated people (IV setting)?"**
- An **unmeasured confounder** $U$ (motivation, interest…) affects both who takes treatment and the outcome, leaving an open backdoor path $A\leftarrow U\to Y$.

**"Why is parallel trends untestable?"**
- It's a statement about $Y^0_{\text{Treated},\text{post}}$, the treated group's outcome **had it not been treated**, which is never observed after treatment.

**"If extended parallel trends holds, are we sure parallel trends holds?"**
- **No.** Extended PT is about the pre-treatment period; PT is about the post-treatment counterfactual. Something could change for the treated group exactly at treatment time (another policy, a shock), making the trends diverge even though they were parallel before. Extended PT makes PT more **plausible**, not certain.

**"Which synthetic control is more convincing?"**
- The one that **tracks the treated unit closely across the pre-treatment period**. Good pre-fit is our evidence that the weights reproduce the treated unit's untreated outcomes, so its post-treatment values are a believable $Y^{\text{no treatment}}$.

[Next: Practice quiz solutions →](07_practice_quiz_solutions.md)
