# 2. Instrumental Variables I — Experiments with Non-compliance

[← Glossary](01_glossary_and_foundations.md) · [Index](README.md) · [Next: IV assumptions →](03_iv_assumptions_observational.md)

**One-sentence idea:** when treatment $A$ is confounded by something we can't measure, find a randomized "nudge" $Z$ that pushes people toward treatment. The nudge's effect on $Y$ has to flow through $A$, so dividing "how much $Z$ moved $Y$" by "how much $Z$ moved $A$" recovers the effect of $A$, at least for the people who responded to the nudge.

---

## 2.1 The setting

![IV DAG](images/iv_dag.png)

A randomized drug trial where people don't always follow their assignment:

| Node | Lecture example | Practice-quiz example |
|---|---|---|
| $Z$ instrument | Randomized to drug or placebo | Randomized to get an email encouraging office hours |
| $A$ treatment | Actually takes the drug | Actually attends at least one office hour |
| $Y$ outcome | Health outcome | Final grade |
| $U$ unmeasured confounder | Inclination to comply | Interest in the course |

**Why not just compare $A=1$ to $A=0$?** Because of $U$. Students who choose to attend office hours are probably more interested in the course, and interested students get better grades anyway. The path $A\leftarrow U\to Y$ is an open backdoor, and $U$ isn't measured, so we can't block it.

**What $Z$ gives us:** $Z$ was randomized, so **nothing** causes $Z$. Every path out of $Z$ is causal, and the only one is $Z\to A\to Y$.

---

## 2.2 Idea 1: the intent-to-treat (ITT) effect

**Ignore $A$ entirely** and ask: what is the effect of being **assigned** $Z=1$ on $Y$?

$$\boxed{\text{ITT}=E(Y^{z=1}-Y^{z=0})=E(Y\mid Z=1)-E(Y\mid Z=0)}$$

The equality holds by **positivity, consistency, and exchangeability for $Z$**, all of which randomization of $Z$ provides. It's just the difference in mean outcomes between the two assigned groups.

**Why the ITT is useful (common quiz question):**
1. **It needs no extra assumptions.** Randomization alone identifies it. No IV assumptions, no models.
2. **It's the policy-relevant effect.** The professor controls the *email*, not who attends. The ITT answers "if I send this email to students, how much do grades change on average?", which is exactly what a decision-maker can act on.
3. **It's the numerator of the IV estimate** (step 1 of the recipe).
4. It's a **conservative** (diluted) view of the treatment: with non-compliance, the ITT is usually smaller in magnitude than the effect of actually taking the treatment.

**What the ITT is not:** the effect of attending office hours. It mixes people whose attendance changed with people whose attendance didn't change at all.

---

## 2.3 Idea 2: principal strata

Each person has **two potential treatments**: $A^{z=0}$ (what they'd do if sent the placebo email) and $A^{z=1}$ (what they'd do if sent the encouragement email). The four possible combinations are the **principal strata**:

| Stratum | $A^{z=0}$ | $A^{z=1}$ | Lecture definition | Office-hours story |
|---|---|---|---|---|
| **Complier** | 0 | 1 | Follows assignment | Goes to office hours **because** of the email; wouldn't go after the placebo email |
| **Always-taker** | 1 | 1 | Always takes treatment | Goes to office hours **either way** (e.g. very engaged, or struggling and would go regardless) |
| **Never-taker** | 0 | 0 | Never takes treatment | **Never** goes, email or not (e.g. schedule conflict, or just not interested) |
| **Defier** | 1 | 0 | Defies assignment | Would go after the placebo email, but the encouragement email makes them **not** go (e.g. feels nagged and rebels) |

> 💡 **How to describe a stratum on the quiz:** always state **both** halves: *"a student who would attend office hours if they got the encouragement email **and** would not attend if they got the placebo email."* Saying only "a student who attends when encouraged" is incomplete, since always-takers do that too.

**The fundamental problem applies here too.** We see only one of $A^{z=0}$ and $A^{z=1}$ per person, so we can never say which stratum an individual belongs to:

![Principal strata mixtures](images/principal_strata.png)

---

## 2.4 In which strata does $Z$ affect $Y$?

Key insight from lecture: **the effect of $Z$ on $Y$ operates entirely through $A$.** So:

| Stratum | Effect of $Z$ on $A$ | Effect of $Z$ on $Y$ | Why |
|---|---|---|---|
| Compliers | $+1$ | $=$ effect of $A$ on $Y$ | For them $Z=A$, so changing $Z$ *is* changing $A$ |
| Always-takers | $0$ | $0$ | $Z$ doesn't change $A$, and $Z$ only acts through $A$ |
| Never-takers | $0$ | $0$ | Same reason |
| Defiers | $-1$ | $=-$(effect of $A$ on $Y$) | For them $Z=1-A$: same size, opposite sign |

**Lecture hypothetical.** Population: 50% compliers, 25% always-takers, 25% never-takers (no defiers). Among compliers, the effect of $Z$ on $Y$ is 0.6.
- Average effect of $Z$ on $Y$ in the population: $0.6(0.5)+0(0.25)+0(0.25)=\mathbf{0.3}$.
- Proportion of compliers: $E(A\mid Z=1)-E(A\mid Z=0)=(0.50+0.25)-(0.25)=\mathbf{0.5}$, since under $Z=1$ compliers and always-takers take treatment, and under $Z=0$ only always-takers do.
- So the complier effect is $0.3/0.5=0.6$. ✅ The recipe recovers it.

---

## 2.5 The derivation (know the logic, not every line)

**Step A: the proportion of compliers.** Apply "average over strata" to the effect of $Z$ on $A$:
$$E(A\mid Z=1)-E(A\mid Z=0)=E(A^{z=1}-A^{z=0})=\sum_s E(A^{z=1}-A^{z=0}\mid S=s)\,\pi_s$$
$$=\underbrace{(1)\pi_{\text{Complier}}}_{}+\underbrace{(0)\pi_{\text{Always}}}_{}+\underbrace{(0)\pi_{\text{Never}}}_{}+\underbrace{(-1)\pi_{\text{Defier}}}_{=0\text{ if no defiers}}$$
$$\boxed{\pi_{\text{Complier}}=E(A\mid Z=1)-E(A\mid Z=0)\quad\text{(assuming no defiers)}}$$

**Step B: the ITT is the complier effect, diluted.** Apply the same idea to $Y$:
$$E(Y^{z=1}-Y^{z=0})=E(Y^{z=1}-Y^{z=0}\mid\text{Complier})\,\pi_{\text{Complier}}+\underbrace{0+0}_{\text{always/never}}+\underbrace{0}_{\text{no defiers}}$$
"Average effect of the instrument = average among compliers × proportion who comply."

**Step C: among compliers, $Z\to Y$ equals $A\to Y$.** Rearranging:
$$\boxed{\text{LATE}=E(Y^{a=1}-Y^{a=0}\mid S=\text{Complier})=\frac{E(Y\mid Z=1)-E(Y\mid Z=0)}{E(A\mid Z=1)-E(A\mid Z=0)}}$$

This ratio is called the **Wald estimator**. Where each assumption was used:

| Step | Assumption used |
|---|---|
| $E(Y\mid Z=z)=E(Y^{z})$ and $E(A\mid Z=z)=E(A^{z})$ | **Instrument exchangeability** (from randomizing $Z$) |
| Always- and never-takers contribute 0 to the ITT | **No direct effect** of $Z$ on $Y$ |
| Defier terms vanish | **Monotonicity** (no defiers) |
| We can divide | **Relevance** (denominator $\neq0$, and not tiny) |

---

## 2.6 Worked example: the three-step recipe

A blood-pressure trial. People randomized to $Z=1$ get a free supply of a new drug; $Z=0$ get a placebo, but some of them buy the drug on their own. $Y$ = systolic blood pressure (lower is better).

| | $Z=0$ | $Z=1$ |
|---|---|---|
| Share actually taking the drug, $E(A\mid Z)$ | 0.20 | 0.60 |
| Mean blood pressure, $E(Y\mid Z)$ | 132 | 128 |

![Three steps](images/iv_wald_steps.png)

1. **ITT** $=128-132=\mathbf{-4}$. Being *offered* the drug lowers blood pressure by 4 on average.
2. **Proportion of compliers** $=0.60-0.20=\mathbf{0.40}$.
3. **LATE** $=-4/0.40=\mathbf{-10}$. Among compliers, *taking* the drug lowers blood pressure by 10.

**Bonus: who else is in the population?** Under monotonicity:
- Anyone taking the drug in the $Z=0$ group must be an **always-taker**, so $\pi_{\text{Always}}=P(A=1\mid Z=0)=0.20$.
- Anyone *not* taking it in the $Z=1$ group must be a **never-taker**, so $\pi_{\text{Never}}=P(A=0\mid Z=1)=0.40$.
- Check: $0.40+0.20+0.40=1$. ✅

**Sanity check:** the LATE is always **at least as big in magnitude** as the ITT (you divide by a proportion between 0 and 1), because the ITT averages the real effect together with a lot of zeros from always- and never-takers.

---

## 2.7 Comparisons that look tempting but are wrong

| Comparison | What it does | Why it fails |
|---|---|---|
| **As-treated:** $E(Y\mid A=1)-E(Y\mid A=0)$ | Compares people by what they actually took | Confounded by $U$. Takers chose to take it. |
| **Per-protocol:** compare $Z=1,A=1$ vs $Z=0,A=0$ | Keeps only people who "followed the rules" | Also confounded. The $Z=1,A=1$ cell has compliers **plus always-takers**; the $Z=0,A=0$ cell has compliers **plus never-takers**. Different kinds of people. |
| **ITT** | Compares by assignment | ✅ Valid, but it's the effect of **assignment**, not of treatment |
| **ITT ÷ proportion of compliers** | Wald / IV | ✅ Valid for **compliers**, under the four assumptions |

---

## 2.8 LATE is not the ATE

The IV estimate is the effect **for compliers only**. We learn nothing directly about always-takers or never-takers, because the instrument never changes their treatment. If compliers differ from everyone else (e.g. students who respond to an email may be the ones on the margin), the LATE can differ from the population ATE.

> **Quiz phrasing to recognize:** "average effect among compliers" = "complier average causal effect" = "LATE" = "ATE for compliers."

[Next: the four IV assumptions →](03_iv_assumptions_observational.md)
