# Practice Quiz #4, Variation 1: Worked Solutions

[← Back to the quiz](Variation1_Quiz.md)

Try each question yourself first. Each solution covers what the question is really asking, how to work it out, the answer, and the common mistakes.

---

## Question 1: Instrumental variables

![Variation 1 DAG](images/v1_dag.png)

### Step 0: map the story onto the DAG

| Symbol | Here |
|---|---|
| $Z$ (instrument) | Gym voucher vs water-bottle voucher, **randomized** |
| $A$ (treatment) | Goes to the gym at least once a week |
| $Y$ (outcome) | Blood pressure |
| $U$ (unmeasured confounder) | Health motivation |

Why we need IV at all: health-motivated people are more likely to go to the gym **and** have lower blood pressure for other reasons (diet, sleep, not smoking). Comparing gym-goers to non-gym-goers mixes the gym's effect with motivation, and motivation isn't measured.

### Intent-to-treat effect

✅ **Model answer:** The ITT is the average effect of **receiving the gym voucher** (instead of the water-bottle voucher) on blood pressure, whether or not employees actually went to the gym: $E(Y\mid Z=1)-E(Y\mid Z=0)$. It's useful because the vouchers were randomized, so it's identified **without any further assumptions**, and it's the effect of the policy the company can actually control: offering free gym vouchers. (It's also the numerator of the IV estimate.)

> ⚠️ Not "the effect of going to the gym." That would be the LATE.

### The four strata

The trick is to state what the person would do under **both** vouchers.

✅ **Always-taker:** an employee who would go to the gym weekly **whether they got the gym voucher or the water bottle**, e.g. someone who already has a membership and goes regardless.

✅ **Never-taker:** an employee who would **not** go weekly **with either voucher**, e.g. someone who hates the gym or has no time, and won't go even for free.

✅ **Complier:** an employee who would go weekly **if given the gym voucher**, but **wouldn't** if given the water-bottle voucher. The free membership is what gets them to go.

✅ **Defier:** an employee who would **not** go weekly if given the gym voucher, but **would** go if given the water-bottle voucher, e.g. someone who resents being "told" to exercise by the company and avoids the gym out of spite, but would go on their own otherwise.

### Assumption made credible by randomizing $Z$

✅ **Instrument exchangeability** (exogeneity). Because vouchers were assigned at random, which voucher an employee gets is independent of their potential outcomes and potential gym behavior. No common cause (like health motivation) affects $Z$, so $E(Y\mid Z=1)-E(Y\mid Z=0)$ is the causal effect of the voucher.

### The salt-pamphlet scenario

✅ **No Direct Effect.** The envelope now changes blood pressure through a path that **doesn't go through gym attendance** ($Z\to\text{less salt}\to Y$). Even never-takers and always-takers, whose gym behavior doesn't change, would have lower blood pressure in the $Z=1$ group. The ITT would then overstate the part due to the gym, and dividing by the proportion of compliers would credit the gym with the pamphlet's effect.

Why not the others:
- *Exchangeability* still holds: the envelopes are still randomized.
- *Relevance* is about whether $Z$ moves $A$, not whether $Z$ moves $Y$ in other ways.
- *Monotonicity* is about defiers.

---

## Question 2: Difference in differences

![Variation 1 DiD settings](images/v1_did.png)

### Step 0: read off the numbers

| | Treated $t=0$ | Treated $t=1$ | $Y^1_{T,2}$ | $Y^0_{T,2}$ | Control $t=0$ | Control $t=1$ | Control $t=2$ |
|---|---|---|---|---|---|---|---|
| A | 2 | 3 | 5 | 3 | 1 | 1 | 1 |
| B | 5 | 4 | 4.5 | 3 | 3 | 2 | 1 |

**Recipe:**
- **Extended PT:** compare changes from $t=0$ to $t=1$ (both groups untreated).
- **PT:** compare the treated group's change from $t=1$ to the **$Y^0_{T,2}$** point (its untreated outcome) with the control group's change from $t=1$ to $t=2$.

### Setting A
- Extended PT: treated $3-2=+1$; control $1-1=0$. ❌ **Fails.**
- PT: treated untreated change $3-3=0$; control $1-1=0$. ✅ **Holds.**

### Setting B
- Extended PT: treated $4-5=-1$; control $2-3=-1$. ✅ **Holds.**
- PT: treated untreated change $3-4=-1$; control $1-2=-1$. ✅ **Holds.**

### DiD estimate vs truth in Setting A
- DiD $=(Y^1_{T,2}-Y_{T,1})-(Y_{C,2}-Y_{C,1})=(5-3)-(1-1)=\mathbf{2}$.
- True effect on the treated $=Y^1_{T,2}-Y^0_{T,2}=5-3=\mathbf{2}$.

They **match**, because parallel trends (the assumption DiD actually needs) holds, even though the pre-trends didn't look parallel. The treated group was rising before treatment, but without treatment it would have leveled off just like the control group.

> ⚠️ A common slip: using $Y^1_{T,2}$ to judge parallel trends. The $Y^1$ point includes the treatment effect; parallel trends is about the **untreated** outcome $Y^0_{T,2}$.

---

## Question 3: Does failing extended PT prove PT fails?

✅ **No.** Extended parallel trends is about the **pre-treatment** periods, while parallel trends is about how the treated group would have changed from $t=1$ to $t=2$ **without treatment**. The two can disagree. In **Setting A**, the pre-trends are not parallel (+1 vs 0), yet parallel trends holds (0 vs 0), so the DiD estimate is exactly right.

Failing the pre-trends check is still a **warning sign**: it makes parallel trends less plausible, because if the groups weren't moving together before, we have less reason to believe they'd move together after. But it isn't proof. (The reverse is also true: passing extended PT doesn't prove PT.)

---

## Question 4: Synthetic control

![Variation 1 synthetic control](images/v1_synth.png)

### Effects at time 15

Effect = **observed − synthetic**, read vertically at $t=15$:

| | Value at $t=15$ | Estimated effect |
|---|---|---|
| Observed | 24 | |
| Synthetic1 (dashed) | 23 | $24-23=\mathbf{+1}$ |
| Synthetic2 (dotted) | 16 | $24-16=\mathbf{+8}$ |

Draw a short vertical segment from the dashed line up to the solid line (length about 1), and a longer one from the dotted line up to the solid line (length about 8).

### Which is more convincing?

✅ **Synthetic2.** Before treatment ($t<0$), Synthetic2 tracks the observed series closely across the entire pre-period. Since the treated unit was untreated then, this shows the weighted donors reproduce its **untreated** outcomes, which is what we need them to keep doing after time 0. Synthetic1 is way off for much of the pre-period (e.g. about 14 vs 8 around $t=-15$, and too high from $t=-5$ to $0$), so it doesn't reproduce the treated unit even when we can check, and there's no reason to trust it after treatment.

> ⚠️ Don't pick the synthetic unit that's **closer after treatment**. After treatment the gap *is* the effect; closeness there says nothing about quality. Only the **pre-treatment** fit tells you whether the synthetic unit is a good stand-in.

### One benefit and one drawback vs DiD

✅ **Benefit:** DiD relies on a single hand-picked control group and assumes parallel trends with it. Synthetic control **builds the comparison from data** as a weighted combination of many donors chosen to match the treated unit's pre-treatment path, so it works even when **no single control unit is a good match**, and you can see the quality of the match over many pre-periods.

✅ **Drawback:** it **requires lots of pre-treatment data** to choose good weights; with only a few pre-periods (which is all DiD needs), the weights can overfit noise. *(Also acceptable: it assumes none of the donor units are affected by the treatment; or with one treated unit, uncertainty is hard to quantify.)*

---

## Question 5: Computing the IV estimate

### (a) ITT
$$E(Y\mid Z=1)-E(Y\mid Z=0)=127-130=\mathbf{-3}$$
Getting the gym voucher lowers average blood pressure by 3 points.

### (b) Proportion of compliers
$$E(A\mid Z=1)-E(A\mid Z=0)=0.55-0.15=\mathbf{0.40}$$
This equals the proportion of compliers only under **monotonicity** (no defiers). With defiers it would equal $\pi_{\text{Complier}}-\pi_{\text{Defier}}$.

### (c) Complier average effect (LATE)
$$\text{LATE}=\frac{\text{ITT}}{\pi_{\text{Complier}}}=\frac{-3}{0.40}=\mathbf{-7.5}$$
Among compliers, going to the gym weekly lowers blood pressure by 7.5 points on average.

**Sanity check:** $|{-7.5}|>|{-3}|$. The ITT is diluted by the 60% of employees whose gym behavior the voucher didn't change.

### (d) Always-takers and never-takers
Under monotonicity:
- Going weekly with the water bottle means **always-taker**: $P(A=1\mid Z=0)=\mathbf{0.15}$.
- Not going with the gym voucher means **never-taker**: $P(A=0\mid Z=1)=1-0.55=\mathbf{0.45}$.
- Check: $0.40+0.15+0.45=1$ ✅.

### (e) Why the 12-point "as-treated" comparison differs
It compares people by the treatment they **chose**, so it's confounded by **health motivation** ($U$): motivated employees go to the gym more **and** have lower blood pressure anyway. The open backdoor path $A\leftarrow U\to Y$ inflates the difference. The IV estimate uses only the variation in gym attendance caused by the **randomized** voucher, so it isn't confounded by $U$ (given the four IV assumptions). Keep in mind it's the effect for compliers only.
