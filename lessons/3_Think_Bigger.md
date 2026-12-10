# Think Bigger

With an agent, you can chase down a codebook, trace a variable across two survey cycles, or sketch a join in a few minutes. Think about a question you’d usually skip because the data work sounds annoying.

## 🥊 Challenge 3 — Make a Research Bet

Pick one. Or bring your own.

- **Would a mobility question help?** Two people might have the same activity count, but only one reports difficulty walking. Look for a baseline mobility item in both NHANES cycles. How many people answered it?
- **Would the model travel?** Train on 2003–04 and test on 2005–06. What happens to recall if you flag the top 10% in the later cohort? First find the survey-cycle field you’d need to add.

> Research my idea using the authors’ archive and the NHANES documentation. Give me the exact field, source link, when it was measured, and how you’d join it to our rows. Propose one comparison that could change my mind. Return a five-line plan and wait.

[Authors’ public archive](https://github.com/andrew-leroux/rnhanesdata), [NHANES questionnaires and datasets](https://wwwn.cdc.gov/nchs/nhanes/)

**Your call:** Would you know this field when making the prediction? Would the comparison answer your question? Tell your partner what you’d run next and what result would surprise you.

## Try a Small Version

**If you picked mobility:** Start with the authors’ derived `MobilityProblem` field. Ask the agent to trace it back to the original questionnaire item or items. Read the response options yourself. Does “difficulty walking” mean the same thing in the questionnaire as it did when you proposed the idea? What happens to a skipped question or a “don’t know”?

> Write analysis/extension.py to extract just SEQN and the baseline mobility measure from the linked authors’ archive. Join to our cohort by ID. Show how many IDs are duplicated, how many match, and how many people have a usable response. Print the outcome counts for those with and without a usable response. Stop after the join audit.

Once you trust the join, try one comparison. Fit the age-plus-activity logistic model on participants with a usable mobility response, then add mobility for **those same participants**. Keep their original folds. If your baseline AUC changes just from restricting the sample, write that down before looking at the new model. How much did the new question add? Who moved into or out of the top 10%?

**If you picked survey cycles:** Ask your agent to find the cycle field in the archived cohort and verify its codes against the documentation. Get a table with one row per cycle showing sample size, deaths, median age and median activity. Which difference would worry you most if you were using the earlier cohort to score the later one?

> Fit the age-plus-activity logistic model once on the earlier cycle. Score the later cycle and flag its highest-scoring 10%. Show weighted AUC and the actual number of deaths reached. Include the number of test deaths so we can see how much evidence went into recall. Save the work in analysis/extension.py.

This is a tougher test than mixing both periods into ten folds. If the score drops, you have several leads: fewer people to train on, a different mix of participants, or chance variation. Pick one and ask the agent for a comparison that could help distinguish it from the others.

## Pitch the Next Study

Take a minute to write a three-sentence pitch for a collaborator. What did you observe? What larger question does it suggest? What’s the smallest new piece of evidence that would make you pursue it? For example, maybe your goal is to learn whether a short survey could stand in for a week of wearable data. That calls for a different comparison than asking whether a survey can improve a model that already has the wearable.

Swap pitches. Give the agent your partner’s question and ask it to find **one** obstacle to answering it with NHANES. Open the source behind its answer. Would you narrow the question, find another dataset, or run the study as proposed? That’s your decision to make.
