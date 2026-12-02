# Practice Quiz #4: Variation 1

**Name:** ______________________ **NetId:** ____________

[Worked solutions →](Variation1_Walkthrough.md)

---

## 1. Instrumental Variables

Suppose you are a public health researcher interested in the effect of **going to the gym regularly** on **blood pressure**. At a large company, you randomly select some employees to receive a voucher for a free 6-month gym membership. The remaining employees receive a voucher for a free water bottle.

![Variation 1 DAG](images/v1_dag.png)

Let $Z_i=1$ if employee $i$ receives the gym voucher and $Z_i=0$ if they receive the water-bottle voucher. Let $A_i=1$ if the employee goes to the gym at least once a week during the six months and $A_i=0$ otherwise. Answer the following in 1–2 sentences each.

- In this setting, what is the intent-to-treat effect, and why would it be useful to know?
- In this setting, describe an always-taker.
- In this setting, describe a never-taker.
- In this setting, describe a complier.
- In this setting, describe a defier.
- What assumption was made credible by randomization of $Z$? What did we call this assumption in class?
- Suppose the gym voucher came in an envelope that also contained a pamphlet on cutting salt from your diet, and reading it lowers blood pressure on its own. Which assumption would that violate?

  ○ Relevance  ○ Monotonicity  ○ Instrument Exchangeability  ○ No Direct Effect

<br><br>

---

## 2. Difference in Differences

In the figures below, the treated group becomes treated between time 1 and time 2. The control group never becomes treated. The figures are hypothetical scenarios that depict true potential outcomes, even if those outcomes would not be observed in an actual study. For each setting (A and B), state whether or not the **extended parallel trends** assumption holds and whether or not the **parallel trends** assumption holds.

![Variation 1 DiD settings](images/v1_did.png)

| | Extended parallel trends | Parallel trends |
|---|---|---|
| Setting A | ○ Holds ○ Fails | ○ Holds ○ Fails |
| Setting B | ○ Holds ○ Fails | ○ Holds ○ Fails |

For **Setting A**, what would the DiD estimate be, and what is the true effect on the treated group at time 2?

<br><br>

---

## 3.

If the extended parallel trends assumption **fails**, does that prove the parallel trends assumption fails? Use one of the settings above to explain.

<br><br><br>

---

## 4. Synthetic Control

- You plan to use synthetic control to estimate a causal effect for some treatment that occurs at time 0. You estimate a set of weights using two different sets of controls (labeled Synthetic1 and Synthetic2 in the plot). Draw a line to indicate the causal effect estimated by each synthetic control at time point **15**. Which synthetic version of the treated unit provides a more convincing estimate of the causal effect for you? Explain why.

![Variation 1 synthetic control](images/v1_synth.png)

<br><br>

- Explain one benefit of using synthetic control when compared to difference in differences. Explain one drawback of using synthetic control when compared to difference in differences.

<br><br><br>

---

## 5. Computing an IV estimate

In the gym study above, 800 employees were randomized, 400 to each voucher.

| | $Z=0$ (water bottle) | $Z=1$ (gym voucher) |
|---|---|---|
| Proportion who went to the gym weekly | 0.15 | 0.55 |
| Mean systolic blood pressure | 130 | 127 |

**(a)** Compute the intent-to-treat effect.

**(b)** Compute the proportion of compliers. Which assumption do you need for this to be the proportion of compliers?

**(c)** Compute the average effect of going to the gym weekly among compliers.

**(d)** What proportion of employees are always-takers? Never-takers?

**(e)** A colleague compares employees who went to the gym weekly with those who didn't and finds a 12-point difference in blood pressure. Why is this different from your answer in (c)?

<br><br><br>
