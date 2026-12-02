# Practice Quiz #4: Variation 2

**Name:** ______________________ **NetId:** ____________

[Answer key →](Variations2-4_AnswerKey.md#variation-2)

---

## 1. Instrumental Variables

Cornell Health wants to know the effect of **getting a flu shot** on the **number of sick days** students have this winter. They randomly select some students to receive a text message reminding them to get a flu shot, with the clinic's hours and location. The remaining students receive a text with a link to the campus newsletter.

![Variation 2 DAG](images/v2_dag.png)

Let $Z_i=1$ if student $i$ receives the flu-shot reminder text and $Z_i=0$ if they receive the newsletter text. Let $A_i=1$ if the student gets a flu shot by December 1 and $A_i=0$ otherwise. Answer the following in 1–2 sentences each.

- In this setting, what is the intent-to-treat effect, and why would it be useful to know?
- In this setting, describe an always-taker.
- In this setting, describe a never-taker.
- In this setting, describe a complier.
- In this setting, describe a defier.
- What assumption was made credible by randomization of $Z$? What did we call this assumption in class?
- Suppose the flu-shot rate was 30% among students who got the newsletter text and 31% among students who got the reminder text. Which assumption is in danger? What would happen to the IV estimate?

  ○ Relevance  ○ Monotonicity  ○ Instrument Exchangeability  ○ No Direct Effect

<br><br>

---

## 2. Difference in Differences

In the figures below, the treated group becomes treated between time 1 and time 2. The control group never becomes treated. The figures are hypothetical scenarios that depict true potential outcomes, even if those outcomes would not be observed in an actual study. For each setting (A and B), state whether or not the **extended parallel trends** assumption holds and whether or not the **parallel trends** assumption holds.

![Variation 2 DiD settings](images/v2_did.png)

| | Extended parallel trends | Parallel trends |
|---|---|---|
| Setting A | ○ Holds ○ Fails | ○ Holds ○ Fails |
| Setting B | ○ Holds ○ Fails | ○ Holds ○ Fails |

For **Setting B**, compute the DiD estimate and the true effect on the treated group at time 2. Explain why they differ.

<br><br>

---

## 3.

Explain why the parallel trends assumption is **untestable**, while the extended parallel trends assumption **is** testable.

<br><br><br>

---

## 4. Synthetic Control

- A state adopts a new policy at time 0, and you use synthetic control to estimate its effect. **Synthetic1** is built from a donor pool of states far from the treated state. **Synthetic2** is built from a donor pool that includes two **neighboring** states, which adopted a very similar policy shortly after time 0. Draw a line to indicate the causal effect estimated by each synthetic control at time point **10**. Which synthetic version of the treated unit provides a more convincing estimate of the causal effect for you? Explain why.

![Variation 2 synthetic control](images/v2_synth.png)

<br><br>

- Explain one way synthetic control is **similar** to matching and one way it is **different**.

<br><br><br>

---

## 5. Computing a DiD estimate

State T raised its cigarette tax in 2015; neighboring state C did not. Average packs of cigarettes sold per person:

| | 2014 (before) | 2016 (after) |
|---|---|---|
| State T (treated) | 60 | 48 |
| State C (control) | 70 | 64 |

**(a)** Compute the DiD estimate of the effect of the tax.

**(b)** We fit $Y=\alpha+\gamma\,\text{Treated}+\lambda\,\text{Time}+\delta\,(\text{Treated}\times\text{Time})+\varepsilon$, with $\text{Time}=1$ for 2016. Give the values of $\alpha$, $\gamma$, $\lambda$, and $\delta$.

**(c)** State the parallel trends assumption in words for this example.

**(d)** What additional data would help you judge whether the assumption in (c) is reasonable?

<br><br><br>
