# Take the Model Apart

## Look at the People First

> Write and run analysis/explore.py. Count people and five-year deaths. Make a two-row table showing median age and median activity for people who survived and people who died. Use ordinary sample counts and medians. Stop after the table.

✅ **Check:** There are 297 deaths among 2,978 people. Median age is about 76 among those who died and 64 among survivors. Median activity is 0.96 and 1.79, respectively, in the archive’s scaled units.

🔔 **Question:** If you predicted “survived” for everyone, you’d be about 90% accurate. How many deaths would you catch?

Now break those two rows apart. A useful first question is whether older participants also tend to move less. If they do, how much of what we learned from activity could we already have learned from age?

> Add three age groups to the exploration: 50 to under 60, 60 to under 70, and 70 to under 85. Within each group, show the number of participants, median TAC, and the fraction who died within five years. Use the input rows as they are. Show the table before drawing a conclusion.

Across the three groups, median activity falls from **2.21** to **1.80** to **1.21**. The fraction who died rises from about **3%** to **7%** to **19%**. Those are descriptions of the people in our file. If you want population estimates, the survey design matters.

**Try a plot.** Ask for two activity histograms for the 70-and-up group, one for each outcome. Give them the same horizontal axis and bins, and show the fraction of each group in each bin. Save the code in `analysis/explore.py` and the figure in `outputs/`. Where do the distributions overlap? Point to a range of activity where you’d hesitate to guess someone’s outcome. If the plot used raw counts, how would the larger number of survivors affect what you see?

## Build a Classifier

> Write and run analysis/classify.py. Use age and activity together to predict five-year death. Fit logistic regression without a penalty, then a random forest with 300 trees, both features available per split, minimum leaf size 30, and seed 42. Reuse the replication’s folds and weights for both models. Save one held-out probability per model per person in outputs/predictions.csv alongside their ID. Report both AUCs and stop.

Open the part of the script that scores a fold. Look for the equivalent of these lines. Check that `X` contains only `Age` and `TAC`.

```python
model.fit(X[train], y[train], sample_weight=w[train])
score[test] = model.predict_proba(X[test])[:, 1]
```

**AUC** asks how often a person who died ranks above a survivor in a randomly drawn pair, with half credit for ties. The paper weights those comparisons. Both models land around 0.79. What helped more: adding activity to age, or switching algorithms?

## What Did the Models Learn?

Pick one held-out fold. Consider three hypothetical people aged 70 with activity values of 1, 2, and 3. Make a quick sketch of how you expect their scores to change. Does either model have to follow the shape you drew?

> Use the two models trained with fold 1 held out. Score those three examples. Then keep activity fixed at 2 and try ages 55, 65, and 75. Print a small table with inputs and both probabilities. Keep the hypothetical examples out of the performance calculations.

In logistic regression, a one-unit change in activity gives the same change in **log odds** at each age in our specification. It can give different changes in probability. A forest averages predictions from trees that split the data into groups. Two nearby inputs can land together in many trees. Look at your table: which model gives a smoother pattern? Could you work out which model is more accurate from those six examples alone?

Now look back at the four held-out scores. Comparing age alone with age plus activity tells you what you gained by measuring movement. Comparing the two age-plus-activity models tells you what you gained by changing algorithms. Write down both differences. Which would you mention first to a researcher deciding whether to collect accelerometer data?

## Pick a Cutoff

> In analysis/errors.py, use the saved predictions. Imagine we have 298 invitations for a follow-up study. For each model, flag the 298 highest scores, breaking ties by ascending ID. Join the outcomes by ID. Count true positives, false positives, false negatives, and true negatives in people. Then try 596 invitations. Keep the scores fixed. Run the script.

At 298 invitations, logistic regression flags **103** people who died and **195** who survived. It misses **194** deaths. **Precision** asks how many flagged people died (103/298). **Recall** asks how many of all deaths we flagged (103/297). Both are about 35% here. What happens at 596? Why does AUC stay put?

### What Did the Extra Invitations Buy?

At 298 invitations the two denominators happen to be almost identical. Double the budget and the distinction gets much easier to see. The logistic model now reaches **163 of 297 deaths**, and **433 of the 596 invitees** survived. Calculate precision and recall before asking your agent to check. Then subtract your first set of counts from your second: how many of those **additional** 298 invitations reached someone who died?

Here’s a different benchmark. If we invited 298 people completely at random, how many deaths would we expect to reach? Use the observed event rate to make a back-of-the-envelope estimate. Compare it with 103. How would you describe the value of the model to someone who sees “35% precision” and thinks it sounds low?

## 🥊 Challenge 2 — Investigate a Miss

> Add one table to analysis/errors.py for the logistic model at 298 invitations. Show the count and median age and activity in each confusion-matrix cell. Compare false negatives with true positives, then false positives with true negatives. Give me one pattern supported by the table and one possible explanation we’d need new data to test. Stop before fitting anything else.

Does the explanation follow from the data? Age and activity help explain why someone got a particular **score**. They tell us much less about why that person died or survived.

✅ **Check:** Among people who died, the missed group had a median age of about **70**. The flagged group had a median age of about **81**. Among people the model flagged, median age was about **81** for both survivors and deaths. So “the model flags older people” gets us partway. It doesn’t tell us much about which of those older adults will survive.

**Ask one more question.** Pick a false positive close to the invitation cutoff and a false negative just below it. Have the agent show their age, activity and predicted probability side by side. How different were the scores? What changed when you expanded the invitation list? Keep your explanation at the level of the measurements. There’s no individual medical history in this table.

**Compare the invitation lists.** The forest has a slightly higher AUC but catches **97** deaths in its top 298, compared with **103** for logistic regression. Ask the agent to count how many people appear on both lists and to summarize outcomes among the people each model alone would invite. Why can a model win the overall ranking comparison and lose this particular one? Decide which result you’d show someone who actually has to send the invitations.

[Next: Think Bigger](3_Think_Bigger.md)
