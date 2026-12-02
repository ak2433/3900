# 3. Instrumental Variables II — The Four Assumptions and Observational Settings

[← IV in experiments](02_iv_experiments_noncompliance.md) · [Index](README.md) · [Next: Difference in differences →](04_difference_in_differences.md)

**One-sentence idea:** the IV recipe (effect of $Z$ on $Y$ divided by effect of $Z$ on $A$) only gives the complier effect if **four** requirements hold. In a randomized experiment some of them hold by design; in observational data you have to argue for every one.

---

## 3.1 The four requirements (memorize names and meanings)

| # | Name on the slides | Other names | What it says | What it buys you |
|---|---|---|---|---|
| 1 | **Instrument exchangeability** | exogeneity, "$Z$ as good as random" | $Y^{z}\perp\!\!\!\perp Z$ and $A^{z}\perp\!\!\!\perp Z$: nothing causes both $Z$ and $Y$ | The effect $Z\to Y$ (and $Z\to A$) is **identified** |
| 2 | **No direct effect** | exclusion restriction | $Z\to Y$ is **entirely** $Z\to A\to Y$ | Always- and never-takers have zero ITT, so $Z\to Y$ isolates $A\to Y$ |
| 3 | **Relevance** | first stage, strong instrument | $Z\to A$ is **sufficiently large** | You can divide; the denominator isn't tiny |
| 4 | **Monotonicity** | no defiers | The instrument affects treatment in **one direction**: $A^{z=1}\ge A^{z=0}$ for everyone | Defier terms drop out, so the ratio equals the complier effect |

> ⚠️ **Classic quiz pairing:** *"What assumption was made credible by randomization of $Z$?"* → **Instrument exchangeability**. *"If a defier exists, which assumption is violated?"* → **Monotonicity**.

### What randomization does and does not give you

| Assumption | Guaranteed by randomizing $Z$? | Checkable in data? |
|---|---|---|
| Instrument exchangeability | ✅ **Yes**, that's exactly what a coin flip does | No (but guaranteed by design) |
| No direct effect | ❌ No. The email itself could change behavior | No, must be argued |
| Relevance | ❌ No. Nobody may respond to the email | ✅ **Yes**: estimate $E(A\mid Z=1)-E(A\mid Z=0)$ |
| Monotonicity | ❌ No. Someone could rebel against the email | No, must be argued |

---

## 3.2 What each violation looks like

![IV violations](images/iv_violations.png)

### 1) Instrument exchangeability fails: something causes both $Z$ and $Y$

Lecture example (*invited to tutoring → attends tutoring → SAT score*): suppose invitations go to students whose **parents attended an info session**. Those parents are also more involved in general, which raises SAT scores directly. Now $Z\leftarrow\text{Parent}\to Y$ is a backdoor path, so $E(Y\mid Z=1)-E(Y\mid Z=0)$ no longer equals the effect of $Z$. "Doesn't work!"

**Telltale sign on a quiz:** $Z$ was **chosen by someone** (a teacher, a doctor, the person themselves) or depends on **where you live / who your parents are**, instead of a coin flip or lottery.

### 2) No direct effect fails: $Z$ reaches $Y$ by another route

Lecture example: the tutoring invitation makes a student think *"I guess the SAT matters! I ought to study!"* Now the invitation raises SAT scores even for never-takers who skip tutoring, so the ITT isn't purely the effect of tutoring. It "doesn't isolate $A\to Y$."

**Telltale sign:** the instrument **itself** carries information, motivation, money, or a side effect that could change the outcome. (An office-hours email that also says *"the final is very hard, start studying now"*.)

### 3) Relevance fails: $Z$ barely moves $A$

Lecture example: hardly anyone who's invited actually attends tutoring. Then the denominator $E(A\mid Z=1)-E(A\mid Z=0)$ is **tiny**.

Why that's a problem, with numbers: suppose the true ITT is 0.2 points and the share of compliers is 0.02.
$$\text{LATE}=\frac{0.2}{0.02}=10$$
If sampling noise makes the estimated ITT 0.3 instead of 0.2, the estimate jumps to $0.3/0.02=15$. Dividing by a tiny number **multiplies every error** (here by 50), so the estimate is extremely unstable (huge variance). Any small violation of the other assumptions gets blown up the same way.

### 4) Monotonicity fails: defiers exist

If some people do the **opposite** of their assignment, then
$$E(A\mid Z=1)-E(A\mid Z=0)=\pi_{\text{Complier}}-\pi_{\text{Defier}}$$
and the ITT is (complier effect)$\times\pi_C$ − (defier effect)$\times\pi_D$. The effects of compliers and defiers partly **cancel**, and the Wald ratio is no longer the complier effect in general.

Lecture phrasing: *"Assume the invitation never **prevents** tutoring."* Monotonicity can't be drawn on a DAG, since it's about the direction of each person's response.

---

## 3.3 Two-stage least squares (2SLS)

The Wald ratio needs a **binary** instrument. When $Z$ is continuous (e.g. settler mortality) or there are several instruments, use 2SLS:

1. **First stage:** regress $A$ on $Z$ and save the predictions $\hat A_i$.
2. **Second stage:** regress $Y$ on $\hat A_i$. The slope on $\hat A$ is the IV estimate of $A\to Y$.

**Why it works:** $\hat A_i$ only varies because $Z_i$ varies, and $Z$ is unrelated to $U$ ("Exclusion: the variation in $\hat A_i$ is only because of $Z_i$ and not $U_i$"). So the second stage uses only the "clean," randomly induced part of the variation in treatment.

- With a binary $Z$ and binary $A$, 2SLS gives **exactly the Wald estimate**.
- In R: `ivreg(outcome ~ treatment | instrument, data = ...)` from the `AER` package. Do the two stages by hand and you get the same coefficient, **but the standard errors from the manual second stage are wrong**; `ivreg` corrects them.

**Discussion 9 lab** (Acemoglu, Johnson & Robinson): $Z$ = log European settler mortality, $A$ = protection against expropriation (institutional quality), $Y$ = log GDP per capita in 1995. The manual 2SLS slope was about **0.94**: one more point of institutional quality → about 0.94 higher log GDP.

---

## 3.4 Observational examples from lecture

### A clean one: the Vietnam draft lottery (Angrist 1990)

$Z$ = drafted (random draft number) → $A$ = served in the military → $Y$ = earnings in the 1980s; $U$ = motivation.

| Assumption | Argument |
|---|---|
| Exogeneity | Draft numbers were **randomly drawn** |
| Exclusion | Being drafted affects earnings **only through** serving |
| Relevance | Being drafted really changed who served |
| Monotonicity | No one **joins** the military *because* they weren't drafted |

Result: serving caused roughly a **\$2,000 loss** of income (for compliers).

### A difficult one: genes as instruments

$Z$ = gene for height → $A$ = being tall → $Y$ = earnings.

| Problem | Which assumption fails |
|---|---|
| **Pleiotropy:** one gene affects many traits (and better nutrition affects height and earnings) | **No direct effect / exclusion**: the gene reaches earnings through other paths |
| **Parents are tall too.** Your genes come from your parents, and tall parents may be advantaged in the labor market and help you get a job | **Exogeneity**: parents cause both $Z$ and $Y$ |

### Others you've seen

| $Z$ | $A$ | $Y$ | Main worry |
|---|---|---|---|
| Settler mortality | Institutions | GDP | Exclusion: disease environment might affect GDP directly |
| 401(k) **eligibility** | 401(k) participation | Net wealth | Exogeneity: eligibility comes with your employer, and employers offering 401(k)s may pay more |

---

## 3.5 How to argue about an instrument on the quiz (template)

For each assumption, answer one question about the story:

1. **Exchangeability:** *How was $Z$ assigned?* Coin flip/lottery → credible. Chosen by people or tied to background → name a common cause of $Z$ and $Y$.
2. **No direct effect:** *Could $Z$ change $Y$ even for someone whose $A$ doesn't change?* Name the side channel if there is one.
3. **Relevance:** *Does $Z$ noticeably change $A$?* Say how you'd check: compare treatment rates across $Z$ groups.
4. **Monotonicity:** *Could anyone take the treatment **because** $Z=0$, or refuse it **because** $Z=1$?* Describe that defier.

[Next: Difference in differences →](04_difference_in_differences.md)
