# 4. Difference in Differences (DiD)

[← IV assumptions](03_iv_assumptions_observational.md) · [Index](README.md) · [Next: Synthetic control →](05_synthetic_control.md)

**One-sentence idea:** if a group becomes treated at some point and another group never does, use the control group's **change over time** to predict how the treated group **would have changed** without treatment. Whatever extra change the treated group shows is the effect.

---

## 4.1 The setting: Card & Krueger (1994)

- **Question:** when the minimum wage rises, what happens to employment at fast-food restaurants?
- **Treatment:** New Jersey raised its minimum wage from \$4.25 to **\$5.05** on April 1, 1992. Neighboring **Pennsylvania** didn't change.
- **Data:** phone interviews with fast-food stores before (Feb–Mar 1992) and after (Nov–Dec 1992). Outcome: full-time-equivalent (FTE) employees per store.

| | Before | After | Change |
|---|---|---|---|
| **NJ** (becomes treated) | 20.44 | 21.03 | $+0.59$ |
| **PA** (never treated) | 23.33 | 21.17 | $-2.16$ |

### Two naive comparisons, and why each fails

| Naive comparison | Value | Hidden assumption | Problem |
|---|---|---|---|
| **Before vs after in NJ**: $21.03-20.44$ | $+0.59$ | Untreated NJ wouldn't have changed from March to May | Seasons, the economy, etc. change employment anyway |
| **NJ vs PA after**: $21.03-21.17$ | $-0.14$ | NJ and PA would have had the same **level** of employment | They started at different levels (20.44 vs 23.33) |

DiD fixes both by subtracting one change from another:
$$\widehat{\text{DiD}}=(21.03-20.44)-(21.17-23.33)=0.59-(-2.16)=\mathbf{+2.75}\text{ FTE per store}$$
Contrary to simple economic theory, employment in NJ went **up** relative to the counterfactual.

![Card and Krueger DiD](images/did_basic.png)

---

## 4.2 The DiD estimator and what it targets

$$\boxed{\widehat{\text{DiD}}=\underbrace{\big(\bar Y_{\text{Treated, post}}-\bar Y_{\text{Treated, pre}}\big)}_{\text{1st difference: treated group's change}}-\underbrace{\big(\bar Y_{\text{Control, post}}-\bar Y_{\text{Control, pre}}\big)}_{\text{1st difference: control group's change}}}$$

The difference of the two changes is the **2nd difference**, hence "difference in differences."

**Target (estimand):** the effect **on the treated group at the post-treatment time**, an ATT:
$$E\big(Y^1_{\text{Treated},2}-Y^0_{\text{Treated},2}\big)$$
We observe $Y^1_{\text{Treated},2}$. The whole game is predicting $Y^0_{\text{Treated},2}$, the treated group's outcome **had it not been treated**.

### The 2×2 table (Discussion 10)

Write each group's mean as baseline + time effect + treatment effect:

| Group | Pre | Post | 1st difference |
|---|---|---|---|
| Treated | $B_1$ | $B_1+T+D$ | $T+D$ |
| Control | $B_0$ | $B_0+T$ | $T$ |
| | | **2nd difference** | $D$ ✅ |

- Different baselines ($B_1\ne B_0$) are **fine**; they cancel in the first differences.
- The key assumption is that the **same time effect $T$** applies to both groups. That's parallel trends.

---

## 4.3 The parallel trends assumption

Using the slides' notation $Y^{\text{treatment}}_{\text{unit},\,\text{time}}$, with time 1 = before and time 2 = after:

$$\boxed{E\big(Y^0_{\text{Treated},2}-Y^0_{\text{Treated},1}\big)=E\big(Y^0_{\text{Control},2}-Y^0_{\text{Control},1}\big)}$$

**In words:** *without treatment*, the treated group's average outcome would have changed by the same amount as the control group's.

**Why it identifies the effect:** the treated group is untreated at time 1, so $Y_{\text{Treated},1}=Y^0_{\text{Treated},1}$ (consistency) is observed, and the control group is never treated. Rearranging parallel trends:
$$E(Y^0_{\text{Treated},2})=\underbrace{E(Y_{\text{Treated},1})}_{\text{observed}}+\underbrace{E(Y_{\text{Control},2})-E(Y_{\text{Control},1})}_{\text{observed}}$$
Plug that into the ATT and you get exactly the DiD formula.

**Why it's untestable:** it involves $Y^0_{\text{Treated},2}$, which is never observed (fundamental problem of causal inference: after treatment, we only see *treated* NJ). More data can help us decide whether it's **reasonable**, but can never prove it.

> ⚠️ Parallel trends is about the **untreated potential outcome** of the treated group. In a quiz figure, compare the slope from $Y_{\text{Treated},1}$ to the $Y^0_{\text{Treated},2}$ point (**not** the $Y^1$ point) with the control group's slope from $t=1$ to $t=2$.

---

## 4.4 Extended parallel trends (the pre-trends check)

With **two** pre-treatment periods ($t=0$ and $t=1$), you can check whether the groups were already moving in parallel **before** treatment:

$$\boxed{E\big(Y^0_{\text{Treated},1}-Y^0_{\text{Treated},0}\big)=E\big(Y^0_{\text{Control},1}-Y^0_{\text{Control},0}\big)}\qquad\textbf{(testable)}$$

It's testable because at $t=0$ and $t=1$ nobody is treated yet, so every quantity is observed.

| | Parallel trends | Extended parallel trends |
|---|---|---|
| Time window | $t=1\to t=2$ (across the treatment) | $t=0\to t=1$ (entirely before treatment) |
| Involves $Y^0_{\text{Treated},2}$? | Yes, never observed | No |
| Testable? | **No** | **Yes** |
| Role | What DiD **needs** | **Evidence** that the needed assumption is plausible |

Example from lecture: Malesky, Nguyen & Tran (2014), re-analyzed by Egami & Yamauchi (2023). Vietnam abolished elected district councils in some places in 2009. Survey data from **2006 and 2008** (both before) and **2010** (after). The 2006 → 2008 trend lets you check extended parallel trends before trusting the 2008 → 2010 comparison.

### How to read a quiz figure: the four possible cases

![Four cases](images/did_four_cases.png)

**Recipe:**
1. **Extended PT:** compare the treated group's slope from $t=0$ to $t=1$ with the control group's slope from $t=0$ to $t=1$. Same slope → holds.
2. **PT:** compare the change from $Y_{\text{Treated},1}$ to the **$Y^0_{\text{Treated},2}$** point with the control group's change from $t=1$ to $t=2$. Same change → holds.
3. The **×** in each panel shows where $Y^0_{\text{Treated},2}$ would need to be for PT to hold. PT holds exactly when the hollow circle sits on the ×.

| Panel | Extended PT | PT | DiD estimate | True effect $Y^1_{T,2}-Y^0_{T,2}$ |
|---|---|---|---|---|
| Top left | holds (−1 vs −1) | holds (−1 vs −1) | $(3.5-3)-(0-1)=1.5$ | $3.5-2=1.5$ ✅ |
| Top right | holds (−1 vs −1) | **fails** (−2.5 vs −1) | $(3-3)-(0-1)=1$ | $3-0.5=2.5$ ❌ |
| Bottom left | **fails** (+1 vs 0) | holds (0 vs 0) | $(5-3)-(1-1)=2$ | $5-3=2$ ✅ |
| Bottom right | **fails** (+1 vs +0.5) | **fails** (+2 vs +0.5) | $(5.5-2)-(3-2.5)=3$ | $5.5-4=1.5$ ❌ |

**Big takeaway:** the DiD estimate is right **exactly when PT holds**, whatever extended PT says. Extended PT is only a clue.

### Does extended PT guarantee PT? **No.**
- Extended PT is about the **past** ($t=0\to1$). PT is about a **counterfactual future** ($t=1\to2$).
- Trends can diverge **right when treatment happens**: another policy that starts at the same time in the treated state only, a recession hitting one region, people anticipating the policy, etc. (Top right panel.)
- And the converse: pre-trends can differ while PT still holds by coincidence (bottom left). So failing the pre-trends test makes PT **less believable**, but doesn't prove it false either.

---

## 4.5 DiD as a regression (Discussion 10)

$$Y_{i,t}=\alpha+\gamma\,\text{Treated}_i+\lambda\,\text{Time}_t+\delta\,(\text{Treated}_i\times\text{Time}_t)+\varepsilon_{i,t}$$

- $\text{Treated}=1$ if in the treatment group, $0$ for control.
- $\text{Time}=1$ in the post-treatment period, $0$ pre.

Plug in the four combinations:

| Group / period | Treated | Time | Predicted mean |
|---|---|---|---|
| Control, pre | 0 | 0 | $\alpha$ |
| Control, post | 0 | 1 | $\alpha+\lambda$ |
| Treated, pre | 1 | 0 | $\alpha+\gamma$ |
| Treated, post | 1 | 1 | $\alpha+\gamma+\lambda+\delta$ |

- 1st differences: control $=\lambda$, treated $=\lambda+\delta$.
- 2nd difference $=(\lambda+\delta)-\lambda=\boxed{\delta}$. **The interaction coefficient is the DiD estimate.**

| Coefficient | Meaning |
|---|---|
| $\alpha$ | Control group's pre-treatment mean |
| $\gamma$ | Baseline gap between groups (allowed to be anything) |
| $\lambda$ | Common time trend (what parallel trends says the treated group shares) |
| $\delta$ | Extra change for the treated group = **estimated effect** |

![DiD regression](images/did_regression.png)

In R (lab): create `did = treatment * post_treat`, then `lm(pro4 ~ treatment + post_treat + did, data = ...)` and read off the `did` coefficient.

---

## 4.6 Common quiz traps

| Trap | Correct idea |
|---|---|
| "The groups have different levels, so DiD fails." | Levels may differ. Only **changes** must be parallel. |
| "Pre-trends are parallel, so DiD is valid." | Pre-trends make PT **plausible**, not certain. |
| Checking PT with the $Y^1_{\text{Treated},2}$ point | PT is about $Y^0_{\text{Treated},2}$. The $Y^1$ point is the actual treated outcome. |
| "DiD estimates the ATE for everyone." | It estimates the effect **on the treated group** in the post period. |
| "DiD needs no assumptions because it uses a control group." | It swaps conditional exchangeability for parallel trends, which is just as untestable. |

[Next: Synthetic control →](05_synthetic_control.md)
