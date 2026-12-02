# Practice Quiz #4: Answer Key for Variations 2, 3, and 4

These are short answers for checking your work. See the [Variation 1 walkthrough](Variation1_Walkthrough.md) for the full method on each question type. Values read off plots are approximate.

---

## Variation 2

[← Back to Variation 2](Variation2_Quiz.md)

**Q1.**
- **ITT:** the average effect of **receiving the reminder text** (vs the newsletter text) on sick days, whether or not students got a shot: $E(Y\mid Z=1)-E(Y\mid Z=0)$. Useful because the texts were randomized, so it needs no further assumptions, and it answers the question Cornell Health can act on: *should we send reminder texts?*
- **Always-taker:** gets a flu shot by Dec 1 whichever text they receive.
- **Never-taker:** doesn't get a flu shot whichever text they receive.
- **Complier:** gets a shot if sent the reminder, wouldn't if sent the newsletter.
- **Defier:** wouldn't get a shot if sent the reminder, but would if sent the newsletter (e.g. annoyed by being reminded).
- **Randomization:** makes **instrument exchangeability** credible.
- **30% vs 31%: Relevance.** The denominator is only $0.31-0.30=0.01$, so LATE $=100\times$ ITT. Any noise in the estimated ITT, or any tiny violation of another assumption, gets multiplied by 100, so the estimate would be wildly unstable (huge variance).

**Q2.**

| | Extended PT | PT |
|---|---|---|
| Setting A | ✅ holds (treated $+1$, control $+1$) | ✅ holds (treated untreated change $4\to5=+1$, control $+1$) |
| Setting B | ❌ fails (treated $+2$, control $+0.5$) | ❌ fails (treated untreated change $3\to5=+2$, control $+0.5$) |

Setting B: DiD $=(4-3)-(3-2.5)=\mathbf{+0.5}$; true effect $=4-5=\mathbf{-1}$. The treated group was rising by 2 per period and would have kept doing so without treatment. DiD assumes it would have risen only 0.5 (like the control group), so it credits the treatment with growth that would have happened anyway, and even gets the **sign** wrong.

**Q3.** Parallel trends is about $Y^0_{\text{Treated},2}$, the treated group's outcome **after** treatment time **had it not been treated**. That's never observed (fundamental problem of causal inference), so the assumption can't be checked. Extended parallel trends compares changes between two **pre-treatment** periods, when nobody is treated yet and every outcome is observed, so you can just compare the two groups' slopes.

**Q4.**
- At $t=10$: observed $\approx22$, Synthetic1 $\approx14$, Synthetic2 $\approx19$. Effects: Synthetic1 $\approx\mathbf{+8}$, Synthetic2 $\approx\mathbf{+3}$.
- **More convincing: Synthetic1.** Both fit the pre-period equally well, so pre-fit can't separate them. But Synthetic2's donor pool includes neighbors that adopted a **similar policy** after time 0, so their post-treatment outcomes are themselves affected by (a version of) the treatment. That violates the assumption that **control units are not affected by the treatment**: Synthetic2 rises along with the treated state and absorbs part of the effect, so it **underestimates** it.
- **Similar to matching:** both predict the treated unit's missing untreated outcome using **similar untreated units**, and both should be checked for covariate **balance**.
- **Different from matching:** synthetic control uses **longitudinal** data, so it observes the treated unit's own untreated outcomes before treatment and **chooses weights to directly minimize pre-treatment fit**. Matching picks look-alikes from covariates at one time point, usually with equal weights.

**Q5.**
- **(a)** $(48-60)-(64-70)=-12-(-6)=\mathbf{-6}$ packs per person.
- **(b)** $\alpha=70$ (control pre), $\gamma=60-70=-10$, $\lambda=64-70=-6$, $\delta=-6$. Check: $70-10-6-6=48$ ✅.
- **(c)** Without the tax, cigarette sales per person in state T would have fallen from 2014 to 2016 by the same amount as in state C (6 packs).
- **(d)** Data from **earlier years** (e.g. 2010–2013) for both states, to check whether their trends were parallel before the tax (extended parallel trends).

---

## Variation 3

[← Back to Variation 3](Variation3_Quiz.md)

**Q1.**
- **Complier:** attends college if they grew up near one, but wouldn't if they grew up far away (e.g. can only afford it by living at home).
- **Always-taker:** attends college either way.
- **Never-taker:** doesn't attend either way.
- **Defier:** would attend if they grew up far away, but not if they grew up nearby (e.g. only wants college as a way to move away from home).
- **Instrument exchangeability: doubtful.** Families who live near colleges differ from others: more urban, wealthier, more educated parents (some work at the college), better high schools. Family background then causes both $Z$ and $Y$.
- **No direct effect: doubtful.** Places near colleges tend to be cities with stronger labor markets and higher wages, so growing up there can raise earnings directly, not just through attending college.
- **Relevance: plausible and checkable.** Living close lowers the cost of college (you can live at home), so attendance is probably higher when $Z=1$. Compare attendance rates by $Z$ to check.
- **Monotonicity: mostly plausible.** Proximity shouldn't make most people *less* likely to attend, but defiers like the one above could exist.
- **Can $E(Y\mid Z=1)-E(Y\mid Z=0)$ be read as causal?** **No, not automatically.** $Z$ wasn't randomized, and families choose where to live. The difference equals the causal effect of $Z$ only if instrument exchangeability holds, which is doubtful here for the reasons above (adjusting for measured family background could make it more plausible).

**Q2.**

| | Extended PT | PT |
|---|---|---|
| Setting A | ✅ holds ($+0.5$ vs $+0.5$) | ❌ fails (treated untreated change $2.5\to4.5=+2$ vs control $+0.5$) |
| Setting B | ✅ holds ($-0.5$ vs $-0.5$) | ✅ holds ($5\to4.5=-0.5$ vs $-0.5$) |

- **Different levels in B are not a problem.** DiD only needs the **changes** to be parallel; the baseline gap cancels out (it's the $\gamma$ term in the regression).
- **Setting A:** DiD $=(6-2.5)-(2-1.5)=\mathbf{3}$; true effect $=6-4.5=\mathbf{1.5}$. DiD **overestimates**, because without treatment the treated group would have jumped up anyway.

**Q3.**
- **(a)** $(21.03-20.44)-(21.17-23.33)=0.59-(-2.16)=\mathbf{+2.75}$ FTE employees per store.
- **(b)** $E\big(Y^0_{\text{NJ,after}}-Y^0_{\text{NJ,before}}\big)=E\big(Y^0_{\text{PA,after}}-Y^0_{\text{PA,before}}\big)$: without the wage increase, NJ employment would have changed like PA's.
- **(c)** Employment data for both states from an **earlier** period (e.g. 1991), so you can check whether NJ and PA moved in parallel before the increase.

**Q4.**
- At $t=20$: observed $\approx32$, Synthetic1 $\approx20$, Synthetic2 $\approx25$. Effects: Synthetic1 $\approx\mathbf{+12}$, Synthetic2 $\approx\mathbf{+7}$.
- **More convincing: Synthetic2.** It tracks the observed series across the **entire** pre-period. Synthetic1 only matches over the last ~6 pre-periods ($t\approx-6$ to $0$) and is far off before that (e.g. about 12 vs 1 at $t=-25$). Matching a few periods could be luck or overfitting; matching the whole pre-period is much stronger evidence that the weights reproduce the treated unit's untreated behavior.
- **Backdating:** pick a fake treatment time inside the pre-period (say $t=-10$), choose weights using only data before $-10$, and see whether the synthetic unit still tracks the observed series from $-10$ to $0$, where there is no real effect. Small gaps there → more confidence that the method isn't just overfitting.
- **Placebo test:** rerun synthetic control pretending each **donor** was treated at time 0 and record its "effect." The donors were never treated, so these gaps show what chance looks like. If the real treated unit's gap is **much larger** than nearly all placebo gaps, you're more confident the effect is real.

**Q5.**
- **(a)** ITT $=70.5-64.0=\mathbf{6.5}$.
- **(b)** $P(A=1\mid Z=1)=300/400=0.75$ and $P(A=1\mid Z=0)=40/400=0.10$. **Compliers** $=0.75-0.10=\mathbf{0.65}$; **always-takers** $=P(A=1\mid Z=0)=\mathbf{0.10}$; **never-takers** $=P(A=0\mid Z=1)=\mathbf{0.25}$. Sum $=1$ ✅.
- **(c)** LATE $=6.5/0.65=\mathbf{10}$ points.
- **(d)** **No.** It's the effect for **compliers** only. Always-takers and never-takers' attendance never changes with the offer, so the data say nothing directly about their effects, which could be different (e.g. always-takers may already be very motivated).

---

## Variation 4

[← Back to Variation 4](Variation4_Quiz.md)

**Q1.**
- **ITT:** the average effect of **receiving the free access code** (vs the calendar link) on exam scores, whether or not students used the app: $E(Y\mid Z=1)-E(Y\mid Z=0)$. Identified by randomization alone; it tells the professor whether *handing out codes* raises scores; it's the numerator of the IV estimate.
- **Always-taker:** uses the app weekly whether or not they get the code (e.g. would pay for it themselves).
- **Never-taker:** doesn't use it weekly either way.
- **Complier:** uses it weekly if given the code, but not otherwise.
- **Defier:** wouldn't use it weekly if given the code, but would if given the calendar link (e.g. refuses anything the professor pushes).
- **Why not compare users to non-users:** **motivation ($U$)** affects both app use and exam scores, so the backdoor path $A\leftarrow U\to Y$ is open. $U$ isn't measured, so we can't adjust for it, and the comparison mixes the app's effect with motivation (probably overstating it).
- **Honors program choosing: Instrument Exchangeability.** Honors status now causes $Z$ **and** affects exam scores, opening a backdoor path $Z\leftarrow\text{honors}\to Y$, so $Z$ is no longer as good as random.

**Q2.**

| | Extended PT | PT |
|---|---|---|
| Setting A | ❌ fails (treated $+1$, control $+0.5$) | ❌ fails (treated untreated change $2\to2.5=+0.5$, control $3.5\to4.5=+1$) |
| Setting B | ✅ holds ($+0.5$ vs $+0.5$) | ✅ holds ($2.5\to3.5=+1$ vs $0.5\to1.5=+1$) |

Setting A: DiD $=(5.5-2)-(4.5-3.5)=\mathbf{2.5}$; true effect $=5.5-2.5=\mathbf{3}$. (DiD underestimates here.)

**Q3.** Parallel pre-trends support **extended** parallel trends, but DiD needs **parallel trends** in the post-treatment period, which can't be checked. Example: in the same year the law took effect, the treated state also had **another change** that affects the outcome (a different policy, a major employer opening or closing, a natural disaster), or people **changed behavior in anticipation** of the law. The treated state's untreated trend would then diverge from the control state's right at treatment time, violating **parallel trends**, and the DiD estimate would mix the law's effect with the other change.

**Q4.**
- **(a)** At $t=10$: observed $\approx24$, Synthetic1 $\approx18$, Synthetic2 $\approx26.5$. Effects: Synthetic1 $\approx\mathbf{+6}$, Synthetic2 $\approx\mathbf{-2.5}$.
- **(b)** $0.6(15)+0.4(22.5)=9+9=\mathbf{18}$ ✅.
- **(c)** **Synthetic1.** Its weights follow the synthetic control rules: **non-negative and summing to 1**. They're **sparse and interpretable** ("60% Ohio, 40% Utah") and stay within the range of real states. Synthetic2's weights come from unrestricted regression: large and **negative** (−160% of Utah?), so it's uninterpretable and **extrapolates** far beyond any real state. Its almost-perfect pre-treatment fit is a sign of **overfitting** noise, which shows after treatment: it swings up and down by about 10 units within a few periods, implausible for an untreated state. (Its weights do sum to 1, $2.3-1.6+0.9-0.6=1$, but sum-to-1 alone isn't enough.)
- **(d)** *Benefit:* builds the comparison unit from data (a weighted mix of donors that matches the treated unit's pre-period) instead of relying on one hand-picked control group, so it works when no single unit is a good match. *Drawback:* needs **lots of pre-treatment data** to choose good weights (or: assumes donors are unaffected by the treatment).

**Q5.**
- **(a)** Control 2008: $\alpha=\mathbf{40}$. Control 2010: $\alpha+\lambda=\mathbf{43}$. Treated 2008: $\alpha+\gamma=\mathbf{45}$. Treated 2010: $\alpha+\gamma+\lambda+\delta=\mathbf{56}$.
- **(b)** $\hat\delta=\mathbf{8}$, the coefficient on $\text{Treated}\times\text{Time}$: abolishing elected councils raised the percent of communes with an education and culture program by about 8 points. Check: $(56-45)-(43-40)=11-3=8$ ✅.
- **(c)** $\hat\gamma=5$: treated districts were already 5 points higher in 2008 (baseline gap). $\hat\lambda=3$: control districts rose 3 points from 2008 to 2010, the common time trend that parallel trends says treated districts would have shared without treatment. **$\gamma\ne0$ is fine**: DiD allows different levels; only the trends must be parallel.
- **(d)** Use 2006 → 2008 to check **extended parallel trends**: if treated and control districts changed by similar amounts before 2009, parallel trends for 2008 → 2010 is more plausible (this is what Egami & Yamauchi did).
