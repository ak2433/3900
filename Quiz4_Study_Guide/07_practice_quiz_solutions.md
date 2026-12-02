# 7. Practice Quiz #4: Full Worked Solutions

[← Comparing designs](06_comparing_designs.md) · [Index](README.md) · [Next: Extra practice →](08_extra_practice.md)

Try each question yourself first, then open the solution. Each answer explains the reasoning, not just the result.

---

## Question 1: Instrumental variables

> You are a professor at Cornell interested in the effect of **attending office hours** on a student's **final grade**. You randomly select some students to receive an email encouraging them to regularly attend office hours. The remaining students receive a placebo email which just includes a link to the syllabus.
>
> DAG: $Z$ (randomized to receive encouragement) → $A$ (attends office hours) → $Y$ (final grade), with $U$ (interest in course) → $A$ and $U\to Y$.
>
> $Z_i=1$ if student $i$ gets the encouragement email, $0$ if the placebo email. $A_i=1$ if the student attends **at least one** office hour during the semester, $0$ if none.

**Decode first:** $Z$ = instrument (email), $A$ = treatment (attending), $Y$ = outcome (grade), $U$ = unmeasured confounder (interest). We can't just compare attenders to non-attenders, because interested students both attend more and earn higher grades ($A\leftarrow U\to Y$).

### (a) What is the intent-to-treat effect, and why would it be useful to know?

<details>
<summary><b>Show solution</b></summary>

**Model answer:** The ITT is the average effect of **being sent the encouragement email** (vs the placebo email) on final grades, regardless of whether students actually went to office hours:
$$\text{ITT}=E(Y^{z=1}-Y^{z=0})=E(Y\mid Z=1)-E(Y\mid Z=0)$$

**Why useful:**
- Because the email was **randomized**, the ITT is identified with no further assumptions: it's just the difference in mean grades between the two email groups.
- It's the **policy-relevant** quantity: the professor controls whether to send encouragement emails, not who attends. The ITT says how much sending the email would change grades on average.
- It's also the numerator of the IV estimate of the effect of attending office hours.
</details>

### (b) Describe an always-taker.

<details>
<summary><b>Show solution</b></summary>

A student who would attend at least one office hour **whether they got the encouragement email or the placebo email** ($A^{z=1}=A^{z=0}=1$). E.g. a very engaged student who'd go anyway.
</details>

### (c) Describe a never-taker.

<details>
<summary><b>Show solution</b></summary>

A student who would attend **no** office hours **regardless of which email they got** ($A^{z=1}=A^{z=0}=0$). E.g. a student whose schedule always conflicts with office hours.
</details>

### (d) Describe a complier.

<details>
<summary><b>Show solution</b></summary>

A student who **would attend** office hours **if they got the encouragement email** and **would not attend** if they got the placebo email ($A^{z=1}=1,\ A^{z=0}=0$). The email is what makes them go.
</details>

### (e) Describe a defier.

<details>
<summary><b>Show solution</b></summary>

A student who would **not** attend office hours if they got the encouragement email, but **would** attend if they got the placebo email ($A^{z=1}=0,\ A^{z=0}=1$). They do the opposite of what the email says, e.g. they feel nagged by the encouragement and avoid office hours out of spite.

> 💡 For all four strata, state **both** potential behaviors (what they'd do under each email). Describing only one isn't enough to pin down the stratum.
</details>

### (f) What assumption was made credible by randomization of $Z$? What did we call it in class?

<details>
<summary><b>Show solution</b></summary>

**Instrument exchangeability** (also called exogeneity): the email assignment is independent of students' potential outcomes and potential treatments, $Y^{z}\perp\!\!\!\perp Z$ and $A^{z}\perp\!\!\!\perp Z$. Nothing (interest, ability…) causes which email a student receives, so the effects of $Z$ on $Y$ and of $Z$ on $A$ are identified by simple differences in means.

Randomization does **not** guarantee the others: the email could affect grades directly (no direct effect), almost nobody could respond (relevance), or someone could rebel (monotonicity).
</details>

### (g) If a defier actually exists in the class, which assumption would that violate?

- ○ Relevance  ○ Monotonicity  ○ Instrument Exchangeability  ○ No Direct Effect

<details>
<summary><b>Show solution</b></summary>

**Answer: Monotonicity.** Monotonicity says the instrument pushes treatment in **one direction** for everyone ($A^{z=1}\ge A^{z=0}$): the encouragement email never *prevents* anyone from attending. A defier has $A^{z=1}=0<1=A^{z=0}$, so it's violated.

Why it matters: with defiers, $E(A\mid Z=1)-E(A\mid Z=0)=\pi_{\text{Complier}}-\pi_{\text{Defier}}$, and the defiers' effects partly cancel the compliers' effects in the ITT, so the ratio is no longer the complier effect.
</details>

---

## Question 2: Parallel trends vs extended parallel trends

> The treated group becomes treated between time 1 and time 2; the control group never does. The figures show **true** potential outcomes, even ones that wouldn't be observed. For each setting, state whether the **extended parallel trends** assumption holds and whether the **parallel trends** assumption holds.

Values read from the figures:

| | Treated $t=0$ | Treated $t=1$ | $Y^1_{\text{Treated},2}$ | $Y^0_{\text{Treated},2}$ | Control $t=0$ | Control $t=1$ | Control $t=2$ |
|---|---|---|---|---|---|---|---|
| Setting A | 4 | 3 | 3 | **0.5** | 2 | 1 | 0 |
| Setting B | 4 | 3 | 3 | **2** | 2 | 1 | 0 |

<details>
<summary><b>Show solution</b></summary>

![Settings annotated](images/quiz_q2_annotated.png)

**Method:**
- *Extended PT* compares the pre-treatment changes ($t=0\to1$).
- *PT* compares the change from $Y_{\text{Treated},1}$ to the **$Y^0_{\text{Treated},2}$** point with the control group's change from $t=1\to2$. Use the $Y^0$ point, not the $Y^1$ point!

**Setting A**
- Extended PT: treated $3-4=-1$; control $1-2=-1$. Equal, so ✅ **holds**.
- PT: treated untreated change $0.5-3=-2.5$; control $0-1=-1$. Not equal, so ❌ **fails**.

**Setting B**
- Extended PT: $-1$ vs $-1$. ✅ **Holds**.
- PT: treated untreated change $2-3=-1$; control $-1$. ✅ **Holds**.

**What DiD would estimate (both settings):** $(3-3)-(0-1)=1$.
- Setting B: true effect $=3-2=1$. DiD is **right**.
- Setting A: true effect $=3-0.5=2.5$. DiD **underestimates** it, because without treatment the treated group would have fallen faster than the control group.

Notice the **observed** data are identical in A and B. Only the unobservable $Y^0_{\text{Treated},2}$ differs. That's exactly why PT can't be tested.
</details>

---

## Question 3: If extended parallel trends holds, can we be 100% sure parallel trends holds?

<details>
<summary><b>Show solution</b></summary>

**No.** Extended parallel trends is about the **pre-treatment** periods ($t=0\to t=1$), where everything is observed, so it can be tested. Parallel trends is about how the treated group **would have changed after treatment time without treatment** ($t=1\to t=2$), which involves $Y^0_{\text{Treated},2}$, never observed. Something could make the trends diverge **exactly when treatment happens** (another policy or economic shock hitting only the treated group), so trends that were parallel before needn't stay parallel. **Setting A** is a concrete counterexample: extended PT holds but PT fails.

Extended PT holding makes parallel trends more **plausible**; it's supporting evidence, not proof.
</details>

---

## Question 4: Synthetic control

> Treatment occurs at time 0. Weights were estimated using two different sets of controls (Synthetic1 and Synthetic2). Draw a line indicating the causal effect estimated by each synthetic control at time 10. Which synthetic version provides a more convincing estimate? Explain why.

### (a) Effects at time 10, and which is more convincing

<details>
<summary><b>Show solution</b></summary>

![Annotated synthetic control](images/quiz_q4_annotated.png)

**Effect = observed − synthetic**, read vertically at $t=10$ (values approximate):
- Observed $\approx21$.
- **Synthetic1** $\approx14.5$: estimated effect $\approx21-14.5=\mathbf{+6.5}$. Draw a vertical segment from the dashed line up to the solid line.
- **Synthetic2** $\approx24$: estimated effect $\approx21-24=\mathbf{-3}$. Draw a vertical segment from the dotted line down to the solid line.

The two synthetic controls disagree even on the **sign** of the effect, so which one we trust matters.

**More convincing: Synthetic1.** Before treatment ($t<0$), Synthetic1 tracks the observed series almost exactly across all ~25 pre-periods. The treated unit is untreated then, so this shows the weighted donors reproduce the treated unit's **untreated** outcomes, which is the job of a synthetic control, and makes it believable as $Y^{\text{no treatment}}$ after time 0. Synthetic2 is far from the observed series before treatment (often 5–8 units above it, with different ups and downs), so its weights don't reproduce the treated unit's behavior even when we can check them. There's no reason to trust it after treatment, and its post-treatment gap mixes any real effect with pre-existing differences.
</details>

### (b) One benefit and one drawback of synthetic control compared to difference in differences

<details>
<summary><b>Show solution</b></summary>

**Benefit (any one):**
- DiD compares to a **fixed, hand-picked** control group (PA for NJ) and must assume parallel trends with it. Synthetic control **chooses a weighted combination of many donors from the data** to match the treated unit's pre-treatment path. That works even when **no single control unit is a good match**, and parallel trends only has to hold for this tailored synthetic unit.
- The counterfactual is **transparent and easy to explain** (e.g. "66% Hurts, 20% Bosa, 14% Mahomes"), and how well it fits before treatment is **visible over many periods**.

**Drawback (any one):**
- It **requires lots of pre-treatment data** to pick good weights. DiD can work with a single pre-period, but with few pre-periods synthetic control's weights can overfit.
- It **assumes none of the control (donor) units are affected by the treatment**. Spillovers into any donor contaminate the synthetic unit.
- Typically one treated unit, so standard errors aren't straightforward (we use placebo tests).
</details>

---

## Question 5 (bonus, not on quiz 4): Regression discontinuity

> Treatment is given to units with $R_i>0$ and not to units with $R_i<0$.

<details>
<summary><b>Show solution</b></summary>

![RDD solution](images/quiz_q5_rdd.png)

**(a) Flexible curves.** For $r<0$ draw a curve through the untreated points: that's $E(Y^{a=0}\mid R=r)$. For $r>0$ draw a curve through the treated points: that's $E(Y^{a=1}\mid R=r)$. Both are concave curves (rising quickly, then flattening). The estimated effect is the **vertical jump at $R=0$**: about $2-(-2)\approx\mathbf{4}$.

**(b) Straight lines, bandwidth 1.** Fit one line using only points with $-1<R<0$ and another using only $0<R<1$. The jump between them at $R=0$ is again about **4** (≈3.7 here).

**Increasing the bandwidth:**
- **Variance goes down:** more data points go into each line.
- **Bias goes up:** points far from the cutoff are less comparable to units right at $R=0$, and a straight line can't follow the curvature over a wide range, so the lines' values at 0 get pulled away from the truth.

**(c) The local ATE.** The average treatment effect for units **right at the cutoff**, $E(Y^{a=1}-Y^{a=0}\mid R=0)$. Units just above and just below the threshold are essentially the same, so the jump in average outcome at the threshold is caused by treatment. It says nothing directly about units far from the cutoff.

**(d) Example.** A merit scholarship given to students with an entrance-exam score $\ge$ a cutoff (treatment = scholarship, outcome = college graduation, running variable = exam score). RDD applies because treatment is determined entirely by whether the score crosses the threshold, and students scoring just above vs just below are similar in everything except the scholarship (as long as students can't precisely manipulate their score).
</details>

[Next: Extra practice →](08_extra_practice.md)
