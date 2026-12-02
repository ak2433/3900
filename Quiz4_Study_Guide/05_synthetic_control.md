# 5. Synthetic Control

[← Difference in differences](04_difference_in_differences.md) · [Index](README.md) · [Next: Comparing designs →](06_comparing_designs.md)

**One-sentence idea:** when one unit gets treated and no single untreated unit looks like it, build a **"synthetic" twin**: a weighted average of untreated units chosen so it tracks the treated unit closely **before** treatment. After treatment, the gap between the real unit and its synthetic twin is the estimated effect.

---

## 5.1 The setting: Travis Kelce and Taylor Swift

- **Question:** what is the effect of dating Taylor Swift on how often Travis Kelce is Google-searched?
- **Effect at time $t$:** $\tau_{t,\text{Kelce}}=Y^{\text{Swift}}_{t,\text{Kelce}}-Y^{\text{NoSwift}}_{t,\text{Kelce}}$. It **may vary over time**, which is why it carries a $t$.
- **The missing data:** let $T_0$ be the treatment time. We see $Y^{\text{NoSwift}}$ before $T_0$ and $Y^{\text{Swift}}$ after, never both at the same time. After $T_0$, $Y^{\text{NoSwift}}_{t,\text{Kelce}}$ is a blank we must fill.
- **The donors:** other top NFL players (Mahomes, Jefferson, Hurts, Bosa) who didn't date Taylor Swift. Kelce is similar to each in **different** ways (same team as Mahomes, similar position to Jefferson, college in Ohio like Bosa) but matches **none** exactly.

### The synthetic unit

$$Y^{NS}_{t,\text{Kelce}}\approx w_1Y^{NS}_{t,\text{Mahomes}}+w_2Y^{NS}_{t,\text{Hurts}}+w_3Y^{NS}_{t,\text{Bosa}}+w_4Y^{NS}_{t,\text{Jefferson}}\qquad w_j\ge0,\ \ \sum_j w_j=1$$

Then for any post-treatment time $t>T_0$:
$$\boxed{\hat\tau_t=Y_{t,\text{Kelce}}-Y^{NS}_{t,\text{Synthetic}}=\text{observed}-\text{synthetic}}$$

The weights the data picked in lecture: **Synthetic Kelce = .14 × Mahomes + .20 × Bosa + .66 × Hurts.**

![Synthetic control idea](images/synth_donors.png)

---

## 5.2 Picking the weights

Before treatment, Kelce is untreated, so $Y_{t,\text{Kelce}}=Y^{NS}_{t,\text{Kelce}}$ is **observed**. Choose the weights that make the synthetic unit match him as closely as possible in that period:

$$\min_{w}\ \sum_{t<T_0}\Big(Y_{t,\text{Kelce}}-\underbrace{\big(w_1Y_{t,M}+w_2Y_{t,H}+w_3Y_{t,B}+w_4Y_{t,J}\big)}_{Y_{t,\text{Synthetic}}}\Big)^2\qquad\text{with }w_j\ge0,\ \sum w_j=1$$

**Using covariates too (discussion):** you can also ask the synthetic unit to match pre-treatment **covariates** (population, economic activity, past outcomes…). With $X_1$ = the treated unit's covariates and $X_0$ = the donors' covariates, minimize
$$(X_1-X_0W)^TV(X_1-X_0W)=\sum_h v_h\Big(X_{1,h}-\sum_j w_jX_{j,h}\Big)^2$$
where the diagonal matrix $V$ says how much each covariate matters (compare the Mahalanobis distance from Quiz 3). Usually $V$ itself is picked to minimize the pre-treatment outcome error, since the point is for the synthetic unit to match the treated unit's **outcomes** before treatment.

### Why non-negative weights that sum to 1?

- **Interpretable:** "Basque Country ≈ 85% Cataluña + 15% Madrid" makes sense. "−40% of Ohio" does not.
- **Sparse:** most weights come out exactly 0, so you can inspect the handful of donors that matter. (In the Basque example, only two regions got any weight.)
- **No extrapolation:** the synthetic unit stays inside the range of real donors.
- Unrestricted regression could fit the pre-period even better, but with negative weights and a real risk of **overfitting**.

### Worked example

| | $t=-3$ | $t=-2$ | $t=-1$ | $t=+1$ (post) |
|---|---|---|---|---|
| Treated unit | 10 | 12 | 14 | **22** |
| Donor A | 8 | 10 | 12 | 14 |
| Donor B | 14 | 16 | 18 | 20 |
| Donor C | 20 | 15 | 10 | 9 |

**Candidate 1: ½ A + ½ B.** Pre-period: 11, 13, 15. Errors: −1, −1, −1. Sum of squared errors = **3**.

**Candidate 2: ⅔ A + ⅓ B.** Pre-period: $\tfrac23(8)+\tfrac13(14)=10$, then 12, then 14. Errors: 0, 0, 0. Sum of squared errors = **0**. ✅ Better.

Donor C is moving in the opposite direction, so it gets weight 0.

**Effect at $t=+1$** using candidate 2: synthetic $=\tfrac23(14)+\tfrac13(20)=16$, so $\hat\tau_{1}=22-16=\mathbf{6}$.

---

## 5.3 Is the synthetic control convincing?

### Check 1: pre-treatment fit (the main one)

If the synthetic unit **tracks the treated unit closely across the whole pre-treatment period**, we have evidence that the weights reproduce the treated unit's untreated behavior, so it's believable as $Y^{NS}$ after treatment too. If it **doesn't** track before treatment, there's no reason to trust it after, and the post-treatment gap mixes the real effect with pre-existing differences.

This is exactly practice-quiz question 4:

![Practice quiz Q4](images/quiz_q4_annotated.png)

### Check 2: is the fit too good? Overfitting and backdating

With few pre-periods and many donors, you can fit noise perfectly. **Backdating** checks for this: pretend treatment happened earlier (a "fake treatment time"), fit the weights using only the data before that, and see whether the synthetic unit still predicts the real pre-treatment data **after** the fake date. If it does, the method isn't just memorizing.

### Check 3: placebo (permutation) tests

Run synthetic control **pretending each donor was the treated unit**. Those donors were never treated, so their "effects" show how big a gap you get by chance. A real effect should look **unusually large** compared to the placebo gaps.

![Synthetic control checks](images/synth_checks.png)

### Check 4: look at the weights and covariate balance

Like matching, the treated unit and its synthetic version should be **balanced on covariates**. And sanity-check the weights: does it make sense that Kelce is 66% Jalen Hurts?

### Check 5: were the donors really untreated?

If a donor was **also affected** by the treatment (spillover, or it adopted a similar policy), its post-treatment outcomes are contaminated and the synthetic unit absorbs part of the effect.

---

## 5.4 Real examples

| Study | Treated unit | Donor pool | Outcome |
|---|---|---|---|
| Abadie & Gardeazabal (2003) | Basque Country (terrorist conflict from the 1970s) | Other Spanish regions | GDP per capita: fell well below synthetic Basque Country |
| Abadie, Diamond & Hainmueller (2010) | California (Prop 99: cigarette tax + anti-smoking campaign, 1988) | 38 states without big tobacco-tax increases | Cigarette sales per capita |

Lecture discussion questions for Prop 99:
- *Could regular matching find a good match for California?* Not really: California is unusual (huge, already low smoking), so no single state matches.
- *For DiD, should we average all 38 states?* An equal-weight average probably wouldn't trend like California. Synthetic control instead **learns** weights from the pre-period.

---

## 5.5 Pros and cons (straight from the slides)

| Pros | Cons |
|---|---|
| Works well when a **single good match may be difficult to find** | Requires **lots of pre-treatment data** to pick good weights |
| Counterfactual prediction is **easy to understand and explain** (a short list of weighted donors) | **Assumes control units are not affected by the treatment** (no spillovers) |
| Allows for **extrapolation away from treatment time** (effects at many post-treatment times, $\tau_t$) | |

Other drawbacks worth knowing:
- Usually there's **one treated unit**, so ordinary standard errors don't apply. You lean on placebo tests.
- If the treated unit is **extreme** (e.g. higher than every donor), no non-negative weights summing to 1 can match it, and the pre-treatment fit will be poor.

---

## 5.6 How synthetic control relates to other methods

### vs difference in differences
| | DiD | Synthetic control |
|---|---|---|
| Data | Pre and post treatment | Pre and post treatment (usually **many** pre-periods) |
| Comparison unit | Fixed by prior knowledge (NJ vs **PA**) | Chosen **by the data** from a large donor pool |
| Key assumption | Parallel trends between treated and control | A "parallel trends"-type assumption for the **synthetic unit**: it would have kept tracking the treated unit |
| How you check it | Pre-trends (extended PT) | Pre-treatment fit, backdating, placebos |

Think of DiD as synthetic control with a single donor at weight 1 that's also allowed a **constant level shift** (DiD matches changes, not levels).

### vs matching
- **Similar:** both predict the missing potential outcome from **similar untreated units**, and both check **balance** on covariates.
- **Different:** synthetic control has **longitudinal** data, so it observes the eventually-treated unit's own untreated outcomes (pre-period) and can **choose weights to directly minimize pre-treatment fit**. Matching picks look-alikes from covariates at one point in time.

### vs regression
Regression could predict the treated unit from the donors too, but with unrestricted (possibly negative) weights: less interpretable, not sparse, and easier to overfit.

[Next: Comparing designs →](06_comparing_designs.md)
