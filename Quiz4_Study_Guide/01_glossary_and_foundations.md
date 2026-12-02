# 1. Glossary and Foundations

This file defines every term and symbol used in Quiz 4, then explains the big picture: **why** Part IV of the course exists.

[← Back to index](README.md) · [Next: IV in experiments →](02_iv_experiments_noncompliance.md)

---

## 1.1 Why we need new tools

Everything through Quiz 3 (standardization, IPW, AIPW, matching) relied on **conditional exchangeability**:
$$Y^a\perp\!\!\!\perp A\mid L$$
"Once we adjust for the measured variables $L$, treatment is as good as random." That fails whenever there is an **unmeasured confounder** $U$ (motivation, ability, health consciousness…) that affects both who gets treated and the outcome. No amount of modeling fixes it, because you can't adjust for something you didn't measure.

Part IV asks: *what else can we try?* Each method replaces conditional exchangeability with a **different** assumption.

| Design | Replaces "we measured every confounder" with… | Extra data it needs |
|---|---|---|
| **Instrumental variables** | a variable $Z$ that randomly nudges treatment and affects $Y$ only through $A$ | the instrument $Z$ |
| **Difference in differences** | the treated group would have **changed** over time the same way as the control group (parallel trends) | outcomes **before and after** treatment for both groups |
| **Synthetic control** | a weighted mix of untreated units that tracked the treated unit before treatment would have kept tracking it | many pre-treatment time points and a **donor pool** of untreated units |

> None of these is "assumption-free." They swap one untestable assumption for another one that is more believable **in the right setting**.

---

## 1.2 Notation cheat table

### Instrumental variables

| Symbol | Read it as | Meaning |
|---|---|---|
| $Z$ | "Z" | **Instrument.** E.g. randomly assigned to receive an encouragement email. |
| $A$ | "A" | **Treatment actually taken.** E.g. actually attends office hours. |
| $Y$ | "Y" | **Outcome.** E.g. final grade. |
| $U$ | "U" | **Unmeasured confounder** of $A$ and $Y$. E.g. interest in the course. |
| $A^{z}$, $A^{z=1}$, $A^{z=0}$ | "A superscript z" | **Potential treatment**: whether the person *would* take the treatment if assigned $Z=z$. |
| $Y^{z}$ | | Potential outcome if the **instrument** were set to $z$. |
| $Y^{a}$ | | Potential outcome if the **treatment** were set to $a$. |
| $S$ | "stratum" | Which **principal stratum** a person is in: complier, always-taker, never-taker, or defier. |
| $\pi_s$, $\pi_{\text{Complier}}$ | "pi sub s" | **Proportion of people in stratum $s$**. ⚠️ Not the propensity score from Quiz 3! |
| ITT | "intent to treat" | Effect of the **instrument** on the outcome: $E(Y^{z=1}-Y^{z=0})$. |
| LATE / CACE | "local average treatment effect" / "complier average causal effect" | Effect of the **treatment** among **compliers**: $E(Y^{a=1}-Y^{a=0}\mid S=\text{Complier})$. |
| 2SLS | "two-stage least squares" | Regression version of IV, used when $Z$ is continuous or there are several instruments. |
| $\hat A_i$ | "A hat" | Predicted treatment from the first-stage regression of $A$ on $Z$. |

### Difference in differences

| Symbol | Meaning |
|---|---|
| $Y^{a}_{\text{unit},\,\text{time}}$ | The slides' notation: **superscript = treatment value, first subscript = unit/group, second subscript = time**. E.g. $Y^0_{i,1}$ = unit $i$ at time 1 under no treatment. |
| $Y^1_{\text{Treated},2}$ | Treated group at time 2 under treatment: what we **observe** after treatment. |
| $Y^0_{\text{Treated},2}$ | Treated group at time 2 **had it not been treated**: the counterfactual we need. **Never observed.** |
| $Y^0_{\text{Control},t}$ | Control group at any time. It's never treated, so this is always observed. |
| $t=0,1$ / $t=2$ | Pre-treatment times / post-treatment time (treatment happens between 1 and 2). |
| $\alpha,\gamma,\lambda,\delta$ | Coefficients in the DiD regression. $\delta$ (on $\text{Treated}\times\text{Time}$) is the DiD estimate. |

### Synthetic control

| Symbol | Meaning |
|---|---|
| $T_0$ | The time the treatment happens. |
| $Y^{S}_{t,\text{Kelce}}$, $Y^{NS}_{t,\text{Kelce}}$ | Kelce's outcome at time $t$ with / without the treatment ("S" = Swift, "NS" = no Swift). |
| $\tau_t$ | Causal effect **at time $t$**: $\tau_t=Y^{S}_{t}-Y^{NS}_{t}$. It can change over time. |
| Donor pool | The untreated units we may borrow from (other players, other states, other regions). |
| $w_j$ | Weight on donor $j$. Must satisfy $w_j\ge0$ and $\sum_j w_j=1$. |
| $X_1$, $X_0$, $V$ | Covariates of the treated unit, covariates of the donors, and a diagonal matrix saying how much each covariate matters when choosing weights. |

---

## 1.3 Core terms in plain English

**Non-compliance.** In an experiment, people are *assigned* a treatment ($Z$) but don't always *take* it ($A$). E.g. you're randomized to the drug group but skip your pills.

**Intent-to-treat (ITT) effect.** The effect of being **assigned** to treatment, ignoring whether people actually took it. Easy to estimate because assignment was random.

**Principal strata.** Groups of people defined by how they **would** respond to assignment, i.e. by the pair $(A^{z=0},A^{z=1})$. Like any potential outcome, we only see one of the two values per person, so we can't tell which stratum any individual is in.

**Local average treatment effect (LATE).** The average effect of actually taking the treatment, **for compliers only**. "Local" because it's about one subgroup, not the whole population.

**Instrument.** A variable that (1) is as good as random, (2) affects the outcome only through the treatment, (3) actually changes the treatment, and (4) never pushes anyone *away* from treatment.

**Parallel trends.** Without treatment, the treated group's average outcome would have **changed** by the same amount as the control group's.

**Pre-trends / extended parallel trends.** The same statement for two **pre-treatment** periods. Since nobody is treated yet, you can check it in the data.

**Synthetic control unit.** A weighted average of untreated units, chosen so that it **matches the treated unit before treatment**. After treatment, it stands in for "the treated unit if it had not been treated."

**Pre-treatment fit.** How closely the synthetic unit tracks the treated unit before treatment. Good fit is the main evidence that the synthetic unit is believable.

**Placebo test / backdating.** Robustness checks for synthetic control: pretend an untreated donor was treated (placebo-in-space), or pretend treatment happened earlier (backdating), and confirm you *don't* find a big "effect."

---

## 1.4 Two facts from earlier in the course you'll reuse

1. **Consistency:** if $Z_i=z$ then $Y_i=Y_i^{z}$ and $A_i=A_i^{z}$; if $A_i=a$ then $Y_i=Y_i^{a}$. This is what lets us replace potential outcomes with observed data.
2. **Law of total expectation (averaging over groups):** an overall average equals the group averages weighted by group sizes:
$$E(X)=\sum_s E(X\mid S=s)\,P(S=s)$$
The whole IV derivation in [file 2](02_iv_experiments_noncompliance.md) is just this formula applied to the four strata.

[Next: IV in experiments →](02_iv_experiments_noncompliance.md)
