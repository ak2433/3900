# Practice Quiz #4: Variation 4

**Name:** ______________________ **NetId:** ____________

[Answer key →](Variations2-4_AnswerKey.md#variation-4)

---

## 1. Instrumental Variables

A professor wants to know the effect of **using a study app** on **exam scores**. She randomly selects some students to receive an email with a free access code for a premium study app. The remaining students receive an email with a link to the course calendar.

![Variation 4 DAG](images/v4_dag.png)

Let $Z_i=1$ if student $i$ receives the access code and $Z_i=0$ if they receive the calendar link. Let $A_i=1$ if the student uses the app at least once a week and $A_i=0$ otherwise. Answer the following in 1–2 sentences each.

- In this setting, what is the intent-to-treat effect, and why would it be useful to know?
- In this setting, describe an always-taker.
- In this setting, describe a never-taker.
- In this setting, describe a complier.
- In this setting, describe a defier.
- A colleague says: "Why bother with IV? Just compare the exam scores of students who used the app weekly with those who didn't." Use the DAG to explain the problem with this.
- Suppose that instead of a random draw, the honors program decided who got access codes, giving them first to honors students. Which assumption would no longer be credible?

  ○ Relevance  ○ Monotonicity  ○ Instrument Exchangeability  ○ No Direct Effect

<br><br>

---

## 2. Difference in Differences

In the figures below, the treated group becomes treated between time 1 and time 2. The control group never becomes treated. The figures are hypothetical scenarios that depict true potential outcomes, even if those outcomes would not be observed in an actual study. For each setting (A and B), state whether or not the **extended parallel trends** assumption holds and whether or not the **parallel trends** assumption holds.

![Variation 4 DiD settings](images/v4_did.png)

| | Extended parallel trends | Parallel trends |
|---|---|---|
| Setting A | ○ Holds ○ Fails | ○ Holds ○ Fails |
| Setting B | ○ Holds ○ Fails | ○ Holds ○ Fails |

For **Setting A**, compute the DiD estimate and the true effect on the treated group at time 2.

<br><br>

---

## 3.

A researcher studying a new state law plots the outcome for the treated state and a control state over five years before the law. The lines are perfectly parallel, and she concludes that her DiD estimate must be causal. Give a concrete example of something that could still make her estimate wrong, and say which assumption it violates.

<br><br><br>

---

## 4. Synthetic Control

You use synthetic control to estimate the effect of a policy adopted by one state at time 0. You build two synthetic versions of the treated state:

| Donor state | Synthetic1 weight | Synthetic2 weight (unrestricted regression) |
|---|---|---|
| Ohio | 0.6 | 2.3 |
| Utah | 0.4 | −1.6 |
| Texas | 0 | 0.9 |
| Maine | 0 | −0.6 |

![Variation 4 synthetic control](images/v4_synth.png)

**(a)** Draw a line to indicate the causal effect estimated by each synthetic control at time point **10**, and give each estimate.

**(b)** At time 10, Ohio's outcome is 15 and Utah's is 22.5. Show that Synthetic1's value at time 10 matches the plot.

**(c)** Both synthetic versions fit the pre-treatment period well. Which provides a more convincing estimate of the causal effect for you? Explain why, using both the weights and the plot.

**(d)** Explain one benefit and one drawback of using synthetic control when compared to difference in differences.

<br><br><br>

---

## 5. Interpreting a DiD regression

In the Vietnam recentralization study, some districts had their elected councils abolished in 2009 (treated) and others did not (control). Using data from 2008 (pre) and 2010 (post), we fit

$$Y=\alpha+\gamma\,\text{Treated}+\lambda\,\text{Time}+\delta\,(\text{Treated}\times\text{Time})+\varepsilon$$

where $Y$ is the percent of communes with an education and culture program. The estimates are $\hat\alpha=40$, $\hat\gamma=5$, $\hat\lambda=3$, $\hat\delta=8$.

**(a)** Compute the predicted mean outcome for each of the four group × period combinations.

**(b)** What is the DiD estimate of the effect of abolishing elected councils? Which coefficient is it?

**(c)** Interpret $\hat\gamma$ and $\hat\lambda$ in words. Does $\hat\gamma\neq0$ violate any DiD assumption?

**(d)** The survey also has 2006 data. How could you use it?

<br><br><br>
