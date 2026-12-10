# Send an Agent at a Paper

Smirnova and colleagues asked how well physical activity predicts five-year mortality in older adults. Let’s try the thing you’d probably do on your own first. Hand the paper to your agent. Give it a target and room to figure out the method.

## About the Data

The [workshop CSV](../data/participants.csv) has one row per participant in Smirnova and colleagues’ NHANES 2003–06 analysis cohort. Participants were 50 to under 85 and had at least three valid accelerometer days. The CSV comes from the authors’ processed cohort. We added the fold column using their R sampling method and seed. [Paper](https://pubmed.ncbi.nlm.nih.gov/31504213/), [Archived data object](https://github.com/andrew-leroux/rnhanesdata/blob/b67cff02c33744dff7eb7400c7d42bbc4011ca31/vignettes/data_analysis_svy_adj.Rds)

| Field | Meaning |
|---|---|
| SEQN | Participant ID |
| Age | Age in years at examination |
| TAC | Total accelerometer activity count, scaled by the cohort standard deviation |
| yr5_mort | 1 if the participant died within five years, 0 if they survived |
| wtmec4yr_adj_norm | Adjusted, normalized four-year examination survey weight |
| fold | Held-out group, numbered 1–10 |

[Authors’ analysis and cohort exclusions](https://andrew-leroux.github.io/rnhanesdata/articles/vignette_prediction.html)

The underlying CDC/NCHS survey data are generally in the public domain. The NCHS public-use agreement permits statistical analysis and reporting and prohibits attempts to identify participants. The authors’ processed data package lists GPL v3 or later. [CDC citation guidance](https://wwwn.cdc.gov/Nchs/Nhanes/Nhanescitation.Aspx), [NCHS data use agreement](https://www.cdc.gov/nchs/policy/data-user-agreement.html), [Package license declaration](https://github.com/andrew-leroux/rnhanesdata/blob/b67cff02c33744dff7eb7400c7d42bbc4011ca31/DESCRIPTION)

## Try It

Before you run this, jot down which predictor you think will win. Age has a long track record in mortality research. Activity could pick up something age misses. Two people born in the same year can spend their days very differently. How big a gap in AUC would surprise you?

> Read https://pmc.ncbi.nlm.nih.gov/articles/PMC7494021/ and the authors’ analysis at https://andrew-leroux.github.io/rnhanesdata/articles/vignette_prediction.html. Reproduce the two single-predictor AUCs for age and total activity count using data/participants.csv. Work from participant rows. Save and run analysis/replicate.py. Show me the command, your two numbers, the paper’s numbers, and the part of the methods you followed. Stop there.

## 🥊 Challenge 1 — Check the Receipts

Open the script. Find the line that picks the test participants. Ask your agent to trace **one fold**. Which rows trained the model? Which rows got scored? Where did the survey weights enter?

✅ **Check:** Age should round to **0.758** and activity to **0.771**. If one misses, compare how the script combines the ten fold scores with how the authors do it. Rerun the script yourself. Can you get the same numbers without the conversation?

## How Much of the Paper Did We Just Reproduce?

Take a look at the two rows your agent reported. If we closed the paper now, what could we say we checked? We started from the authors’ analysis cohort, fit two models, and checked their performance. Someone had already decided which participants to include, what counted as a valid day of wear, and how to turn a week of movement into a single number. Those decisions happened upstream of our CSV.

> Open the authors’ vignette. Find one decision about wear time and one about mortality follow-up. For each, show me the passage you used and tell me whether we have the columns to revisit that decision here. Just report what you find.

Suppose a participant was alive at their last interview, but that interview was only three years after their exam. Would you count them as a five-year survivor? Look up how the authors handled that case. Now try the same reasoning for a participant who died three years after the exam. Why can we assign the second person a label?

## Follow a Prediction Through One Fold

Pick fold 1. Imagine you’re holding its rows off to the side while your partner trains the model on everyone else. Which information can your partner see? When do you need to uncover the outcomes for fold 1?

> Add a short audit to analysis/replicate.py. For fold 1, print the number of training and test participants, the number of test deaths, and how many IDs appear in both sets. Then show how often each participant gets a test prediction across the ten folds. Run it and pause.

You can check the overlap yourself. Find your agent’s train and test masks and read this expression aloud:

```python
set(data.loc[train, "SEQN"]) & set(data.loc[test, "SEQN"])
```

✅ **Check:** Fold 1 holds out 299 people, including 30 who died. That leaves 2,679 for training. The intersection should be empty, and every person should get one held-out prediction. If your agent got the right AUC but you can’t locate those rows, ask it to walk you through the script.

## Change One Decision

The paper uses survey weights. Some NHANES participants represent more people in the target population than others. What happens if every participant counts equally when we **score** a model? Make a prediction first. Can you even tell which direction the AUC should move?

> Take the held-out probabilities we already made. For each single-predictor model, calculate AUC inside each fold twice: once with the survey weights and once with equal weights. Keep the fitted models, scores, folds, and averaging rule fixed. Print the two versions side by side. Label the extra column “workshop experiment.”

Find the call to `roc_auc_score()`. Which argument changed? Pick a fold where the scores differ and ask the agent to show one correctly ranked death–survivor pair and one incorrectly ranked pair. Look at their weights. Two pairs are enough to illustrate what’s being counted, even though the AUC uses every eligible pair.

**Compare with a neighbor.** Give them a two-sentence replication note. In the first sentence, say which result you matched and which data you started from. In the second, name one decision that changed your result or that you’d need more data to check. Could they tell where the reproduction ends and your experiment begins?

[Next: Take the Model Apart](2_Take_the_Model_Apart.md)
