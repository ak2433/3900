# Practice Quiz #4: Variation 3

**Name:** ______________________ **NetId:** ____________

[Answer key →](Variations2-4_AnswerKey.md#variation-3)

---

## 1. Instrumental Variables (observational setting)

An economist wants to estimate the effect of **attending college** on **earnings at age 30**, using national survey data. Because family background affects both college attendance and earnings, she proposes **living within 10 miles of a 4-year college** (as a teenager) as an instrument.

![Variation 3 DAG](images/v3_dag.png)

Let $Z_i=1$ if person $i$ grew up within 10 miles of a 4-year college and $Z_i=0$ otherwise. Let $A_i=1$ if they attended college. Answer the following in 1–3 sentences each.

- In this setting, describe a complier, an always-taker, a never-taker, and a defier.
- For **each** of the four IV assumptions (instrument exchangeability, no direct effect, relevance, monotonicity), give one specific reason it might fail in this setting, or explain why it is plausible.
- Unlike the experiments from class, $Z$ was not randomized here. Can we interpret $E(Y\mid Z=1)-E(Y\mid Z=0)$ as the causal effect of living near a college? Why or why not?

<br><br><br>

---

## 2. Difference in Differences

In the figures below, the treated group becomes treated between time 1 and time 2. The control group never becomes treated. The figures are hypothetical scenarios that depict true potential outcomes, even if those outcomes would not be observed in an actual study. For each setting (A and B), state whether or not the **extended parallel trends** assumption holds and whether or not the **parallel trends** assumption holds.

![Variation 3 DiD settings](images/v3_did.png)

| | Extended parallel trends | Parallel trends |
|---|---|---|
| Setting A | ○ Holds ○ Fails | ○ Holds ○ Fails |
| Setting B | ○ Holds ○ Fails | ○ Holds ○ Fails |

In Setting B, the treated group's outcomes are much higher than the control group's at every time point. Does this cause a problem for DiD? Explain.

For **Setting A**, compute the DiD estimate and the true effect on the treated group at time 2.

<br><br>

---

## 3.

Card and Krueger (1994) measured full-time-equivalent (FTE) employees per fast-food store before and after New Jersey raised its minimum wage. Pennsylvania did not change its minimum wage.

| | Before (Feb–Mar 1992) | After (Nov–Dec 1992) |
|---|---|---|
| New Jersey | 20.44 | 21.03 |
| Pennsylvania | 23.33 | 21.17 |

**(a)** Compute the DiD estimate of the effect of the minimum-wage increase on employment.

**(b)** Using the notation $Y^{a}_{\text{state},\,\text{time}}$, write the parallel trends assumption needed for (a) to be causal.

**(c)** Name one additional piece of data that would let you check the **extended** parallel trends assumption.

<br><br><br>

---

## 4. Synthetic Control

- You plan to use synthetic control to estimate a causal effect for some treatment that occurs at time 0. You estimate a set of weights using two different sets of controls (labeled Synthetic1 and Synthetic2 in the plot). Draw a line to indicate the causal effect estimated by each synthetic control at time point **20**. Which synthetic version of the treated unit provides a more convincing estimate of the causal effect for you? Explain why.

![Variation 3 synthetic control](images/v3_synth.png)

<br><br>

- Describe how you would perform a **backdating** check and a **placebo** (permutation) test for a synthetic control analysis, and what result would make you more confident in the estimated effect.

<br><br><br>

---

## 5. Computing an IV estimate

A school randomly offers free after-school tutoring to 400 of 800 students. Some offered students don't attend, and some students who weren't offered find a way to attend anyway.

| | Not offered ($Z=0$) | Offered ($Z=1$) |
|---|---|---|
| Number who attended tutoring | 40 of 400 | 300 of 400 |
| Mean exam score | 64.0 | 70.5 |

**(a)** Compute the intent-to-treat effect.

**(b)** Assuming monotonicity, what proportion of students are compliers, always-takers, and never-takers?

**(c)** Compute the average effect of attending tutoring among compliers.

**(d)** Is your answer to (c) the average effect of tutoring for **all** students? Explain.

<br><br><br>
