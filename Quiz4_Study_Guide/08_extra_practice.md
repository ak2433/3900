# 8. Extra Practice Problems (with hidden solutions)

[← Practice quiz solutions](07_practice_quiz_solutions.md) · [Index](README.md)

These mirror the practice-quiz question types and add the calculations that could show up. Work each one on paper, then expand the solution.

---

## Problem 1: The IV recipe with numbers

A city runs a lottery: 500 randomly chosen unemployed residents get a letter **inviting** them to a free job-training program ($Z=1$); 500 others get no letter ($Z=0$), though they can still find and join the program. Outcome $Y$ = earnings the following year.

| | $Z=0$ (no letter) | $Z=1$ (letter) |
|---|---|---|
| Number who joined the program | 50 of 500 | 300 of 500 |
| Mean earnings | \$29,500 | \$31,000 |

(a) Compute the ITT.
(b) Compute the proportion of compliers. Which assumption do you need?
(c) Compute the LATE, and say in words what it means.
(d) What fraction of people are always-takers? Never-takers?
(e) A colleague compares everyone who joined the program to everyone who didn't and finds a \$5,000 difference. Why is that different from (c), and which number do you trust?

<details>
<summary><b>Solution</b></summary>

**(a)** ITT $=31{,}000-29{,}500=\mathbf{\$1{,}500}$. Being *invited* raises earnings by \$1,500 on average.

**(b)** $E(A\mid Z=1)-E(A\mid Z=0)=0.60-0.10=\mathbf{0.50}$. This equals the share of compliers only under **monotonicity** (no defiers, i.e. nobody skips the program *because* they were invited).

**(c)** LATE $=1{,}500/0.50=\mathbf{\$3{,}000}$. Among compliers (people who join the program if and only if invited), joining raises next-year earnings by \$3,000 on average.

**(d)** Always-takers = joined without a letter $=P(A=1\mid Z=0)=\mathbf{0.10}$. Never-takers = didn't join despite a letter $=P(A=0\mid Z=1)=\mathbf{0.40}$. Check: $0.50+0.10+0.40=1$ ✅.

**(e)** The \$5,000 is an **as-treated** comparison. People who choose to join may be more motivated (unmeasured $U$), and motivated people earn more anyway, so it's confounded. Trust the IV estimate (\$3,000), which uses only the random variation from the lottery (assuming the four IV conditions hold). It's an effect for **compliers**, though, not everyone.
</details>

---

## Problem 2: What defiers do to the Wald ratio

Suppose the population is 50% compliers, 10% defiers, 20% always-takers, 20% never-takers. The effect of treatment is **0.6 for compliers** and **1.0 for defiers**.

(a) Compute $E(A\mid Z=1)-E(A\mid Z=0)$.
(b) Compute the ITT.
(c) Compute the Wald ratio. Does it equal the complier effect?

<details>
<summary><b>Solution</b></summary>

**(a)** Under $Z=1$, compliers and always-takers take treatment: $0.5+0.2=0.7$. Under $Z=0$, always-takers and defiers do: $0.2+0.1=0.3$. Difference $=\mathbf{0.4}$ ($=\pi_C-\pi_D$, not $\pi_C$).

**(b)** Compliers contribute $+0.6\times0.5=0.30$. Defiers' $Z$ effect has the **opposite sign**: $-1.0\times0.1=-0.10$. Always/never-takers contribute 0. ITT $=\mathbf{0.20}$.

**(c)** $0.20/0.40=\mathbf{0.5}\neq0.6$. ❌ With defiers (**monotonicity violated**), the Wald ratio isn't the complier effect: the defiers' effects cancel part of the compliers'.
</details>

---

## Problem 3: Name the violated assumption

For each scenario, name the IV assumption most clearly in danger: **instrument exchangeability**, **no direct effect**, **relevance**, or **monotonicity**.

(a) Doctors decide which patients get a reminder to take a new medication, and they tend to send reminders to their healthiest patients.
(b) A randomized charter-school admission lottery ($Z$) is used to study the effect of attending a charter school ($A$) on test scores ($Y$). Lottery winners also receive a free laptop.
(c) A randomized text message encourages people to get a flu shot. Flu-shot rates are 31% among those texted vs 30% among those not texted.
(d) In a randomized "please exercise more" campaign, some contrarian participants exercise *less* because they were told to.
(e) Distance to the nearest hospital is used as an instrument for having surgery. People who live close to hospitals tend to live in wealthier urban areas.
(f) A randomized reminder letter for flu shots also says "wash your hands frequently this winter."

<details>
<summary><b>Solution</b></summary>

| | Assumption | Why |
|---|---|---|
| (a) | **Instrument exchangeability** | Health causes both the reminder ($Z$) and the outcome: $Z\leftarrow\text{health}\to Y$. |
| (b) | **No direct effect** | The laptop can raise test scores even for winners who don't attend the charter school. |
| (c) | **Relevance** | The first stage is only 0.01, a tiny denominator, so the estimate would be extremely unstable. |
| (d) | **Monotonicity** | These are defiers. |
| (e) | **Instrument exchangeability** | Wealth/urbanicity causes both distance and health outcomes. (Also possibly no direct effect: living near a hospital means faster emergency care.) |
| (f) | **No direct effect** | Handwashing reduces flu even for people whose flu-shot behavior isn't changed. |
</details>

---

## Problem 4: The 2×2 DiD table and the regression

Town T introduces a soda tax in January; neighboring town C doesn't. Average weekly soda sales per store:

| | Before (Dec) | After (Feb) |
|---|---|---|
| Town T (treated) | 50 | 38 |
| Town C (control) | 45 | 41 |

(a) Compute the naive before-after change in T, and the naive T vs C comparison after. What does each assume?
(b) Compute the DiD estimate.
(c) We fit $Y=\alpha+\gamma\,\text{Treated}+\lambda\,\text{Time}+\delta(\text{Treated}\times\text{Time})$. Find all four coefficients.
(d) State the assumption needed in words, for this example.

<details>
<summary><b>Solution</b></summary>

**(a)** Before-after in T: $38-50=-12$. Assumes T's sales wouldn't have changed without the tax (but C fell by 4 anyway, perhaps winter). After-only comparison: $38-41=-3$. Assumes T and C would have the same **level** of sales (but T was 5 higher to begin with).

**(b)** $(38-50)-(41-45)=-12-(-4)=\mathbf{-8}$ per store per week.

**(c)**
- $\alpha$ = control pre = **45**
- $\gamma$ = treated pre − control pre = $50-45=$ **5**
- $\lambda$ = control post − control pre = $41-45=$ **−4**
- $\delta$ = DiD = **−8**. Check: $\alpha+\gamma+\lambda+\delta=45+5-4-8=38$ ✅

**(d)** Parallel trends: *without the tax, average soda sales in town T would have changed from December to February by the same amount as in town C (a drop of 4).*
</details>

---

## Problem 5: Three periods

| | 2018 | 2019 | 2020 (after treatment, which began in 2020) |
|---|---|---|---|
| Treated group | 30 | 34 | 45 |
| Control group | 20 | 24 | 27 |

(a) Does extended parallel trends hold?
(b) Compute the DiD estimate using 2019 and 2020.
(c) Under parallel trends, what is $Y^0_{\text{Treated},2020}$?
(d) A classmate says: "The treated group was growing by 4 per year, so without treatment it would have been 38 in 2020, and the effect is 7." What assumption is the classmate making instead of parallel trends? Why do the answers differ?

<details>
<summary><b>Solution</b></summary>

**(a)** Treated $34-30=+4$; control $24-20=+4$. ✅ **Holds** (testable, and it passes).

**(b)** $(45-34)-(27-24)=11-3=\mathbf{8}$.

**(c)** $34+(27-24)=\mathbf{37}$.

**(d)** The classmate assumes the treated group's **own past trend** would have continued (+4), ignoring the control group. DiD assumes the treated group would have changed like the **control group did in the same period** (+3, since the control group's growth slowed). They differ because the control group's growth changed in 2020; DiD attributes that slowdown to something both groups experienced, which is the whole point of having a control group.
</details>

---

## Problem 6: Choosing synthetic control weights

| | $t=-4$ | $t=-3$ | $t=-2$ | $t=-1$ | $t=+2$ (post) |
|---|---|---|---|---|---|
| Treated | 20 | 22 | 24 | 26 | **35** |
| Donor P | 10 | 12 | 14 | 16 | 20 |
| Donor Q | 30 | 32 | 34 | 36 | 40 |
| Donor R | 25 | 23 | 21 | 19 | 15 |

(a) Compute the pre-treatment sum of squared errors for weights $(w_P,w_Q,w_R)=(\tfrac12,\tfrac12,0)$ and for $(\tfrac13,\tfrac13,\tfrac13)$. Which is better?
(b) Using the better weights, estimate the effect at $t=+2$.
(c) What would the other weights estimate? Why don't we trust it?
(d) An unrestricted regression gives weights $(1.4,\ 0.4,\ -0.8)$. Name two reasons synthetic control doesn't allow this.

<details>
<summary><b>Solution</b></summary>

**(a)**
- $(\tfrac12,\tfrac12,0)$: synthetic = 20, 22, 24, 26. Errors all 0. **SSE = 0.**
- $(\tfrac13,\tfrac13,\tfrac13)$: synthetic = $\tfrac{65}{3}\approx21.67$, $\tfrac{67}{3}\approx22.33$, $23$, $\tfrac{71}{3}\approx23.67$. Errors (treated − synthetic): $-1.67,\ -0.33,\ +1,\ +2.33$. SSE $\approx2.78+0.11+1+5.44=\mathbf{9.33}$.
- **$(\tfrac12,\tfrac12,0)$ is better.** R moves in the opposite direction from the treated unit, so it should get weight 0.

**(b)** Synthetic at $t=+2$: $\tfrac12(20)+\tfrac12(40)=30$. Effect $=35-30=\mathbf{5}$.

**(c)** $\tfrac13(20+40+15)=25$, so effect $=35-25=10$. It doesn't track the treated unit before treatment (the error grows each period), so part of that "10" is just the pre-existing divergence continuing.

**(d)** Negative weights aren't **interpretable** ("−80% of donor R"?), the weights aren't **sparse**, and weights outside $[0,1]$ **extrapolate** beyond the real donors and make **overfitting** the pre-period easier.
</details>

---

## Problem 7: Rapid-fire true or false

1. Randomizing $Z$ guarantees the no-direct-effect assumption.
2. The ITT is usually smaller in magnitude than the LATE.
3. IV estimates the average treatment effect for the whole population.
4. Relevance can be checked with data.
5. DiD requires the treated and control groups to have the same average outcome before treatment.
6. If pre-treatment trends are not parallel, DiD is guaranteed to be wrong.
7. The coefficient on $\text{Treated}\times\text{Time}$ in the DiD regression is the DiD estimate.
8. In synthetic control, weights are chosen to make the synthetic unit match the treated unit **after** treatment.
9. A synthetic control with poor pre-treatment fit should not be trusted.
10. Synthetic control assumes donor units are unaffected by the treatment.

<details>
<summary><b>Solution</b></summary>

1. **False.** Randomization guarantees **instrument exchangeability** only.
2. **True.** LATE = ITT ÷ (proportion of compliers ≤ 1).
3. **False.** It's the effect among **compliers** (LATE).
4. **True.** Compare $E(A\mid Z=1)$ and $E(A\mid Z=0)$.
5. **False.** Levels can differ; only the **changes** must be parallel.
6. **False.** It makes parallel trends less plausible, but PT could still hold (bottom-left panel in [file 4](04_difference_in_differences.md#how-to-read-a-quiz-figure-the-four-possible-cases)).
7. **True.** That's $\delta$.
8. **False.** They're chosen to match **before** treatment. After treatment, the gap *is* the estimated effect.
9. **True.**
10. **True.** It's one of the cons on the slides.
</details>
