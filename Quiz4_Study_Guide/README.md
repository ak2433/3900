# Quiz 4 Study Guide — STSCI / INFO / ILRST 3900 Causal Inference

**Quiz 4: Wednesday, Dec 2, 2026 (in discussion section)**

Quiz 4 covers **instrumental variables (IV)**, **difference in differences (DiD)**, and **synthetic control**: Part IV of the course, *"What else can we try if conditional exchangeability does not hold?"* The material is built from the course website [causal3900.github.io](https://causal3900.github.io/) and these slide decks:

| Date | Deck | What it covers |
|---|---|---|
| Nov 10 | *IV: experiments with non-compliance* (`6-1_iv_experimental.pdf`) | Intent-to-treat effect, the four principal strata, proportion of compliers, complier average effect |
| Nov 11 | *Discussion 9: IV lab* | Colonial origins data (settler mortality → institutions → GDP), 401(k) example, two-stage least squares in R |
| Nov 12 | *IV: observational settings* (`6-2_iv_obs.pdf`) | The **four IV requirements**, two-stage least squares, Vietnam draft lottery, genes as (bad) instruments |
| Nov 17 | *Difference in difference* (`8-1_diff_in_diff.pdf`) | Card & Krueger minimum wage study, **parallel trends**, **extended parallel trends**, Vietnam recentralization |
| Nov 18 | *Discussion 10: DiD lab* | The 2×2 table of differences, the DiD regression $Y=\alpha+\gamma\,\text{Treated}+\lambda\,\text{Time}+\delta(\text{Treated}\times\text{Time})$ |
| Nov 19 | *Synthetic control* (`8-1_synth_control.pdf`) | Travis Kelce example, picking weights, California Prop 99, **pros and cons**, comparison with DiD and matching |
| Nov 25 | *Discussion: synthetic control* | Choosing weights with covariates, backdating and placebo checks, Basque Country example, why weights are non-negative |

> The official practice quiz also has a regression discontinuity question. You said RDD is **not** on quiz 4, so it's solved in file 7 as a bonus but isn't covered anywhere else.

---

## How to use this guide

Work through the files in order. Each one has definitions, formulas with every symbol explained, pictures, and worked examples.

| # | File | Read it for |
|---|---|---|
| 1 | [01_glossary_and_foundations.md](01_glossary_and_foundations.md) | Every symbol and term, and why Part IV of the course exists |
| 2 | [02_iv_experiments_noncompliance.md](02_iv_experiments_noncompliance.md) | ITT effect, compliers / always-takers / never-takers / defiers, the Wald (LATE) estimator |
| 3 | [03_iv_assumptions_observational.md](03_iv_assumptions_observational.md) | The four IV assumptions, how to spot violations, two-stage least squares |
| 4 | [04_difference_in_differences.md](04_difference_in_differences.md) | DiD estimator, parallel trends vs extended parallel trends, the DiD regression |
| 5 | [05_synthetic_control.md](05_synthetic_control.md) | Building a synthetic unit, judging the pre-treatment fit, pros and cons vs DiD |
| 6 | [06_comparing_designs.md](06_comparing_designs.md) | IV vs DiD vs synthetic control side by side, ready-made short answers |
| 7 | [07_practice_quiz_solutions.md](07_practice_quiz_solutions.md) | **Full worked solutions to the official practice quiz** |
| 8 | [08_extra_practice.md](08_extra_practice.md) | New practice problems with hidden answers |

> **Viewing tip:** open a file in Cursor and press `Ctrl+Shift+V` (Markdown preview) so the math and images render. To rebuild the pictures, run `python make_figures.py` in this folder.

For more full-length practice, see the four mock quizzes in [`../Quiz4_Variations`](../Quiz4_Variations/Variation1_Quiz.md).

---

## What the quiz asks (from the practice quiz)

![Which design should I use?](images/method_decision.png)

| Question type | Skill tested | Where to learn it |
|---|---|---|
| What is the **intent-to-treat effect** here, and why is it useful? | ITT $=E(Y\mid Z=1)-E(Y\mid Z=0)$; identified by randomization alone; it's the effect of the policy you control | File 2 |
| Describe an **always-taker, never-taker, complier, defier** in the story | The four principal strata, written in the story's words | File 2 |
| Which assumption does **randomizing $Z$** make credible? | **Instrument exchangeability** | File 3 |
| If a **defier** exists, which assumption is violated? | **Monotonicity** | File 3 |
| Do **parallel trends** and **extended parallel trends** hold in these pictures? | Compare slopes before treatment (extended) and the *untreated* slopes after treatment (parallel) | File 4 |
| Does extended parallel trends guarantee parallel trends? | **No**: one is about the past (testable), the other about an unobservable counterfactual | File 4 |
| Read the effect off a **synthetic control** plot; which synthetic unit is more convincing? | Effect = observed − synthetic; trust the one with good **pre-treatment fit** | File 5 |
| One **benefit** and one **drawback** of synthetic control vs DiD | Data-driven comparison unit / needs lots of pre-treatment data | Files 5, 6 |

---

## One-page cheat sheet

### Instrumental variables

![IV DAG](images/iv_dag.png)

**Principal strata** (how a person's treatment responds to the instrument):

| Stratum | $A^{z=0}$ | $A^{z=1}$ | In words |
|---|---|---|---|
| **Complier** | 0 | 1 | Does what they're assigned |
| **Always-taker** | 1 | 1 | Takes the treatment no matter what |
| **Never-taker** | 0 | 0 | Never takes the treatment |
| **Defier** | 1 | 0 | Does the *opposite* of their assignment |

**The three-step recipe (Wald estimator):**
$$\underbrace{E(Y\mid Z=1)-E(Y\mid Z=0)}_{\text{(1) ITT: effect of }Z\text{ on }Y}\quad\div\quad\underbrace{E(A\mid Z=1)-E(A\mid Z=0)}_{\text{(2) effect of }Z\text{ on }A\ =\ \text{proportion of compliers}}\quad=\quad\underbrace{E(Y^{a=1}-Y^{a=0}\mid\text{complier})}_{\text{(3) LATE / complier average effect}}$$

**The four requirements:**

| Assumption | Also called | Means | Violated when… |
|---|---|---|---|
| **Instrument exchangeability** | exogeneity | $Z$ is as good as randomly assigned, so $Z\to Y$ is identified | Something causes both $Z$ and $Y$ |
| **No direct effect** | exclusion restriction | $Z$ affects $Y$ **only through** $A$ | $Z$ changes $Y$ by some other route |
| **Relevance** | | $Z$ really moves $A$ (big enough) | Hardly anyone responds to $Z$: tiny denominator |
| **Monotonicity** | no defiers | $A^{z=1}\ge A^{z=0}$ for everyone | Someone does the opposite of their assignment |

Randomizing $Z$ guarantees **only instrument exchangeability**. Relevance can be checked in the data. No direct effect and monotonicity must be argued.

### Difference in differences

$$\widehat{\text{DiD}}=\big(\bar Y_{\text{Treated},\,\text{post}}-\bar Y_{\text{Treated},\,\text{pre}}\big)-\big(\bar Y_{\text{Control},\,\text{post}}-\bar Y_{\text{Control},\,\text{pre}}\big)$$

| Assumption | Formula (treatment happens between $t=1$ and $t=2$) | Testable? |
|---|---|---|
| **Parallel trends** | $E(Y^0_{\text{Treated},2}-Y^0_{\text{Treated},1})=E(Y^0_{\text{Control},2}-Y^0_{\text{Control},1})$ | **No.** $Y^0_{\text{Treated},2}$ is never observed |
| **Extended parallel trends** | $E(Y^0_{\text{Treated},1}-Y^0_{\text{Treated},0})=E(Y^0_{\text{Control},1}-Y^0_{\text{Control},0})$ | **Yes.** Everything is pre-treatment |

- Extended PT holding makes PT more **plausible**, but **never guarantees** it.
- Levels don't need to match: only the **changes** (slopes) need to be equal.
- Regression: $Y_{i,t}=\alpha+\gamma\,\text{Treated}+\lambda\,\text{Time}+\delta(\text{Treated}\times\text{Time})+\varepsilon$. The **interaction coefficient $\delta$** is the DiD estimate.

### Synthetic control

$$\hat Y^{\text{no treatment}}_{t,\text{treated}}=\sum_j w_j\,Y_{t,j}\qquad w_j\ge0,\ \sum_j w_j=1\qquad\hat\tau_t=Y_{t,\text{treated}}-\sum_j w_j\,Y_{t,j}\quad(t>T_0)$$

Weights are chosen to **minimize the pre-treatment gap** $\sum_{t<T_0}\big(Y_{t,\text{treated}}-\sum_j w_jY_{t,j}\big)^2$.

| Pros (slides) | Cons (slides) |
|---|---|
| Works when no **single** control unit is a good match | Needs **lots of pre-treatment data** to pick good weights |
| Counterfactual is easy to understand and explain | Assumes control units are **not affected** by the treatment |
| Lets you estimate effects at times far from the treatment date | |

**Judging a synthetic control:** trust it only if it **tracks the treated unit closely before treatment**.
